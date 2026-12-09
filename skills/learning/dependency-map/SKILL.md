---
name: dependency-map
description: "Build or audit a dependency map for a proof, research result or course. Locate missing prerequisites and circular justifications."
license: MIT
metadata:
  author: AeonDave
---

# Trace a dependency to its use

Start at the result the reader wants. For each step ask which earlier fact it consumes and where that fact enters the argument. Show a short chain in the answer when that settles the question. Use a larger map when the reader must navigate several branches, maintain a course plan or audit an existing derivation.

- Use one node per claim precise enough to check. Mark an accepted input as a premise, a step justified from its listed inputs as a lemma, and a missing result as a gap. A lemma downstream of a gap remains conditional. Put the proof fragment or source locator beside the statement when available.
- Give each edge a reason: for example, which inequality supplies a sign, or which construction supplies a witness. A preferred teaching order can be listed separately. It supplies no logical implication.
- Keep each competing proof in a separate map when a lemma has alternative derivations. The checker interprets all dependencies of one node as jointly used. For induction, represent the base case and the induction step as prerequisites of the inductive conclusion. Unrolling a step back into the conclusion creates an artificial cycle.
- When auditing a map, read each edge against the actual proof and version. Check for an unrecorded premise, an irrelevant predecessor or a hypothesis weakened in transit. Follow the first unresolved chain from the target and say which fact would unblock it.

Load the [graph format and commands](references/graph-format.md) for a machine-checked order, cycle report, or navigable offline HTML. The checker uses the Python 3.9+ standard library. Structural validation trusts the mathematical labels and edge reasons you supply.
