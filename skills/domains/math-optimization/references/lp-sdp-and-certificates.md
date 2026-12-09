# LP and SDP: from a floating answer to a proved bound

A solver's objective value is a number with a tolerance. A bound in a paper is a certificate: a primal point that is exactly feasible, a dual point that is exactly feasible, or both with equal objectives. Produce that object and check it in rational arithmetic.

## LP certificates

| Claim | Certificate | Exact check |
|---|---|---|
| max cᵀx s.t. Ax ≤ b, x ≥ 0 is at most U | y ≥ 0 with Aᵀy ≥ c and bᵀy ≤ U | Rational matrix-vector products |
| value at least L | x ≥ 0 with Ax ≤ b and cᵀx ≥ L | Same |
| optimal value is V | both, with cᵀx = bᵀy = V | Same |
| infeasible | Farkas ray y ≥ 0, Aᵀy ≥ 0, bᵀy < 0 | Same |
| unbounded | feasible x plus a ray d ≥ 0, Ad ≤ 0, cᵀd > 0 | Same |

Two routes from a float solution to rationals:

1. **Rationalize the dual** (`Fraction(v).limit_denominator(D)`) and check dual feasibility exactly. Weak duality needs nothing else, so a slightly suboptimal rational dual still proves a valid bound; when rounding breaks feasibility, shrink toward a known feasible dual or perturb the bound.
2. **Rebuild from the basis**: take the active rows and the support of x from the float solve, solve the square system exactly, then check primal and dual feasibility. This is the approach of exact LP solvers that verify a floating basis ([Koch 2004](https://doi.org/10.1016/S0167-6377(03)00094-4), final NETLIB results).

```python
from fractions import Fraction as F
import sympy as sp
from scipy.optimize import linprog
A = [[3, 7, 2], [5, 2, 9], [4, 6, 1], [1, 1, 1]]; b = [11, 13, 10, 4]; c = [5, 6, 4]   # max c.x, Ax <= b, x >= 0
r = linprog([-v for v in c], A_ub=A, b_ub=b, bounds=[(0, None)] * 3, method="highs")
y_float = -r.ineqlin.marginals                       # HiGHS marginals of the min problem; negate for the max dual
y = [F(v).limit_denominator(10**6) for v in y_float]
assert all(v >= 0 for v in y) and all(sum(A[i][j] * y[i] for i in range(4)) >= c[j] for j in range(3))
upper = sum(bi * yi for bi, yi in zip(b, y))         # proved upper bound by weak duality
act = [i for i in range(4) if y_float[i] > 1e-9]; supp = [j for j in range(3) if r.x[j] > 1e-9]
xs = sp.Matrix([[A[i][j] for j in supp] for i in act]).solve(sp.Matrix([b[i] for i in act]))
x = [F(0)] * 3
for k, j in enumerate(supp): x[j] = F(str(xs[k]))
assert all(v >= 0 for v in x) and all(sum(A[i][j] * x[j] for j in range(3)) <= b[i] for i in range(4))
lower = sum(cj * xj for cj, xj in zip(c, x))
assert lower == upper == F(197, 15)                  # exact optimum 197/15; float said 13.1333...
```

The square-system route assumes a nondegenerate basis with |act| = |supp|; under degeneracy pick a basis (e.g. from HiGHS `highspy` basis status) instead of thresholds. Scale: the same check is linear algebra over ℚ and handles thousands of rows; denominators grow with the basis determinant.

### Exact LP solvers (doc-verified, not run here)

- **SoPlex**: `soplex --solvemode=2 --readmode=1 -X -Y file.lp` solves in exact rational arithmetic by iterative refinement and prints the rational primal (`-X`) and dual (`-Y`). The default `--solvemode=1` is "auto", `0` is floating point; `-c` performs a final check in the original problem ([soplexmain.cpp usage text](https://github.com/scipopt/soplex/blob/master/src/soplexmain.cpp)).
- **QSopt_ex**: executable `esolver file.mps`; GMP-based exact simplex, GPL 3 fork at [jonls/qsopt-ex](https://github.com/jonls/qsopt-ex) of the original by Applegate, Cook, Dash and Espinoza.
- Exact LP is the inner engine of SCIP's exact MIP mode (`integer-and-combinatorial.md`).

## QP: OSQP statuses and infeasibility certificates

OSQP solves min ½xᵀPx + qᵀx s.t. l ≤ Ax ≤ u by ADMM; complementarity holds by construction, so read the residuals and the status ([OSQP status values](https://osqp.org/docs/interfaces/status_values.html), [solver page](https://osqp.org/docs/solver/index.html)):

- The `... inaccurate` statuses mean the optimality or infeasibility test passed only at tolerances ten times larger than those set. Report them as unconverged.
- Non-convexity is detected only when an eigenvalue of P is clearly negative (P + σI not PSD). A missing `non convex` status does not prove P ⪰ 0; check it.
- Check the feasibility of a returned x before comparing objectives: a point that violates a constraint slightly can have a lower objective than the true optimum, which looks like an improvement.
- An infeasibility status comes with a vector you can check. Primal: v with Aᵀv = 0 and uᵀv₊ + lᵀv₋ < 0, where v₊ may only touch finite u and v₋ only finite l. Dual (unbounded objective): s with Ps = 0, qᵀs < 0 and As in the recession cone of [l, u] (zero on two-sided rows, ≥ 0 if uᵢ = ∞, ≤ 0 if lᵢ = −∞). Normalize by ‖·‖∞ before judging a tolerance, then round to rationals and check exactly, as for an LP Farkas ray.

```python
import numpy as np, scipy.sparse as sp, osqp
from fractions import Fraction as F
P = sp.csc_matrix(np.eye(2)); q = np.zeros(2)
A = sp.csc_matrix([[1., 1.], [1., 1.]]); l = np.array([2., -np.inf]); u = np.array([np.inf, 1.])  # x1+x2 >= 2 and <= 1
solver = osqp.OSQP(); solver.setup(P, q, A, l, u, verbose=False); res = solver.solve()
assert res.info.status == "primal infeasible"
v = res.prim_inf_cert / np.abs(res.prim_inf_cert).max()
assert np.abs(A.T @ v).max() < 1e-4 and v[0] < 0 < v[1]       # v- on the finite l, v+ on the finite u
vr = [F(round(t)) for t in v]                                  # rational candidate (-1, 1)
assert vr[0] + vr[1] == 0 and 1 * vr[1] + 2 * vr[0] < 0        # exact: A^T v = 0, u.v+ + l.v- = -1
```

## SDP: what the numbers do not tell you

Interior-point and first-order SDP solvers assume strict feasibility on both sides. Without it ([Drusvyatskiy–Wolkowicz 2017](https://arxiv.org/abs/1706.03705), survey): the duality gap can be positive, the optimum can be unattained, and the problem can be weakly infeasible (infeasible at distance 0 from feasible data). Solvers then report success anyway.

```python
import cvxpy as cp
X = cp.Variable((2, 2), symmetric=True)
p = cp.Problem(cp.Minimize(X[0, 0]), [X >> 0, X[0, 1] == 1]); p.solve(solver="SCS")   # inf = 0, not attained
assert p.status == "optimal" and p.value < 1e-2 and X.value[1, 1] > 1e3   # "optimal" on an unattained infimum
Y = cp.Variable((2, 2), symmetric=True)
q = cp.Problem(cp.Minimize(0), [Y >> 0, Y[0, 0] == 0, Y[0, 1] == 1])       # infeasible: det Y = -1 < 0
q.solve(solver="SCS")
if q.status.startswith("optimal"):    # the lab's SCS said "optimal"; read the point, not the status
    y00, y01, y11 = Y.value[0, 0], Y.value[0, 1], Y.value[1, 1]
    assert y00 * y11 - y01 ** 2 < -0.5 or abs(y00) > 1e-3 or abs(y01 - 1) > 1e-3   # not feasible
```

Real output (WSL lab, CVXPY 1.9.4, 2026-12-09): `optimal 5.5988324193308985e-05 SCS [[0.0, 1.0], [1.0, 31953.88]]` and `optimal SCS` for the infeasible one; `q.solve(solver="CLARABEL")` raised `SolverError`. Installed CVXPY solvers in the lab: CLARABEL, SCS, GLPK, GLPK_MI, CVXOPT, SCIPY, HIGHS, GLOP, PDLP, OSQP. Read `p.solver_stats.solver_name`; the default differs across versions and installed backends.

Diagnose before trusting:

- A huge entry in X (31953 above) or a dual blowing up signals a missing Slater point.
- **Facial reduction**: find an exposing vector, a nonzero W ⪰ 0 in the range of the adjoint with ⟨W, X⟩ = 0 forced on the feasible set (here the constraint X₀₀ = 0 forces the first row of X to vanish), restrict X = V R Vᵀ to the face, repeat. The reduced problem has a Slater point and the gap closes. Sources of failure: symmetry, redundant equality constraints, SOS programs whose polynomial has zeros (every Gram matrix is singular).
- Cross-check two solvers of different type (interior point Clarabel/MOSEK vs first-order SCS) at tightened tolerances; agreement is still not a proof.

### Certified SDP bounds

**Rigorous bound from an approximate dual** (the idea behind VSDP; [Jansson, Chaykin, Keil 2007](https://doi.org/10.1137/050622870), SIAM J. Numer. Anal. 46): for min ⟨C,X⟩ s.t. 𝒜(X) = b, X ⪰ 0, any y gives ⟨C,X⟩ = bᵀy + ⟨C − 𝒜*y, X⟩ ≥ bᵀy + λ_min(C − 𝒜*y)·tr(X) when λ_min < 0, so an upper bound on tr(X) and a rigorous lower bound on λ_min turn a float y into a proved bound. With rational y, prove Z ⪰ 0 exactly (LDLᵀ or `is_positive_definite` over ℚ) and the bound is bᵀy itself:

```python
from fractions import Fraction as F
import numpy as np, sympy as sp
C = sp.Matrix([[2, 1, 0], [1, 3, 1], [0, 1, 4]])     # min <C,X> s.t. tr X = 1, X PSD; dual: max y s.t. C - yI PSD
y_float = np.linalg.eigvalsh(np.array(C, dtype=float))[0]   # stands in for the solver's dual value
fr = F(y_float - 1e-9).limit_denominator(10**12)     # back off slightly so the rounded dual is strictly feasible
y = sp.Rational(fr.numerator, fr.denominator)
assert (C - y * sp.eye(3)).is_positive_definite      # exact: y is dual feasible, so SDP value >= y is proved
assert y <= min(sp.re(sp.N(e, 30)) for e in C.eigenvals())
```

**Exact SOS certificate** ([Peyrl–Parrilo 2008](https://doi.org/10.1016/j.tcs.2008.09.025), Theor. Comput. Sci. 409, 269–281): solve the Gram SDP p = mᵀQm numerically, round Q to rationals, project orthogonally onto the affine space {Q : mᵀQm = p} in exact arithmetic, and check Q ⪰ 0 exactly. It succeeds when the numerical Q lies in the interior of the PSD cone with margin larger than the rounding error, so it fails exactly in the Slater-failure cases above: apply facial reduction (drop monomials forced to vanish, e.g. by Newton polytope) first. Algebraic coefficients and the SOS/Positivstellensatz side belong to `math-algebraic-geometry`.

## Lab solvers (smoke-tested 2026-12-09, WSL lab)

| Call | Output observed |
|---|---|
| CVXPY 1.9.4, LP default | `lp optimal 35.99999999857805 CLARABEL` |
| CVXPY SDP `min tr X, X ⪰ 0, X₀₁ = 1` | `sdp optimal 1.9999440727909494 SCS` (true value 2) |
| SciPy 1.18.1 `linprog(method="highs")` (Windows) | runs the example above |
| OR-Tools 9.15 `pywraplp.Solver.CreateSolver(name)` | non-None for SCIP, CBC, GLOP, PDLP, CP_SAT, HIGHS; None for GUROBI |

SCS's default accuracy gave 2 − 5.6e-5: never report SCS digits beyond its tolerance. MOSEK, SDPA-GMP (multiprecision SDP) and VSDP were not available: doc-level only.
