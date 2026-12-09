# Numerical algebraic geometry and certification

HomotopyContinuation.jl (docs v2.24.1), Bertini and PHCpack are not in the lab: statements about them are from their documentation (2026-12). Root counts below were computed in Sage 10.10 and SymPy 1.14.

## What a homotopy run gives you

| Output | Status by default | Upgrade |
|---|---|---|
| List of approximate solutions from `solve` | Heuristic: paths can fail, jump, or merge | Certify each point (below); compare the count with an upper bound |
| "k real solutions" | Heuristic: HC.jl `results(...; only_real=true)` uses `real_atol = 1e-6` on the imaginary part | `certify` reports which certified intervals are real |
| Number of paths tracked | An upper bound on isolated solutions (total degree, multihomogeneous or mixed volume) | — |
| Monodromy solution set | Lower bound; stops heuristically (`max_loops_no_progress = 5`) | `trace_test = true`, or a known count, or certification against a proved upper bound |
| Witness sets / numerical irreducible decomposition (Bertini, HC.jl) | Degrees and dimensions of components, numerically | Exact Groebner or primary decomposition when feasible; certified monodromy/trace test |

[HC.jl certification docs](https://www.juliahomotopycontinuation.org/HomotopyContinuation.jl/stable/certification/); [monodromy docs](https://www.juliahomotopycontinuation.org/HomotopyContinuation.jl/stable/monodromy/); [results docs](https://www.juliahomotopycontinuation.org/HomotopyContinuation.jl/stable/result/).

## Root counts as checks

- **Bézout**: for a square system with degrees d₁..d_n, at most ∏dᵢ isolated solutions in Cⁿ, counted in Pⁿ with multiplicity (n homogeneous polynomials: H_{S/I}(1) ≤ ∏dᵢ when S/I is finite, BFS §1.4 after [CLO05]; bivariate form: [Sturmfels, *Solving systems of polynomial equations*, Thm 3.1](https://math.berkeley.edu/~bernd/cbms.pdf)). Solutions at infinity or on the coordinate hyperplanes eat the difference: in the example below 12 − 7 = 5.
- **Multihomogeneous Bézout**: group variables, take the coefficient of the multidegree product; HC.jl builds such a start system when `variable_groups` are declared (Wampler 1993, total_degree docstring).
- **BKK (Bernstein–Kushnirenko–Khovanskii)**: for generic coefficients on fixed supports, the number of solutions in the torus (C*)ⁿ equals the mixed volume of the Newton polytopes (Bernstein's theorem, 1975; bivariate form: Sturmfels Thm 3.2, where M(P,Q) = area(P+Q) − area(P) − area(Q)). For **any** coefficients, the polyhedral homotopy with that many paths finds all isolated torus solutions, and with conv(supp fᵢ ∪ {0}) all isolated solutions in Cⁿ (Li–Wang; [HC.jl `polyhedral` docstring](https://www.juliahomotopycontinuation.org/HomotopyContinuation.jl/stable/start_systems/)). Convention: MV(P,…,P) = n!·vol(P) with Euclidean volume; Sage `volume()` is Euclidean, `volume(measure='induced_lattice')` (needs `backend='normaliz'`) is the normalized one.
- **Discriminating use**: if the number of *distinct certified* solutions equals a proved upper bound (Bézout, BKK, or a degree from a Groebner basis), the list is complete. Otherwise you have a lower bound only.

## Failure modes

- **Path jumping**: two paths converge to the same endpoint and a solution is missed; detect by duplicate endpoints among nonsingular solutions, rerun with a different random γ (`gamma = cis(2π*rand())` in `total_degree`) and tighter tracker options, compare sets.
- **Singular endpoints**: multiplicity > 1 or positive-dimensional components produce clusters of endpoints (HC.jl separates them with `results(...; only_singular=true)`); Krawczyk and α-theory certify only nonsingular zeros, so a singular endpoint stays uncertified. Deflate, or switch to exact methods.
- **Ill-conditioned but nonsingular** solutions fail certification at 64-bit and succeed at higher precision (`max_precision`, default 256 bits).
- **Undercounting in the literature**: a published Bertini count of 92,736 nonsingular solutions for a 22×22 six-bar linkage start system was undercounted; HC.jl monodromy plus `certify` gave 92,752 distinct certified solutions, a lower bound that refutes the earlier number ([Breiding–Rose–Timme, arXiv 2011.05000, §5](https://arxiv.org/abs/2011.05000)).

## Certification

- **Krawczyk / interval arithmetic**: HC.jl `certify(F, result)` proves for each candidate that an interval box contains a unique true nonsingular solution of the **square** system F, reports which boxes contain real solutions, and counts distinct certified solutions ([BRT](https://arxiv.org/abs/2011.05000); docs example: 18 certified, 4 real, 14 complex). It never proves that no solution is missing.
- **Smale α-theory**: α(f,x) < (13 − 3√17)/4 ≈ 0.157671 certifies that Newton's method from x converges quadratically to a solution; α < 0.03 plus a distance condition certifies that two points approximate distinct solutions; alphaCertified works in exact rational or arbitrary-precision arithmetic and also certifies reality ([Hauenstein–Sottile, arXiv 1011.1091, Thms 2 and 4](https://arxiv.org/abs/1011.1091)).
- **Overdetermined systems**: square up with random combinations, certify, then check the remaining equations exactly or with intervals; alphaCertified validates overdetermined systems only heuristically (same paper, abstract).
- **Positive-dimensional output** (witness sets, irreducible decomposition) has no comparable lightweight certificate; treat the decomposition as a conjecture to confirm algebraically.

## Exact alternative for zero-dimensional systems

For a 0-dim system over Q of moderate degree, msolve returns a rational parametrization and isolating boxes for the real solutions (see `groebner-and-elimination.md` for format and its probabilistic status over Q); `Singular` `vdim`/`std` gives the exact count with multiplicity. Use numerical continuation when the degree D is too large for FGLM-type O(nD³) work or when parameters vary and a parameter homotopy reuses one solve.

Tools (doc-verified): Bertini offers adaptive multiprecision tracking, witness sets and numerical irreducible decomposition ([bertini.nd.edu](https://bertini.nd.edu/)); PHCpack offers root counts, mixed volumes and polyhedral homotopies ([PHCpack](https://homepages.math.uic.edu/~jan/PHCpack/phcpack.html)).

## Example: Bézout 12, BKK 7, resultant with an extraneous factor

Supports A₁ = {(0,0),(1,0),(0,1),(2,2)}, A₂ = {(0,0),(2,0),(0,1),(1,2)}; random coefficients from a lab Sage run (`set_random_seed(1)`). Sage: mixed area 7, and the ideal (f₁, f₂, 1 − t·xy) has `vector_space_dimension()` 7, so all 7 solutions lie in the torus.

```python
from sympy import symbols, resultant, factor_list, degree, Poly
from scipy.spatial import ConvexHull
import itertools
x, y = symbols('x y')
A1 = [(0, 0), (1, 0), (0, 1), (2, 2)]
A2 = [(0, 0), (2, 0), (0, 1), (1, 2)]
area = lambda pts: ConvexHull(pts).volume          # 2-D "volume" is area
mink = [(a[0] + b[0], a[1] + b[1]) for a, b in itertools.product(A1, A2)]
MV = area(mink) - area(A1) - area(A2)
assert abs(MV - 7) < 1e-9
c = [28, 41, -28, -1, -3, 25, 2, 5]
f1 = c[0] + c[1]*x + c[2]*y + c[3]*x**2*y**2
f2 = c[4] + c[5]*x**2 + c[6]*y + c[7]*x*y**2
assert Poly(f1).total_degree() * Poly(f2).total_degree() == 12   # Bezout
r = resultant(f1, f2, y)
facs = dict(factor_list(r)[1])
assert facs.get(x) == 1                  # extraneous: leading coefficients in y vanish at x=0
assert [f1.subs(x, 0), f2.subs(x, 0)] == [28 - 28*y, -3 + 2*y]   # no common root at x=0
core = [g for g in facs if g != x]
assert len(core) == 1 and degree(core[0], x) == 7 == round(MV)
```
