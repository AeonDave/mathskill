# Interval and ball arithmetic: models, libraries, exact inputs, boxes

Runs on 2026-12-09: python-flint 0.9.0 and mpmath 1.3.0 under Python 3.14 (Windows), SageMath 10.10 in the lab. IntervalArithmetic.jl, INTLAB, CAPD, COSY and MPFI-as-a-C-library are doc-verified only.

## Models and what each loses

| Model | Stores | Gains | Loses | Implementations |
|---|---|---|---|---|
| Inf-sup interval | [a, b] with outward-rounded endpoints | Simple, IEEE 1788 standardized | Dependency: each occurrence of x is independent, so x − x = [−w, w]; wrapping of rotated sets | MPFI (Sage `RIF`), mpmath `iv`, IntervalArithmetic.jl, INTLAB, CAPD `interval` |
| Midpoint–radius ball | m ± r, r a low-precision bound | Cheap at high precision: the radius costs 30 bits, not p | Same dependency effect, plus sign information: [0.5 ± 0.5]² = 0.25 ± 0.75, where inf-sup gives [0, 1]; complex balls are rectangles of real balls | Arb in FLINT (python-flint `arb`/`acb`, Sage `RBF`/`CBF`, Arblib.jl) |
| Affine form | x₀ + Σ xᵢεᵢ, εᵢ ∈ [−1, 1] | Linear correlations cancel: x − x = 0 | Each nonlinear operation adds a fresh noise symbol; cost grows with their number | Not covered by the tools run here |
| Taylor model | Polynomial in the box variables + interval remainder | Error O(wⁿ⁺¹) on a box of width w; tames dependency and wrapping in ODE flows | Cost grows with degree and dimension; remainder bounding is the delicate step | COSY INFINITY ([project page](https://www.bmtdynamics.org/cosy/)), INTLAB Taylor model toolbox, CAPD `map`/`dynsys` jets |

The dependency effect, run in Sage: `x = RIF(1,2); x - x` prints `0.?` with `absolute_diameter()` equal to `2.00000000000000`; in python-flint `arb(0.5, 0.5) - arb(0.5, 0.5)` prints `[+/- 1.01]`. Reformulate so that each variable occurs once (x(1 − x) rather than x − x²) or use a centred form below. The single-occurrence rule gives the exact range in inf-sup arithmetic; in ball arithmetic a product of balls containing 0 still overestimates, so evaluate sign-critical factors with `RIF`/`iv` or split where they change sign.

Wrapping: enclosing the image of a box under a rotation in a new axis-parallel box multiplies the volume at each step; iterating a linear flow in a fixed frame grows widths exponentially even for an isometry. Lohner's method propagates a moving parallelepiped frame (QR) for this reason; INTLAB ships "AWA toolbox implementing Lohner's method" ([INTLAB page](https://www.tuhh.de/ti3/rump/intlab/), version 14.1 in 2026).

## python-flint `arb`/`acb` (smoke-tested)

- Precision: `ctx.prec = 128` or the context manager `with ctx.workprec(128):`; `ctx.dps` is the decimal view. Default 53 bits. Rebuild inputs inside the new precision; a ball built at low precision keeps its radius.
- Input: `arb(0.1)` is exact (`rad() == 0`, `is_exact()` True) and equals the double nearest 0.1. `arb("0.1")` prints `[0.100000000000000 +/- 1.12e-17]` and contains 1/10; `arb("1 +/- 0.5")` and `arb(mid, rad)` build balls; `arb(fmpq(1,10))` encloses 1/10.
- Predicates: `x.contains(y)` (y ⊆ x), `x.contains_interior(y)`, `x.overlaps(y)`, `x.contains_integer()`, `x.is_exact()`, `x.mid()`, `x.rad()`, `x.lower()`, `x.upper()`, `x.intersection(y)`, `x.union(y)`.
- Comparisons are "proved for all points" predicates. For `s = arb("0.1") + arb("0.2")`, `t = arb("0.3")`, run output: `s > t`, `s < t`, `s >= t`, `s == t`, `s != t` are all `False`, `s.overlaps(t)` is `True`. mpmath `iv` instead uses three-valued logic: `iv.mpf([1,2]) < 2` returns `None` ([mpmath contexts docs](https://mpmath.org/doc/current/contexts.html)).
- Polynomials and matrices: `arb_poly`, `acb_poly` (`roots`, `evaluate`, `derivative`), `arb_mat`, `acb_mat` (`solve`, `inv`, `det`, `eig`, `charpoly`, `exp`); exact-coefficient isolation lives on `fmpz_poly.complex_roots()`. See `validated-solving.md` for the certified calls.
- Special functions on `arb`/`acb` (`gamma`, `zeta`, `hypgeom_2f1`, `bessel_j`, `lambertw`, `airy`, `polylog`, …) return enclosures. Arb guarantees containment, not correct rounding: the midpoint need not be the nearest float.

## Other libraries

| Library | Run / doc | Call and convention |
|---|---|---|
| Sage `RIF`, `RBF`, `CBF` | Run | `RBF(0.1)` → `[0.1000000000000000 +/- 5.56e-18]` encloses the double; `RBF("0.1")` → radius 1.12e-17 encloses 1/10; `RIF("0.1").str(style="brackets")` → `[0.099999999999999991 .. 0.10000000000000001]`. `RBF(0,1) > 0` and `RBF(0,1) < 0` are both `False`. `p.roots(RIF)` isolates real roots exactly for `p` over `QQ`. |
| mpmath `iv` | Run | `iv.mpf('0.1')` encloses 1/10, `iv.mpf(0.1)` is the degenerate interval at the double 0.1 (run: both endpoints 0.10000000000000000555), so it does not contain 1/10. The docs call interval support "still experimental, and many functions do not yet properly support intervals" ([mpmath contexts](https://mpmath.org/doc/current/contexts.html)); restrict it to the documented arithmetic, `exp`, `log`, `sin`, `cos`, powers. |
| IntervalArithmetic.jl | Doc | `interval(a, b)` returns a decorated `Interval` with an `isguaranteed` (NG) flag; `bareinterval` drops decorations, so `sqrt` silently discards a negative part. `interval(0.1)` does not contain 1/10; `I"0.1"` does ([construction manual](https://juliaintervals.github.io/IntervalArithmetic.jl/stable/manual/construction/)). An interval marked not guaranteed comes from an unsafe conversion. |
| INTLAB (MATLAB/Octave) | Doc | Version 14.1 (2026): verified dense and sparse linear systems, nonlinear systems, eigenproblems including clusters, verified factorizations (`lu`, `chol`, `qr`, `svd`, `eig`), polynomial zeros, quadrature, Lohner ODE (AWA) and Taylor models, verified global optimization ([INTLAB](https://www.tuhh.de/ti3/rump/intlab/)). |
| CAPD | Doc | C++ templates: `interval` over double, long double or multiprecision; `map` for derivatives; `dynsys` rigorous ODE solvers and Poincaré maps ([CAPD](http://capd.ii.uj.edu.pl/), [CAPD::DynSys, arXiv:2010.07097](https://arxiv.org/abs/2010.07097)). |
| MPFR / MPFI | Doc | MPFR rounds each elementary function correctly in the requested direction; MPFI builds inf-sup intervals on it. Sage `RIF` is the MPFI wrapper. |

## Floating-point inputs and rounding in Python

- Python floats round to nearest; there is no portable way to set the rounding direction from Python, and NumPy offers none. An emulation that widens each `+ − × ÷ √` result by one ulp with `math.nextafter(x, ±inf)` is valid because IEEE 754 rounds these correctly; it is invalid for `math.exp`, `math.sin`, `math.pow`, which call the platform libm without a correct-rounding guarantee. Prefer Arb.
- A decimal literal in source code is already rounded before any interval library sees it. Pass strings or rationals. The double `0.1` exceeds 1/10 by about 5.55e-18; the error is not symmetric and has a different sign for 0.3.
- `math.fma` rounds once (Python 3.13+): `math.fma(0.1, 10, -1)` = 5.551115123125783e-17 while `0.1*10 - 1` = 0.0 (run). A C/C++ compiler allowed to contract `a*b + c` into an FMA changes results of the same source; see `pitfalls-and-checklist.md`.

## Inequalities on a box: subdivide, centre, then add precision

- Natural interval extension: overestimation O(w) in the box width w. Mean-value form f(m) + f′(X)(X − m) with m the midpoint: overestimation O(w²), so it wins on small boxes and near a minimum of a smooth function. Taylor models push to O(wⁿ⁺¹).
- Raising precision only removes rounding error; it does nothing against dependency. Run: f(X) = X − X² + 10⁻⁶ on X = [0, 1] (true minimum 10⁻⁶ > 0) evaluates to `[+/- 1.51]` at 53 bits and at 1000 bits alike (true range of the ball [−0.999999, 1.500001]; the last digit is a display guard). Adaptive bisection proves f > 0 with 38 accepted dyadic boxes for the natural extension and 18 for the mean-value form (margins 10⁻² and 10⁻⁴: 13/6 and 26/12).
- Bisect adaptively on the boxes that fail, with exact dyadic endpoints (`arb(fmpq_mid, fmpq_rad)`), and record every accepted box as the certificate. Near a touching point (minimum exactly 0) no finite subdivision succeeds: prove the local statement analytically (a sign of f″, a factorization) and subdivide only away from it.
- In dimension d the box count grows like (1/w)^d: reduce dimension by symmetry, monotonicity in a variable (check the sign of ∂f/∂xᵢ on the box and evaluate at one face), or a convexity argument before subdividing.

## Example: floats give the wrong sign, balls decide

Rump's expression at a = 77617, b = 33096 has the exact value −0.8273960599…; binary64 returns +1.17. At 53 bits the ball is wide and decides nothing, which is the correct outcome; at 128 bits it proves the sign.

```python
from fractions import Fraction as F
from flint import arb, ctx, fmpq

def rump(a, b, c1, c2):
    return (c1 - a**2) * b**6 + a**2 * (11 * a**2 * b**2 - 121 * b**4 - 2) + c2 * b**8 + a / (2 * b)

naive = rump(77617.0, 33096.0, 333.75, 5.5)
exact = rump(F(77617), F(33096), F(33375, 100), F(11, 2))
assert naive > 0 and exact < 0                      # binary64: wrong sign

with ctx.workprec(53):
    v = rump(arb(77617), arb(33096), arb("333.75"), arb("5.5"))
    assert not (v < 0) and not (v > 0)              # undecided, both comparisons False
with ctx.workprec(128):
    v = rump(arb(77617), arb(33096), arb("333.75"), arb("5.5"))
    assert v < 0 and v.overlaps(arb(fmpq(exact.numerator, exact.denominator)))
```

The same expression scales to any polynomial with large cancellation: increase the precision until the comparison returns `True` or the cost becomes the obstacle, then switch to exact rationals if the inputs are rational.
