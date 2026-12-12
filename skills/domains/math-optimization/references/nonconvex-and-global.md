# Nonconvex and global optimization

A small step, a small first-order residual, a local minimum and a global bound need different evidence. Record which test fired. For a global claim, recover a rigorous lower bound and compare it to a verified feasible value.

## Global optimization with guarantees

| Tool | Method | Default answer | Upgrade |
|---|---|---|---|
| BARON (commercial), Couenne (COIN-OR), SCIP (MINLP) | Spatial B&B: convex under-estimators (McCormick envelopes for bilinear terms, αBB, outer approximation), bound tightening, branching on continuous variables | Global within absolute/relative gap and feasibility tolerances, in floating point | Re-verify the incumbent and every pruned box rigorously |
| Gurobi `NonConvex=2` | Non-convex quadratic terms rewritten as bilinear, spatial branching; default `-1` is "almost equivalent to 2" ([Gurobi parameters](https://docs.gurobi.com/projects/optimizer/en/current/reference/parameters.html)) | Same | Same |
| Interval branch-and-bound | Outward-rounded enclosures of f and constraints on boxes | Rigorous enclosure of the global minimum | Owned by `math-rigorous-numerics` |
| Lasserre / SOS hierarchy | SDP relaxations of polynomial programs | Lower bound per level (up to SDP numerics) | Flat truncation, exact rounding |

BARON and Couenne behaviour is doc-level here (not run). Tolerances are the gap: an "optimal" MINLP solution may violate constraints by about 1e-6 and its value may be off by the gap; a box pruned on a float bound is not pruned in a proof. For a computer-assisted theorem: take the solver's incumbent and partition, then re-prove each box's bound in interval arithmetic (`math-rigorous-numerics`).

## Local methods: what convergence theorems give

- **Inspect the stopping test.** [SciPy L-BFGS-B, `ftol` and `gtol`](https://docs.scipy.org/doc/scipy/reference/optimize.minimize-lbfgsb.html) can stop on relative objective decrease even with a large projected gradient. A constant offset changes the denominator of that test. Even a zero gradient can be a saddle.

```python
import numpy as np
from scipy.optimize import minimize

def shifted(c):
    return minimize(lambda z: c + (z[0]-2)**2, [0.], jac=lambda z: np.array([2*(z[0]-2)]),
                    method="L-BFGS-B", options={"ftol": 1e-9, "gtol": 1e-6})
a, b = shifted(0.), shifted(1e10)
assert a.success and b.success and abs(a.jac[0]) < 1e-6
assert abs(b.jac[0]) > 1 and abs(b.x[0]-1) < 1e-8  # derivative -2, one unit from the minimizer

f = lambda z: z[0]**2 - z[1]**2 + z[1]**4          # global minima at (0, +-1/sqrt 2), value -1/4; strict saddle at 0
g = lambda z: np.array([2*z[0], -2*z[1] + 4*z[1]**3])
r = minimize(f, [1.0, 0.0], jac=g, method="BFGS")   # start on the invariant line y = 0
H = np.array([[2.0, 0.0], [0.0, -2.0 + 12*r.x[1]**2]])
assert r.success and abs(r.fun) < 1e-10 and np.linalg.eigvalsh(H)[0] < 0   # "success" at a saddle, f = 0 > -1/4
```

- **Avoiding strict saddles does not supply a limit.** For C² f on ℝⁿ with L-Lipschitz gradient, constant step 0 < α < 1/L and absolutely continuous initialization, gradient descent converges to a critical point with a negative Hessian eigenvalue with probability zero, even for non-isolated critical points ([Panageas–Piliouras, Thm 2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol067-itcs2017/LIPIcs.ITCS.2017.2/LIPIcs.ITCS.2017.2.pdf#page=5)). For f(x,y) = y² − x²/(1+x²), the origin is a strict saddle and the only critical point. The Hessian is diagonal with entries (6x²−2)/(1+x²)³ and 2, so L=2 works. For 0<α<1/2, y contracts and x is multiplied by 1+2α/(1+x²)². Starting with x≠0, its magnitude increases without a finite limit (a finite limit would have to be zero). Values tend to −1, an unattained infimum.
- **Kurdyka–Łojasiewicz (KL) and alternating updates.** For F=f(x)+Q(x,y)+g(y) on ℝⁿ × ℝᵐ, check proper lsc f,g, C¹ coupling Q with gradient Lipschitz on bounded sets, F bounded below and KL, and a proper initial slice F(·,y₀). [Attouch et al., (H), (H1), (5)–(6), Thm 9](https://arxiv.org/pdf/0801.1780#page=6) require successive **exact** block minimizations with proximal penalties ‖Δ‖²/(2λ) and both parameters bounded above and away from zero. A bounded orbit then has finite length and converges to a critical point. An inexact block solver needs a separate error argument.
- **Derivative-free**: Nelder–Mead can converge to a nonstationary point even on a strictly convex function in two variables ([McKinnon 1998](https://doi.org/10.1137/S1052623496303482), SIAM J. Optim. 9, 148–158). Use methods with convergence theory (pattern search/MADS, model-based trust region) when a stationarity claim is needed.

## Polynomial optimization: Lasserre hierarchy

For min f(x) over K = {g_i(x) ≥ 0}, level d uses a moment matrix of size C(n+d, d). The exact relaxation bounds are nondecreasing. To identify their limit with the true infimum, check a convergence hypothesis.

- **Asymptotic convergence**. To use the Archimedean quadratic module guarantee, add a redundant ball constraint R − ‖x‖² ≥ 0 when an independent bound R is known. Budget for its localizing matrix.
- **Finite convergence**: holds when LICQ, strict complementarity and second-order sufficiency hold at every global minimizer, under archimedeanity; these conditions hold on a Zariski open set of input data, so finite convergence is generic ([Nie 2014](https://arxiv.org/abs/1206.0319), Math. Prog.). Generic does not cover your structured instance: symmetric or degenerate problems often violate them.
- **Certificate of exactness**. An exact feasible point and a matching SOS lower bound suffice. For extraction from an **optimal** order-k moment solution y, write d_f = ⌈deg(f)/2⌉ and d_g = max(1, maxᵢ ⌈deg(gᵢ)/2⌉) for inequalities gᵢ ≥ 0. Check rank M_t(y) = rank M_(t−d_g)(y) for some max(d_f,d_g) ≤ t ≤ k ([Nie, §1.2, (1.7)](https://arxiv.org/pdf/1106.2384#page=3)). This certifies the moment optimum and gives minimizers. Identifying the dual SOS value also requires zero gap. Numerical rank is a lead. Check the extracted points against the original constraints and a certified lower bound.
- **Scale**: n = 20, d = 4 already gives a moment matrix of order C(24,4) = 10626; exploit correlative or term sparsity and symmetry before raising d. Nonnegativity versus SOS (Motzkin-type gaps), Positivstellensätze and real algebraic geometry: `math-algebraic-geometry`.

### Consecutive ranks can agree at a strictly wrong bound

Minimize f = g+h subject to g=(1−x)³ ≥ 0 and h=x(2−x) ≥ 0. On [0,1] either g ≥ 1/8 (x ≤ 1/2) or h ≥ 3/4. The order-2 relaxation nevertheless attains 0. The functional L(p)=(p(0)+p(2))/2 is feasible for that relaxation. The cubic is tested only against constants, so the inadmissible atom at 2 survives. The matching lower bound 0 follows from f = g+h.

```python
from sympy import Matrix, Rational, symbols, expand
x = symbols("x")
g, h = (1-x)**3, x*(2-x)
def L(p):
    return (p.subs(x,0) + p.subs(x,2))/2
def moment(t, p=x**0):
    return Matrix(t+1,t+1,lambda i,j: L(p*x**(i+j)))
assert moment(2).is_positive_semidefinite
assert moment(0,g).is_zero_matrix and moment(1,h).is_zero_matrix
assert L(expand(g+h)) == 0
# Stronger than the elementary lower bound: exact minimum on [0,1] at x = 1/3.
assert expand(g+h - Rational(23,27) - (x-Rational(1,3))**2*(Rational(4,3)-x)) == 0
assert [moment(t).rank() for t in (0,1,2)] == [1,2,2]
```

Here d_g = 2. Compare M₂ against M₀. The tempting comparison against M₁ accepts the false optimum.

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
