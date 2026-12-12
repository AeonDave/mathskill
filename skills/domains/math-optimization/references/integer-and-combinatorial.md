# Integer and combinatorial optimization

A MIP solver's "optimal" is a statement about floating-point tolerances and a gap limit. To claim an extremal number from it, either run an exact mode with a checkable certificate or re-derive the bound independently.

## What the solver status means

| Solver, default | "Optimal" means | Upgrade |
|---|---|---|
| HiGHS (`scipy.optimize.milp`, `highspy`) | \|ub − lb\|/\|ub\| ≤ `mip_rel_gap` = 1e-4, integrality within `mip_feasibility_tolerance` = 1e-6, rows within `primal_feasibility_tolerance` = 1e-7 ([HiGHS options](https://ergo-code.github.io/HiGHS/dev/options/definitions/)) | `options={"mip_rel_gap": 0}` in `milp`; then verify exactly |
| Gurobi | gap < `MIPGap` = 1e-4 times \|incumbent\|; `IntFeasTol` = 1e-5 ([Gurobi parameters](https://docs.gurobi.com/projects/optimizer/en/current/reference/parameters.html)) | `MIPGap=0`, `IntegralityFocus=1`, then verify |
| SCIP 10, floating mode | gap limit 0 by default but floating tolerances | `exact/enable = TRUE` (build with exact support), `certificate/filename = out.vipr`, check with VIPR |
| CP-SAT | `OPTIMAL` when \|O − B\| ≤ `absolute_gap_limit` = 1e-4 (default) or a set `relative_gap_limit` ([sat_parameters.proto](https://github.com/google/or-tools/blob/stable/ortools/sat/sat_parameters.proto)) | For an integer objective a *certified* absolute gap < 1 suffices. Beware double rounding below |

For a minimization with exact incumbent z and certified lower bound b, check ⌈b⌉ = z when every objective is integral. A solver's relative gap may use a different denominator or objective scaling. Recover b before applying this test.

**Big-M and integrality tolerance.** With y ≤ M·b and b binary, a tolerance ε accepts b = ε as 0 and lets y reach εM ("trickle flow": the Gurobi parameter docs give the example with IntFeasTol 1e-5). With M = 10⁷ and ε = 1e-5 that is y = 100 with the indicator "off". Fixes, in order: derive the smallest valid M from bounds on y; use indicator/SOS1 constraints; set `IntegralityFocus=1` (Gurobi); after solving, round integer variables, fix them, re-solve the LP exactly and check. HiGHS presolve tightened M itself on a toy instance (SciPy 1.18.1; M up to 10⁹ gave the correct 0 with presolve on and off), so a toy that behaves proves nothing about a large model.

## Exact MIP and certificates (doc-verified, not run here)

- **SCIP 10.0** (Nov 2025, [arXiv:2511.18580](https://arxiv.org/abs/2511.18580)) adds a solving mode for rational MIPs. Parameters (from `src/scip/set.c`, compiled only with `SCIP_HAS_EXACTSOLVE`): `exact/enable` ("solved exactly, without numerical tolerances"), `exact/safedbmethod` (safe dual bounds: `n` Neumaier–Shcherbina, `p` project-and-shift, `e` exact LP, `a` automatic), `certificate/filename`.
- **VIPR** ([Cheung–Gleixner–Steffy, IPCO 2017](https://arxiv.org/abs/1611.08832)): an elementary file format for LP-based branch-and-cut certificates, checked in exact rational arithmetic by `viprchk`; development continues at [scipopt/vipr](https://github.com/scipopt/vipr). This is the object to publish with a MIP-derived theorem.
- Without exact mode: fix the claimed optimal integer assignment, verify feasibility in ℚ; for the bound, extract a dual (LP relaxation plus cuts) or prove it by an independent argument. A floating B&B tree is not a proof: a pruned node's bound is a float.

## Formulation strength

The LP relaxation bound drives everything. Compare formulations by their relaxation value, not by size:

- Disaggregated x_ij ≤ y_j beats aggregated Σ_i x_ij ≤ n·y_j (facility location): same integer points, much tighter LP.
- Big-M disjunctions give weak relaxations; the convex-hull (Balas) extended formulation is tight per disjunction at the cost of copies of variables.
- Symmetric models (interchangeable colours, bins, machines) explode the tree: add symmetry breaking (lexicographic or orbitopal constraints) or let SCIP/Gurobi symmetry handling act, and never break symmetry in a way that removes the optimum (state the group).
- An integrality gap lower bound (e.g. a family of instances with LP/IP ratio r) means this relaxation cannot certify better than r; hardness of approximation is in `math-computational-complexity`.

## Lagrangian relaxation and column generation

**Geoffrion's bound** ([Geoffrion 1974](https://doi.org/10.1007/BFb0120690), Math. Prog. Study 2, 82–114): the Lagrangian dual equals the LP bound over {relaxed constraints} ∩ conv(kept integer set). If the kept subproblem has the integrality property (its LP relaxation is integral: boxes, network flows, bipartite matching), Lagrangian relaxation gives exactly the LP bound and buys only speed. It is stronger only when the subproblem is a genuinely integer problem (knapsack, shortest path with resource constraints).

```python
from fractions import Fraction as F
from itertools import product
v = [10, 13, 7, 8, 4]; w = [4, 6, 3, 5, 2]; W = 11        # 0/1 knapsack: max v.x, w.x <= W
ip = max(sum(a * b for a, b in zip(v, x)) for x in product([0, 1], repeat=5) if sum(a * b for a, b in zip(w, x)) <= W)
cap, lp = F(W), F(0)
for vi, wi in sorted(zip(v, w), key=lambda t: F(t[0], t[1]), reverse=True):   # Dantzig bound
    take = min(F(1), cap / wi); lp += take * vi; cap -= take * wi
L = lambda lam: lam * W + sum(max(F(0), vi - lam * wi) for vi, wi in zip(v, w))   # relax w.x <= W, subproblem is a box
lag = min(L(lam) for lam in [F(0)] + [F(vi, wi) for vi, wi in zip(v, w)])       # convex piecewise linear: min at a breakpoint
assert ip == 24 and lag == lp == F(77, 3)             # Lagrangian dual = LP bound > integer optimum
```

**Column generation / Dantzig–Wolfe**: the master LP over extreme points of the subproblem has the Lagrangian bound. A valid lower bound exists at every iteration: (restricted master value) + K·(most negative reduced cost) for a minimization when the solution uses at most K columns (Σλ ≤ K holds); stopping without it gives no bound. Integer solutions need branch-and-price (branching compatible with the pricing problem, e.g. Ryan–Foster for set partitioning); rounding the master LP is a heuristic. Generic frameworks: GCG (in the SCIP suite), SCIP pricers.

## Constraint programming and CP-SAT

Status semantics (`CpSolverStatus` in [cp_model.proto](https://github.com/google/or-tools/blob/stable/ortools/sat/cp_model.proto)): `UNKNOWN` (limit hit), `MODEL_INVALID`, `FEASIBLE` (stopped before proving optimality or before enumerating all solutions), `INFEASIBLE` (proved, but not by a checkable proof by default), `OPTIMAL` (also for a feasibility model with a solution, or within the gap limit). LRAT proof output and checking (`output_lrat_proof`, `check_lrat_proof`) work only for pure SAT models with `cp_model_presolve = false`, `linearization_level <= 1`, `symmetry_level <= 1` (as of Dec 2025, per the proto comments; re-check). For a nonexistence theorem, encode to CNF and produce a DRAT/LRAT proof: route to `math-research` (finite search, computational tools).

The [CP-SAT response schema, fields 2–4](https://github.com/google/or-tools/blob/stable/ortools/sat/cp_model.proto#L730-L749) stores the assignment as int64 and both objective fields as doubles. Above 2⁵³ even a displayed zero gap can give the wrong integer. Recompute k from the assignment and original coefficients, then exclude objective ≥ k+1 for a maximum.

```python
from ortools.sat.python import cp_model
m = cp_model.CpModel()
upper = 2**53 + 1
x = m.new_int_var(0, upper, "x")
m.maximize(x)
s = cp_model.CpSolver()
assert s.solve(m) == cp_model.OPTIMAL
assert s.value(x) == upper  # the domain supplies the matching exact upper bound
assert s.objective_value == s.best_objective_bound == upper-1
```

Smoke test (WSL lab, OR-Tools 9.15.6755, 2026-12-09): `2a + 2b == 7`, a, b ∈ [0,10] gave `cpsat INFEASIBLE` in well under a second (parity reasoning in presolve).

## Solver landscape and benchmarking

| Solver | Licence | Notes |
|---|---|---|
| HiGHS | MIT | LP (simplex, IPM, PDLP), MIP; behind `scipy.optimize.linprog`/`milp` |
| SCIP 10 | Apache 2.0 | MIP, MINLP, CIP framework; exact rational MIP mode; PaPILO, UG, GCG in the suite |
| Gurobi, CPLEX, Xpress, COPT | commercial, academic licences | compare on current Mittelmann tables, not on reputation |
| OR-Tools | Apache 2.0 | CP-SAT; `pywraplp` wrappers (lab: SCIP, CBC, GLOP, PDLP, CP_SAT, HIGHS available, GUROBI absent) |

- **MIPLIB 2017** ([miplib.zib.de](https://miplib.zib.de/)): Benchmark Set of 240 instances solvable by current codes; a larger Collection Set; download includes a solution checker. Instance status (open/solved) changes: check the site before calling an instance open.
- **Mittelmann benchmarks** ([plato.asu.edu/bench.html](https://plato.asu.edu/bench.html)): MILP benchmark on MIPLIB 2017 dated 11-20-2026 when checked; a vendor missing from a table may have withdrawn, which says nothing about speed.
- Practice: MIP run time varies strongly with the random seed and row/column permutation (HiGHS `random_seed`, Gurobi `Seed`): report several seeds, shifted geometric means, time limits, hardware, versions and the number of instances solved, and verify each claimed optimum with an independent checker.
