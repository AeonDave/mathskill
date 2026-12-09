---
name: topology
description: "Compare spaces or filtrations by constructing maps, homotopies or separating invariants, with the ambient topology and coefficient system made explicit."
license: MIT
metadata:
  author: AeonDave
  topic-source: "https://skilldb.dev/skills/mathematics-skills/topology"
---

# Topology

## Distinguish equivalence from an obstruction

- Identify the topology on the space, the induced topology on subsets, and any identifications. Prove continuity using preimages of a basis or the appropriate universal property. A continuous map constant on each fiber of a quotient map induces a continuous map on the quotient. To establish a homeomorphism verify both directions, or apply the compact-to-Hausdorff continuous bijection criterion with its hypotheses.
- Exploit compactness via finite subcovers, continuous images or products. A Hausdorff ambient space ensures its compact subsets are closed. Compactness in a general topology need not be characterized by convergent subsequences. Identify which separation and countability axioms a proposed argument actually uses. Products and quotients need their respective topologies even on the same underlying set.
- Distinguish components and path components. The topologist's sine curve with its limiting segment is connected but not path-connected. Singular H₀ records path components. Graph reachability under directed edges is a different relation from connectedness of its underlying one-dimensional complex.
- A retraction plus a compatible deformation can establish a homotopy equivalence. Different fundamental groups or homology groups obstruct such an equivalence. Agreement in selected invariants leaves it undecided. For van Kampen choose an open, path-connected cover and account for the intersection and basepoint. Covering-space classification via subgroups needs hypotheses including local path connectedness and semilocal simple connectivity in the standard formulation.
- For a cellular or simplicial calculation record coefficients, orientations and boundary matrices, verifying that successive boundaries compose to zero. Rational homology discards torsion. Torsion can affect homology in positive characteristic, but dimensions over a single field do not determine the integral homology groups. Euler characteristic is a useful check on finite complexes. Equal characteristics do not classify spaces. For surfaces specify closedness, connectedness and orientability before using genus. For persistent homology, include the filtration, scale convention, distance and sampling perturbation: a long bar can justify stability of an observed feature under the chosen model, not identification of an unsampled space. [Hatcher, homotopy and homology](https://pi.math.cornell.edu/~hatcher/AT/ATpage.html)
- For a graph with V vertices, E undirected edges and c components, the first Betti number is E−V+c. If triangles in the graph are filled as 2-simplices, their boundaries may kill cycles. The same three edges can represent a circle or bound a disk depending on which simplices are present. For a closed connected surface, χ=2−2g in the orientable case and χ=2−k for a nonorientable connected sum of k projective planes.

Load [worked checks](references/worked-checks.md) when checking a boundary matrix, integral torsion or a cycle before and after filling.
