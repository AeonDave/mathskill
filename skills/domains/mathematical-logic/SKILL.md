---
name: mathematical-logic
description: "Audit quantifiers, proof dependencies and formal encodings. Separate a derivation in a theory from validity in structures or success of a bounded decision procedure."
license: MIT
metadata:
  author: AeonDave
  topic-source: "https://skilldb.dev/skills/mathematics-skills/mathematical-logic"
---

# Mathematical Logic

## Look for the cheapest decisive witness

- Write a signature, variable domains and quantifier scopes. In ∀x ∃y P(x,y), a witness can depend on x. Reversing the order asserts a single witness. Negate the exact statement, moving the quantifiers and hypotheses with it. To refute a propositional implication, find an assignment satisfying all premises and the negation of the conclusion. For first-order claims specify a structure and interpretations as well as an assignment.
- Separate a truth-preserving transformation from an equisatisfiable encoding with auxiliary variables. Equality substitutions need freedom from variable capture. If a solver returns a finite model, check it satisfies every hypothesis in the intended language. Failure to find a model up to size k leaves larger structures unresolved.
- Choose a direct implication when the hypotheses exhibit a construction, a contrapositive when an obstruction is simpler, and induction when recursive subobjects have a well-founded measure. Check every base case and the decrease property. Structural induction over syntax covers the freely generated constructors. Quotient terms can require a separate representative-independence argument.
- Distinguish semantic entailment from derivability in the chosen proof calculus. First-order completeness links the two, but does not supply a decision procedure for all validities. Gödel incompleteness concerns suitable consistent effectively axiomatized theories strong enough for arithmetic. Absence of a proof in a search run is not evidence of independence.
- For a computability reduction, give a total computable instance transformation and both directions of membership. To transfer undecidability, reduce the known undecidable problem to the candidate. A recognizer can run forever on nonmembers. A decider must halt on every input. For complexity bounds price the reduction as well as the solver in encoded input length.
- For set-theoretic constructions list the axioms supporting the disputed existence step, such as choice of representatives. For formal verification record the specification, logical assumptions and theorem-prover obligations. A type-correct construction or a checked bounded trace establishes only the property encoded.
- For an existence-and-uniqueness claim, separate construction from comparison of two arbitrary witnesses. In a proof by cases verify their union covers every input. An injection bounds cardinalities, and opposing injections suffice for equality of cardinalities. Transfinite induction requires the limit-ordinal step as well as successor and base cases.

Load [worked checks](references/worked-checks.md) when testing a Boolean encoding or checking the base and step of an induction.
