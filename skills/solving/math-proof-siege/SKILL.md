---
name: math-proof-siege
description: "Coordinate independent proof attempts and reviews across sessions for a hard claim with rival constructions, separable lemmas, or a contested step."
license: MIT
metadata:
  author: AeonDave
---

# Collaborative proof

Use several contexts when independent attempts or audits can discriminate: rival constructions, lemmas that can be proved separately, or one disputed step. Keep the target statement and its conventions identical and visible to every participant. A second derivation that uses the same disputed premise adds little evidence.

## Split into lemmas with interfaces

Write a dependency graph before assigning work. Each node gets a contract:

- **Statement**: exact, with quantifiers, the dependence of each constant (C = C(d, ε)) and the regime ("for all n ≥ n₀(ε)").
- **Consumes**: the hypotheses it may use, by node number. **Supplies**: the conclusion the parent node uses, word for word.
- **Kill condition**: the counterexample or obstruction that ends the branch.
- **Check**: what a reviewer must reproduce: a derivation, a computation with script and version, or a Lean declaration.

Check every edge before work starts: the "supplies" of a child must match the "consumes" of its parent in domain, quantifier order and constant dependence. The slip to screen for at each edge is a "for some n₀" supplied where "for all n" is consumed. In a Lean blueprint the same contract is a `\uses{}` graph with statements written with `sorry` (`math-lean-formalization`).

## Review that finds real errors

Gate order, cheapest first ([proofQED regulator](https://github.com/proofQED/QED/blob/main/prompts/decomposition-prover/regulator.md), MIT; idea only): statement integrity (the candidate proves the target as written, conventions unchanged), then completeness of the lemma graph and its edges, then citations against sources, then step-by-step checking. If statement integrity fails, stop: a step review of a proof of the wrong statement is wasted.

1. **Fresh context, blind first pass.** Give the reviewer the target, the exact candidate version (archive ID) and the node contracts. Withhold the prover's reasoning and other verdicts. Same-context second passes are self-review: label them so.
2. **Instruct for refutation, not approval.** Ask for the first step that does not follow, with a counterexample or a failed instance, or else a reconstruction of the most vulnerable step in the reviewer's own words. Have the reviewer run the proof-failure-mode tests (`math-research-conduct`, `references/proof-failure-modes.md`): weaker statement proved, quantifier slip, unused hypothesis, proves too much, invalid WLOG, degenerate case, illegal interchange, circularity. Also require a check of each cited result against its source.
3. **Resolve mathematically.** Replay a counterexample against every hypothesis. A valid defect invalidates its step regardless of votes. Trace which dependent nodes survive. A repair creates a new candidate version; approvals of the old text do not carry over. Re-review only the changed node and its dependents.
4. **Map the failure to an action.** An execution error (wrong computation, missed case, unjustified detail in a sound plan): repair the step and resubmit. A structural gap (missing intermediate claim, wrong dependency, a node too ambitious for one proof): re-split the lemma graph and recheck its edges. Repeated failure at the same node across repairs: change the strategy for that node or its parent, not the wording.
5. **Formalize the critical lemma.** When one node carries the risk and is formalizable, have one participant write the Lean statement and another prove it. Review the statement against the informal node, and keep the informal review for the rest.

## Stop rules

Stop and report when one of these holds:

- **Settled**: an independently readable proof whose every node passed a fresh review or a formal check, or a checked disproof.
- **Reduced**: the target is reduced to a precisely stated missing implication, and each attempted route has a recorded first invalid step.
- **Not discriminating**: two rounds produce no new defect and no new proved node, or reviewers split without a reproducible objection. More votes will not settle it: change the method (formalize, compute a certificate, find a counterexample family) or stop.
- **Known or misstated**: the source check finds the result in the literature, or the target turns out to differ from the intended problem.

A schedule, a vote count or a collection of favorable opinions never discharges a missing implication. Report the claim status with the `math-research-conduct` labels.

## Load on demand

- Load [proof-archive.md](references/proof-archive.md) when several sessions or concurrent workers need a durable record of candidates and reviews (`script/proof_archive.py`: `init`, `submit`, `review` with `supported | defect | open | withdrawn`, `report`).
- Load [collaboration-lessons.md](references/collaboration-lessons.md) when designing a multi-agent or crowd proof effort, judging an AI-produced proof of an open problem, or deciding how to combine informal review with Lean. It covers what Polymath, the Equational Theories Project, the Erdős problems AI wiki and the 2026 FirstProof challenge showed.

Siblings, optional: `math-proof-solo` (one context, proof construction moves), `math-research` (route search, barriers, AI search loops), `math-research-conduct` (failure modes, source and novelty checks, claim status), `math-lean-formalization`, `math-research-paper` (write-up).
