---
name: math-low-dimensional-topology
description: "Identify, distinguish and certify knots, links, 3-manifolds and 4-manifolds with SnapPy, Regina and KnotInfo: invariant choice, verified hyperbolic structures, recognition and census lookup, slice and surgery obstructions, braids and mapping classes, with the trust level and current status of each answer."
license: MIT
metadata:
  author: AeonDave
---

# Low-Dimensional Topology

## Triage by problem shape

| Shape | Machinery and call | What the answer certifies, or the barrier | Load |
|---|---|---|---|
| Which knot/link is this diagram | SnapPy `Manifold(L).identify()`, `isometry_signature(of_link=True, verified=True)` | Verified signature is a complete link invariant for hyperbolic links; `identify()` can return `[]` for non-hyperbolic knots | knots |
| Are two knots distinct | Jones/HOMFLY, then `Link.knot_floer_homology()`, Sage `khovanov_polynomial()` | 5_1 and 10_132 share Jones and HOMFLY; HFK separates them | knots |
| Unknot? genus? fibered? | HFK (genus, fiberedness detected); Regina `complement().isSolidTorus()` | Proved by theorem plus exact computation | knots |
| Slice, 4-genus, concordance | τ, ε, s, `fox_milnor_test()`, `slice_obstruction_HKL()`, KnotInfo | Obstructions only; the Conway knot passes τ, Fox–Milnor and HKL and is not slice | knots |
| Unknotting number | KnotInfo intervals, signature/HF bounds | Ten 10-crossing knots open in KnotInfo 2026-12; not additive (2025) | knots |
| Is M hyperbolic; which manifold | `verify_hyperbolicity()`, `identify()`, `isometry_signature(verified=True)` | Interval-certified; equal volume does not mean isometric | three |
| Is M = S³; prime decomposition; Haken | Regina `isSphere()`, `summands()`, `isIrreducible()`, `isHaken()` | Exact normal-surface algorithms; can be slow | three |
| Dehn surgery, cosmetic surgery | SnapPy `M.dehn_fill`, then the two rows above; HF surgery formula | Check orientation, slope basis and number of cusps | three |
| L-space ⇔ non-LO ⇔ no taut foliation | Status by class | Open in general | three |
| Homeomorphic vs diffeomorphic 4-manifolds | Freedman, Donaldson, SW/HF; Regina `Triangulation4.intersectionForm()` | H₁=0 permits a nontrivial perfect fundamental group | four |
| Braid word/conjugacy; Nielsen–Thurston type | Sage `left_normal_form()`, `is_conjugated()`, `thurston_type()`; flipper; curver | Exact; polynomial conjugacy algorithm for B_n not known | braids |
| Mapping torus volume | `snappy.twister.Surface(...).bundle(word)`, flipper `bundle` | Then verify as any 3-manifold | braids |

Siblings, optional: `math-topology` (homology, homotopy, persistence), `math-group-theory` (3-manifold groups as groups, decision problems), `math-differential-geometry`, `math-euclidean-geometry` (hyperbolic models), `math-rigorous-numerics` (interval methods behind verified SnapPy), `math-computational-complexity`.

## Trust flags

- SnapPy floating answers are heuristic: `volume()`, `solution_type()`, `identify()`, default `isometry_signature()` (numerical canonical triangulation). `is_isometric_to()`: True is rigorous, False may be wrong (SnapPy docs); it raises RuntimeError often on closed manifolds. Upgrade: `verify_hyperbolicity()` (returns `(bool, intervals)`, no exception), `volume(verified=True)`, `isometry_signature(verified=True)` and `canonical_retriangulation(verified=True)` need SnapPy inside Sage (lab: SnapPy 3.3.2 with Sage 10.10).
- `identify()` searches SnapPy censuses by isometry: `[]` proves nothing (non-hyperbolic, e.g. `4_1(1,1)` = Σ(2,3,7), or outside the tables). A degenerate or flat `solution_type()` is not a proof of non-hyperbolicity.
- `knot_floer_homology()` (Szabó's HFK calculator, coefficients F₂ by default) is exact for the diagram; genus, fiberedness and τ read from it are proved. Jones, Alexander, HOMFLY (SnapPy, Regina, Sage) are exact.
- `fox_milnor_test()` True and `slice_obstruction_HKL()` None mean no obstruction found in the searched range, never sliceness.
- Regina `isSphere()`, `isSolidTorus()`, `isIrreducible()`, `isHaken()`, `summands()` are exact (Regina 7.4 docs); `isHaken` needs a closed orientable connected triangulation and returns False for reducible manifolds; non-orientable `summands()` may fail with two-sided RP². Regina 7.4 spells it `isSphere`, not `isThreeSphere`.
- `regina.Census.lookup` matches isomorphism signatures of stored triangulations: no hit says nothing about the manifold.
- Chirality: KnotInfo `3_1` is the positive trefoil (signature −2, τ = 1, Jones t+t³−t⁴); SnapPy `Link('3_1')` is its mirror (writhe −3, signature +2). Compare tables only after fixing chirality and the variable (SnapPy Jones uses q with q² = t since SnapPy 3.0).
- Sage braid methods (`thurston_type`, `is_conjugated`, `conjugating_braid`) are exact Garside computations. flipper's `is_pseudo_anosov()` is a decision procedure; curver implements Bell–Webb in polynomial time but is impractical (both doc-verified, not in the lab).
- Records, census coverage and conjecture statuses below carry dates as of 2026-12: re-check before citing.

## Load on demand

- Load [knots-and-invariants.md](references/knots-and-invariants.md) when distinguishing or identifying knots, choosing an invariant, querying KnotInfo, or bounding genus, slice genus, unknotting number or volume.
- Load [three-manifolds.md](references/three-manifolds.md) when certifying hyperbolicity, recognising or identifying a 3-manifold, doing Dehn surgery, or citing geometrization, recognition complexity, virtual Haken or L-space status.
- Load [four-manifolds.md](references/four-manifolds.md) when a smooth-versus-topological question, an intersection form, torus filling, a homotopy sphere, SW/HF obstructions, Kirby calculus or trisections are at stake.
- Load [braids-mapping-class-groups.md](references/braids-mapping-class-groups.md) when solving word or conjugacy problems in braid or mapping class groups, classifying a mapping class, building a mapping torus, or citing problem lists.
