---
name: math-discrete-geometry
description: "Compute and certify facts about polytopes, convex bodies, lattice points, sphere packings and coverings, and point-line incidences: f- and h-vectors, Ehrhart polynomials, diameters, packing and kissing bounds, extremal configurations, with the status and source of each frontier result."
license: MIT
metadata:
  author: AeonDave
---

# Discrete Geometry

## Triage by problem shape

| Shape | Machinery | Tool call | What the answer certifies, or the barrier | Load |
|---|---|---|---|---|
| Vertices ↔ facets, face lattice, f/h/g-vector | Double description, reverse search; g-theorem | Sage `Polyhedron(...).f_vector()`, `lcdd_gmp`, polymake `F_VECTOR`/`H_VECTOR` | Exact over QQ; g-theorem characterizes simplicial polytopes, spheres via Adiprasito (check journal status) | polytopes |
| Count lattice points in tP, volume, h* | Ehrhart theory, Barvinok, triangulation | Normaliz `polytope` + `EhrhartSeries`; Sage `ehrhart_polynomial(engine='normaliz')`; LattE `count` | Exact polynomial or quasi-polynomial; coefficients other than three can be negative | polytopes, convexity |
| Diameter or pivot count | Minimum common face by active rank | Edge or bounded-face moves | Superpolynomial lower bounds (2026) depend on the allowed moves | polytopes |
| Minimum volume product | Polar first moments | Rational supporting planes | An arbitrary center gives an upper bound | convexity |
| Reflexive or Fano polytope classification | Kreuzer–Skarke lists | `ReflexivePolytope(3,k)`, PALP data | Complete lists for d ≤ 4 | polytopes |
| Upper bound on packing density or kissing number | Cohn–Elkies LP, three-point SDP | SDP solver, then rational rounding | Numerical until a rounded certificate is checked | packing |
| Lower bound: a packing or kissing configuration | Explicit construction | Exact integer check of distances | Proved once the coordinates check; compare with Cohn's tables first | packing |
| Translational tilings, unit cubes, monotiles | Finite window vs periodic quotient, SAT | Keep offset multiplicities | A single finite tile of Z³ can tile only aperiodically (2026) | packing |
| Incidences, distinct or unit distances | Szemerédi–Trotter, polynomial partitioning | Brute-force small cases only | Global, pinned and fixed-radius counts differ | incidence |
| Helly/Radon/Tverberg, Erdős–Szekeres, Borsuk | Topological method, SAT for small n | PySAT/CaDiCaL with proof | Topological Tverberg false for non-prime-powers | incidence |
| Volume inequality, mixed volumes, ellipsoids | Brunn–Minkowski, Alexandrov–Fenchel, John | Exact Minkowski sums; CVXPY `log_det` | Equality cases known for polytopes (2020); slicing settled (2024) | convexity |

Siblings, optional: `math-euclidean-geometry` (planar configurations, exact predicates), `math-combinatorics`, `math-extremal-and-probabilistic-combinatorics` (polynomial method in general), `math-optimization` (LP/SDP duality, rounding SDP output), `math-algebraic-geometry` (toric varieties, BKK root counts via mixed volume), `math-graph-theory` (unit-distance graphs, Hadwiger–Nelson), `math-rigorous-numerics` (interval verification of inequalities).

## Trust flags

- Sage `Polyhedron`: QQ input uses the exact `ppl` backend; float input silently selects `cdd` over `RDF` (floating). A symbolic `sqrt(2)` raises "no default backend"; use `AA` (backend `field`) or a number field with `backend='normaliz'`, both exact. `h_star_vector()` requires `backend='normaliz'`; `ehrhart_polynomial()` defaults to LattE's `count` and fails without it even on a Normaliz polyhedron; pass `engine='normaliz'`.
- Normaliz: exact integer arithmetic. `polytope` input needs `amb_space d+1` (one more than the point length); otherwise "Unexpected number ... when expecting a type".
- cdd: `lcdd`/`scdd` float; `lcdd_gmp` exact rational. lrs is exact (doc-verified, not in the lab). SciPy `ConvexHull` (Qhull) is floating and reports triangulated facets: the cube gives 12 simplices, not 6 facets.
- polymake (doc-verified): homogeneous coordinates with leading 1; `EHRHART_POLYNOMIAL` depends on the LattE or libnormaliz extension; `H_VECTOR` is the toric h-vector, equal to the combinatorial one only for simplicial polytopes.
- Packing and kissing upper bounds from LP/SDP are numerical until a rational or interval certificate is checked; many 2026 table entries are preprints or repositories. Lower bounds are proved by their coordinates; the tables also list numerical ones (n = 12, 841), so check before citing.
- SAT results (Keller dimension 7, empty hexagon 30) are proved modulo the encoding and any unverified symmetry breaking; read the paper's certificate chain.
- Dates: every record below carries a year and source. Re-check Cohn's tables and arXiv before claiming a record or novelty.

## Load on demand

- Load [polytopes-and-lattice-points.md](references/polytopes-and-lattice-points.md) when computing face numbers, h/g-vectors, Ehrhart data, polytope diameters or reflexive polytopes, or choosing an exact backend.
- Load [packing-and-covering.md](references/packing-and-covering.md) when bounding packing density, kissing numbers or covering density, checking a configuration, or citing a tiling result.
- Load [incidence-and-combinatorial-geometry.md](references/incidence-and-combinatorial-geometry.md) when counting incidences or distances, or using Helly/Radon/Tverberg, Erdős–Szekeres, Sylvester–Gallai, Borsuk or Hadwiger–Nelson.
- Load [convexity-and-geometric-inequalities.md](references/convexity-and-geometric-inequalities.md) when using Brunn–Minkowski, mixed volumes, Alexandrov–Fenchel, Mahler, slicing, Kneser–Poulsen or John ellipsoids, or for runnable lattice-point and mixed-area checks.
