---
name: math-proof-solo
description: "Prove or disprove a specified mathematical claim in one reasoning session, including finishing a partial argument or locating its first missing inference."
license: MIT
metadata:
  author: AeonDave
---

# Single-author proof

Put the exact statement above the work: domains, quantifier order, conventions, every side condition. If the wording admits two readings, give an instance on which they differ, and prove each reading separately or the one the user fixed.

## Workflow

1. **Try to refute first.** Evaluate small, degenerate and extremal instances exactly before investing in a proof. One admissible witness with a failed conclusion settles a universal claim. Use brute force, a SymPy identity or a solver; a float pattern is a lead.
2. **Choose the move by shape.** Universal, existential, inequality, extremal, structural, asymptotic, existence versus construction, uniqueness and classification statements each have a standard attack and a check that it worked ([proof-construction.md](references/proof-construction.md)).
3. **Meet in the middle.** Write the last implication the proof needs, and work forward from the hypotheses. A bridging lemma states which variables it quantifies over and what each constant depends on. Test it at an endpoint, a degenerate object and the extremal configuration before proving it.
4. **When stuck, change the lemma, not the effort.** Strengthen the induction hypothesis to carry what the step lacks. Prove a special case to find the mechanism. Find the link of a chain that is not tight at the extremal object. A counterexample to a lemma usually leaves the theorem standing: weaken the lemma to what the next step consumes.
5. **Certify the risky step.** Hand an algebraic identity to a CAS, a finite case split to a SAT solver with a DRAT proof, a polynomial inequality to an exact SOS identity, and the critical lemma to Lean. Each certifies only its encoded statement (table in the reference).
6. **Audit backwards.** Read from the conclusion to the leaves. For each step, name its premise, its operation and the condition that makes the operation legal. Run the proof-failure-mode tests (`math-research-conduct`, `references/proof-failure-modes.md`): weaker statement proved, quantifier slip, unused hypothesis, proves too much, invalid WLOG, degenerate case, illegal interchange.

## Trust flags

- A cited theorem is a dependency until its statement is opened and its hypotheses are checked at the point of use. A citation from memory counts as "claimed, unverified" (`math-research-conduct` source check).
- `simplify(...) == 0` proves an identity on a generic domain. `False` or an unsimplified result proves nothing. Floats prove nothing (`math-computer-algebra-systems` trust model, `math-rigorous-numerics`).
- A Z3 `unsat` is a decision trusted to the implementation, with no certificate. The encoding is part of the claim: SMT-LIB division by zero is an arbitrary value. A Lean proof certifies its formal statement under `#print axioms`; check that the statement is the intended one (`math-lean-formalization`).
- Agreement of a second model, or a second pass in the same context, is self-review, not verification. For independent review use `math-proof-siege`.

## Output contract

Deliver: the **statement**; a **proof** in numbered lemmas, each citing only earlier ones; a **dependency list** (external results with locators and where their hypotheses are checked, computations with script, version and output or a certificate); and a **claim status** from the `math-research-conduct` table (proved in text, formally verified, computer-verified with certificate, conditional on H, heuristic, numerical evidence up to N, conjecture, `claimed, unverified`). If the proof stops, give the first unproved implication and the strongest consequence that is established. Write a proof up as a document with `math-research-paper` (LaTeX and PDF).

For work across sessions, save the statement, the reusable lemmas with their hypotheses, and the obstruction that killed each route. On return, compare the statement with the saved version before reusing a lemma.

## Load on demand

- Load [elementary-toolbox.md](references/elementary-toolbox.md) when a step is an elementary inequality, divisibility, invariant or ambiguous reading: SOS, uvw/pqr, tangent line, Schur, LTE, Zsigmondy, orders and residues with the hypotheses that break them, and the one-line-step test.
- Load [proof-construction.md](references/proof-construction.md) when choosing an attack for a statement shape, repairing a stuck induction or failed lemma, deciding what a solver or Lean check certifies, or assembling the final output.

Siblings, optional: `math-research` (open-ended route search, barriers, AI search loops), `math-proof-siege` (several contexts, independent review), the domain skill for the field's machinery.
