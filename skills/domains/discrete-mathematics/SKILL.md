---
name: discrete-mathematics
description: "Find an exact count, graph invariant, recurrence, or finite witness. Check that the construction counts every admissible object with the correct multiplicity."
license: MIT
metadata:
  author: AeonDave
  topic-source: "https://skilldb.dev/skills/mathematics-skills/discrete-mathematics"
---

# Discrete Mathematics

## Build a witness or count in two ways

- Specify labels, repetition, symmetries and order before using products, factorials or binomial coefficients. Count an object via a bijection or independent double count. For overlapping exclusions use inclusion–exclusion. For a group action with unequal stabilizers use orbit counting instead of dividing blindly by the group order. A pigeonhole proof should identify the exact objects and boxes.
- Choose ordinary generating functions for size by degree or exponential generating functions for labeled products. Translate a recurrence together with every initial term. Multiplying formal series requires no analytic convergence. Validate the first exceptional sizes and repeated characteristic roots. Catalan decompositions need a unique split.
- Fix loops, multiple edges, directions and weights. For connectivity use the appropriate directed or undirected notion. In a finite undirected graph an Euler circuit needs all nonisolated vertices in one component and even degrees. Hamiltonian traversal is a different constraint. A tree has a unique simple path between vertices. Euler's planar relation assumes an embedding and a component convention. Counting faces alone does not certify planarity.
- Certify a flow by conservation, capacities, and a cut of equal capacity. A feasible coloring proves an upper bound on the chromatic number. A clique gives a lower bound. If they differ, choose a sharper obstruction or an exhaustive argument. Validate shortest-path comparisons against allowed signs of edge weights.
- For a Boolean claim, search finite assignments or use distributive identities under the stated algebra. In a partial order, distinguish maximal from greatest. A claimed lattice requires meets and joins for every pair. Return the offending pair when that property fails.
- For T(n)=aT(n/b)+f(n), compare f with n^(log_b a). The master theorem’s polynomially larger case also needs its regularity condition. When f sits outside the covered regimes, use the recursion tree or substitution. For shortest paths on a unit-cost graph, breadth-first search suffices. Dijkstra’s settled-distance argument needs nonnegative edge weights.

Load [worked checks](references/worked-checks.md) when testing a counting argument, recurrence or graph certificate.
