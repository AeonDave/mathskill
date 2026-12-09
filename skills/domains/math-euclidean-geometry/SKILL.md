---
name: math-euclidean-geometry
description: "Prove, refute or certify statements about Euclidean, projective, inversive, hyperbolic or spherical configurations by computer algebra or synthetic provers, make geometric predicates and constructions exact, and check claims on classical open problems (Heilbronn, moving sofa, unit distances, Thomson)."
license: MIT
metadata:
  author: AeonDave
---

# Euclidean geometry

First decide over which field the claim lives. An incidence or equality statement translated into polynomials is decided over C and only generically. Betweenness, "inside", internal bisectors, acute angles and inequalities need the reals and cannot be checked by an ideal computation. Calls below ran in SymPy 1.14, z3 5.0, Singular, Sage 10.10 and SnapPy 3.3.2 (2026-12).

| Shape | Machinery and call | What the answer certifies, or the barrier | Load |
|---|---|---|---|
| Incidence/equality theorem (collinear, concyclic, parallel, equal lengths) | Wu or Groebner: Rabinowitsch `1 - t*ndg*g` in SymPy `groebner`; Singular `sat(H, ndg)` then `reduce(g, std(S))` | GB = {1}: true over C wherever the listed nondegeneracy (NDG) polynomial is nonzero. Without NDG, complex isotropic witnesses refute it | automated |
| Same, with orientation, order or inequality | Real QE/CAD (QEPCAD, Tarski, Mathematica `Reduce`), z3 `Solver` on QF_NRA, SOS with exact Gram matrix | `unsat` of the negation is a decision, not a checkable certificate; SOS is | automated |
| Readable proof or a diagram conjecture | Area method (GCLC, Coq), JGEX, AlphaGeometry/AG2, GeoGebra Discovery `ProveDetails` | A proof in the prover's rule language; coverage limited to its language | automated |
| Sign of orientation/incircle on float input | Shewchuk adaptive predicates; CGAL `Exact_predicates_inexact_constructions_kernel`; `fractions.Fraction` | Exact sign of the determinant of the stored doubles | exact |
| Constructed points feed later predicates | CGAL `Exact_predicates_exact_constructions_kernel` (`_with_sqrt` needs CORE or LEDA); Sage `AA`/`QQbar` | Exact constructions; double-kernel constructions are rounded | exact |
| Ruler-and-compass or origami constructibility | SymPy `minimal_polynomial`, `galois_group` (degree <= 6) | Degree not a power of 2 refutes; a 2-power degree alone does not prove constructibility | exact |
| Projective incidence, conics, cross-ratio, Möbius maps | Homogeneous coordinates, 3x3 determinants, conic matrices, `PGL(2,C)` | Exact over Q or a number field | proj |
| Hyperbolic or spherical distance, area, volume | Model conversion formulas; Sage `HyperbolicPlane()`; SnapPy `volume(verified=True)` | Interval volume when verified; float otherwise | proj |
| Record, bound or "open problem" claim | Dated status table and checker per problem | Status at the stated date only | problems |

Siblings, optional: `math-algebraic-geometry` (Groebner, saturation, CAD and SOS machinery), `math-discrete-geometry` (convexity, polytopes, packing, incidence bounds), `math-differential-geometry`, `math-low-dimensional-topology` (SnapPy, Regina, hyperbolic 3-manifolds), `math-olympiad` (contest technique), `math-fields-and-galois-theory` (Galois groups beyond degree 6), `math-rigorous-numerics` (interval proofs of numerical optima).

## Trust flags

- **Groebner/Wu (SymPy `groebner`, Singular `std`, `sat`, `reduce`)**: exact arithmetic; a returned {1} or zero remainder proves the statement over C under the NDG you supplied, hence over R under the same NDG. The NDG list is part of the theorem. A nonzero remainder is not a disproof: the hypothesis variety may be reducible (internal and external bisectors are one ideal) or the NDG may be incomplete. Upgrade: decompose (`minAssGTZ`) or give an explicit counterexample point.
- **C versus R**: x²+y²=0 ⇒ x=0 holds over R, fails over C; a complex-only counterexample does not refute a real theorem.
- **z3 nonlinear real arithmetic**: `unsat` comes from a complete decision procedure (nlsat), trusted to the implementation. Upgrade: an SOS/Positivstellensatz identity rounded to rationals and expanded, or a CAD run in a second system.
- **GeoGebra**: `A == B` in the algebra view is decided numerically (heuristic). `Prove` and `ProveDetails` are symbolic; `{true, {...}}` is true only off the listed degeneracies, `{}` means undecided.
- **AlphaGeometry/AG2**: results are benchmark rates on problems expressible in the AG language (AG2 language coverage of IMO 2000–2024 geometry: 88%). A non-proof is no evidence of falsity; check any claimed proof step by step.
- **Float geometry**: double orientation can return the wrong sign near degeneracy; CGAL EPICK predicates are exact, its constructions are not. Sage `HyperbolicPlane` on `CC` points is float; exact input stays exact (`arccosh(5/3)`).
- **SnapPy `volume()`**: float; `high_precision()` adds digits, not proof; `volume(verified=True, bits_prec=100)` returns an interval.
- **Records** (Heilbronn, sofa, Thomson): a numerically found optimum is only a bound for that instance; re-check status before claiming novelty.

## Load on demand

- Load [automated-proving.md](references/automated-proving.md) when proving or refuting a configuration theorem by Wu, Groebner, the area method, a synthetic or neural prover, or real quantifier elimination, or when stating nondegeneracy conditions.
- Load [exact-geometric-computation.md](references/exact-geometric-computation.md) when a geometric predicate or construction must be exact, degeneracies must be handled, or ruler-and-compass/origami constructibility is asked.
- Load [projective-hyperbolic-spherical.md](references/projective-hyperbolic-spherical.md) when working with homogeneous coordinates, conics, inversion, Möbius maps, hyperbolic models, hyperbolic or spherical trigonometry, or ideal polyhedra volumes.
- Load [problems-and-records.md](references/problems-and-records.md) when a claim touches the Heilbronn problem, distinct or unit distances, the chromatic number of the plane, the moving sofa or Thomson problem, or any claimed new bound or optimal configuration.
