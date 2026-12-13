---
name: math-research
description: "Investigate or resume a mathematical problem when the route is unknown. Use to develop a construction, improve a bound or the record on a named instance, explain an observed pattern, or test whether a proposed method generalizes."
license: MIT
metadata:
  author: AeonDave
---

# Mathematical research

## Choose the test that changes the investigation

| Where progress stops | Discriminating test | Decision |
|---|---|---|
| A construction falls short of a record | Recheck the published object with your predicate. Try the next size both with and without its apparent symmetry on a tractable instance | A verified gap on that instance isolates a cost of the ansatz. A symmetry tied to size can even destroy monotonicity |
| A split search reports every job closed | For each cube with a verified proof, form one clause by negating all its literals. Solve the conjunction of these clauses | A satisfying assignment identifies an uncovered branch. Check it against the original constraints before spending more compute |
| Every observed term fits | Seek a bound on the state dimension from the definition, or locate the first singular step of the guessed recurrence | A proved d-state transfer matrix reduces a constant-coefficient guess to d residuals. Polynomial coefficients can hide an arbitrarily late free value. See `math-experimental` |
| A stronger lemma would finish the proof | Build an object satisfying exactly the facts available before that lemma while violating its conclusion | This refutes the implication. It refutes the target only if it also satisfies the original hypotheses and violates the target |
| A numerical improvement vanishes on rounding | Re-evaluate the exact witness, then inspect active constraints and forced equalities | For a Gram certificate, exploit known zeros to restrict the face before rounding. For a strict inequality, enclose the margin including truncation error |
| A proposed transfer beats a known barrier | Identify the step that uses structure outside the barrier's hypotheses | Test that step on two inputs indistinguishable by the restricted method. If the argument still cannot separate them, the claimed escape needs proof |

## Load for the bottleneck

- [Change the order of the proof](references/proof-strategies.md) for a witness whose cost grows with precision, signed feedback, divergent log terms, or a residue tree that never closes.
- [Discovery from data](references/discovery-from-data.md) when terms, numerical constants or generated examples suggest a formula or a reusable construction, when judging how far numerical evidence can be trusted, or when running an integer-relation or recurrence-guessing tool.
- [Construction toolkit](references/construction-toolkit.md) when mining witnesses, choosing an ansatz or extending a construction with SAT cores, MaxSAT, local search and large neighbourhoods.
- [Finite construction and extremal search](references/finite-search.md) when checking an encoding, counting projected models, proving coverage of a split search or comparing methods on matched starts.
- [Computational tools](references/computational-tools.md) when choosing a representation, solver, arithmetic backend or way to accelerate a measured bottleneck.
- [From computation to proof](references/proof-and-computation.md) when an experimental identity, numerical sign, solver answer or formal theorem carries part of the argument.
- [AI search loops](references/ai-search-loops.md) when a construction or bound is to be found by LLM-driven program search, a learned generator or reinforcement learning: fit, evaluator design, baselines, and turning a float-found object into an exact one.
- [Research questions](references/research-questions.md) when generating questions from a known result (six operators with worked instances), designing a question that separates rival explanations, or choosing the next experiment by what its answers would change.
- [Barriers and hardness triage](references/barriers-and-triage.md) before committing to a hard target, when a result looks stronger than the known record, or when a full proof is out of reach and a partial result must be scoped.

For a fixed lemma use `math-proof-solo`, or `math-proof-siege` for several independent attempts. Use `math-research-conduct` to check a suspected record against the literature, resolve conflicting evidence or audit a proof.

## Resume without repeating a failed search

Replay the strongest surviving witness or lemma against the current definitions. For each discarded route recover the first failed implication and its counterexample or the exact restrictions of the failed run. Reopen it only if a new hypothesis, a changed parameter or a different feasible region removes that obstruction.
