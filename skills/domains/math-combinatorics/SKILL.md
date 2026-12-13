---
name: math-combinatorics
description: "Count combinatorial objects exactly or asymptotically, decide whether a generating function is rational, algebraic, D-finite or worse, and use the algebraic structures behind a count (tableaux, posets, matroids, permutation patterns) with certified tool output."
license: MIT
metadata:
  author: AeonDave
---

# Combinatorics

## Triage by problem shape

| Shape | Machinery | Call | Certifies / barrier | Ref |
|---|---|---|---|---|
| Strip of bounded width, finite local constraint | Transfer matrix | exact integer powers or `det(I - xT)` | Rational GF; states grow exponentially in width, so 2D lattice counts stay series | exact |
| Walks with a boundary (half-plane, quadrant) | Kernel method; group of the walk | DP for terms, then a proof route by model | 23 of 79 quadrant models D-finite; others not (sourced) | exact |
| Recursive decomposition (trees, maps, species) | Symbolic method, Lagrange inversion | Sage `LazyPowerSeriesRing.undefined()` + `define` | Algebraic system gives algebraic GF; a unique split is required | exact |
| Unlabelled up to symmetry | Pólya, cycle index | Sage `G.cycle_index()` | Exact orbit count; dividing by \|G\| is wrong with unequal stabilisers | exact |
| Non-intersecting paths, dimers, spanning trees | LGV, Kasteleyn, matrix-tree | exact integer determinant | Counts only if the hypothesis holds (non-crossing forced, planar, ...) | exact, tools |
| Coefficient asymptotics, one variable | Singularity analysis, saddle point | Sage `AsymptoticRing.coefficients_of_generating_function` | Proved only under Δ-analyticity and correct dominant singularities | asymptotic |
| Diagonal of a multivariate rational GF | ACSV | `sage_acsv.diagonal_asymptotics_combinatorial` | Rigorous with exact algebraic numbers, under its stated assumptions | asymptotic |
| Only terms known | Ratio method, differential approximants | numerics on the series | Heuristic; an exponent estimate is not a theorem | asymptotic |
| Tableaux, posets, matroids, patterns, q-counts | RSK, Möbius, Hodge theory for matroids, Lorentzian polynomials, Marcus–Tardos | Sage `StandardTableaux`, `posets`, `matroids`, `Permutations(n, avoiding=...)` | Exact for given n; asymptotic and log-concavity claims need a theorem | algebraic |
| Is this sequence known; guess its GF | OEIS, FindStat, PermPAL, guessing | see tools | Lead only until a proof or a specification is checked | tools |

Siblings, optional: `math-graph-theory` (graph enumeration and invariants), `math-extremal-and-probabilistic-combinatorics`, `math-additive-combinatorics`, `math-combinatorial-designs`, `math-representation-theory` (symmetric functions in depth), `math-asymptotics-and-special-functions` (creative telescoping, symbolic summation), `math-experimental` (guessing workflow, OEIS mechanics).

## Trust flags

- **Exact enumeration** (`Permutations(n, avoiding=p).cardinality()`, brute force, transfer-matrix powers, DP): proved for each n computed, nothing about n+1. A formula fitted to the terms is heuristic.
- **Guessing** (PARI `seralgdep`, Sage/ore_algebra `guess`, gfun): heuristic; it checks the relation only up to the series precision. Upgrade: derive the equation from a decomposition, or prove the recurrence by creative telescoping or a kernel-method identity. `seralgdep(C,2,1)` on 20 Catalan terms returns `t*x^2 - x + 1` (lab run, PARI in Sage 10.10).
- **Sage singularity analysis** `coefficients_of_generating_function(f, singularities=...)`: correct only if the listed points are exactly the dominant singularities and f is Δ-analytic there; the call checks neither; likewise `FractionWithFactoredDenominatorRing(...).asymptotics(p, ...)` trusts that your point p is minimal. Upgrade: prove the location (Pringsheim, aperiodicity) and the continuation, or use sage_acsv.
- **sage_acsv**: exact algebraic arithmetic, but it assumes the input "has a combinatorial expansion" (nonnegative coefficients) without checking; it raises `ACSVException` when no smooth minimal or contributing point is found. Not in the verification lab; doc-verified against version 0.4.0.
- **Numerical estimates** (ratio method, differential approximants, transfer-matrix extrapolation): heuristic, quoted error bars are spreads, not confidence intervals. Rigorous bounds come from separate arguments (bridges for lower, finite-memory automata for upper bounds).
- **Floating determinants** (Kasteleyn, LGV, matrix-tree) at real sizes: not a count. Use an exact integer determinant (python-flint `fmpz_mat.det`) or modular determinants with a Hadamard bound.
- **OEIS / FindStat matches**: leads. Check offset, definition and whether the entry itself is conjectural before reusing a formula.
- **PermPAL / Combinatorial Exploration**: a found combinatorial specification is a proof of the enumeration, resting on the correctness of the implemented strategies; absence of a specification proves nothing.
- Records here (self-avoiding walks, 1324, Rota) are dated 2026-12; recheck before claiming novelty.

## Load on demand

- Load [diagonal-sums.md](references/diagonal-sums.md) when substituting a coloring into its own factors destroys a fast count or interpolation has too few nodes.
- Load [exact-enumeration.md](references/exact-enumeration.md) when choosing a method for an exact count, classifying a generating function, or proving one is not D-finite.
- Load [asymptotic-enumeration.md](references/asymptotic-enumeration.md) when extracting coefficient asymptotics, a limit law, or estimating growth constants and exponents from terms.
- Load [algebraic-combinatorics.md](references/algebraic-combinatorics.md) when the count runs through tableaux, posets, Coxeter groups, matroids, log-concavity, permutation patterns or q-analogues.
- Load [tools-and-data.md](references/tools-and-data.md) when running Sage combinat, querying OEIS, FindStat, the Combinatorial Object Server or PermPAL, or self-checking a determinant or transfer-matrix count.
