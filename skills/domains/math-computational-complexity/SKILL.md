---
name: math-computational-complexity
description: "Place a problem in the complexity landscape and state the result at its true strength: hardness reductions, class inclusions, circuit, algebraic and proof-complexity lower bounds against their barriers, fine-grained and hardness-of-approximation conditionals, and checkable unsatisfiability certificates."
license: MIT
metadata:
  author: AeonDave
---

# Computational Complexity

## Triage by problem shape

| Shape | Machinery and call | What the answer certifies, or the barrier | Load |
|---|---|---|---|
| "Is X NP-hard / in P?" with numbers in the input | Karp reduction from a strongly NP-hard source (3-Partition, not Partition) | Weak hardness leaves a pseudo-polynomial algorithm open; unary vs binary encoding decides | classes |
| Class inclusion or separation claim | Class map, Complexity Zoo entry, the cited theorem | Only hierarchy-theorem separations are unconditional among L, P, PSPACE, EXP; oracle results are not theorems about the real classes | classes |
| Counting, #P, permanent | Parsimonious reductions, Toda, Valiant | A Karp reduction does not preserve the count | classes |
| Explicit lower bound (circuits, formulas) | Random restrictions, approximation method, Williams' algorithmic method | Must evade relativization, natural proofs, algebrization; formula bounds stall near n³ | lower-bounds |
| Permanent vs determinant, VP vs VNP, GCT | Partial-derivative and shifted-partials measures, set-multilinearisation | Permanent equals determinant in characteristic 2. Separate exact arithmetic, border and Boolean models | lower-bounds |
| Faster algorithm for ω, time vs space | Rectangular exponents, laser method, tree evaluation | Passing all inputs over a finite field can miss a formal identity | lower-bounds |
| Can a quadratic or cubic exponent drop? | OV, 3SUM, APSP reductions | Check which hypothesis actually survives and whether the reduction spends the saving | fine-grained |
| Transfer a subexponential #SAT bound | Count variables, width and encoding bits | A polynomial blow-up can lose all savings | counting |
| Approximation ratio: is it optimal? | PCP, translation games, rational gap reductions | Check the alphabet, objective scale and baseline added by each gadget | fine-grained |
| Running time in a parameter k | FPT, W[1]-hardness, ETH, kernel lower bounds | A polynomial reduction can destroy the parameter | fine-grained |
| UNSAT claim from a SAT/PB solver | `cadical f.cnf p.drat` then `drat-trim f.cnf p.drat`; VeriPB for pseudo-Boolean | `s VERIFIED` certifies the CNF, not your encoding of the problem | proof |
| Lower bound for a proof system or for SOS/PC degree | Width, degree, interpolation, pseudo-expectations | No superpolynomial Frege lower bound is known | proof |

Siblings, optional: `math-logic` (decidability, computability), `math-provable-security` (cryptographic reductions), `math-research` (barriers-and-triage: one-line versions of the three barriers), `math-optimization` (approximation algorithms and LP/SDP certificates in practice), `math-graph-theory` (graph invariants and nauty), `math-combinatorics`.

## Trust flags

- CaDiCaL/Kissat `s UNSATISFIABLE`: a solver claim. `drat-trim f.cnf proof` printing `s VERIFIED` (exit 0) proves the CNF unsatisfiable, assuming drat-trim is correct; `cadical --lrat` or `drat-trim -L out.lrat`, then `cake_lpr f.cnf out.lrat` (CakeML, formally verified; doc-verified) upgrades to a verified checker. A truncated proof gives `s NOT VERIFIED`, exit 1. CaDiCaL writes binary DRAT by default (`--binary=true`); drat-trim detects it.
- `s SATISFIABLE`: proved once you evaluate the model against the original CNF yourself.
- Pseudo-Boolean or MaxSAT optimum: heuristic until a VeriPB proof (`veripb instance.opb proof.pbp`) checks; doc-verified only.
- Complexity Zoo: a curated wiki. Every inclusion line is a pointer to the cited paper; read the paper before citing it.
- Match the assumed hypothesis (SETH, OV, 3SUM, APSP, ETH) or the precise source promise. For Unique Games, fix the errors **before** the input. Subdivision can preserve a gap while destroying the desired ratio.
- Oracle separations and barrier results restrict proof techniques; they say nothing about the truth of P vs NP.

## Load on demand

- Load [classes-and-reductions.md](references/classes-and-reductions.md) when writing or checking a hardness proof, placing a problem in a class, choosing a reduction type, or citing an inclusion or separation.
- Load [lower-bounds-and-barriers.md](references/lower-bounds-and-barriers.md) when a circuit, formula or algebraic lower bound is claimed or attempted, when checking a barrier, or choosing rectangular batch sizes and citing ω or time–space bounds.
- Load [counting-transfers.md](references/counting-transfers.md) to check a fixed-width #SAT encoding, its count or whether a 2026 result invalidates a hardness assumption.
- Load [fine-grained-and-approximation.md](references/fine-grained-and-approximation.md) when stating a conditional polynomial lower bound, an inapproximability result, a parameterized bound, or reporting an algorithmic improvement.
- Load [proof-and-algebraic-complexity.md](references/proof-and-algebraic-complexity.md) when certifying UNSAT or an optimum, or when proving or citing proof-system, Nullstellensatz, PC or SOS lower bounds.
