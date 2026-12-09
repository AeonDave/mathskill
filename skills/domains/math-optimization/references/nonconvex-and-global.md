# Nonconvex and global optimization

Separate three claims that solvers blur: a point is stationary (local method), a value is globally optimal within a floating tolerance (spatial branch-and-bound), a value is globally optimal (certificate checked rigorously). Only the last is a theorem.

## Global optimization with guarantees

| Tool | Method | Default answer | Upgrade |
|---|---|---|---|
| BARON (commercial), Couenne (COIN-OR), SCIP (MINLP) | Spatial B&B: convex under-estimators (McCormick envelopes for bilinear terms, αBB, outer approximation), bound tightening, branching on continuous variables | Global within absolute/relative gap and feasibility tolerances, in floating point | Re-verify the incumbent and every pruned box rigorously |
| Gurobi `NonConvex=2` | Non-convex quadratic terms rewritten as bilinear, spatial branching; default `-1` is "almost equivalent to 2" ([Gurobi parameters](https://docs.gurobi.com/projects/optimizer/en/current/reference/parameters.html)) | Same | Same |
| Interval branch-and-bound | Outward-rounded enclosures of f and constraints on boxes | Rigorous enclosure of the global minimum | Owned by `math-rigorous-numerics` |
| Lasserre / SOS hierarchy | SDP relaxations of polynomial programs | Lower bound per level (up to SDP numerics) | Flat truncation, exact rounding |

BARON and Couenne behaviour is doc-level here (not run). Tolerances are the gap: an "optimal" MINLP solution may violate constraints by about 1e-6 and its value may be off by the gap; a box pruned on a float bound is not pruned in a proof. For a computer-assisted theorem: take the solver's incumbent and partition, then re-prove each box's bound in interval arithmetic (`math-rigorous-numerics`).

## Local methods: what convergence theorems give

- **Stationarity, not minimality.** Gradient, quasi-Newton, SQP and interior-point methods (IPOPT, `scipy.optimize.minimize`) return points where a first-order residual is below tolerance. `success=True` says nothing about a minimum:

```python
import numpy as np
from scipy.optimize import minimize
f = lambda z: z[0]**2 - z[1]**2 + z[1]**4          # global minima at (0, +-1/sqrt 2), value -1/4; strict saddle at 0
g = lambda z: np.array([2*z[0], -2*z[1] + 4*z[1]**3])
r = minimize(f, [1.0, 0.0], jac=g, method="BFGS")   # start on the invariant line y = 0
H = np.array([[2.0, 0.0], [0.0, -2.0 + 12*r.x[1]**2]])
assert r.success and abs(r.fun) < 1e-10 and np.linalg.eigvalsh(H)[0] < 0   # "success" at a saddle, f = 0 > -1/4
```

  Check the second-order condition (reduced Hessian on the active constraints) before calling a point a local minimum, and use multistart only as a heuristic search.
- **Random initialization avoids strict saddles**: gradient descent with constant step below 1/L on a C² function converges to a local minimizer, or to −∞ when f is unbounded below, almost surely when every saddle is strict ([Lee, Simchowitz, Jordan, Recht 2016](https://arxiv.org/abs/1602.04915), via the stable manifold theorem). It gives no rate and fails on non-strict (degenerate) saddles; the example above shows the measure-zero failure set is real for structured starts.
- **Kurdyka–Łojasiewicz (KL) framework**: for proper lsc objectives satisfying the KL inequality (every semi-algebraic or subanalytic function does), bounded sequences of proximal alternating minimization have finite length and converge to a single critical point ([Attouch–Bolte–Redont–Soubeyran 2010](https://arxiv.org/abs/0801.1780)); SQP/majorization-minimization analogues in [Bolte–Pauwels 2014](https://arxiv.org/abs/1409.8147). The limit is critical, not minimal; the rate depends on the unknown KL exponent; boundedness of the iterates is a hypothesis to verify (coercivity).
- **Derivative-free**: Nelder–Mead can converge to a nonstationary point even on a strictly convex function in two variables ([McKinnon 1998](https://doi.org/10.1137/S1052623496303482), SIAM J. Optim. 9, 148–158). Use methods with convergence theory (pattern search/MADS, model-based trust region) when a stationarity claim is needed.

## Polynomial optimization: Lasserre hierarchy

min f(x) over K = {g_i(x) ≥ 0}: level d solves an SDP on moment matrices of order d (size C(n+d, d)), giving lower bounds f_d ↑ f*.

- **Asymptotic convergence** needs the quadratic module to be archimedean (add a ball constraint R − ‖x‖² ≥ 0 when a bound R is known; it costs nothing and buys the hypothesis).
- **Finite convergence**: holds when LICQ, strict complementarity and second-order sufficiency hold at every global minimizer, under archimedeanity; these conditions hold on a Zariski open set of input data, so finite convergence is generic ([Nie 2014](https://arxiv.org/abs/1206.0319), Math. Prog.). Generic does not cover your structured instance: symmetric or degenerate problems often violate them.
- **Certificate of exactness**: flat truncation (rank of the moment matrix stabilizes between consecutive degrees) certifies f_d = f* and enables extraction of the minimizers, and under general assumptions with finitely many minimizers finite convergence holds iff flat truncation holds ([Nie 2013](https://arxiv.org/abs/1106.2384)). A numerical rank decision is a tolerance call: confirm by evaluating f at the extracted points (upper bound) against the rounded certified lower bound (`lp-sdp-and-certificates.md`).
- **Scale**: n = 20, d = 4 already gives a moment matrix of order C(24,4) = 10626; exploit correlative or term sparsity and symmetry before raising d. Nonnegativity versus SOS (Motzkin-type gaps), Positivstellensätze and real algebraic geometry: `math-algebraic-geometry`.

## Nonconvex landscapes in ML-style problems

Each benign-landscape theorem is a statement about one objective under explicit hypotheses; transport none of them by analogy.

| Result | Hypotheses | Conclusion |
|---|---|---|
| [Ge–Lee–Ma 2016](https://arxiv.org/abs/1605.07272) | PSD matrix completion, low rank, incoherence, enough random samples, with their regularizer | No spurious local minima; noisy version too |
| [Boumal–Voroninski–Bandeira 2016](https://arxiv.org/abs/1606.04970) | SDPs whose constraint set in the factor is a smooth compact manifold (Max-Cut, synchronization, phase retrieval classes); rank p with p(p+1)/2 > m | For almost every cost matrix, second-order critical points of Burer–Monteiro are global optima |
| [Waldspurger–Waters 2018](https://arxiv.org/abs/1812.03046) | Same setting, smaller p | Tightness: below order √(2m), second-order critical points are not generically optimal, even with a rank-1 solution |

Discriminating checks: "almost every cost" excludes structured costs you may care about; a second-order critical point found numerically is approximate, and the global-optimality certificate for Burer–Monteiro is the dual SDP certificate (S = C − 𝒜*(y) ⪰ 0 at the candidate), which can be checked as in `lp-sdp-and-certificates.md`.

## Bayesian optimization claims

GP-UCB regret bounds ([Srinivas et al. 2010](https://arxiv.org/abs/0912.3995)) hold when f is a sample from the assumed GP or has bounded RKHS norm for the chosen kernel, and scale with the maximal information gain γ_T of that kernel. A practitioner's kernel and hyperparameters fitted from data do not certify either hypothesis, so a BO run yields a best observed point and its value: a witness for a lower bound on a maximum, never a certificate of global optimality. Report evaluations, seeds and the incumbent; for a claimed optimum, switch to a method with a bound (Lipschitz constant with proof, interval B&B, relaxation).

## Orthogonality and other manifold constraints

For XᵀX = I (Stiefel), fixed-rank matrices, spheres, oblique or Grassmann manifolds, optimize on the manifold: project the Euclidean gradient onto the tangent space, step, and retract (QR or polar). Theory and rates: [Absil–Mahony–Sepulchre 2008](https://press.princeton.edu/absil), [Boumal 2023](https://doi.org/10.1017/9781009166164); software: Manopt, [Pymanopt](http://www.jmlr.org/papers/v17/16-177.html). Constraint dissolving ([Xiao–Liu–Toh, Math. Oper. Res. 2023](https://doi.org/10.1287/moor.2023.1360)) replaces the manifold by an unconstrained penalty with the same stationary points near the manifold, so an unconstrained solver applies; its equivalence holds only for a penalty parameter above the paper's threshold. What any of these returns is a stationary point that is feasible to rounding: check ‖XᵀX − I‖ and the Riemannian gradient norm, and claim a global optimum only where one is known, as in the trace example below (Ky Fan: the maximum of tr XᵀAX over n×p Stiefel matrices is the sum of the p largest eigenvalues).

```python
import numpy as np
rng = np.random.default_rng(1)
n, p = 8, 3
M = rng.normal(size=(n, n)); A = M + M.T
X, _ = np.linalg.qr(rng.normal(size=(n, p)))
for _ in range(3000):
    G = 2 * A @ X                                  # Euclidean gradient of tr(X^T A X)
    R = G - X @ (X.T @ G + G.T @ X) / 2            # Riemannian gradient (tangent projection)
    X, _ = np.linalg.qr(X + 0.01 * R)              # step, then QR retraction
assert np.linalg.norm(X.T @ X - np.eye(p)) < 1e-12 and np.linalg.norm(R) < 1e-8
assert abs(np.trace(X.T @ A @ X) - np.sort(np.linalg.eigvalsh(A))[-p:].sum()) < 1e-9
```
