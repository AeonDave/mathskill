# Exact geometric computation: predicates, constructions, degeneracy, constructibility

Runs: Python 3.14 with SymPy 1.14 (Windows), Sage 10.10 (lab), 2026-12-09. CGAL, Shewchuk's C code, CORE and LEDA were not run: doc-verified only.

## Decide what must be exact

A geometric algorithm branches on **predicates** (signs of polynomials in the input: orientation, incircle, comparison of distances) and outputs **constructions** (new points: intersections, circumcentres). Combinatorial correctness (a valid hull, a planar triangulation, a consistent arrangement) needs exact predicate signs only. Exact constructions are needed when constructed objects feed later predicates or the output itself must be exact.

| Need | Use | Guarantee |
|---|---|---|
| Signs of orient2d/orient3d/incircle/insphere on double input | Shewchuk adaptive predicates ([page](https://www.cs.cmu.edu/~quake/robust.html); DCG 18 (1997) 305–363) | Correct sign for the stored doubles; adaptive cost, slow only near zero |
| C++ pipeline, predicates only | CGAL `Exact_predicates_inexact_constructions_kernel` (EPICK) | "Exact geometric predicates, but geometric constructions are not exact in general"; trivial constructions (copying coordinates) are exact ([CGAL Kernel_23](https://doc.cgal.org/latest/Kernel_23/group__kernel__predef.html)) |
| Constructions feed predicates | CGAL `Exact_predicates_exact_constructions_kernel` (EPECK) | Exact predicates and constructions over a field type |
| Square roots in constructions (circle intersections) | EPECK `_with_sqrt` (FT models FieldWithSqrt; needs CORE or LEDA), `_with_root_of`, `_with_kth_root` | Exact algebraic constructions |
| Python, rational input | `fractions.Fraction` or python-flint `fmpq`; `Fraction(float)` is the exact binary value | Exact |
| Python/Sage, algebraic coordinates | Sage `AA` (real algebraic) and `QQbar`; SymPy `minimal_polynomial` | Exact equality and sign decisions |
| Robust floating kernels without exactness | Interval filters (CGAL `Filtered_kernel`) | Exact sign whenever the filter certifies it, fallback to exact otherwise |

Rounding the *input* to doubles already changes the problem: exact predicates decide the configuration of the stored doubles, not of the decimal data. If the data are decimals, read them as rationals (`Fraction("0.1")`).

## Floating orientation fails; exact arithmetic decides

Grid of points p near (0.5, 0.5) in steps of one ulp, tested against the line through (12,12) and (24,24) (the construction of Kettner, Mehlhorn, Pion, Schirra and Yap, Comput. Geom. 40 (2008) 61–78, [doi:10.1016/j.comgeo.2007.06.003](https://doi.org/10.1016/j.comgeo.2007.06.003)):

```python
from fractions import Fraction
def orient(p, q, r):
    return (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0])
def orient_exact(p, q, r):
    return orient(*[tuple(map(Fraction, v)) for v in (p, q, r)])   # Fraction(float) is exact
sgn = lambda v: (v > 0) - (v < 0)
u, q, r = 2.0**-53, (12.0, 12.0), (24.0, 24.0)
p = (0.5 + 41*u, 0.5 + 48*u)
assert orient(p, q, r) < 0 and orient_exact(p, q, r) == Fraction(21, 2**51)   # float says right turn, truth is left
grid = [(0.5 + i*u, 0.5 + j*u) for i in range(64) for j in range(64)]
wrong = sum(sgn(orient(g, q, r)) != sgn(orient_exact(g, q, r)) for g in grid)
assert wrong > 0.5 * len(grid)        # most signs on this ulp grid are wrong (zero or reversed)
```

Consequences: an incremental hull or Delaunay code fed such signs can loop, crash or output a non-planar result. A Python prototype can call `orient_exact` only when `abs(orient(p,q,r))` is below a forward error bound (a static filter); Shewchuk's paper gives the bounds and the adaptive stages.

## Degenerate input

- Exact predicates return 0 on degenerate input (collinear, cocircular, coplanar). The algorithm must then either handle the case (e.g. Delaunay of cocircular points is not unique: report the Delaunay subdivision with a non-triangular face, or break ties consistently) or remove it by **symbolic perturbation**.
- Simulation of simplicity (Edelsbrunner and Mücke, SCG 1988, [doi:10.1145/73393.73406](https://doi.org/10.1145/73393.73406)) perturbs coordinates by infinitesimals of decreasing order indexed by point, so that every predicate is nonzero and decisions are consistent; the cost is extra determinant expansions and an output for the perturbed input, which may contain zero-area triangles that must be removed afterwards.
- A degenerate output under perturbation (e.g. sliver triangles of zero area) is correct for the perturbed instance; do not report it as a property of the original data.

## Algebraic coordinates

Sage, lab run:

```sage
a = AA(sqrt(2)) + AA(sqrt(3)); b = AA(sqrt(5 + 2*sqrt(6)))
print(a == b, (a - b).is_zero())        # True True
print(QQbar(cos(2*pi/17)).minpoly().degree())   # 8
P = matrix(AA, [[1, AA(sqrt(2)), 1], [2, AA(sqrt(8)), 1], [3, AA(sqrt(18)), 1]])
print(P.det(), P.det().sign())          # 0 0   (exactly collinear: y = sqrt(2) x)
```

`AA`/`QQbar` comparisons refine intervals and fall back to exact algebraic computation, so zero tests are decided, not guessed; costs grow with the degree of the number field reached by nested constructions. SymPy `nsimplify` and mpmath `identify` are heuristic: they guess a closed form from digits and need an exact check (`minimal_polynomial`) afterwards; see `math-experimental`.

## Constructibility

- **Ruler and compass**: a real (or complex) number is constructible from Q iff it lies in a tower of quadratic extensions, iff the Galois closure of Q(α) has 2-power degree. Degree [Q(α):Q] not a power of 2 refutes; a 2-power degree alone does not prove constructibility.
- **Origami** (single-fold axioms): Alperin's hierarchy ([NYJM 6 (2000) 119–133](https://nyjm.albany.edu/j/2000/6-8.html), Theorem 5.2) gives Thalian ⊂ Pythagorean ⊂ Euclidean ⊂ Origami numbers, the last tied to pencils of conics; the origami field O is the smallest subfield of C closed under square roots, cube roots and complex conjugation, so angle trisection and the cube root of 2 become possible. Galois-theoretic test (standard equivalent, not Alperin's wording): the Galois closure of Q(α) is reached by a tower of degree-2 and degree-3 steps (order 2^a·3^b, solvable). Multi-fold origami goes further.

```python
from sympy import cos, pi, symbols, minimal_polynomial, degree, Poly, galois_group
x = symbols('x')
assert minimal_polynomial(cos(2*pi/7), x) == 8*x**3 + 4*x**2 - 4*x - 1   # degree 3: heptagon not constructible
assert minimal_polynomial(cos(2*pi/9), x) == 8*x**3 - 6*x + 1            # trisecting 60 degrees is impossible
assert degree(minimal_polynomial(cos(2*pi/17), x), x) == 8                # 17-gon: Gauss, Galois group cyclic of order 8
G, _ = galois_group(Poly(x**4 - 4*x + 2, x), by_name=True)               # irreducible (Eisenstein at 2)
assert G.name == 'S4'      # degree 4 = 2^2 yet order 24: roots not ruler-and-compass constructible (S4 is solvable with 2^2·3, so origami-constructible)
```

`galois_group` covers degree at most 6 and may raise after `max_tries` Tschirnhausen attempts instead of answering; beyond degree 6 use PARI `polgalois` (lab: degree 8 answered, degree 12 raises "galois of degree higher than 11 is not yet implemented") or Magma (`math-fields-and-galois-theory`). For a regular n-gon use Gauss–Wantzel directly: n = 2^k times distinct Fermat primes.

## Sage geometry modules (pointers)

- `HyperbolicPlane()` with models `UHP`, `PD`, `KM`, `HM` and exact distances on exact input (see the projective/hyperbolic reference).
- `Polyhedron`, `LatticePolytope`, triangulations of point configurations (`PointConfiguration`): owned by `math-discrete-geometry`.
- Exact linear algebra over `AA`, `QQbar` and number fields (`NumberField`, `QuadraticField`) for coordinates of constructible points; prefer an explicit number field over `QQbar` when the field is known, it is much faster.
