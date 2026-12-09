---
name: math-optimization
description: "Use optimization as a research instrument: model a question as an LP, SDP, MIP, CP or nonconvex program, choose the solver, and turn its floating-point answer into a certified bound, an exact optimality certificate or a computer-assisted convergence rate, with the trust level of each output."
license: MIT
metadata:
  author: AeonDave
  topic-source: "https://skilldb.dev/skills/mathematics-skills/optimization"
---

# Optimization

## Triage by problem shape

| Shape | Machinery and call | What the answer certifies, or the barrier | Load |
|---|---|---|---|
| Linear bound or extremal value with rational data | LP: `scipy.optimize.linprog(method="highs")`, then rationalize the dual and check exactly; SoPlex `--solvemode=2`, QSopt_ex `esolver` | A float objective certifies nothing; a rational dual y ≥ 0 with Aᵀy ≥ c proves the bound bᵀy | lp-sdp |
| Spectral / quadratic / moment bound | SDP: CVXPY (default SCS or Clarabel), MOSEK | Numerical only; "optimal" also returned for weakly infeasible and non-attained problems. Certify by rounding or a rigorous eigenvalue bound | lp-sdp |
| Polynomial nonnegativity, SOS bound | Lasserre/SOS SDP, Peyrl–Parrilo rounding | Exact certificate needs a strictly feasible Gram matrix; facial reduction first | lp-sdp, nonconvex |
| Integer optimum, combinatorial extremal number | MIP: HiGHS (`scipy.optimize.milp`), SCIP, Gurobi; SCIP 10 `exact/enable` + VIPR certificate | Default "optimal" means gap ≤ 1e-4 relative under 1e-6/1e-5 integrality tolerance | integer |
| Feasibility of a finite combinatorial object | CP-SAT, SAT | `OPTIMAL` means within the gap limit; INFEASIBLE needs a DRAT/LRAT proof (`math-research`) | integer |
| Structured bound by decomposition | Lagrangian relaxation, column generation | Cannot beat the LP bound when the subproblem has the integrality property | integer |
| Global minimum of a nonconvex program | Spatial B&B: BARON, Couenne, SCIP, Gurobi `NonConvex` | Float tolerances; route a rigorous claim through interval methods (`math-rigorous-numerics`) | nonconvex |
| Orthogonality, fixed rank, sphere constraints | Riemannian methods (Manopt, Pymanopt), constraint dissolving | A feasible stationary point; check ‖XᵀX − I‖ | nonconvex |
| Convergence of a local method | KL property, stationarity theorems | Limit points are critical points, not minimizers | nonconvex |
| Low-rank SDP, matrix factorization, ML landscape | Burer–Monteiro, benign-landscape theorems | Each result needs its rank and genericity hypothesis; tight at rank ≈ √(2m) | nonconvex |
| Expensive black-box objective | Bayesian / derivative-free optimization | A witness and its score, never optimality | nonconvex |
| Worst-case rate of a first-order method | PEP: SDP over Gram matrices, PEPit | A tight numerical rate; a proof needs the dual multipliers made exact | convex |
| Duality, conjugates, splitting | Fenchel–Rockafellar under a CQ, ADMM, Douglas–Rachford | Strong duality is not guaranteed without the CQ; 3-block ADMM can diverge | convex |

Siblings, optional: `math-algebraic-geometry` (SOS, real algebraic geometry), `math-computational-complexity` (hardness of approximation), `math-research` (SAT/CP certificates for finite search), `math-extremal-and-probabilistic-combinatorics` (flag algebras), `math-discrete-geometry` (polytopes), `math-coding-theory` (Delsarte LP bounds), `math-rigorous-numerics` (interval verification).

## Trust flags

- `linprog`/`milp` (HiGHS), Gurobi, CPLEX, default SCIP: floating point, heuristic as a proof. HiGHS defaults: `primal_feasibility_tolerance` 1e-7, `mip_feasibility_tolerance` 1e-6, `mip_rel_gap` 1e-4. Gurobi defaults: `IntFeasTol` 1e-5, `MIPGap` 1e-4. Upgrade: rational dual check (LP), SoPlex `--solvemode=2` (default 1 = auto), QSopt_ex, SCIP 10 `exact/enable = TRUE` with `certificate/filename` and the VIPR checker.
- CVXPY SDP: numerical. In CVXPY 1.9.4 the default SDP solver (SCS) returned `optimal` for a weakly infeasible SDP and `optimal` with value 5.6e-5 for an infimum 0 that is not attained (lab run, 2026-12-09). Upgrade: exact rounding (Peyrl–Parrilo), or a rigorous lower bound from an approximate dual plus an eigenvalue enclosure (Jansson et al. 2007).
- CP-SAT `OPTIMAL` means \|objective − bound\| ≤ `absolute_gap_limit` (default 1e-4) or a set `relative_gap_limit` ([sat_parameters.proto](https://github.com/google/or-tools/blob/stable/ortools/sat/sat_parameters.proto)): a true optimum for integer objectives only. `FEASIBLE` is a witness; `INFEASIBLE` carries no checkable proof by default.
- Global NLP solvers (BARON, Couenne, SCIP, Gurobi `NonConvex=2`): global within gap and feasibility tolerances, in floating point. Local NLP (IPOPT, `scipy.optimize.minimize`): `success` means a small first-order residual, saddles included; multistart is heuristic.
- Lasserre hierarchy: each level is a valid bound (up to SDP numerics); equality is certified only by flat truncation and extracted minimizers.
- PEP and PEPit: the numerical optimum is the worst case up to solver accuracy; a theorem needs the closed form verified by exact dual multipliers.
- Bayesian optimization: regret bounds assume a GP prior or RKHS-norm bound that a fitted kernel does not certify; the output is a witness.

## Load on demand

- Load [lp-sdp-and-certificates.md](references/lp-sdp-and-certificates.md) when an LP or SDP value must become a proved bound: exact LP, rational duals, Slater failure, facial reduction, SOS rounding, solver choice.
- Load [integer-and-combinatorial.md](references/integer-and-combinatorial.md) when modelling with integers, reading a MIP gap, distrusting big-M or tolerances, using Lagrangian relaxation, column generation or CP-SAT, or benchmarking solvers.
- Load [nonconvex-and-global.md](references/nonconvex-and-global.md) when a global optimum, a polynomial minimum, a convergence guarantee for a local method, a benign-landscape claim or a black-box optimizer is at stake.
- Load [convex-analysis-and-first-order.md](references/convex-analysis-and-first-order.md) when using conjugate duality, proving or bounding a first-order method's rate, running a PEP, or choosing step sizes for accelerated, proximal or splitting methods.
