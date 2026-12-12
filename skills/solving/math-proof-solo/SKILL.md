---
name: math-proof-solo
description: "Prove or disprove a specified mathematical claim in one reasoning session, including finishing a partial argument or locating its first missing inference."
license: MIT
metadata:
  author: AeonDave
---

# Single-author proof

## Diagnose the first missing implication

| Where the proof stops | Test | Repair or obstruction |
|---|---|---|
| A second “without loss of generality” makes the problem easy | Compute the stabilizer of the first normalization. A common permutation can sort a in Σaᵢbᵢ. For distinct aᵢ this leaves only the identity | Sorting both (1,2) and (2,1) changes 4 to 5. Prove an extremal rearrangement in the needed direction or keep the relative order |
| A sharp inequality resists decomposition | Write the slack along a feasible path through equality. Compare its order of vanishing with each proposed nonnegative summand | If the slack is O(t⁴), a summand ct²+o(t²) with c>0 already rules out the decomposition. Include any vanishing weight in the order count |
| The induction step appeals to a different problem of the same size | Draw the calls with their parameter changes. Seek a secondary measure that drops on every size-preserving call | A(n) using B(n) and B(n) using A(n−1) works with ranks 2n+1 and 2n, respectively, and appropriate bases. Replacing A(n−1) by A(n) leaves a cycle |
| A proposed bridge lemma is false | Test its counterexample against the original hypotheses and the negation of the target separately | If the example cannot arise, isolate the missing invariant of reachable objects. If the example meets the target, weaken the bridge to what the next step needs |
| A limiting argument gives the right value but no extremizer | Normalize a maximizing sequence and check whether the objective survives the convergence actually obtained | On ℓ², the unit vectors converge weakly to zero while their squared norms stay 1. Weak lower semicontinuity serves minimization. Maximization needs the opposite direction or a separate compactness argument |

For a claim with two readings, first produce an instance that separates them. A proof that survives deletion of a purportedly essential hypothesis may be stronger than intended. Test the enlarged statement on known obstructions before accepting the gain.

## Trust flags

- A cited theorem is a dependency until its statement is opened and its hypotheses are checked at the point of use. A citation from memory counts as "claimed, unverified" (`math-research-conduct` source check).
- Preserve the original domain before calling a simplifier. For rational functions prove a polynomial numerator vanishes on each defined branch. A zero from `simplify` can hide an uncovered interval (`math-computer-algebra-systems`, trust model).
- A bare Z3 `unsat` leaves the encoding and solver in the trust base. For quotients, check denominator domains and signs separately. A Lean proof certifies its formal statement under `#print axioms`; check that the statement is the intended one (`math-lean-formalization`).
- For a second derivation, name the first step independent of the disputed one. Repeating the same unchecked reduction with a different solver leaves the reduction open.

## Output contract

Identify the exact statement proved and its indispensable external inputs. For a finite exclusion include the reduction and coverage check alongside the proof file. For a stalled argument give the strongest unconditional consequence and state the remaining implications, with their quantifiers and parameter dependencies. Use `math-research-conduct` for evidence status and `math-research-paper` for a typeset document.

## Load on demand

- Load [elementary-toolbox.md](references/elementary-toolbox.md) when a step is an elementary inequality, divisibility, invariant or ambiguous reading: SOS, uvw/pqr, tangent line, Schur, LTE, Zsigmondy, orders and residues with the hypotheses that break them, and the one-line-step test.
- Load [proof-construction.md](references/proof-construction.md) when choosing an attack for a statement shape, repairing a stuck induction or failed lemma, deciding what a solver or Lean check certifies, or assembling the final output.

Siblings, optional: `math-research` (open-ended route search, barriers, AI search loops), `math-proof-siege` (several contexts, independent review), the domain skill for the field's machinery.
