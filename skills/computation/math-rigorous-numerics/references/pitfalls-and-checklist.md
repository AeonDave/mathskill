# Pitfalls that void a "rigorous" computation, and the reporting checklist

Runs on 2026-12-09 with python-flint 0.9.0 and Python 3.14. GCC behaviour is quoted from the [GCC optimize-options manual](https://gcc.gnu.org/onlinedocs/gcc/Optimize-Options.html) (current online version).

## Failure modes

| Failure | How it enters | Detect | Fix |
|---|---|---|---|
| Unvalidated input constant | A decimal literal (`0.1`, `333.75` is fine, `2.7182818` is not e) or a constant pasted from a float printout | Grep the code for float literals feeding a ball constructor; `arb(x).is_exact()` on a value meant to be irrational | Strings, `fmpq`, or library constants (`arb.pi()`, `arb.const_e()`); for physical or table data, a ball with the stated uncertainty |
| A "proof" about the doubles, not the reals | `arb(0.1) + arb(0.2) > arb(0.3)` is `True` at 64 bits: a true statement about binary64 values, false for 1/10 + 2/10 vs 3/10 | Same as above | Build the mathematical input; equality of non-exact quantities is never decidable by balls: prove it exactly |
| Non-correctly-rounded library function | `math.exp`, `numpy.sin`, C `libm`, GPU intrinsics, then "outward rounding by one ulp" | Any transcendental call outside Arb or MPFR | Use Arb, MPFR; widening by one ulp is valid only after `+ − × ÷ √` and `fma` |
| Compiler contraction to FMA | GCC: "-ffp-contract=off for C in a standards compliant mode (-std=c11 or similar), -ffp-contract=fast otherwise" | Results differ between `-std=c11` and `-std=gnu11`, or between machines | `-ffp-contract=off` for hand-rolled rounding code, or code whose correctness does not depend on the rounding of each operation |
| Rounding-mode changes optimized away | GCC defaults to `-fno-rounding-math`, which assumes round-to-nearest and constant-folds; the manual calls `-frounding-math` experimental and incomplete | Directed-rounding code compiled without it | Use a library that does not rely on the hardware mode (Arb, MPFI) or verify the binary |
| `-ffast-math` / `-Ofast` | Sets `-ffinite-math-only`, `-funsafe-math-optimizations`, `-fno-rounding-math`: reassociation, NaN/Inf assumptions | Build flags of every linked object | Never for the validated part |
| Python's FMA difference | `math.fma(0.1, 10, -1)` = 5.55e-17, `0.1*10 - 1` = 0.0 | — | Do not reuse float residuals as bounds |
| Parallel non-determinism | Reduction order changes float sums; interval sums stay valid but widths vary | Repeat runs differ | Fine for the non-rigorous approximate solution if it is validated afterwards; log the validated run itself |
| Mixed chain | An approximate step (SciPy root, `eig(algorithm="approx")`, `solve(algorithm="approx")`, `mp` quadrature) feeds a conclusion without validation | Trace each number in the decisive inequality back to an enclosure | Treat approximate output only as a starting point for Krawczyk/Kantorovich |
| Undecided read as decided | `not (x < 0)` taken as `x >= 0`; mpmath `iv` returns `None` for undecided, which is falsy | Search for negated comparisons | Test the needed predicate positively (`x >= 0`, `x > 0`) |
| NaN and infinite balls | `arb(1) / arb("0 +/- 1")` prints `nan`; every comparison with it is `False` | `x.is_finite()` before any conclusion; Arb never overflows exponents but IEEE intervals do | Treat non-finite as failure; split the box at the singularity |
| Uniqueness beyond the box | Interval Newton/Krawczyk proves one zero in X; the write-up says "the zero" globally | Compare the claim's domain with X | Exclude the complement separately (bound \|f\| from below there, or count zeros by the argument principle) |
| Wrong domain for analytic routines | `acb.integral` with a branch-cut integrand ignoring `analytic` returns [4.66941489478101 ± 7.48e-15] for ∫₁⁴√x = 4.6667 | — | Forward `analytic`; split at kinks |
| Truncated tail left out | Series, improper integrals, Fourier coefficients | Every infinite object in the reduction | Add an explicit tail ball |

## An enclosure too wide to decide: which remedy

| Width dominated by | Symptom | Remedy |
|---|---|---|
| Rounding (cancellation of huge terms) | Width falls by 2^Δp when precision rises by Δp | Raise `ctx.prec`, rebuilding inputs |
| Dependency (repeated variables) | Width independent of precision, shrinks linearly with the box | Reformulate so variables occur once; mean-value or Taylor form; subdivide |
| Wrapping (iterated maps, ODE) | Width grows geometrically with steps even at high precision | Lohner frame, Taylor models, shorter steps, change of coordinates |
| Input uncertainty | Width equals that of the inputs times a condition number | Tighter inputs; otherwise the claim is false or not provable at this resolution |
| A touching point (minimum exactly at the bound) | Boxes near one point never pass | Prove the local statement analytically, subdivide elsewhere |

## Example: inputs and comparison semantics

```python
import math
from fractions import Fraction
from flint import arb, fmpq, ctx

with ctx.workprec(64):
    assert arb(0.1) + arb(0.2) > arb(0.3)           # true for the doubles, false for decimals
for bits in (64, 1000):
    with ctx.workprec(bits):
        s, t = arb("0.1") + arb("0.2"), arb("0.3")  # the decimal statement: equality
        assert not (s > t) and not (s < t) and not (s == t) and s.overlaps(t)
assert fmpq(1, 10) + fmpq(2, 10) == fmpq(3, 10)     # equality needs exact arithmetic

x = arb("0 +/- 1e-30")
assert not (x < 0) and not (x >= 0)                 # "not negative" is not "nonnegative"
assert not (arb(1) / x).is_finite()
fused = float(Fraction(0.1) * 10 - 1)               # what one rounding gives: 2**-54 = 5.55e-17
assert fused == 2**-54 and 0.1 * 10 - 1 == 0.0      # two roundings lose it
if hasattr(math, "fma"):                            # math.fma exists from Python 3.13
    assert math.fma(0.1, 10, -1) == fused
```

## Example: precision does not cure dependency; reformulate, centre, subdivide

```python
from flint import arb, fmpq, ctx
from mpmath import iv

c = arb("1e-6")
naive = lambda X: X - X * X + c                     # x appears twice; true minimum on [0,1] is 1e-6
factored = lambda X: X * (1 - X) + c                # same function

for bits in (53, 1000):
    with ctx.workprec(bits):
        assert not (naive(arb(0.5, 0.5)) > 0)       # [+/- 1.51] at every precision
assert not (factored(arb(0.5, 0.5)) > 0)            # a ball product loses the sign: [+/- 1.01]
Y = iv.mpf([0, 1])
assert Y * (1 - Y) + iv.mpf("1e-6") > 0             # inf-sup product keeps it: one box suffices

def boxes(F):
    todo, done = [(fmpq(0), fmpq(1))], 0
    while todo:
        a, b = todo.pop()
        if F(arb((a + b) / 2, (b - a) / 2)) > 0:
            done += 1
        else:
            todo += [(a, (a + b) / 2), ((a + b) / 2, b)]
    return done

def centred(X):
    m = arb(X.mid())
    return naive(m) + (1 - 2 * X) * (X - m)        # mean-value form

assert (boxes(naive), boxes(factored), boxes(centred)) == (38, 20, 18)
```

Midpoint-radius multiplication of [0.5 ± 0.5] by itself gives 0.25 ± 0.75: balls trade the endpoint-sign information of inf-sup intervals for speed at high precision. When a proof rests on signs of factors, evaluate those factors in an inf-sup library (Sage `RIF`, MPFI) or split the box where the factors change sign.

## Checklist before writing "proved by computation"

- [ ] Every input is exact or an enclosure of the mathematical constant; no float literal enters a ball.
- [ ] Every operation in the logical chain is enclosure-preserving (Arb, MPFI, an IEEE 1788 library with guaranteed flag, or exact); approximate steps are only starting points.
- [ ] Every comparison used is the positive predicate that the claim needs, and it returned `True`.
- [ ] Domains match the lemma: closed boxes cover the set, endpoints are included, excluded neighbourhoods and tails have their own proofs.
- [ ] Analytic-routine hypotheses hold (`analytic` flag, squarefree input to `acb_poly.roots`, simple eigenvalues for `eig()`).
- [ ] No `-ffast-math`; contraction and rounding-mode flags are stated for compiled code.
- [ ] Uniqueness is stated for the verified set only.
- [ ] Code, versions, precision, inputs, box lists or certificates and a run log are archived; one independent re-run or re-implementation exists for a decisive claim.

## Reporting wording

State what was enclosed, by which tool and version, at which precision, on which domain, and what the success condition was: "For all x in [0, 1] (covered by 38 dyadic intervals), f(x) > 0: each interval's ball evaluation in python-flint 0.9.0 (Arb, 53-bit) has positive lower bound; inputs exact; code and box list in archive A." Avoid "numerically verified" unless the computation was heuristic, and then say so.
