---
name: geometry-and-trigonometry
description: "Choose geometric invariants, coordinate representations and predicates that survive degenerate cases and distinguish local constructions from global geometry."
license: MIT
metadata:
  author: AeonDave
  topic-source: "https://skilldb.dev/skills/mathematics-skills/geometry-and-trigonometry"
---

# Geometry and Trigonometry

## Normalize the problem without erasing a solution

- Record incidence, metric, orientation, units and strict inequalities. Translate, rotate, reflect or scale only when that operation preserves the desired conclusion. A normalization that puts a baseline on a coordinate axis assumes its endpoints differ. Square roots and squared lengths can lose a sign or add a reflected solution.
- For triangle claims start with congruence, similarity, the cosine/sine laws or an area identity. In the ambiguous side-side-angle case use the altitude or check both angle branches for a valid triangle. Equality cases and collinear limits often identify the sharp bound. For circles, power of a point can replace solving explicitly for an intersection.
- Dot products control lengths and angles. Oriented determinants detect side, area and intersection. Prefer an exact sign predicate for integer or rational input. Near collinearity can reverse a hull or triangulation decision after rounding. For conics retain the quadratic form and its rank under change of coordinates, including degenerate cases.
- Trigonometric substitutions entail branch and period choices. Use atan2 for directed angles. In spherical geometry use unit vectors and central angles. The minor great-circle arc is shortest for distinct nonantipodal endpoints. Antipodal endpoints admit many shortest arcs. Euclidean angle sums do not transfer to spherical triangles.
- For projective data homogeneous coordinates are scale-equivalent. Distinguish ideal points before taking Euclidean distances. In differential geometry require regular parameterizations for tangents, curvature and surface normals. A geodesic's stationary-length condition yields local information. Global minimality also depends on topology and endpoints. For Voronoi cells include ties and degeneracies when constructing their Delaunay dual.
- For ranges measured from known sensors, compare two possible intersections before adding a third constraint. Tangencies, collinearity and poor angular spread make estimates nonunique or ill-conditioned. With noise, fit distances with their measurement uncertainties and inspect the Jacobian. Use a valid local metric projection or a geodesic distance model for geographic coordinates. For nearly collinear input, use an adaptive or exact orientation predicate. [Shewchuk’s robust predicates](https://www.cs.cmu.edu/~quake/robust.html)

Load [worked checks](references/worked-checks.md) when checking ambiguous intersections, exact predicates or coordinate normalization.
