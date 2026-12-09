---
name: differential-equations
description: "Analyze existence, stability, and solutions of differential equations. Choose a symbolic method or numerical solver that respects the initial or boundary data."
license: MIT
metadata:
  author: AeonDave
  topic-source: "https://skilldb.dev/skills/mathematics-skills/differential-equations"
---

# Differential Equations

## Separate existence, evolution and observation

- Write the state, independent variable, initial or boundary data, time interval and regularity class. For an ODE with a jointly continuous right-hand side, a local Lipschitz bound in the state, uniform on a time neighborhood, suffices for local existence and uniqueness. Local uniqueness does not rule out finite-time blow-up. Dividing by the right-hand side can remove equilibrium solutions.
- In a first-order equation, test separability, an integrating factor for the linear form, or exactness of the differential form. Closed forms are globally exact under suitable domain topology. A Bernoulli substitution can miss zero solutions. For constant linear coefficients, handle repeated characteristic roots and resonant forcing. Use variation of parameters if a fundamental system is available.
- For x'=Ax use the matrix exponential even when eigenvectors do not span. For nonlinear dynamics evaluate the Jacobian at each equilibrium. If every eigenvalue has negative real part, this implies local asymptotic stability. A positive real part implies instability. With no growing linear mode, a zero real part calls for a nonlinear argument or Lyapunov function. Track a parameter across equilibria when testing a bifurcation.
- For linear PDEs examine the principal part, boundary geometry and admissible initial data. Heat, wave and Laplace equations propagate or constrain data differently. In separated-variable problems the boundary conditions select the eigenfunctions and spectrum. Laplace transforms carry the initial values; Fourier representations need the domain's periodicity, decay or boundary-extension convention.
- For stiff dynamics compare an implicit method against an explicit adaptive one. Tolerance controls a local error estimate. For shooting or finite differences on a boundary-value problem check the boundary residuals and sensitivity to the start value. Confirm mesh refinement, invariant drift or agreement with an exact special solution over the full reported interval.
- For y′=λy with Re λ<0, explicit Euler multiplies each step by 1+hλ. Decay requires |1+hλ|<1. For negative real λ this reduces to h<2/|λ|. At λ=−1000, h=0.0025 amplifies the magnitude whereas h=0.0015 damps it. This distinguishes a numerical instability from a growing model before changing the parameters. [Driscoll and Braun, absolute stability](https://fncbook.com/python/absstab-diffusion/)

Load [worked checks](references/worked-checks.md) when checking an initial-value solution or separating unstable dynamics from numerical instability.
