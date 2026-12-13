---
name: math-topology
description: "Compute and certify algebraic-topological invariants (signed intersections, integral homology, cohomology rings, Steenrod squares, homotopy groups, rational models, persistence barcodes) and test point-set arguments against counterexamples, with the trust level of each tool's answer."
license: MIT
metadata:
  author: AeonDave
  topic-source: "https://skilldb.dev/skills/mathematics-skills/topology"
---

# Topology

## Triage by problem shape

| Shape | Machinery and call | What the answer certifies, or the barrier | Load |
|---|---|---|---|
| Integral homology of a finite complex | Smith normal form; Sage `K.homology()` (default `algorithm='pari'`, `'dhsw'` elimination for large matrices) | Exact. Default is reduced homology; `H_0 = 0` means connected | homology |
| Field coefficients, Betti numbers at scale | `K.homology(base_ring=GF(p))`, rank only; discrete Morse/coreduction first | Dimensions over one field do not determine integral torsion | homology |
| Cup products, Steenrod operations | Sage `K.cohomology_ring(GF(2))`, `x.Sq(i)`; Wu formula for Stiefel–Whitney classes | Field coefficients only; `ZZ` raises `ValueError` | homology |
| Is f a homotopy equivalence | Whitehead (CW complexes), homology Whitehead (simply connected CW) | Fails off CW (Warsaw circle) and without π₁ hypothesis | homotopy |
| π_k of a sphere or a simply connected finite space | Isaksen–Wang–Xu tables (stable, ≤ 90 with listed uncertainties); Kenzo `homotopy_group` | Kenzo assumes simply connected; tables carry open cases | homotopy |
| Rational homotopy, formality | Sullivan model: Sage `cdg_algebra(...).minimal_model(i)`, `is_formal(i)` | Proved to degree i; may raise instead of deciding | homotopy |
| Does an argument survive "compact / connected / metrizable" | Counterexample search in π-Base (traits + deduction) | A listed counterexample refutes; absence proves nothing | point-set |
| Fixed point existence | Brouwer, Lefschetz (compact triangulable / ENR), Kakutani (closed graph, convex values) | Lefschetz number 0 gives no conclusion | point-set |
| Shape of a point cloud, function, image | Persistent homology (GUDHI, Ripser, giotto-tda, Perseus) | Stability bounds in a named distance; not identification of the space | applied |
| Motion planning, configuration spaces | Topological complexity TC; zero-divisor cup length lower bound | Check normalization (Farber's TC(contractible) = 1) | applied |

Siblings, optional: `math-low-dimensional-topology` (knots, 3- and 4-manifolds, SnapPy, Regina), `math-homological-algebra` (spectral sequences including Adams, derived functors), `math-differential-geometry`, `math-group-theory` (fundamental groups as groups, group cohomology in HAP), `math-discrete-geometry`.

## Trust flags

- Sage `homology()`, `cohomology()`: proved (exact SNF over Z or rank over a field). `reduced=True` by default; pass `reduced=False` before comparing with an Euler characteristic. CHomP is no longer an algorithm option in Sage 10.10 (`'no_chomp'` is a synonym of `'auto'`).
- Sage `cohomology_ring(F)`: field only. The integral ring of a torsion-rich space is not computed: combine the F_p rings at several primes with the universal coefficient theorem; a product over GF(2) does not lift to Z.
- Sage `minimal_model(i)`, `is_formal(i)`: proved through degree i when they return; "not granted to finish", raises on undecided criteria (Sage docstring, 10.10).
- Kenzo `homotopy_group(n)` (Sage interface, optional package): constructive, but "assumes that the underlying space is simply connected. You might get wrong answers if it is not" (Sage docs).
- Published stable stems: proved except the "carefully enumerated uncertainties" of [Isaksen–Wang–Xu 2020](https://arxiv.org/abs/2001.04511); re-check later work before using a stem past 61.
- Ripser, giotto-tda default `coeff=2`; barcodes depend on the field (RP² gives an H₁ bar over F₂, none over F₃). giotto-tda drops the infinite H₀ bar (`reduced_homology=True`). Perseus 6 reports the bad primes with a certificate (doc).
- Persistence software output is exact for the filtration given; statements about an underlying space are probabilistic (sampling) and need a stability or confidence-set argument. `n_perm` subsampling and GUDHI `sparse=` are approximations with a stated bottleneck bound.
- GUDHI `bottleneck_distance(d1, d2, e=None)` allows last-bit multiplicative error; `e=0` is exact. `gudhi.hera.bottleneck_distance` has relative error `delta=0.01` by default.
- π-Base stores asserted traits only; the website deduces the rest from theorems. A raw-data query without deduction misses most answers.

## Load on demand

- Load [homology-computation.md](references/homology-computation.md) for homology, cohomology rings, torsion, Steenrod squares or an orientation and normal Euler check at a double point.
- Load [homotopy-theory-tools.md](references/homotopy-theory-tools.md) when a homotopy group, Whitehead/Hurewicz step, obstruction, characteristic class, rational model or the Kervaire problem is at stake.
- Load [point-set-and-continuum.md](references/point-set-and-continuum.md) when a point-set argument, a dimension statement or a fixed-point theorem needs its exact hypotheses, or a counterexample space is wanted.
- Load [applied-and-computational-topology.md](references/applied-and-computational-topology.md) when computing or interpreting persistence, choosing a TDA package, using Mapper, or bounding topological complexity.

Cut from the course-level version: continuity via preimages, compact-to-Hausdorff bijections, components vs path components, Euler characteristic of surfaces, graph Betti numbers.
