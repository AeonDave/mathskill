---
name: math-lean-formalization
description: "Formalize a mathematical statement, proof or paper in Lean 4 with mathlib so that the formal statement says what was meant: statement and definition fidelity, faithfulness to a paper's statements and proofs, and what is already formalized or claimed by AI provers."
license: MIT
metadata:
  author: AeonDave
compatibility: "Lean 4 with mathlib via lake. Recipes were run on Lean 4.37.0-rc2 with mathlib tag v4.37.0-rc2 (2026-12-09); tactic availability changes between releases."
---

# Lean formalization

A Lean check proves the statement as elaborated, under the axioms `#print axioms` lists and the hypotheses in its binders, against the imported library. It says nothing about whether that statement is the one you meant. Run three exit gates before calling anything proved: statement fidelity (this skill), then compilation of the exact target in a pinned project and the transitive axiom audit (`lean4`), plus a reading of every hypothesis.

## Triage by problem shape

| Shape | Machinery and call | What the answer certifies, or the barrier | Load |
|---|---|---|---|
| Informal claim or new `def` to Lean | `#check @thm`, back-translate, instances by `decide`/`norm_num`, `plausible`, `False` from hypotheses; witness/non-witness for each `def` | Nothing yet: `3 - 5 = 0` in ℕ, `Real.log 0 = 0`, `Nat.card ℕ = 0` all compile | fidelity |
| Which exact claim did a formal release target? | `script/lean_targets.py`, Comparator config and solution probe | One name can occur in two configs. A scope page can cite papers with no matching target. | paper |
| Formalize or audit a paper's results | Cited results as named hypotheses, route check of proof dependencies, bridge lemmas | An axiom-clean theorem can still assume the paper's hard step; a different proof is no check of the paper's proof | paper |
| Does mathlib have X; plan a project; judge an AI-prover claim | 1000+ theorems page, Loogle, blueprints; miniF2F-v2, PutnamBench, Formal Conjectures | Status pages lag; benchmark statements carry known misformalizations | landscape |
| Run Lean: project setup, lemma search, tactics, lean-lsp-mcp, timeouts, axiom audit, CI gates | `lean4` | Tool workflow and what each tool's output certifies | — |

Siblings, optional: `lean4` (driving Lean and mathlib), `math-proof-solo`, `math-proof-siege` (informal proofs), `math-research-conduct` (source and novelty checks; search endpoints), `math-logic` (decidability, foundations), `math-research` (where formalization fits).

## Trust flags

- Axiom line, `sorry`, `native_decide`, search hits, lean-lsp-mcp verdicts, oracle tactics, local notation and comparator: owned by `lean4` (trust flags and its trust-and-verification reference). In short: proved only when the exact target builds and `#print axioms` ⊆ `[propext, Classical.choice, Quot.sound]`.
- Hypotheses never appear in `#print axioms`: a binder `(key : ...)`, a `Prop` field of a structure argument or a `[Class]` assumption can carry the missing mathematics, and the theorem reads "key implies result" with standard axioms (lab run in `lean4`, trust-and-verification). Read every binder of `#check @thm`; prove each structure or class hypothesis satisfiable.
- `plausible`: a counterexample refutes; silence proves nothing.
- A statement that compiles is no evidence of fidelity: junk values, coercions and vacuous hypotheses make wrong statements typecheck and sometimes trivially provable.
- AI-prover output and benchmark scores: heuristic until the gates pass on the exact statement; miniF2F-v2 found discrepancies in more than half of miniF2F (arXiv 2511.03108, 2025).

## Load on demand

- Load [statement-fidelity.md](references/statement-fidelity.md) when writing, reviewing or accepting a formal statement or a new definition, or when a "proof" seems too easy.
- Load [formalizing-a-paper.md](references/formalizing-a-paper.md) to index Comparator targets, emit a probe, or trace a paper lemma through proof dependencies.
- Load [formalization-landscape.md](references/formalization-landscape.md) when checking what is formalized, planning a project, or judging AI-prover, autoformalization or benchmark claims.
