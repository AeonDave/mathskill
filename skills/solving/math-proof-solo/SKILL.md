---
name: math-proof-solo
description: "Prove or disprove a specified mathematical claim in one reasoning session, including finishing a partial argument or locating its first missing inference."
license: MIT
metadata:
  author: AeonDave
---

# Single-author proof

Put the given statement above the working argument. If a hypothesis, convention, or quantifier is ambiguous, exhibit the point at which the readings diverge. Work on the reading the user specified or state the conditional result for each relevant reading.

**Start from the costly inference.** Write the last implication the proof needs. Work forward from the assumptions until the two chains meet. If a lemma would bridge them, spell out which variables it quantifies over and what constants may depend on. Try to make it fail at an endpoint, a degenerate object, or an extremal configuration. A counterexample to the lemma can leave the original claim intact.

**Change the route when it stops paying.** Identify what information was lost by the current estimate or representation. Try recovering that information, splitting the equality case, or constructing an object that realizes the loss. For a construction, verify all constraints together on the same witness. For a universal assertion, one admissible witness with a failed conclusion settles the disproof.

**Audit the finished argument.** Read it from the conclusion back to its leaves. For each nontrivial step, locate its premise, the operation performed, and any condition that makes the operation legal. Supply the missing argument for a quoted result or identify the exact external theorem and check its hypotheses. If a cited theorem remains unverified, state the dependence explicitly. A layered proof can expose a hidden assumption without lengthening the main derivation. [Lamport on structured proofs](https://lamport.azurewebsites.net/pubs/proof.pdf)

**Deliver or resume.** Give the statement and derivation in a form a reader can check without the working conversation. Identify the first unproved implication when the proof stops, and give the strongest independently established consequence. For work spanning sessions, save the statement, reusable lemmas with their assumptions, and the obstruction that invalidated a promising approach. On return, compare the statement with the saved version before using its lemmas.
