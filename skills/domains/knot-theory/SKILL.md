---
name: knot-theory
description: "Compare labeled knot or link diagrams using isotopy witnesses and computable obstructions. Distinguish diagram artifacts from properties of the embedded curve."
license: MIT
metadata:
  author: AeonDave
  topic-source: "https://skilldb.dev/skills/mathematics-skills/knot-theory"
---

# Knot Theory Diagrams and Invariants

## Test diagram equivalence

- Specify an ambient space, orientation convention, ordered or unordered components and any tangle endpoints held fixed. Trace each strand into cycles or endpoints. Store crossing identifiers, the overstrand and local signs. Supply a diagram code if a drawing can be read multiple ways.
- A local Reidemeister I move removes a twist, II cancels a correctly ordered pair, and III slides a strand across a crossing. Exhibit which strands participate at each step and keep the endpoints and crossing information outside the disk fixed. A sequence gives an isotopy witness. The remaining crossing count is an upper bound on minimal crossing number.
- For two oriented components compute one half of the sum of signs over crossings between them. The components of a Hopf link with two positive mutual crossings have linking number +1. An unlink gives 0. Reversing one orientation negates the result. A zero linking number does not force the components to split (the Whitehead link is a counterexample).
- Compare polynomial invariants only up to their normalization. The one-variable Alexander polynomial of a knot is defined up to multiplication by ±t^k. For a Seifert matrix V, evaluate det(V−tVᵀ). The trefoil yields t²−t+1 in one normalization, unlike the unknot's 1. Matching polynomials leave the isotopy question open. Escalate to a stronger invariant or construct explicit moves.
- Record the invariant, conventions and move witness independently. Distinguish a diagram in the plane from the knot complement, whose fundamental group can provide a different obstruction. [Hatcher, the fundamental group](https://pi.math.cornell.edu/~hatcher/AT/ATpage.html)

For the Seifert matrix `V = [[-1, 1], [0, -1]]`, expand `(t-1)**2+t` to check the trefoil calculation. The optional `math-tools` skill can expand the determinant exactly.
