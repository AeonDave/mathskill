---
name: math-proof-siege
description: "Coordinate independent proof attempts and reviews across sessions for a hard claim with rival constructions, separable lemmas, or a contested step."
license: MIT
metadata:
  author: AeonDave
---

# Collaborative proof

Split work where two failures could be independent. For a finite classification, give one reader the definition and the proposed representatives to check coverage. Give a second the equivalence relation to test duplicates. If both import the same canonicalizer, a faulty identification can survive both checks.

## Split into lemmas with interfaces

Write a dependency graph before assigning work. Each node gets a contract:

- **Statement**: exact, with quantifiers, the dependence of each constant (C = C(d, ε)) and the regime ("for all n ≥ n₀(ε)").
- **Consumes**: the hypotheses it may use, by node number. **Supplies**: the conclusion the parent node uses, word for word.
- **Kill condition**: the counterexample or obstruction that ends the branch.
- **Check**: what a reviewer must reproduce: a derivation, a computation with script and version, or a Lean declaration.

Test the interfaces **together**. Suppose one lemma works for all ε > 0 and n ≥ n₀(ε), another needs ε ≤ 1/n. Even perfectly valid proofs do not give a common parameter choice. For n₀(ε) = ⌈2/ε⌉ there is none. Ask for the dependence, or change the order of the argument. In a Lean blueprint record the actual imports of each node with `\uses{}` (`math-lean-formalization`).

## Review that finds real errors

Gate order, cheapest first ([proofQED regulator](https://github.com/proofQED/QED/blob/main/prompts/decomposition-prover/regulator.md), MIT; idea only): statement integrity (the candidate proves the target as written, conventions unchanged), then completeness of the lemma graph and its edges, then citations against sources, then step-by-step checking. If statement integrity fails, stop: a step review of a proof of the wrong statement is wasted.

1. **Fresh context, blind first pass.** Give the reviewer the target, the exact candidate version (archive ID) and the node contracts. Withhold the prover's reasoning and other verdicts. Same-context second passes are self-review: label them so.
2. **Instruct for refutation, not approval.** Ask for the first step that does not follow, with a counterexample or a failed instance, or else a reconstruction of the most vulnerable step in the reviewer's own words. Have the reviewer run the proof-failure-mode tests (`math-research-conduct`, `references/proof-failure-modes.md`): weaker statement proved, quantifier slip, unused hypothesis, proves too much, invalid WLOG, degenerate case, illegal interchange, circularity. Also require a check of each cited result against its source.
3. **Revalidate after a repair.** Distinguish a counterexample to the intermediate implication from one to the original claim. When a lemma changes, trace its consumers. A stronger hypothesis can invalidate a caller even if the new lemma is now proved. A weaker conclusion may still supply every fact actually used.
4. **Map the failure to an action.** An execution error (wrong computation, missed case, unjustified detail in a sound plan): repair the step and resubmit. A structural gap (missing intermediate claim, wrong dependency, a node too ambitious for one proof): re-split the lemma graph and recheck its edges. Repeated failure at the same node across repairs: change the strategy for that node or its parent, not the wording.
5. **Formalize the critical lemma.** When one node carries the risk and is formalizable, have one participant write the Lean statement and another prove it. Review the statement against the informal node, and keep the informal review for the rest.

## Close the dependency graph

A reviewer can reconstruct both A ⇒ B and B ⇒ A while neither statement holds. Look for an independent starting point in each cycle. For a descent in disguise, annotate every recursive call with its parameter and exhibit a well-founded decrease around the loop. A strictly smaller parameter on one edge is insufficient if another edge increases it.

For an archived argument read `dependency_cycle` and `conditional_on` alongside `verdict`. A `SETTLED` review record may rest on an open lemma. If a necessary edge was refused, resolve that gap before using the report. When reviewers disagree without a reproducible defect, isolate one disputed implication for an independent derivation or a countermodel. Report the strongest surviving conclusion with the `math-research-conduct` labels.

## Load on demand

- Load [proof-archive.md](references/proof-archive.md) to record candidates and reviews, find circular dependencies or trace which arguments depend on a revised lemma with `script/proof_archive.py`.
- Load [collaboration-lessons.md](references/collaboration-lessons.md) when designing a multi-agent or crowd proof effort, judging an AI-produced proof of an open problem, or deciding how to combine informal review with Lean. It covers what Polymath, the Equational Theories Project, the Erdős problems AI wiki and the 2026 FirstProof challenge showed.

Siblings, optional: `math-proof-solo` (one context, proof construction moves), `math-research` (route search, barriers, AI search loops), `math-research-conduct` (failure modes, source and novelty checks, claim status), `math-lean-formalization`, `math-research-paper` (write-up).
