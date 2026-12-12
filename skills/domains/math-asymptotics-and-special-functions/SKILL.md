---
name: math-asymptotics-and-special-functions
description: "Prove or evaluate a definite sum, integral or identity, derive and validate an asymptotic expansion, or compute with a special function under the right convention, and judge whether a CAS answer is proved, conditional or heuristic."
license: MIT
metadata:
  author: AeonDave
---

# Asymptotics and Special Functions

## Triage by problem shape

| Shape | Machinery | Tool call or theorem | Certifies, or the barrier | Load |
|---|---|---|---|---|
| Indefinite hypergeometric sum | Gosper | SymPy `gosper_sum`; Maxima `Gosper` | Check term recognition before interpreting failure | summation |
| Definite sum Σ_k F(n,k), identity in n | Zeilberger, WZ | Maxima `load(zeilberger)`, `Zeilberger(F,k,n)`; Maple `SumTools[Hypergeometric][Zeilberger]` | Certificate checkable by rational arithmetic; boundary terms and initial values owed | summation |
| Closed form for a recurrence's solution | Petkovšek's Hyper | SymPy `rsolve_hyper` | `0` can miss algebraic roots. Check root coverage | summation |
| Nested sums, harmonic numbers | Karr–Schneider ΠΣ fields | Sigma (Mathematica) | Negative answer is relative to the field built | summation |
| Multivariate D-finite sums, integrals | Holonomic creative telescoping | HolonomicFunctions, `ore_algebra` | Compare boundary contributions and initial data for the same operator | summation |
| Elementary antiderivative or none | Risch | SymPy `risch_integrate`; FriCAS | `NonElementaryIntegral` is a proof | summation |
| Integral with large parameter | Watson, Laplace, stationary phase, steepest descent | DLMF §2.3–2.4 | Which saddles count is topological; error bounds need the stated hypotheses | asymptotic |
| Σ f(k), harmonic sums Σ λ_k g(μ_k x) | Euler–Maclaurin (remainder 2.10.1), Mellin | Flajolet–Gourdon–Dumas 1995 | Hidden periodic fluctuations of tiny amplitude | asymptotic |
| ODE, large or small parameter | WKB, Airy at turning points, matched layers | DLMF §2.7–2.8 | Matching is formal; Olver's bounds are rigorous | asymptotic |
| Divergent series, Stokes lines | Optimal truncation, Borel, hyperasymptotics | DLMF §2.11; Braaksma 1992 | Rigorous for meromorphic ODEs, heuristic for most physics series | asymptotic |
| GF coefficients | Singularity analysis | `math-combinatorics` | | — |
| Normalization, branch, k vs m | DLMF equation level | mpmath, SciPy, Arb | Silent convention mismatch | special |
| ₂F₁ transformation or value | Kummer's 24, quadratic, contiguous | DLMF §15.8, 15.10 | Degenerate parameter cases, branch | special |
| "Is there a closed form", polylog/MZV value | Basis choice, PSLQ, proof | MZV Data Mine; `math-experimental` | A relation is a conjecture until proved | closed-forms |

Siblings, optional: `math-experimental` (PSLQ, guessing), `math-combinatorics` (analytic combinatorics), `math-complex-analysis`, `math-analytic-number-theory`, `math-real-analysis` (interchange of limits), `math-rigorous-numerics` (ball arithmetic, validated quadrature and ODE), `math-computer-algebra-systems`, `math-fields-and-galois-theory` (irrationality, transcendence), `math-arithmetic-geometry` (modular q-series).

## Trust flags

- **SymPy `integrate`/`summation`/`simplify`, Mathematica `Integrate`, Maple `int`**: heuristic. Wrong on part of the domain through branch cuts, `force=True`, dropped `Piecewise`/`ConditionalExpression` conditions. Upgrade: differentiate, check continuity on the interval, compare with a numeric value in every sign region; Arb or validated quadrature for a certificate.
- **SymPy `risch_integrate`** (exp/log towers only) and `integrate(..., risch=True)`: `NonElementaryIntegral` is proved; `NotImplementedError` decides nothing. A bare unevaluated `Integral` from `integrate` proves nothing.
- **Gosper/Zeilberger/WZ**. Check the undivided identity at support changes and poles of the rational certificate. Sum the actual boundary flux. Check the initial values and the steps where the leading coefficient vanishes.
- **Guessed recurrence/ODE** (`ore_algebra` `guess`, gfun): heuristic until proved by creative telescoping or closure.
- **Asymptotic series**. Test the scaled remainder against the predicted next term away from its zeros. Across a Stokes line or near coalescing saddles, inspect the domain of uniformity before extrapolating.
- **mpmath, SciPy**: no error bound. **Arb (python-flint `acb`)**: rigorous ball for every point of the input ball. Re-evaluate any decisive value in Arb.
- **PSLQ**. A relation is a candidate. `None` can reflect a step limit. For a proved exclusion use `math-experimental`.
- **Frontier** (irrationality of zeta and L-values, MZV dimension conjectures, WZ proofs of 1/π^k series): dated in the references; re-check arXiv before claiming novelty.

## Load on demand

- Load [symbolic-summation-and-integration.md](references/symbolic-summation-and-integration.md) when proving a sum or integral identity, checking a WZ/creative-telescoping certificate, deciding elementary integrability, or auditing a CAS integral.
- Load [asymptotic-expansions.md](references/asymptotic-expansions.md) when deriving an expansion in a large or small parameter, choosing a contour, handling turning points or Stokes lines, or validating an expansion numerically.
- Load [special-functions.md](references/special-functions.md) when a normalization, branch, parameter convention, transformation formula or rigorous evaluation of a special function matters.
- Load [closed-forms-and-constants.md](references/closed-forms-and-constants.md) when deciding whether a closed form exists, evaluating via polylogarithms or MZVs, or turning a numerical match into a theorem.
