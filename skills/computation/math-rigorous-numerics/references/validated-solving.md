# Validated solving: zeros, roots, linear algebra, integrals, ODEs, optimization, zeta

Runs on 2026-12-09: python-flint 0.9.0 (Windows), SageMath 10.10 and PARI/GP in the lab. CAPD, COSY, INTLAB, MPSolve and ore_algebra (absent from the lab's Sage) are doc-verified only.

## Existence and uniqueness of a zero

| Test | Inputs | Conclusion on success | Notes |
|---|---|---|---|
| Interval Newton | Box X, point m ∈ X, enclosure F′(X) not containing a singular matrix | N(X) = m − F′(X)⁻¹f(m) ⊂ int X: exactly one zero in X. N(X) ∩ X = ∅: no zero in X | Iterate X ← N(X) ∩ X to tighten; a quadratic contraction confirms a simple zero |
| Krawczyk | X, y ∈ X, any nonsingular approximate inverse Y of f′(y) | K(X) = y − Y f(y) + (I − Y F′(X))(X − y) ⊂ int X: unique zero in X | No interval inverse needed; standard for systems |
| Miranda / Poincaré–Miranda | Continuous f, opposite weak signs of fᵢ on the two i-faces of a box | Existence only | Use after a preconditioning by a nonsingular matrix; never gives uniqueness |
| Radii polynomial | C¹ map F between Banach spaces, bounded injective linear A from target to source, ‖AF(x̄)‖ ≤ Y, ‖I − A DF(x)‖ ≤ Z(r) on the closed ball of radius r > 0 about x̄ | Y + (Z(r)−1)r < 0 gives a unique zero there | [Radii polynomial approach, Thm. 2.1, Remark 2.2](https://www.math.mcgill.ca/jplessard/Publications_files/compuproofsDEs.pdf#page=3) |

**Which equation did the contraction solve?** The inequality makes T(x)=x−AF(x) a contraction into the ball. Its fixed point solves AF(x)=0. For square finite matrices ‖I−A DF(x̄)‖<1 forces A invertible. This shortcut fails in sequence spaces. On ℓ² let F(x)=(1,x₁,x₂,…) and let A discard the first coordinate. Then T ≡ 0, Y = Z = 0 at x̄ = 0, yet F has no zero. For a block-diagonal A check the finite block's kernel and every tail multiplier, including exceptional modes. A lost equation needs a separate argument.

Interval Newton with a regular derivative enclosure cannot certify a multiple zero directly. Use deflation or count zeros with multiplicity by the argument principle. A count of two still allows two simple zeros.

```python
from flint import arb, ctx
ctx.prec = 53
f  = lambda x: x**3 - 2*x - 5          # Wallis' cubic
df = lambda x: 3*x**2 - 2
X = arb("2.1 +/- 0.1")                  # the box [2, 2.2]
N = arb(X.mid()) - f(arb(X.mid())) / df(X)
assert X.contains_interior(N)
assert N > 2 and N < arb("2.2")  # the input ball can be slightly wider than [2,2.2]
for _ in range(4):                      # contract: quadratic convergence of the radius
    X = N.intersection(X)
    N = arb(X.mid()) - f(arb(X.mid())) / df(X)
assert N.rad() < 1e-14 and N.overlaps(arb("2.0945514815423265915"))
```

## Polynomial roots

| Call | Input | Output | Trust |
|---|---|---|---|
| python-flint `fmpz_poly(c).complex_roots()` (also `fmpq_poly`) | Exact coefficients, any multiplicities | `[(acb, m), …]`: disjoint balls with multiplicity, via exact squarefree factorization | Proved |
| `acb_poly(c).roots(tol=None, maxprec=None)` | Ball coefficients, squarefree | Isolating balls; raises `ValueError: roots() failed to converge: insufficient precision, or squareful input` | Proved on success |
| PARI `polrootsreal(T, [a,b])` | Real coefficients (rounded to rationals) | Real roots to `realprecision`, multiplicities repeated | Uspensky / Rouillier–Zimmermann; "barring bugs" guaranteed ([PARI docs](https://pari.math.u-bordeaux.fr/dochtml/html/Polynomials_and_power_series.html)) |
| PARI `polroots(T)` | Any | Floats, no enclosures | Accuracy documented only for rational coefficients |
| Sage `p.roots(RIF)`, `p.roots(ComplexBallField(100))` | `p` over `QQ` | Intervals / balls | Proved |
| MPSolve `mpsolve file.pol`, `mpsolve -as` (secular algorithm) | Integer, rational or float coefficients | Approximations with "guaranteed inclusion radii" ([MPSolve](https://numpi.dm.unipi.it/scientific-computing-libraries/mpsolve/)) | Doc-verified |

Lab run with `default(realprecision,19)`: `polrootsreal(x^3-2*x+1)` → `[-1.618033988749894848, 0.6180339887498948482, 1.000000000000000000]~`; Sage `(t^3-2*t+1).roots(RIF, multiplicities=False)` → `[-1.61803398874989484820458683437?, 0.6180339887498948482045868343657?, 1.000000000000000000000?]`.

## Linear systems and eigenvalues

- `arb_mat.solve(B)` / `acb_mat.solve(B)`: enclosure of the solution, or `ZeroDivisionError` if A is not proved nonsingular (`nonstop=True` returns NaN). `algorithm="lu"` or `"precond"` for wide inputs; `"approx"` returns floats "without error bounds".
- `acb_mat.eig()`: succeeds only if all n eigenvalues are proved simple and pairwise isolated, else `ValueError: failed to isolate eigenvalues`. Default `algorithm="vdhoeven_mourrain"` (faster); `"rump"` gives tighter balls. `left=True`/`right=True` add eigenvector enclosures with L = R⁻¹ ([Arb acb_mat docs](https://flintlib.org/doc/acb_mat/index.html), `acb_mat_eig_simple`). `multiple=True` returns runs of identical balls, each run of k containing exactly k eigenvalues: a cluster, not a proof of multiplicity k. The 20×20 Hilbert matrix fails at 53 bits; raise `ctx.prec`.
- Gershgorin discs bound eigenvalues of any matrix but separate them only when discs are disjoint; apply them to R⁻¹AR with an approximate eigenvector matrix R (done in ball arithmetic) to get tight radii. For symmetric matrices, Weyl's inequality with a ball enclosure of A − R D Rᵀ does the same.
- INTLAB covers verified dense, sparse, underdetermined and least-squares systems, and eigenvalue clusters ([INTLAB 14.1](https://www.tuhh.de/ti3/rump/intlab/)); Rump's survey, [Acta Numerica 19 (2010)](https://doi.org/10.1017/S096249291000005X), states the methods.

## Integrals

- `acb.integral(func, a, b, params=None, rel_tol=None, abs_tol=None, deg_limit=None, eval_limit=None, depth_limit=None, use_heap=None, verbose=None)` uses the Petras algorithm: adaptive bisection with Gauss–Legendre rules whose error is bounded through |f| on complex ellipses, so no derivatives are needed ([Johansson, arXiv:1802.07942](https://arxiv.org/abs/1802.07942)).
- `func(x, analytic)` must return an `acb`. When `analytic` is True it must return a non-finite ball unless f is analytic on the ball x; meromorphic functions do this automatically (poles give infinite balls), branch cuts do not: forward the flag (`x.sqrt(analytic=a)`, `x.log(analytic=a)`). `abs`, `max`, piecewise definitions: split the path at the kinks and integrate analytic pieces.
- The C routine returns a valid enclosure even on `ARB_CALC_NO_CONVERGENCE`; improper integrals "must be truncated or transformed by the caller" ([acb_calc docs](https://flintlib.org/doc/acb_calc/index.html)): bound the tail by hand and add it as a ball.
- Sage `CBF.integral(f, a, b)` wraps the same routine.

## ODEs and flows

- Taylor-series step with an interval remainder plus a priori enclosure (Picard–Lindelöf on a box); Lohner's QR frame or Taylor models (COSY, CAPD) to contain wrapping. Tucker's Lorenz solver partitions sections and uses directed-rounding intervals ([FoCM 2 (2002)](https://doi.org/10.1007/s002080010018)). CAPD `dynsys` provides C⁰–Cʳ rigorous solvers and Poincaré maps ([arXiv:2010.07097](https://arxiv.org/abs/2010.07097)). INTLAB ships AWA (Lohner) and a Taylor model toolbox.
- Linear ODEs with polynomial coefficients (D-finite functions): ore_algebra's `dop.numerical_solution(ini, path, eps)` and `dop.numerical_transition_matrix(path, eps)` return balls, handle regular singular points and analytic continuation along a path ([ore_algebra.analytic source](https://github.com/mkauers/ore_algebra/blob/master/src/ore_algebra/analytic/__init__.py); [Mezzarobba, arXiv:1607.01967](https://arxiv.org/abs/1607.01967)). Doc example: `((x^2+1)*Dx^2 + 2*x*Dx).numerical_solution([0, 1], [0, 1], 1e-30)` → `[0.7853981633974483096156608458198...]` (arctan 1).
- Widths grow with time at the rate of the flow's expansion; for chaotic flows the reachable time at fixed precision is limited by the Lyapunov exponent. Prove statements on short pieces (sections, return maps) rather than long trajectories.

## Global optimization

Branch and bound: keep boxes with an interval lower bound F(X); an upper bound u from point evaluations in ball arithmetic; discard X if inf F(X) > u; discard by monotonicity if 0 ∉ ∂f/∂xᵢ(X) and X is interior; split the rest. The certificate is the final list of boxes with their bounds; the minimum lies in the union of surviving boxes. Constrained problems add interval feasibility tests. INTLAB implements verified (constrained) global optimization; Rump, [Optim. Methods Softw. (2018)](https://doi.org/10.1080/10556788.2018.1435649). For polynomial objectives an SOS certificate rounded to exact rationals is the alternative (`math-optimization`).

## Special functions, zeta zeros

- Arb special functions (`arb`/`acb` methods: `gamma`, `zeta`, `hypgeom_*`, `bessel_*`, `elliptic_*`, `polylog`, `lambertw`, `airy_ai_zero`, `legendre_p_root`) return enclosures; the parameters must be enclosed exactly too.
- `acb.zeta_zero(1)` → `0.500000000000000 + [14.1347251417347 +/- 9.01e-15]j`: the real part is exact because the zero is isolated on the critical line (Riemann–Siegel sign changes plus Turing's count). `arb(100).zeta_nzeros()` → `29.0000000000000`. `acb.zeta_zeros(n, num)` gives consecutive zeros; Platt's method serves large heights ([Arb acb_dirichlet docs](https://flintlib.org/doc/acb_dirichlet/index.html)).
- Records: RH verified up to height 3·10¹² with interval arithmetic (Platt–Trudgian, [arXiv:2004.09765](https://arxiv.org/abs/2004.09765), 2020/21); re-check for a later record before citing.

## Example: what each certified call says

```python
from flint import acb, acb_mat, arb_mat, fmpz_poly, ctx
ctx.prec = 53
roots = (fmpz_poly([-5, -2, 0, 1]) * fmpz_poly([1, 0, 1])**2).complex_roots()
assert sorted(m for _, m in roots) == [1, 1, 1, 2, 2]      # +-i found with multiplicity 2

E = acb_mat([[2, 1], [1, 3]]).eig()                        # proved simple, isolated
assert all(e.imag.contains(0) for e in E) and not E[0].overlaps(E[1])
try:
    acb_mat.dft(4).eig()                                   # eigenvalue 1 is double
    raise AssertionError
except ValueError:
    pass
C = acb_mat.dft(4).eig(multiple=True)                      # a cluster ball, counted twice
assert sum(1 for c in C if c.overlaps(acb(1))) == 2

good = acb.integral(lambda x, a: x.sqrt(analytic=a), 1, 4)
bad  = acb.integral(lambda x, a: x.sqrt(), 1, 4)           # branch cut ignored
assert good.real.overlaps(acb(14).real / 3) and not bad.real.overlaps(acb(14).real / 3)
try:
    arb_mat([[1, 1], [1, 1]]).solve(arb_mat([[1], [2]]))
    raise AssertionError
except ZeroDivisionError:
    pass
```
