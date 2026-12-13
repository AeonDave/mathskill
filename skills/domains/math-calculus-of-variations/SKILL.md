---
name: math-calculus-of-variations
description: "Prove existence, regularity or non-existence of minimizers of integral functionals and geometric variational problems: direct method and its convexity hypotheses, relaxation, Gamma-convergence, geometric measure theory (currents, varifolds, perimeter), free boundaries, and computations whose output a minimization claim can trust."
license: MIT
metadata:
  author: AeonDave
---

# Calculus of Variations and Geometric Measure Theory

## Triage by problem shape

| Shape | Machinery, theorem or call | Certifies, or the barrier | Load |
|---|---|---|---|
| Does ∫f(x,u,∇u) attain its infimum | Direct method: coercivity in W^{1,p} + weak l.s.c. | Scalar: convexity in ∇u. Vectorial: quasiconvexity (Acerbi–Fusco) — not checkable locally | direct |
| Is f quasiconvex | Sufficient: polyconvex; necessary: rank-one convex | Rank-one ⇏ quasiconvex: proved for ≥ 3 components (Šverák), claimed for 2×m, m ≥ 3 (2026 preprints); 2×2 open | direct |
| Infimum not attained (Bolza, microstructure) | Relaxation: integrand → convex / quasiconvex envelope | Relaxed min = original inf; minimizing sequences oscillate | direct |
| Discrete minimizers stall above the true minimum | Lavrentiev test (Manià): compare inf over W^{1,∞} and W^{1,1} | P1 FEM converges to the wrong value; trapezoid rule can hide it | direct |
| Singular perturbation ε → 0, homogenization, discrete → continuum | Γ-convergence + equicoercivity | Minima and minimizers converge; non-continuous constraints need a separate argument | direct |
| Minimal surface / Plateau in any dimension and codimension | Integral currents, Federer–Fleming closure | Existence; regularity is a separate (hard) theorem | gmt |
| Interior singular set of an area-minimizing integral current | Codim 1: dim ≤ n−8 (ambient n); codim > 1: ≤ m−2 (Almgren, De Lellis–Spadaro) | Sharp: Simons cone; branch points | gmt |
| Stationary integral varifold | Boundary conormals, density drops, centre covariance | Density two and small tilt allow crossing sheets | stationary |
| Isoperimetric / bubble cluster problem | Sets of finite perimeter, symmetrization, quantitative inequality | Multi-bubble status dated (Milman–Neeman) | gmt |
| Is a minimizer smooth | Scalar: De Giorgi–Nash–Moser; systems: partial regularity | De Giorgi 1968, Nečas, Šverák–Yan: everywhere regularity false for systems | reg |
| Obstacle, Bernoulli / Alt–Caffarelli | Caffarelli dichotomy; Weiss/Almgren monotonicity | Singular sets; critical dimension 5 ≤ d* ≤ 7 refereed | reg |
| Optimal transport, quadratic cost | Brenier; Kantorovich duality | Map regularity → `math-partial-differential-equations` | reg |
| Compute a minimizer or a relaxation | FEM, phase field (Modica–Mortola, Ambrosio–Tortorelli), moment–SOS | Numerics is evidence; certified bounds via duality | reg |

Siblings, optional: `math-real-analysis` (measure, integration, BV basics), `math-functional-analysis` (Banach-space and weak-topology tools), `math-partial-differential-equations` (regularity of the Euler–Lagrange PDE, Monge–Ampère), `math-differential-geometry` (minimal surfaces from the geometric side), `math-optimization` (finite-dimensional LP/SDP certificates), `math-numerical-methods`, `math-rigorous-numerics` (interval-certified bounds).

## Trust flags

- A feasible trial function with its true energy bounded above gives a continuum upper bound even across a Lavrentiev gap. The gap prevents convergence to the infimum. Nodal quadrature may miss the entire cost. Check [the first cell and the first contact](references/direct-method-and-relaxation.md).
- A small gradient or solver success flag alone cannot certify even a local minimum. A negative second derivative along a two-sided feasible curve refutes local minimality.
- SDP output (CVXPY default solver in the lab run was SCS, first-order, tolerance about 1e-4): floating-point. A rigorous lower bound needs a rounded, exactly checked dual (`math-optimization`).
- Rank-one convexity checked numerically (Legendre–Hadamard on samples) proves nothing about quasiconvexity; polyconvexity found by an SOS certificate does prove it.
- "Γ-limit computed" without equicoercivity says nothing about minimizers. A phase-field run at one ε is evidence about the Γ-limit, not a computation of it.
- Allard needs the whole first variation to be −H μ in the test ball. A double half-plane has unit density at the rim and a singular boundary force.
- Frontiers (Morrey's 2×2 problem, one-phase critical dimension, multi-bubble cases) moved in 2026 through preprints, some AI-produced; re-check refereed status.

## Load on demand

- Load [direct-method-and-relaxation.md](references/direct-method-and-relaxation.md) when proving existence, choosing between convexity notions, relaxing a non-attained problem, testing for Lavrentiev, computing a Γ-limit or homogenized integrand, or deriving the Euler–Lagrange equation for a minimizer.
- Load [stationary-varifolds.md](references/stationary-varifolds.md) for Allard regularity, singular-set bounds on Euclidean and spherical domains or a tilt estimate from multiple centres.
- Load [geometric-measure-theory.md](references/geometric-measure-theory.md) when a problem needs currents, varifolds, BV or finite perimeter, area/coarea, compactness of surfaces, monotonicity, singular-set dimensions or isoperimetric results.
- Load [regularity-and-computation.md](references/regularity-and-computation.md) when deciding smoothness of minimizers, working with obstacle or Bernoulli free boundaries or optimal transport, or computing a minimizer, a phase-field approximation or a convex (SDP) relaxation.
