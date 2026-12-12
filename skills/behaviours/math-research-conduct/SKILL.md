---
name: math-research-conduct
description: "Check whether a mathematical result is already known, audit a claimed proof or record, or recover the strongest supported claim from old notes, conflicting evidence and stalled approaches."
license: MIT
metadata:
  author: AeonDave
---

# Conduct a mathematical investigation

## Which evidence survives a challenge?

| Apparent confirmation | Separate the possible failures | What survives |
|---|---|---|
| Two solvers agree on infeasibility | Both may read one bad encoding. Enumerate the objects on a small instance, project models onto decisions and take the symmetric difference | An omitted feasible object defeats the reduction. An extra model can invalidate the construction even if the optimum happens to agree |
| A checker accepts a record | Mutate a valid object so exactly one required property fails. Copying one row over another keeps each row of a Latin square a permutation and preserves the symbol counts globally, but breaks columns | If both pass, revisit claims using column uniqueness. The original object may still be valid |
| Two papers seem to confirm the same bound | Follow both citations to the first derivation and compare definitions there. A bound for the largest size of a set in [0,N] concerns N+1 positions, even if a table indexed by N uses [1,N] | Transfer witnesses and exclusions separately. The inclusion [1,N] ⊂ [0,N] transports a witness upwards and an exclusion downwards for the same set predicate |
| A proof and its supporting lemma both passed review | Expand each lemma once with all its imports. Contract equivalent restatements, including changes of notation. Look for an appeal back to the claim under review | Two directions can establish equivalence while leaving both statements open. For an induction, check that every circuit decreases a well-founded measure |
| An old run rules out a construction | Identify its feasible family, free variables and fixed boundary. Test whether the new family is contained in the old one | A checked exclusion passes to subfamilies. One extra degree of freedom can reopen the search |

## Check the claim at its source

- Load [finding and checking a source](references/source-check.md) when a theorem, formula, database entry or claim of novelty will change the conclusion. It gives tested query endpoints for the literature, sequence, formal-library and problem-list services, and the protocol for "is this already known?".
- Load [proof failure modes](references/proof-failure-modes.md) before a written proof is accepted, reused or reported, above all one produced by a model, and whenever a result would settle a known open problem.

## Leave a usable handoff

Keep the first failed implication with its counterexample or missing premise. Mark the conclusions that depend on it. If two derivations reach the same result, track their premises separately. A broken route need not invalidate an independent proof.

| Status | What must accompany it |
|---|---|
| proved in text | The argument and a locator for each external result, with its hypotheses matched at the point of use. |
| formally verified | Declaration name, toolchain, printed axioms, and a separate check that the formal statement is the intended one. |
| computer-verified with certificate | The saved witness or proof file, an independent checker, the exact instance, and the coverage argument for any exclusion. |
| conditional on H | List each undischarged premise in H. Distinguish an applicable theorem with a checked source from an assumption about a paper you could not open. In a formal development inspect the declaration for hypotheses still passed as arguments even if the axiom audit is clean. [MerLean trust gates](https://github.com/MerLeanProver/MerLean/blob/main/docs/trust-and-instantiation-gates.md) |
| heuristic | The model or non-rigorous step, and where that model is known to fail. |
| numerical evidence up to N | Range, precision and method. For an exhaustive finite claim, record the coverage argument and upgrade only the checked range. |
| conjecture | The proposed statement, with any evidence labelled separately. |
| claimed, unverified | The reported result and the unresolved check, e.g. a solver answer without a certificate or an unaudited proof. |
