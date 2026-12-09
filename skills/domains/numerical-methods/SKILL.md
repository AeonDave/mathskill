---
name: numerical-methods
description: "Choose a numerical approximation, bound its error and decide whether the computation supplies a conjecture, a diagnostic or a certified inequality."
license: MIT
metadata:
  author: AeonDave
  topic-source: "https://skilldb.dev/skills/mathematics-skills/numerical-methods"
---

# Numerical Methods

## Turn an approximation into a defensible bound

- Identify input uncertainty, conditioning, truncation and floating-point effects separately. Estimate forward error against a reference and backward error by the smallest compatible input perturbation. Cancellation, subnormal values and overflow can defeat relative-error models. A computed residual can be tiny even when an ill-conditioned solution is far off.
- For a continuous scalar root, maintain a sign-changing bracket with validated endpoint signs. Bisection contracts a known interval. Use Newton or secant proposals inside it when derivatives or slopes are reliable. Even-multiplicity zeros need another argument. For a fixed-point proof exhibit a nonempty complete invariant domain and a contraction constant strictly below one there.
- For interpolation avoid the unstable monomial Vandermonde system when barycentric evaluation or piecewise splines fit. High-order equispaced interpolation may oscillate between samples. Least squares is an approximation to data, not interpolation. Integrate smooth pieces separately at known singularities or jumps; Gaussian quadrature, composite rules or adaptive subdivision need regularity appropriate to their error estimates.
- For linear systems use factorizations or preconditioned iteration, checking residual and scale. For eigenpairs examine residuals and sensitivity, particularly for non-normal matrices. For ODE and PDE discretizations check method order, stiffness, solver tolerances and stability conditions together. Mesh convergence on a few refinements gives evidence for an asymptotic regime, not a proof of an error bound.
- If an inequality decides a proof, use exact rational bounds or outward-rounded interval/ball arithmetic. A positive lower endpoint certifies positivity only when truncation and input errors are enclosed. An interval crossing zero leaves the sign undecided. Subdivide the domain or reformulate before increasing precision if dependency inflation is the cause. [Arb ball arithmetic](https://flintlib.org/doc/arb/index.html)
- When a proof needs the integer k-th root, return an integer r and check r^k≤n<(r+1)^k using integer arithmetic. Casting to binary64 first can already identify distinct inputs, for example 2^53 and 2^53+1. For a time-dependent PDE test the stability limit of the actual spatial stencil and time step. A quadrature routine’s reported error or a machine-epsilon estimate alone is insufficient to certify a sign.

Load [worked checks](references/worked-checks.md) when testing convergence, roundoff or root finding against a known case.
