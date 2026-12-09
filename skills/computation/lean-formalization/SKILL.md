---
name: lean-formalization
description: "Formalize a mathematical statement or proof in Lean 4 with mathlib and establish exactly what a successful check certifies: statement fidelity, lemma search and automation, axiom audit and reproducible re-checking, and what is already formalized or claimed by AI provers."
license: MIT
metadata:
  author: AeonDave
compatibility: "Lean 4 with mathlib via lake. Recipes were run on Lean 4.37.0-rc2 with mathlib tag v4.37.0-rc2 (2026-12-09); tactic availability changes between releases."
---

# Lean formalization

A Lean check proves the statement as elaborated, under the axioms `#print axioms` lists, against the imported library. It says nothing about whether that statement is the one you meant. Run three exit gates before calling anything proved: statement fidelity, compilation of the exact target in a pinned project, transitive axiom audit.

## Triage by problem shape

| Shape | Machinery and call | What the answer certifies, or the barrier | Load |
|---|---|---|---|
| Turn an informal claim into a Lean statement | Write it, `#check @thm`, back-translate, test instances with `decide`/`norm_num`, refute with `plausible`, derive `False` from the hypotheses | Nothing yet: `3 - 5 = 0` in ℕ, `Real.log 0 = 0`, `Nat.card ℕ = 0` all compile | fidelity |
| Find the mathlib name for a fact | `exact?`, `apply?`, `rw?`, `simp?`; Loogle; LeanSearch | A name is real only after `#check` in the pinned project; a failed search proves no absence | workflow |
| Close a goal | Automation map: `omega`, `linarith`, `nlinarith`, `positivity`, `norm_num`, `ring`, `field_simp`, `gcongr`, `bound`, `fun_prop`, `aesop`, `grind`, `decide +kernel` | Kernel-checked term; `polyrith` is gone (service shut down) | workflow |
| `motive is not type correct`, timeouts, recursion depth | `subst`/`cases`, generalize then `convert`; `decide +kernel`; split lemmas | `decide` hits max recursion on `Fin 2000` where `decide +kernel` succeeds | workflow |
| "Is it proved?" for your, a paper's or an AI's Lean code | `lake build` of the target, `#print axioms`, `lake check`, `lake comparator --paranoid` | Proof of the elaborated statement under listed axioms; comparator adds statement match against a trusted challenge, not meaning | trust |
| Does mathlib or a project have X; plan a formalization | 1000+ theorems page, Loogle, blueprints (leanblueprint) | Status pages lag: confirm by `#check` and by building the project | landscape |
| Judge an AI-prover or benchmark claim; formal statement of an open problem | Paper, verification artifacts; miniF2F-v2, PutnamBench; Formal Conjectures | Benchmark statements carry known misformalizations | landscape |

Siblings, optional: `math-proof-solo` and `math-proof-siege` (informal proof workflow), `math-research-conduct` (source and novelty checks; Loogle and LeanSearch endpoints), `mathematical-logic` (decidability, independence, foundations), `math-research` (where formalization fits an investigation).

## Trust flags

- `theorem` accepted with `#print axioms` ⊆ `[propext, Classical.choice, Quot.sound]`: proved in Lean's logic for the elaborated statement. Anything else is conditional on what it lists.
- `sorry` anywhere upstream: the file still compiles, `lake env lean` exits 0 with only a warning (lab run); `#print axioms` shows `sorryAx`. A green build or blue tick is no audit.
- `native_decide` / `decide +native`: conditional on the compiler and every `@[implemented_by]`/`@[extern]` it reaches; shows `thm._native.native_decide.ax_1_1`. In the lab, a wrong `implemented_by` let `native_decide` prove `isBig 100 = false` while `decide` proved `= true`. External checkers cannot replay it. Upgrade: `decide +kernel`, `norm_num`, a structured proof.
- `decide`, `decide +kernel`, `omega`, `norm_num`, `linarith`, `ring`, `simp` and the rest of the automation map: proof-producing, kernel-checked; proved.
- `exact?`/`apply?`/`rw?`/`simp?`: search; the printed `Try this` line is a proof only once accepted in place. Loogle and LeanSearch: heuristic retrieval over their own mathlib revision; upgrade with `#check` in the project. Moogle did not answer on 2026-12-09.
- `plausible`: random testing; a counterexample refutes the formal statement, silence proves nothing.
- Local `notation`, `macro_rules`, instances and `set_option` change meaning without any axiom: a `macro_rules` turning `+` into `*` made `2 + 3 = 6` compile. `#check` outside the section shows `2 * 3 = 6`. Upgrade: `lake comparator` against a challenge file written in a trusted environment.
- AI-prover output and benchmark scores: heuristic evidence until the three gates pass on the exact statement; miniF2F-v2 found discrepancies in more than half of miniF2F (arXiv 2511.03108, 2025).

## Load on demand

- Load [statement-fidelity.md](references/statement-fidelity.md) when writing, reviewing or accepting a formal statement, or when a "proof" seems too easy.
- Load [proving-workflow.md](references/proving-workflow.md) when building a proof: the step loop, lemma search, which tactic closes which goal, dependent-rewrite and performance failures.
- Load [trust-and-verification.md](references/trust-and-verification.md) when deciding whether Lean code proves a claim, auditing axioms, re-checking a proof independently or making a result reproducible.
- Load [formalization-landscape.md](references/formalization-landscape.md) when checking what is formalized, planning a project, or judging AI-prover, autoformalization or benchmark claims.
