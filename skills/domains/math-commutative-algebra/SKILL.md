---
name: math-commutative-algebra
description: "Compute and certify invariants of rings and modules (dimension, depth, Cohen-Macaulay, Gorenstein and normal tests, free resolutions, Betti tables, regularity, local cohomology, Frobenius singularities in characteristic p) in Macaulay2 or Singular, compare local multiplicities and test obstructions to finite maximal Cohen–Macaulay modules."
license: MIT
metadata:
  author: AeonDave
---

# Commutative Algebra

Calls below were run in Macaulay2 1.26.11 (2026-12-09) unless marked doc-verified. Gröbner machinery, elimination and scheme pitfalls belong to `math-algebraic-geometry`; Tor/Ext, spectral sequences and D-module `localCohom` to `math-homological-algebra`.

## Triage by problem shape

| Shape | Machinery and call | What it certifies, or the barrier | Load |
|---|---|---|---|
| Dimension, multiplicity, Hilbert function | `dim`, `degree`, `hilbertSeries(A, Reduce=>true)` | Exact for the ring typed; a negative h-vector entry proves a standard graded ring is not CM | depth |
| Depth, CM, regular sequence | `needsPackage "Depth"`: `depth`, `isCM`, `isRegularSequence`; Auslander–Buchsbaum via `pdim` | Graded case only: depth at the ideal of the variables | depth |
| Gorenstein, type, complete intersection | CM + last Betti number of `res` = type; Gorenstein iff type 1 | Needs a minimal (homogeneous) resolution | depth |
| Normal, regular, singular locus | `isNormal` (IntegralClosure), Serre R1+S2, Jacobian criterion | Jacobian criterion needs a perfect field | depth |
| Betti table, its shape, admissible tables | `betti res`, BoijSoederberg `decompose`, `pureBetti` | Positive rational combination of pure tables: a necessary condition, not existence | resolutions |
| Regularity, its bounds | `regularity`; local cohomology / Ext by local duality | Eisenbud–Goto is false (McCullough–Peeva 2018) | resolutions |
| Local cohomology, cohomological dimension | Ext and graded local duality; Grothendieck, Hartshorne–Lichtenbaum | Finite length of H^i_m detects generalized CM | resolutions |
| Monomial or squarefree ideal | SimplicialComplexes: `simplicialComplex`, `ideal`, `dual`, `fVector`; Hochster, Reisner | CM of a Stanley–Reisner ring depends on the characteristic | resolutions |
| Frobenius singularities | TestIdeals: `isFRegular`, `isFPure`, `testIdeal`; FrobeniusThresholds `fpt`; Fedder's criterion | `false` from `isFRegular` is a proof only for normal Q-Gorenstein rings | char-p |
| Local intersection, flat local extension, completed surface cone | Tor Euler sum, competing filtrations, slope bounds | Embedded components can cancel. Graded obstructions need a new argument at completion | local |

Siblings, optional: `math-algebraic-geometry` (Gröbner bases, primary decomposition, varieties), `math-homological-algebra` (Tor, Ext, local duality, `localCohom`), `math-algebraic-number-theory` (Dedekind domains of number fields), `math-combinatorics` (simplicial complexes and posets from the combinatorial side), `math-discrete-geometry` (Normaliz, affine semigroups and polytopes).

## Trust flags

- **`depth` and `isCM` need `needsPackage "Depth"`**; without it `depth A` fails with "no method found". `isCM` only compares depth at the ideal of the generators with `dim`; it is a statement about the graded ring (equivalently its localization at the homogeneous maximal ideal), not about every localization of an inhomogeneous ring. `LocalRings` failed to load in the lab install, so local computations there are doc-verified only.
- **Characteristic matters.** The 6-vertex RP² has a Stanley–Reisner ring of depth 3 (CM) over QQ and ZZ/3 and depth 2 over ZZ/2, with different Betti tables. A computation over QQ proves nothing over ZZ/p, and conversely; computing modulo a random prime to speed up a QQ question is a heuristic.
- **Minimality.** `betti res I` is a set of invariants only for homogeneous I over a field (or a local ring). Type, Gorenstein and CI tests read from a non-minimal resolution are wrong.
- **TestIdeals.** `isFRegular` tests strong F-regularity everywhere unless `AtOrigin=>true`. For a non-Q-Gorenstein ring it can prove F-regular but never disprove it, and that proof attempt must be switched on with `QGorensteinIndex=>infinity` (otherwise the search for the index stops at `MaxCartierIndex`, 10, with an error). `fpt` has the opposite default: it needs coefficients in a finite field, works at the origin unless `AtOrigin=>false`, and returns an exact rational or a list of bounds `{lower, upper}`: read the type of the output.
- **Shellability.** SimplicialDecomposability `isShellable` accepts non-pure complexes (it returned true for a complex of depth 2 and dimension 3): non-pure shellable gives sequentially CM, not CM.
- **Exact versus heuristic.** `dim`, `depth`, `res`, `regularity` over QQ or ZZ/p are exact Gröbner computations. Random-coordinate shortcuts (generic initial ideals, random regular sequences) are correct with high probability only; verify a claimed regular sequence with `isRegularSequence`.

## Load on demand

- Load [dimension-depth-and-singularities.md](references/dimension-depth-and-singularities.md) when testing dimension, depth, CM, Gorenstein, complete intersection, regularity of a ring, normality or multiplicity, or when a discriminating example is needed.
- Load [resolutions-and-local-cohomology.md](references/resolutions-and-local-cohomology.md) when computing or bounding Betti tables and Castelnuovo–Mumford regularity, using local cohomology vanishing, or working with monomial and Stanley–Reisner ideals.
- Load [characteristic-p-and-open-problems.md](references/characteristic-p-and-open-problems.md) when using Frobenius, F-singularities, test ideals, tight closure or big CM algebras, or citing the homological or Stillman conjectures.
- Load [local-multiplicities.md](references/local-multiplicities.md) for Serre intersections, Lech comparisons and quantitative obstructions to small CM modules.
