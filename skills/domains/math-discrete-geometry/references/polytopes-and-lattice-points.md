# Polytopes and lattice points: face numbers, Ehrhart data, diameters, exact backends

Versions for the examples include SageMath 10.10, Normaliz 3.11.0 and cddlib (`lcdd_gmp`). LattE, lrs and polymake entries follow the documentation or source.

## Choose an exact backend first

| Tool | Exact? | Call that worked or is documented | Pitfall |
|---|---|---|---|
| Sage `Polyhedron` | `ppl` for QQ (default), `normaliz`, `field` (AA, number fields) | `Polyhedron(vertices=V)` → `backend()` = `ppl` | Float vertices pick `cdd` over `RDF`: `(0.1,0)` stays a float vertex. Symbolic `sqrt(2)` fails ("no default backend for computations with Symbolic Ring"); `Polyhedron(vertices=[(0,0),(AA(2).sqrt(),0),(0,1)])` uses backend `field` |
| Normaliz | exact (GMP, e-antic for algebraic) | `normaliz -c file.in` | `polytope` rows have length d but `amb_space` must be d+1 |
| cddlib | `lcdd_gmp` exact; `lcdd`, `scdd` float | `lcdd_gmp cube.ext cube.ine` | Rows are homogenized: `1 x1 … xd` for points, `b -a` for b−a·x ≥ 0 |
| lrs (lrslib 7.3) | exact: multiple-precision or fixed integer arithmetic ([lrs home](http://cgm.cs.mcgill.ca/~avis/C/lrs.html)) | reverse search; cddlib-compatible input; output streamed, not stored; `mplrs` parallel (MPI) | Not in the lab |
| polymake | exact `Rational` by default (doc) | `new Polytope(VERTICES=>[[1,…],…])`, `$p->F_VECTOR` | Leading homogenizing 1; `EHRHART_POLYNOMIAL` "depends on extension: latte or libnormaliz" ([Polytope object docs](https://polymake.org/release_docs/latest/polytope/Polytope.html)) |
| SciPy `ConvexHull` | float (Qhull) | `ConvexHull(pts).equations` | Triangulated output: merge coplanar simplices before counting facets |

Qhull reports simplices, not facets, so a facet count from `simplices` is wrong for any non-simplicial polytope:

```python
import numpy as np
from itertools import product
from scipy.spatial import ConvexHull
h = ConvexHull(np.array(list(product((0, 1), repeat=3)), dtype=float))
assert len(h.simplices) == 12                          # triangulated facets of the cube
assert len({tuple(np.round(e, 9)) for e in h.equations}) == 6   # merged by hyperplane; float tolerance
```

cdd on the unit cube (real output): `lcdd_gmp` returns `H-representation`, `6 4 rational`, rows `0 0 0 1`, `0 1 0 0`, `0 0 1 0`, `1 0 0 -1`, `1 0 -1 0`, `1 -1 0 0`. Double description blows up on degenerate inputs with many vertices per facet; switch to lrs or Normaliz there, and exploit symmetry (polymake's sympol interface, whose ray method defaults to `'lrs'`).

## Face numbers and the g-theorem

- Sage: `polytopes.cross_polytope(3).f_vector()` → `(1, 6, 12, 8, 1)`; `cross_polytope(4)` → `(1, 8, 24, 32, 16, 1)`. Build h from f with h(x) = Σ f_{i−1}(x−1)^{d−i}; octahedron h = (1,3,3,1), g = (1,2).
- g-theorem for simplicial d-polytopes: h symmetric (Dehn–Sommerville), g_i = h_i − h_{i−1} ≥ 0 up to ⌊d/2⌋, and g an M-sequence (Macaulay pseudopower condition). Necessity: Stanley (hard Lefschetz for projective toric varieties, rational polytopes; general simplicial polytopes by perturbation); sufficiency: Billera–Lee construction. For a candidate f-vector, test Dehn–Sommerville, then nonnegativity, then the Macaulay condition; failing the last is the usual surprise.
- Spheres: Adiprasito, *Combinatorial Lefschetz theorems beyond positivity* ([arXiv:1812.10454](https://arxiv.org/abs/1812.10454), v4) characterizes the face numbers of simplicial rational homology spheres, "resolving the g-conjecture of McMullen in full generality", and also proves the Grünbaum–Kalai–Sarkaria conjecture and a Kühnel conjecture. Adiprasito–Papadakis–Petrotou ([arXiv:2101.07245](https://arxiv.org/abs/2101.07245)) prove hard Lefschetz for pseudomanifolds and cycles in every characteristic via anisotropy, including Stanley's doubly Cohen–Macaulay generalization. Cite both as arXiv works and check their journal status before calling the result refereed; the proofs are algebraic (generic Artinian reductions), not constructive in a way a computation can replay.
- Non-simplicial polytopes: polymake `H_VECTOR` and `G_VECTOR` are the toric h/g defined by recursion on the face lattice; they coincide with the shelling h-vector only for simplicial polytopes. Do not feed a toric h-vector to a simplicial criterion.

## Ehrhart polynomials and quasi-polynomials

- Lattice polytope P of dimension d: L_P(t) = #(tP ∩ Z^d) is a polynomial; leading coefficient = Euclidean volume, second = half the lattice-normalized boundary volume, constant 1. Other coefficients can be negative: the Reeve tetrahedron conv{0, e1, e2, (1,1,r)} has L(t) = (r/6)t³ + t² + (2 − r/6)t + 1, negative linear term for r ≥ 13 (run checked in `convexity-and-geometric-inequalities.md`). h* (numerator of the Ehrhart series) is nonnegative (Stanley); this is the coefficient vector to test.
- Rational P: L_P is a quasi-polynomial whose period divides the denominator of the vertices; the period can be smaller (period collapse). Sage gives one polynomial per residue class.
- Normaliz input (real run, Reeve tetrahedron r = 3):

```text
amb_space 4
polytope 4
0 0 0
1 0 0
0 1 0
1 1 3
EhrhartSeries
```

Output: `4 lattice points in polytope`, `multiplicity = 3` (normalized volume = 3! · 1/2), `Hilbert series: 1 0 2` over `denominator with 4 factors: 1:4`, `Hilbert polynomial: 2 3 2 1 with common denominator = 2`, i.e. (2 + 3t + 2t² + t³)/2, coefficients in ascending degree. The same points given as `vertices 4` rows `0 0 0 1` … with `amb_space 3` print `Ehrhart series` and `Ehrhart polynomial` directly.

- Sage (real run):

```sage
Q = Polyhedron(vertices=[(0,0,0),(1,0,0),(0,1,0),(1,1,13)], backend='normaliz')
Q.ehrhart_polynomial(engine='normaliz')   # 13/6*t^3 + t^2 - 1/6*t + 1
Q.h_star_vector()                          # needs backend='normaliz'
Polyhedron(vertices=[(0,0),(1/2,0),(0,1/2)], backend='normaliz').ehrhart_quasipolynomial()
# (1/8*t^2 + 3/4*t + 1, 1/8*t^2 + 1/2*t + 3/8)
```

  `ehrhart_polynomial()` with no engine calls LattE's `count` (Sage invokes `count --ehrhart-polynomial --redundancy-check=none --cdd /dev/stdin`) and raises `FeatureNotPresentError` when it is absent. `integral_points_count()` counts points of P itself.
- LattE (doc/source-verified): Barvinok's algorithm, polynomial time in fixed dimension, wins for large dilations and big coordinates; Normaliz (triangulation plus Hilbert-series algorithms) wins for many small-coordinate polytopes and gives h* and Hilbert bases. Cross-check one with the other or with brute-force counting at small t (the polynomial is fixed by d+1 values).

## Diameter: Hirsch and polynomial Hirsch

- Hirsch (diameter ≤ n − d for n facets) is false: Santos built a 43-dimensional polytope with 86 facets ([arXiv:1006.2814](https://arxiv.org/abs/1006.2814), Annals 176 (2012)) from a 5-prismatoid of width 6. Matschke–Santos–Weibel lowered this to dimension 20 using 5-prismatoids with 25 vertices ([arXiv:1202.4701](https://arxiv.org/abs/1202.4701)); prismatoids of dimension ≤ 4 have width ≤ d (Santos–Stephen–Thomas, cited there). A random or exhaustive search in small dimension will not meet these: the route needs a prismatoid of width > d, impossible for d ≤ 4.
- For polynomial Hirsch, the [November 2026 declaration](https://github.com/openai/math/blob/0a7d702ba75d/lean/OAI/Geometry/Hirsch/Main.lean#L36-L64) takes **any prescribed** positive subpolynomial k(n), then gives a family of bounded simple rational polytopes with n facets eventually and subpolynomial dimension. In its [move graph](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/Hirsch.lean#L51-L57) one can cross any face of dimension ≤k(n). For each fixed 0<α<1, even vertices separated by ≥n^(−α) of the chosen objective's range are eventually farther apart than any fixed power of n. This rules out a polynomial move bound from a prescribed minimizing vertex to a maximizer. A solver allowed to start elsewhere, introduce variables or leave vertices needs a separate analysis. See `math-optimization` for the rational LP contract.
- On small instances, compute distances on **vertices**, merging degenerate bases. For distinct vertices u,v of `Ax≤b` in ambient d, the smallest common face has dimension `d−rank A_I` for the rows tight at both. Include affine-hull equations. Their midpoint is strict on all remaining rows and admits small displacements along the kernel. Counting rows works for an irredundant full-dimensional simple polytope and can fail even without duplicate facets.

```python
from sympy import Matrix as M
# Square pyramid |x|,|y| <= 1-z, z>=0, times [-1,1]^2
A = M([[1,0,1,0,0],[-1,0,1,0,0],[0,1,1,0,0],[0,-1,1,0,0],
       [0,0,-1,0,0],[0,0,0,1,0],[0,0,0,-1,0],[0,0,0,0,1],[0,0,0,0,-1]])
b = M([1,1,1,1,0,1,1,1,1])
def tight(v):
    s = b-A*v
    I = {i for i,t in enumerate(s) if t==0}
    assert min(s)>=0 and A[sorted(I),:].rank()==A.cols
    return I
p,q,r = [tight(M([0,0,1,x,y])) for x,y in [(-1,-1),(1,1),(-1,1)]]
def dim(I,J): return A.cols-A[sorted(I&J),:].rank()
assert len(p&q)==4 and dim(p,q)==2
assert dim(p,r)==dim(r,q)==1
```

Here the endpoints are two edge steps apart and one 2-face step apart. Two ways to preserve lower bounds in larger constructions follow from the [diameter argument](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Superpolynomial-graph-diameter-of-simple-polytopes-November-24-2026/build/sections/diameter.tex#L82-L104).

1. To sum local crossing costs despite backtracking, interpolate each move by a chord. For each disjoint open objective band traversed completely, stop at the first hit of its upper level and start at the last preceding hit of its lower level. These time interiors are disjoint. Charge **interior chord breaks**. One straight move may traverse many bands, so a lower bound of h pieces on a traversal contributes only h−1 interior breaks. Add one to the total for a nontrivial walk.
2. To adjust facet count, take a product with a rational t-gon for any t≥3. This adds t facets and two dimensions. Projecting each product face onto the original factor never increases dimension, preserving the obstruction **for the same move size**. If the allowed size depends on the new facet count, budget for it before padding.

## Reflexive polytopes and the Kreuzer–Skarke data

- Counts up to lattice equivalence: 16 in dimension 2 and 4319 in dimension 3 (Sage `len(ReflexivePolytopes(2))` → `16`, `len(ReflexivePolytopes(3))` → `4319`), and 473,800,776 in dimension 4 with 30,108 distinct Calabi–Yau Hodge-number pairs ([Kreuzer–Skarke, hep-th/0002240](https://arxiv.org/abs/hep-th/0002240)).
- `ReflexivePolytope(3, k)` returns a `LatticePolytope` (`ReflexivePolytope(3,4).npoints()` → `6`, `is_reflexive()` → `True`); the 4D list is distributed as PALP-format files from the Kreuzer–Skarke database, not inside Sage. polymake tests `REFLEXIVE` and `GORENSTEIN`, `GORENSTEIN_INDEX`.
- Mirror symmetry pairs a reflexive polytope with its polar; the Calabi–Yau and toric side belongs to `math-algebraic-geometry`.
