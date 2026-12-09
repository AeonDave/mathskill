---
name: math-numerical-methods
description: "Choose a reliable floating-point method for approximation, quadrature, root finding or selected eigenvalues, analyse its rounding and truncation error, and decide how far its error estimate can be trusted."
license: MIT
metadata:
  author: AeonDave
  topic-source: "https://skilldb.dev/skills/mathematics-skills/numerical-methods"
---

# Numerical Methods

## Triage by problem shape

Run while writing (2026-12-09): CPython 3.14, NumPy 2.5.1, SciPy 1.18.1, mpmath 1.3.0. Chebfun, Julia packages, MPSolve and HomotopyContinuation.jl: doc-verified only.

| Shape | Machinery | Call or theorem | What the answer certifies, or the barrier | Load |
|---|---|---|---|---|
| Formula loses digits; long sum or dot product | Rewrites, compensated summation | `log1p`, `expm1`, `hypot`, `math.fsum`, Neumaier, Ogita–Rump–Oishi `Sum2`/`Dot2` | `fsum` correctly rounded; `Sum2` error ≤ u\|s\| + γ²_{n−1}Σ\|p_i\| (twice working precision) | fp |
| Is the answer accurate? | Backward error × condition number | κ·u ≥ 1 means no correct digit in double | Precision reruns are heuristic | fp |
| Smooth function on an interval | Chebyshev interpolation, barycentric formula | `BarycentricInterpolator`, Chebfun; `Chebyshev.interpolate(f, n)` fits coefficients and stalls near 1e−13 | Error ≤ 4M r^(−n)/(r−1) if analytic in the Bernstein ellipse; adaptive degree choice heuristic | approx |
| Poles or branch points near the domain | AAA rational approximation | `scipy.interpolate.AAA` (SciPy ≥ 1.15) | Error known on the samples only; Froissart doublets | approx |
| Best (minimax) approximation | Remez, equioscillation | Chebfun `minimax(f, n)` | n+2 alternation points; Chebyshev interpolant within 1+Λ_n | approx |
| Definite integral | Gauss–Kronrod (QUADPACK), Clenshaw–Curtis, tanh-sinh | `quad(points=, weight=)`, `mpmath.quad` | `abserr` is an estimate, never a bound | approx |
| Limit of a sequence or step size | Richardson, Wynn ε, Levin | `mpmath.richardson`, `shanks`, `levin` | Value plus observed order; wrong p makes it worse | approx |
| Scalar root | Bracketing | `brentq`, `toms748` | Root in bracket if computed end signs are right | roots |
| Polynomial roots | Companion eigenvalues; Aberth with inclusion radii | `numpy.roots`; MPSolve | Normwise backward stable; roots can be ill-conditioned (Wilkinson: about 5·10^13) | roots |
| Nonlinear system, branch | Newton–Krylov, pseudo-arclength continuation, homotopy | `root(method='krylov')`, `newton_krylov` | Local; all isolated solutions need homotopy or `math-algebraic-geometry` | roots |
| Few eigenpairs, large sparse | Implicitly restarted Lanczos/Arnoldi, LOBPCG | `eigsh`, `eigs`, `sigma=` shift-invert | Converged pairs, no completeness; multiplicities undercounted | roots |
| Choosing and validating a method | Observed order, manufactured solutions, independent rerun | refinement table | Evidence of the asymptotic regime, not a proof | select |

Siblings, optional: `math-rigorous-numerics` (enclosures, computer-assisted proofs), `math-experimental` (high-precision evaluation for discovery), `math-linear-algebra` (dense and sparse linear algebra, certificates), `math-differential-equations` and `math-partial-differential-equations` (discretisations), `math-optimization`.

## Trust flags

- `scipy.integrate.quad` → `(y, abserr)`: `abserr` is a Kronrod–Gauss difference, heuristic, and silence certifies nothing: a peak of width 10^−3 on [0, 10] returns `(0.0, 0.0)` with no warning. Upgrade: breakpoints bracketing each feature, a second algorithm, or `acb.integral` (`math-rigorous-numerics`). `mpmath.quad(..., error=True)` is equally heuristic.
- `brentq`/`toms748`/`bisect`: proved for continuous f only if the computed signs at the ends are correct; `xtol`, `rtol` bound the bracket, not \|f\|. `newton` raises `RuntimeError` on a cycle; `fsolve` only warns and returns the last iterate: require `ier == 1` with `full_output=True`.
- `numpy.roots`: companion-matrix eigenvalues, backward stable normwise, not componentwise; no multiplicities. Rounding big integer coefficients to binary64 already moves Wilkinson's roots by 0.09. Upgrade: MPSolve inclusion radii or python-flint isolation.
- `eigsh`/`eigs`: residual-converged Ritz pairs (`tol=0` = machine precision); `which='SM'` may not converge. Upgrade: residual bounds plus a Sylvester inertia count for completeness (`math-linear-algebra`).
- `AAA`: trust only poles near the samples with non-negligible residue; refit on a second sample set.
- Agreement across two precisions, two meshes or two libraries is heuristic. When a sign, an inequality or an existence claim depends on the number, switch to `math-rigorous-numerics`.
- Version traps: CPython ≥ 3.12 `sum()` of floats is compensated; SciPy 1.15 removed `quadrature`/`romberg`; SciPy 1.14 removed `simps`/`trapz`/`cumtrapz`. Bitwise results differ across BLAS builds, thread counts and FMA contraction.

## Load on demand

- Load [floating-point-and-error-analysis.md](references/floating-point-and-error-analysis.md) when digits are lost, a sum or dot product is inaccurate, a bound in units of u is needed, or results differ across precisions or machines.
- Load [approximation-and-quadrature.md](references/approximation-and-quadrature.md) when approximating a function, computing an integral, or accelerating a slowly convergent sequence.
- Load [nonlinear-equations-and-eigenproblems.md](references/nonlinear-equations-and-eigenproblems.md) when finding roots of a function, a polynomial or a system, or computing selected eigenvalues of a large matrix.
- Load [method-selection-and-validation.md](references/method-selection-and-validation.md) when choosing a library or method, designing or reporting a convergence study, or validating a library result independently.
- Load [worked-checks.md](references/worked-checks.md) for runnable checks that refute common shortcuts (float integer roots, residual versus error, periodic trapezoid).
