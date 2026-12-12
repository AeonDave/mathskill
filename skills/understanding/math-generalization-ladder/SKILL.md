---
name: math-generalization-ladder
description: "Propose, compare or test generalizations of a mathematical result: choose the generalization move, predict which part of the proof survives, find the first unsupported extension and the witness that refutes a naive one."
license: MIT
metadata:
  author: AeonDave
---

# Test a proposed generalization

Write the starting result with explicit objects, hypotheses, quantifiers and the strength of the conclusion. Change one degree of freedom at a time so a single example can diagnose the effect. For every candidate, exhibit the specialization that recovers the original statement, tracking parameters and exceptional cases.

## Triage by generalization move

The first column of the [move table](references/moves-and-counterexamples.md) has a discriminating example per move; the rule of thumb is to ask which tool the old proof used.

| Move | What usually survives | What usually breaks | Typical witness |
|---|---|---|---|
| Finite → compact → locally compact | Arguments by averaging over an invariant probability measure (Haar) | Counting, pigeonhole, "injective ⇒ surjective"; averaging when the measure is infinite | t ↦ [[1, t], [0, 1]] on ℂ²: invariant line, no invariant complement |
| Fields → commutative rings | Determinant and polynomial identities (Cayley–Hamilton, adjugate) | Bases, dimension, unique factorization, division | ℤ[√−5]: 6 = 2·3 = (1+√−5)(1−√−5); the ideal (2, x) in ℤ[x] is not free |
| Commutative → noncommutative | Identities valid in the free algebra | Root counts, determinants, points (Gelfand duality) | x² + 1 has infinitely many quaternion roots |
| Euclidean → Riemannian | Local statements (normal coordinates), statements with curvature terms added | Uniqueness of geodesics, angle sums, global statements without completeness | Antipodal points on S² have infinitely many minimizing geodesics |
| Deterministic → random | Statements linear in the data (expectation) | Nonlinear ones; limit theorems without moment hypotheses | For i.i.d. standard Cauchy data the change in mean on doubling n is itself standard Cauchy |
| Groups → groupoids | Covering theory, van Kampen with several base points | "One base point suffices" when the space or intersection is disconnected | S¹ as two arcs with disconnected intersection |
| Sets → categories | Statements proved by universal properties | Existence of limits; mono + epi ⇒ iso | ℤ → ℚ in rings is mono and epi, not iso; fields have no product F₂ × F₃ |
| Existence → effective | Proofs by explicit construction or descent | Compactness, contradiction from a hypothetical exception, choice | Siegel's class number bound (ineffective constant) |
| Qualitative → quantitative | Proofs with explicit finitary steps | Ergodic, ultrafilter, compactness proofs (give no bound) | Furstenberg's proof of Szemerédi gives no bound; quantitative ones need new proofs |
| Low → high dimension | Homological statements, local statements | Planar topology and dynamics; geometric partitions | Alexander horned sphere; Lorenz attractor; Borsuk false in dimension 64 (refereed record; unrefereed 2026 preprints claim 63 and 9) |

## Procedure

1. **Name the move** and the tool the old proof used at each step (counting, division, commutativity, compactness, a planar separation argument). The first step whose tool fails under the move is where the generalization needs a new idea.
2. **Try to break it before proving it**: take the witness from the table for that move, or search small cases by computation (below). One witness refutes only the candidate it violates: a repaired candidate with an added hypothesis may survive.
3. **Repair or obstruct** at the failing step: add the weakest hypothesis that restores the tool (finite invariant measure, PID, completeness, integrability, a moment bound), or prove the obstruction by an example satisfying everything else.
4. **Order the candidates honestly**: a stronger conclusion under stronger hypotheses can be incomparable with the original. For a claimed chain A ⇒ B, prove each arrow or exhibit the object that separates them.
5. **Label every rung** as proved, refuted (with the witness) or conditional on a named missing lemma; check that the strongest rung is not already in the literature (`math-research-conduct`, source-check reference).

## Test a generalization cheaply

- **Small cases first**: groups of small order (GAP SmallGroups; `math-group-theory`), all graphs on ≤ 10 vertices (`geng` from nauty), all rings or modules of small order, random matrices over 𝔽_p, small dimensions. Route the search mechanics and sequence lookups to `math-experimental` and `math-research` (finite-search reference).
- **Scaling test**: substitute u(λx), a product example, or a disjoint union; a proposed inequality with the wrong homogeneity is false.
- **Dimension and degree counts**: count parameters against equations before believing a generic statement.
- **Trust flag**: agreement on small cases is evidence, not proof. Generalizations fail late (Euler's sum-of-powers conjecture at k = 5 by a 5-term identity found in 1966; Keller's conjecture true up to dimension 7 and false from 8). `math-research` (discovery-from-data reference) lists patterns that broke beyond 10⁹.

## Load on demand

- Load [moves-and-counterexamples.md](references/moves-and-counterexamples.md) when choosing a move or checking a proposed generalization: per move, the repaired statement that is true and the witness against the naive one; a dated table of famous naive generalizations that are false; runnable witness checks.

Siblings, optional: `math-research` (research-questions reference: generating the variant questions), `math-theorem-dissection` (which hypothesis each step uses), `math-method-transfer` (moving a proof technique, not a statement), the domain skill of the field.
