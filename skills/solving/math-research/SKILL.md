---
name: math-research
description: "Investigate or resume a mathematical problem when the route is unknown. Use to develop a construction, improve a bound or the record on a named instance, explain an observed pattern, or test whether a proposed method generalizes."
license: MIT
metadata:
  author: AeonDave
---

# Mathematical research

Start from the question or artifact the user has. Make a checkable advance: construct an object, prove an estimate, find a counterexample, or isolate the exact missing implication. State what the result buys for the original problem.

## Find the next mathematical decision

1. **Fix the target.** Write the objects, admissible operations, quantifier order, parameter regime and success criterion. If the question is exploratory, formulate competing explanations that predict different behavior on an accessible case.
2. **Recover the starting point.** On a resumed project, replay the best construction or check the last proved lemma. Read the failed attempt at the current obstruction before repeating it. When invoking a theorem or claiming novelty, locate the primary statement, check its hypotheses and record exactly what remains. An unfamiliar or private problem can be worked directly from its definitions.
3. **Attack the obstruction.** Work backwards from the desired conclusion to a sufficient lemma and forwards from the strongest verified fact. Look for an example that separates the two. Try removing a hypothesis, changing representation, lifting a smaller construction or proving a matching obstruction. Pick the move whose outcome would change the next decision; carry it through to an argument or a checked artifact.
4. **Return to the full problem.** A toy model, relaxed constraint or numerical pattern introduces a proof obligation. Give the map, inequality, coverage argument or uniform estimate needed for transfer. If it fails, retain the strongest surviving statement and the first place the argument breaks.

## Load for the bottleneck

- [Proof strategies and reductions](references/proof-strategies.md) when a deduction stalls, an estimate loses strength, or a method needs to extend across parameters.
- [Discovery from data](references/discovery-from-data.md) when terms, numerical constants or generated examples suggest a formula or a reusable construction, when judging how far numerical evidence can be trusted, or when running an integer-relation or recurrence-guessing tool.
- [Construction toolkit](references/construction-toolkit.md) when a named instance needs an object beyond the published record: verify and mine the published witnesses, impose and audit an ansatz, drive SAT, MaxSAT or CP-SAT as construction engines (assumptions, cores, seeding, symmetry), local and large-neighbourhood search, and propagate a record. Skills carry methods, not per-instance records: take the frontier from the live literature.
- [Finite construction and extremal search](references/finite-search.md) when extending a witness, certifying a bound, dividing a search into cases, or comparing competing search methods.
- [Computational tools](references/computational-tools.md) when choosing a representation, solver, arithmetic backend or way to accelerate a measured bottleneck.
- [From computation to proof](references/proof-and-computation.md) when an experimental identity, numerical sign, solver answer or formal theorem carries part of the argument.
- [AI search loops](references/ai-search-loops.md) when a construction or bound is to be found by LLM-driven program search, a learned generator or reinforcement learning: fit, evaluator design, baselines, and turning a float-found object into an exact one.
- [Research questions](references/research-questions.md) when generating questions from a known result (six operators with worked instances), designing a question that separates rival explanations, or choosing the next experiment by what its answers would change.
- [Barriers and hardness triage](references/barriers-and-triage.md) before committing to a hard target, when a result looks stronger than the known record, or when a full proof is out of reach and a partial result must be scoped.

For a fixed lemma, a single solver can use `math-proof-solo`. Use `math-proof-siege` when independent attempts or audits justify multiple contexts. Return the proved lemma, counterexample or remaining dependency to the main argument. Use `math-research-conduct` when conflicting evidence, repeated retries or an inherited result threaten the direction of the investigation, and for its proof failure-mode tests, literature and novelty protocol, and claim-status labels before a proof or a claim of novelty is reported.

## Hand off a research session

Lead with the strongest result and its scope. Give enough evidence to replay it. For sustained work, keep the current statement and parameters, the best checked object or bound, its proof or checker, and the next unresolved case. Record which assumptions or restrictions produced a failed result. Before combining work from two runs, verify that both used the same definition and parameter conventions.
