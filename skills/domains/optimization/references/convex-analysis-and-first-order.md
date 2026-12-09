# Convex analysis and first-order methods

Use this file to state a duality result with the right qualification condition, to know which rate is optimal for which oracle class, and to prove a rate by computer (performance estimation).

## Duality: the hypothesis that does the work

- **Fenchel–Moreau**: f** = f exactly for proper, lsc, convex f; otherwise f** is the closed convex hull. A dual bound computed from f* is for that hull.
- **Fenchel–Rockafellar**: inf_x f(x) + g(Ax) ≥ sup_y −f*(−Aᵀy) − g*(y) always (weak duality). Equality with dual attainment needs a constraint qualification, e.g. A(ri dom f) ∩ ri dom g ≠ ∅ in finite dimension (Rockafellar, *Convex Analysis*, 1970, §31); in Banach spaces use an Attouch–Brézis-type condition (0 in the core or strong relative interior of dom g − A dom f).
- **Lagrange/KKT**: Slater (a strictly feasible point for the nonlinear convex inequalities) gives zero gap and existence of multipliers. Without it the gap can be zero yet no multiplier exists, so a KKT-based argument fails although the value is right:

```python
import sympy as sp
x, lam = sp.symbols('x lam', real=True)
L = x + lam*x**2                                   # min x s.t. x**2 <= 0: feasible set {0}, value 0, no Slater point
dual = sp.simplify(L.subs(x, sp.solve(sp.diff(L, x), x)[0]))
assert dual == -1/(4*lam) and sp.limit(dual, lam, sp.oo) == 0   # dual sup = 0 = primal value, not attained
assert sp.diff(L, x).subs(x, 0) == 1               # stationarity 1 + 2 lam x = 0 fails at x = 0 for every lam
```

  The SDP versions (positive gap, weak infeasibility) and facial reduction are in `lp-sdp-and-certificates.md`.
- **Subdifferential sum rule** ∂(f+g) = ∂f + ∂g needs a CQ too (one function continuous at a point of the other's domain); the inclusion ⊇ always holds. Optimality 0 ∈ ∂f(x) + Aᵀ∂g(Ax) for a composite problem inherits the same CQ.

## Oracle complexity: what is optimal

| Class (first-order, iterates in span of past gradients) | Lower bound | Matching method |
|---|---|---|
| L-smooth convex, ‖x₀ − x*‖ ≤ R | Exactly L R²/(2θ_N²) (θ_N from the OGM recursion, so of order L R²/N²) ([Drori 2016](https://arxiv.org/abs/1606.01424)), in large enough dimension | OGM ([Kim–Fessler 2014](https://arxiv.org/abs/1406.5468)): f(x_N) − f* ≤ L R²/(2θ_N²), tight; half of Nesterov's fast-gradient bound |
| L-smooth, μ-strongly convex, κ = L/μ | linear rate of order ((√κ − 1)/(√κ + 1))^{2N} (Nesterov, *Lectures on Convex Optimization*, §2.1) | Nesterov acceleration, triple momentum |
| Convex, M-Lipschitz, nonsmooth | M R/√(N+1) for min_t f(x_t) − f* | Subgradient method with a tuned constant step (tight; [PEPit docs](https://pepit.readthedocs.io/en/latest/examples/a.html) §1.2) |

- Lower bounds are dimension-dependent: the resisting function needs about N fresh directions. In fixed small dimension, cutting-plane methods (center of gravity, ellipsoid) converge linearly in N, so "Ω(1/N²) is a barrier" does not hold for d ≪ N.
- They bind only span-type deterministic first-order methods: line search, Newton steps, randomization or problem structure (finite sums, quadratics with known spectrum) change the class.

## Step sizes and rates you can quote

- **Gradient descent**, step γ ≤ 1/L on L-smooth convex f: f(x_n) − f* ≤ L R²/(4nLγ + 2), tight on a Huber function ([Drori–Teboulle 2014](https://doi.org/10.1007/s10107-013-0653-0), Thm 3.1, as quoted in the PEPit docs). With γ = 1/L: L R²/(4n+2).
- **Long steps** beat this without momentum: periodic long steps that sometimes increase f give provably faster rates by multi-step (computer-assisted) analysis ([Grimmer 2023](https://arxiv.org/abs/2307.06324)); the silver step-size schedule reaches κ^{log_ρ 2} ≈ κ^{0.7864} iterations for strongly convex problems, ρ = 1 + √2 ([Altschuler–Parrilo 2023](https://arxiv.org/abs/2309.07879)). The one-step "descent lemma" analysis is not the limit. Frontier as of 2023–2025; re-check before claiming the best constant.
- **FISTA / proximal gradient** for F = f + g, f L-smooth convex, g closed convex with computable prox: step 1/L (or backtracking) gives F(x_k) − F* ≤ 2L R²/(k+1)² ([Beck–Teboulle 2009](https://doi.org/10.1137/080716542), SIAM J. Imaging Sci. 2, Thm 4.4). The step must be ≤ 1/L for the global L of ∇f; a local estimate needs backtracking with the sufficient-decrease test.
- **Strongly convex**: accelerated rates need μ known; restarts (fixed or adaptive) recover them when μ is unknown.

## Performance estimation problems (PEP)

The worst case of a fixed-step method over a function class is itself an optimization problem over functions. With interpolation conditions for L-smooth μ-strongly convex functions it becomes an exact finite SDP over the Gram matrix of iterates and gradients, whose optimum is the tight worst case and whose optimizer is a worst-case function ([Taylor–Hendrickx–Glineur 2017](https://arxiv.org/abs/1502.05666), building on [Drori–Teboulle 2014](https://doi.org/10.1007/s10107-013-0653-0)). For L-smooth convex f the interpolation condition is f_i ≥ f_j + ⟨g_j, x_i − x_j⟩ + ‖g_i − g_j‖²/(2L) for all pairs.

```python
import cvxpy as cp, numpy as np
L, h, N = 1.0, 1.0, 2                          # gradient descent x_{k+1} = x_k - (h/L) g_k, worst f(x_N) - f*, ||x0 - x*|| <= 1
dim = N + 2; e = np.eye(dim)                   # Gram basis: x0 - x*, g0, ..., gN
xs, gs, x = {"*": np.zeros(dim)}, {"*": np.zeros(dim)}, e[0].copy()
for k in range(N + 1):
    xs[k], gs[k] = x, e[k + 1]; x = x - h / L * gs[k]
G = cp.Variable((dim, dim), PSD=True); f = {"*": 0, **{k: cp.Variable() for k in range(N + 1)}}
q = lambda u, v: u @ G @ v
cons = [q(e[0], e[0]) <= 1] + [f[i] >= f[j] + q(gs[j], xs[i] - xs[j]) + q(gs[i] - gs[j], gs[i] - gs[j]) / (2 * L)
                               for i in f for j in f if i != j]
p = cp.Problem(cp.Maximize(f[N]), cons); p.solve()
assert abs(p.value - L / (4 * N + 2)) < 1e-3   # tight bound 1/10 for N = 2
```

Real output (WSL lab, CVXPY 1.9.4 with SCS, 2026-12-09): `optimal 0.09999944147858761 theory L/(4N+2) = 0.1 SCS`.

- **PEPit** ([arXiv:2201.04040](https://arxiv.org/abs/2201.04040), [docs](https://pepit.readthedocs.io/)) builds these SDPs from code that mimics the method (gradient, proximal, linear-optimization oracles, inexact and Bregman variants); each example function such as `wc_gradient_descent(L, gamma, n, wrapper='cvxpy')` or `wc_optimized_gradient(L, n, ...)` prints the PEP value next to the known theoretical guarantee. Not installed in the lab: doc-verified only.
- **From numbers to a theorem**: a PEP value at fixed N is a numerical worst case. To prove a rate for all N, guess the closed form from several N, then take the dual multipliers of the interpolation inequalities, guess them in closed form, and verify symbolically that the weighted sum of inequalities yields the bound (a sum-of-squares/Gram residual ⪰ 0 checked exactly). The multiplier pattern is the proof.
- PEP also finds lower bounds (the primal optimizer is a hard function) and optimal step sizes (OGM, silver steps were found this way).

## Operator splitting

| Method | Convergence hypothesis | Failure mode |
|---|---|---|
| ADMM, two blocks: min f(x) + g(z), Ax + Bz = c | f, g closed proper convex and the unaugmented Lagrangian has a saddle point: residual → 0, objective → p*, dual iterates converge ([Boyd et al. 2011](https://doi.org/10.1561/2200000016), §3.2) | Iterates x, z need not converge; §3.2 promises that only "under additional assumptions", none named there |
| Direct three-block extension of ADMM | None in general | Counterexample with divergence ([Chen–He–Ye–Yuan 2016](https://doi.org/10.1007/s10107-014-0826-5), Math. Prog. 155) |
| Douglas–Rachford for 0 ∈ A x + B x | A, B maximal monotone, zer(A + B) ≠ ∅: weak convergence of the governing sequence; its resolvent image (shadow) solves the inclusion ([Lions–Mercier 1979](https://doi.org/10.1137/0716071)) | Inconsistent problems: governing sequence diverges, the shadow may still carry information |
| Nonconvex ADMM/DR | Only problem-specific results (smoothness of one block, penalty above a threshold, KL property) | Divergence or cycling on generic nonconvex data |

ADMM on a linear program converges at a rate that depends on the penalty ρ and conditioning; solver outputs from first-order conic solvers (SCS, OSQP, PDLP) are accurate to their tolerance only, so certify the result as in `lp-sdp-and-certificates.md`.
