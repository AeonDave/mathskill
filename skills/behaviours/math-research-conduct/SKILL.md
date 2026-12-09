---
name: math-research-conduct
description: "Audit the working state of a mathematical investigation when resuming old notes, resolving conflicting claims, checking borrowed results, or deciding how to escape a stalled line of work."
license: MIT
metadata:
  author: AeonDave
---

# Conduct a mathematical investigation

Start with the claim that the next decision depends on. Spend the first check where a mistaken assumption would invalidate the most work.

## Reopen disputed evidence

- Follow a handoff's strongest claim back to the argument, witness, or run that earned it. Check the original question against the one actually answered. A changed definition, parameter, or feasibility constraint can invalidate a result even when the recorded computation replays.
- Trace apparently independent confirmations to their inputs. Reviewers repeating one citation and programs sharing one encoder can reproduce the same error. Give a fresh checker the statement and candidate object or argument. Ask for the first unsupported implication or an exact witness that violates it. Evaluate the objection yourself. [Research on self-correction without external feedback](https://arxiv.org/abs/2310.01798)
- If a checker is the only support for a disputed constraint, try a valid object and a near miss that breaks that constraint alone. Derive their expected verdicts from the definition. For a Latin square, copying one row over another keeps every row a permutation but repeats symbols in the columns. If both objects pass, reopen the claims that rely on the column check.
- When an objection holds, correct the specific claim and revisit conclusions that depend on it. Preserve useful artifacts that still pass an independent check. Distinguish the origin of a claim from its current status: a colleague's suggestion may become a proved lemma, and a published theorem may still be inapplicable here.

## Choose the next move

If two approaches have stalled at the same inference, write down the shared premise. Choose a test whose two outcomes lead to different actions. A toy case may falsify that premise, a reference may supply the missing hypothesis, or a new representation may reveal why previous attempts failed. Carry out the cheapest decisive check available. Resume a discarded route when its recorded obstruction has changed.

- Load [finding and checking a source](references/source-check.md) when a theorem, formula, database entry or claim of novelty will change the conclusion. It gives tested query endpoints for the literature, sequence, formal-library and problem-list services, and the protocol for "is this already known?".
- Load [proof failure modes](references/proof-failure-modes.md) before a written proof is accepted, reused or reported, above all one produced by a model, and whenever a result would settle a known open problem.

## Leave a usable handoff

Record the strongest surviving statement, who or what supplied it, and where its support can be inspected. For a failed route keep the first invalid step and the condition that would make it worth reopening. State which decision changed and the next unresolved question. If a necessary premise is unavailable, state the conditional result and continue with any consequence independent of that premise.

Label every claim in a handoff. A conclusion inherits undischarged hypotheses; a numerical or heuristic link cannot establish a theorem.

| Status | What must accompany it |
|---|---|
| proved in text | The complete argument, a locator for each cited result that was opened, and which failure-mode tests it passed. |
| formally verified | Declaration name, toolchain, printed axioms, and a separate check that the formal statement is the intended one. |
| computer-verified with certificate | The saved witness or proof file, an independent checker, the exact instance, and the coverage argument for any exclusion. |
| conditional on H | H stated precisely: which conjecture, for which objects, or which unproved lemma. Premise census: H lists every residual premise as an explicit antecedent, "if H₁, …, Hₖ then T": each cited theorem used as a black box (locator, hypotheses matched at the use site), each assumed lemma, each computation without a certificate. A premise missing from the list silently upgrades the claim. [MerLean trust gates](https://github.com/MerLeanProver/MerLean/blob/main/docs/trust-and-instantiation-gates.md) |
| heuristic | The model or non-rigorous step, and where that model is known to fail. |
| numerical evidence up to N | Range, precision and method. No statement beyond N. |
| conjecture | The proposed statement, with any evidence labelled separately. |
| claimed, unverified | The reported result and the unresolved check, e.g. a solver answer without a certificate or an unaudited proof. |
