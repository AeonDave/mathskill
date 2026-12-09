---
name: math-lean-formalization
description: "Formalize a mathematical statement, proof or paper in Lean 4 with mathlib and establish exactly what a successful check certifies: statement and definition fidelity, lemma search and agent tooling, axiom and hypothesis audit, faithfulness to a paper, and what is already formalized or claimed by AI provers."
license: MIT
metadata:
  author: AeonDave
compatibility: "Lean 4 with mathlib via lake. Recipes were run on Lean 4.37.0-rc2 with mathlib tag v4.37.0-rc2 (2026-12-09); tactic availability changes between releases."
---

# Lean formalization

A Lean check proves the statement as elaborated, under the axioms `#print axioms` lists and the hypotheses in its binders, against the imported library. It says nothing about whether that statement is the one you meant. Run three exit gates before calling anything proved: statement fidelity, compilation of the exact target in a pinned project, transitive axiom audit plus a reading of every hypothesis.

## Triage by problem shape

| Shape | Machinery and call | What the answer certifies, or the barrier | Load |
|---|---|---|---|
| Informal claim or new `def` to Lean | `#check @thm`, back-translate, instances by `decide`/`norm_num`, `plausible`, `False` from hypotheses; witness/non-witness for each `def` | Nothing yet: `3 - 5 = 0` in ℕ, `Real.log 0 = 0`, `Nat.card ℕ = 0` all compile | fidelity |
| Formalize or audit a paper's results | Cited results as named hypotheses, route check of proof dependencies, bridge lemmas | An axiom-clean theorem can still assume the paper's hard step; a different proof is no check of the paper's proof | paper |
| Find the mathlib name for a fact | `exact?`, `apply?`, `rw?`, `simp?`; Loogle; LeanSearch; Lean Finder | A name is real only after `#check` in the pinned project; a failed search proves no absence | workflow |
| Close a goal; recursion or `motive` errors | Automation map (`omega`, `linarith`, `positivity`, `norm_num`, `grind`, `decide +kernel`, ...); `subst`/`convert` | Kernel-checked term; `polyrith` is gone | workflow |
| Agent driving a Lean project | lean-lsp-mcp: `lean_multi_attempt`, `lean_verify`, `lean_minimal_hypotheses` | Screening and quick gates; the exit gates still need `lake build` and `#print axioms` | mcp |
| "Is it proved?" for your, a paper's or an AI's code | `lake build` of the target, `#print axioms`, `lake check`, `lake comparator --paranoid` | Proof of the elaborated statement under listed axioms and its hypotheses; comparator adds a statement match against a trusted challenge, not meaning | trust |
| Does mathlib have X; plan a project; judge an AI-prover claim | 1000+ theorems page, Loogle, blueprints; miniF2F-v2, PutnamBench, Formal Conjectures | Status pages lag; benchmark statements carry known misformalizations | landscape |

Siblings, optional: `math-proof-solo`, `math-proof-siege` (informal proofs), `math-research-conduct` (source and novelty checks; search endpoints), `math-logic` (decidability, foundations), `math-research` (where formalization fits).

## Trust flags

- `theorem` with `#print axioms` ⊆ `[propext, Classical.choice, Quot.sound]`: proved for the elaborated statement. Anything else is conditional on what it lists.
- Hypotheses never appear in `#print axioms`: a binder `(key : ...)`, a `Prop` field of a structure argument or a `[Class]` assumption can carry the missing mathematics, and the theorem reads "key implies result" with standard axioms (lab run in `trust-and-verification.md`). Read every binder of `#check @thm`; prove each structure or class hypothesis satisfiable.
- `sorry` upstream: `lake env lean` exits 0 with a warning; `#print axioms` shows `sorryAx`.
- `native_decide` / `decide +native`: conditional on the compiler and every `@[implemented_by]`/`@[extern]` reached; shows `thm._native.native_decide.ax_1_1`. Upgrade: `decide +kernel`, `norm_num`, a structured proof.
- `decide`, `decide +kernel`, `omega`, `norm_num`, `ring`, `simp` and the rest of the automation map: kernel-checked.
- `exact?`/`apply?`/`simp?`: the `Try this` line is a proof only once accepted in place. Loogle, LeanSearch, Lean Finder, premise search: heuristic retrieval over their own mathlib snapshot; upgrade with `#check`.
- `lean_verify` (lean-lsp-mcp): `#print axioms` on a scratch copy plus a regex scan of that one file, not its imports; a quick gate, not the exit gate. `lean_minimal_hypotheses` "removable" is evidence; "load-bearing" may only mean the proof names the binder.
- LeanSage `by sage`: oracle mode closes the goal with `sorry` (`sorryAx`, not a proof); only witness mode on existential goals yields a Lean proof ([README](https://github.com/oOo0oOo/LeanSage), commit 0beba03, 2026-10-09).
- `plausible`: a counterexample refutes; silence proves nothing.
- Local `notation`, `macro_rules`, instances and `set_option` change meaning without any axiom. Upgrade: `lake comparator` against a challenge written in a trusted environment.
- AI-prover output and benchmark scores: heuristic until the gates pass on the exact statement; miniF2F-v2 found discrepancies in more than half of miniF2F (arXiv 2511.03108, 2025).

## Load on demand

- Load [statement-fidelity.md](references/statement-fidelity.md) when writing, reviewing or accepting a formal statement or a new definition, or when a "proof" seems too easy.
- Load [formalizing-a-paper.md](references/formalizing-a-paper.md) when formalizing a paper or preprint, or auditing whether a formalization follows the paper's statements and proofs.
- Load [proving-workflow.md](references/proving-workflow.md) when building a proof: the step loop, lemma search, which tactic closes which goal, dependent-rewrite and performance failures.
- Load [lean-lsp-mcp.md](references/lean-lsp-mcp.md) when an agent works through the lean-lsp-mcp server: tool arguments, what each result certifies, rate limits, local Loogle.
- Load [trust-and-verification.md](references/trust-and-verification.md) when deciding whether Lean code proves a claim, auditing axioms and hypotheses, re-checking a proof independently or making a result reproducible.
- Load [formalization-landscape.md](references/formalization-landscape.md) when checking what is formalized, planning a project, or judging AI-prover, autoformalization or benchmark claims.
