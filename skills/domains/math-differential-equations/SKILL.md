---
name: math-differential-equations
description: "Decide existence, uniqueness and continuation for ordinary and delay differential equations, decide whether an ODE has a closed-form or Liouvillian solution and check what a solver returns, and certify numerical integration and limit cycles of planar polynomial fields."
license: MIT
metadata:
  author: AeonDave
  topic-source: "https://skilldb.dev/skills/mathematics-skills/differential-equations"
---

# Differential Equations (ODE and DDE)

Run 2026-12-09: SymPy 1.14, SciPy 1.18.1; SageMath 10.10 (Maxima). Maple, Mathematica, FriCAS, Julia, CAPD, ore_algebra: doc-verified only.

## Triage by problem shape

| Shape | Machinery and call | What the answer certifies, or the barrier | Load |
|---|---|---|---|
| Existence, uniqueness, lifetime | Picard–Lindelöf, Peano, Osgood, Carathéodory; maximal interval | Continuity gives existence only (x' = √\|x\|); finite T+ forces exit from every compact | existence |
| Bounds, global existence | Comparison, Gronwall (β ≥ 0), Bihari; a priori bound + continuation | Bound must hold on the whole maximal interval | existence |
| Stability of an equilibrium | Lyapunov, LaSalle, Chetaev; Jacobian | Linearization decides only hyperbolic points; global needs radially unbounded V | existence |
| Eigenvalue/boundary problem, oscillation | Sturm–Liouville, Sturm comparison, Kneser; Fredholm alternative; `solve_bvp` | A converged BVP solve is one solution, not uniqueness | existence |
| Delay equation | Method of steps; characteristic quasi-polynomial | Infinite-dimensional state; a delay can destabilize | existence |
| Closed form at all? | Kovacic (order 2, rational coefficients), Singer; differential Galois | "No Liouvillian solution" from Kovacic is a proof; a CAS failing is not | symbolic |
| Get and check a closed form | SymPy `dsolve`, Sage `desolve(contrib_ode=True)`, `DSolve`, Maple `dsolve` | General solutions miss singular ones and may hold on a subinterval | symbolic |
| Symmetries, Painlevé, D-finite | Lie (`infinitesimals`, `symgen`), ARS test, `ore_algebra` | Painlevé test passed is necessary evidence only | symbolic |
| Numerical trajectory | `solve_ivp` RK45/DOP853, BDF/Radau/LSODA; DifferentialEquations.jl | Tolerances bound a local estimate, not the global error | numerical |
| Hamiltonian, DAE, events | Symplectic fixed-step; index reduction; event location | Energy drift; missed events between steps | numerical |
| Theorem from a flow | Validated Taylor integration (CAPD, Taylor models) | Route to `math-rigorous-numerics` | numerical |
| Periodic coefficients | Floquet, monodromy, Hill/Mathieu charts | Frozen eigenvalues decide nothing (Markus–Yamabe) | special |
| Singular points, Fuchsian, Riccati/Abel | Frobenius, Fuchs relation, Heun, linearized Riccati | Integer exponent gap may (not must) give logs | special |
| Limit cycles, integrability | Poincaré return bounds, Kovalevskaya exponents | The exact two-cycle target uses a quintic primitive and linear restoring force | cycles, special |

Siblings, optional: `math-partial-differential-equations`, `math-dynamical-systems` (long-time behaviour, bifurcation, chaos), `math-numerical-methods`, `math-rigorous-numerics`, `math-asymptotics-and-special-functions` (special-function solutions, WKB), `math-complex-analysis`, `math-experimental` (guessing ODEs), `math-computer-algebra-systems`.

## Trust flags

- SymPy `dsolve`: heuristic. Clairaut y = xy' + y'² returns only y = Cx + C² (Sage `contrib_ode=True` also gives y = −x²/4); y' = √y returns (x+C)²/4, false for x < −C; y'' = (x²+1)y returns a truncated series though e^{x²/2} solves it. No answer proves nothing.
- `checkodesol` `(True, 0)`: the residual is identically zero as an expression; initial data, branches and missing solutions are unchecked. `(False, r)` may be a simplification failure: evaluate r.
- Maple `dsolve`, `DSolve` (default `IncludeSingularSolutions -> False`), Maxima `ode2`: heuristic. Maple `DEtools[kovacicsols]` and FriCAS `kovacic` implement the decision procedure (FriCAS needs an irreducible operator).
- `solve_ivp`: defaults `RK45`, `rtol=1e-3`, `atol=1e-6`, `max_step=inf`; keeps a local estimate below `atol + rtol*|y|`. Heuristic for the global error; events are missed when two crossings share a step. Upgrade: tolerance refinement, invariants, validated integration.
- `solve_bvp`: `tol=1e-3` on a scaled collocation residual, `max_nodes=1000`; check `status == 0`.
- Hartman–Grobman gives a homeomorphism only. A centre in the linearization, a Painlevé test passed, integer Kovalevskaya exponents, a simulated limit-cycle count: heuristic. Limit-cycle records carry a date: re-check.

## Load on demand

- Load [existence-and-qualitative.md](references/existence-and-qualitative.md) when proving existence, uniqueness, blow-up, a Gronwall/comparison bound, Lyapunov/LaSalle stability, a Sturm–Liouville, oscillation or BVP claim, or a delay-equation fact.
- Load [symbolic-solution.md](references/symbolic-solution.md) when deciding whether a closed form or Liouvillian solution exists, running a CAS solver, using Lie symmetries, Painlevé or D-finite tools, or checking a returned solution.
- Load [numerical-integration.md](references/numerical-integration.md) when choosing an integrator or tolerances, integrating stiff, Hamiltonian, event-driven or DAE systems, or verifying a trajectory.
- Load [limit-cycle-certificates.md](references/limit-cycle-certificates.md) for Hilbert bounds and rational existence and stability certificates at fixed perturbation size.
- Load [special-classes.md](references/special-classes.md) for periodic coefficients, singular points, Fuchsian, Riccati or Abel equations, limit cycles of polynomial fields, or integrability tests.
- Load [worked-checks.md](references/worked-checks.md) for runnable checks that refute common shortcuts.
