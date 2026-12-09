---
name: calculus
description: "Select a differentiation, integration, or expansion method and check the domain, remainder or boundary conditions that make the resulting identity valid."
license: MIT
metadata:
  author: AeonDave
  topic-source: "https://skilldb.dev/skills/mathematics-skills/calculus"
---

# Calculus

## Choose the calculation that certifies the claim

- For a proposed limit, specify the domain and side of approach. Two paths with different limits disprove a multivariate limit. Agreement along lines leaves nonlinear paths open. At an interior root bracket, continuity and a sign change ensure existence, while uniqueness needs a separate argument such as strict monotonicity.
- For a local linear model, compute the Jacobian and bound the residual relative to the increment norm. Continuous first partials locally suffice for differentiability. Directional derivatives alone can miss nonlinear paths. Apply the chain rule to every dependency. At a zero of a continuously differentiable system F(x,y), an invertible y-Jacobian gives a differentiable local branch y(x) by the implicit function theorem. At a singular Jacobian, inspect the equation directly. For (y−x)³=0 the branch y=x has derivative one everywhere. [Lebl, implicit function theorem](https://www.jirka.org/ra/html/sec_svinvfuncthm.html)
- For extrema, inspect stationary, singular and boundary points. At a regular equality-constrained stationary point, test the Lagrangian Hessian on the tangent space. A nonlinear constraint contributes curvature even for a linear objective. Degenerate curvature needs another test. In one variable the mean-value bound uses continuity up to the endpoints and differentiability in the interior.
- Select an antiderivative by the structure that disappears under substitution, parts or partial fractions. Track changes of endpoint, orientation and absolute Jacobian in a multiple integral. Split improper integrals at interior singularities. Symmetric cancellation can give a principal value where the integral diverges.
- Select a series test by the term ratios, roots, signs or comparison bounds. A ratio limit of one is undecided. For a Taylor polynomial, bound the remainder on the interval used. Smoothness alone does not make the infinite Taylor series equal the function. For a piecewise smooth periodic function the Fourier series gives the average of the one-sided limits at a jump.
- Use Green's theorem, Stokes' theorem or the divergence theorem only after checking regularity, orientation and every boundary component. An omitted puncture can account for an apparently missing circulation. Specify whether the requested quantity is flux, work, area or a local derivative.
- For a bounded estimate of log(n!), use the leading Stirling expression (n+½)log n−n+½log(2π) with remainder strictly between 1/(12n+1) and 1/(12n) for positive integers. For a twice continuously differentiable scalar function, Newton iteration converges at least quadratically when started sufficiently close to a simple root. A multiple root generally loses that rate. For a reciprocal, x′=x(2−dx) gives the exact residual identity 1−dx′=(1−dx)².

Load [worked checks](references/worked-checks.md) when checking one-sided limits, series remainders or an oriented change of variables.
