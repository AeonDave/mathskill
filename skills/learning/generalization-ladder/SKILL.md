---
name: generalization-ladder
description: "Develop or compare extensions of a mathematical result by proving how each candidate specializes and locating the first unsupported extension."
license: MIT
metadata:
  author: AeonDave
---

# Test a proposed generalization

Write the initial result in a form that admits substitution. Identify a degree of freedom: allowed objects, hypotheses, dependency of a bound, or strength of the conclusion. Change one item first so an example can diagnose the effect.

For every candidate extension, exhibit the specialization recovering the starting statement. Track parameters and exceptional cases through it. A stronger conclusion obtained under stronger hypotheses may be incomparable. When two extensions are presented as a chain, try to prove the implication for each arrow or find an object that separates the two.

Build an example that uses the extra freedom. Propagate it through the old proof until a step needs a new argument. Test both a repair and an obstruction at that step. A counterexample may refute just one candidate while leaving another extension viable.

Deliver a chain or branching diagram only to the depth justified by the implications. Label each proposed statement as proved, contradicted or conditional on a specific missing lemma, with the witness or derivation that establishes its status.
