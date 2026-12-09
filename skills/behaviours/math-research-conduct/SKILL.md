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

Load [finding and checking a source](references/source-check.md) when a theorem, formula, or claim of novelty will change the conclusion.

## Leave a usable handoff

Record the strongest surviving statement, who or what supplied it, and where its support can be inspected. For a failed route keep the first invalid step and the condition that would make it worth reopening. State which decision changed and the next unresolved question. If a necessary premise is unavailable, state the conditional result and continue with any consequence independent of that premise.
