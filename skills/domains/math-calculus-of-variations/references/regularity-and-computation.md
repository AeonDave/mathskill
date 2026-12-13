# Regularity of minimizers, free boundaries, optimal transport, computation

Survey used for locators: [Mingione, *Regularity of minima: an invitation to the dark side*, Appl. Math. 51 (2006)](https://cvgmt.sns.it/media/doc/paper/1537/pasekyfinal.pdf) (cited as "M §k"). In it n = domain dimension, N = number of components.

## Regularity of minimizers: scalar vs vectorial

| Setting | Result | Hypotheses that matter | Fails when |
|---|---|---|---|
| Scalar (N = 1), F(x,u,Du) with p-growth and ellipticity | De Giorgi–Nash–Moser: minimizers (even quasi-minima, De Giorgi classes) are locally Hölder; then Schauder bootstrap if F is smooth | No smoothness of F in z needed for Hölder continuity; bounded measurable coefficients allowed | (p,q)-growth with q/p too far apart (M §5–6) |
| Vectorial, every minimizer | Higher integrability: Du ∈ L^s_loc for some s > p (Giaquinta–Giusti; M Thm 4.1) | p-growth | Nothing better holds in general |
| Vectorial, F ∈ C², uniformly strictly quasiconvex, p-growth | Partial regularity: Du ∈ C^{0,α} on an open set of full measure (Evans 1986; Acerbi–Fusco p ≥ 2; Carozza–Fusco–Mingione 1 < p < 2; M Thm 4.11) | No upper bound on F_zz needed | No Hausdorff-dimension bound on the singular set is known for general quasiconvex F (M §4); convex F has dimension bounds |
| Euler–Lagrange system, not minimality | — | — | Lipschitz weak solutions nowhere C¹ for smooth strongly quasiconvex F (Müller–Šverák, Ann. Math. 2003) |

### Choose a counterexample by the regularity lost
- De Giorgi (1968): quadratic functional with bounded measurable coefficients, n = N ≥ 3, unbounded local minimizer u(x) = x\|x\|^{−γ}, γ = (n/2)(1 − 1/√((2n−2)² + 1)); so DGNM has no vectorial version. Impossible for n = 2 (higher integrability + Sobolev give Hölder continuity).
- Giusti–Miranda: analytic coefficients depending on u; x/\|x\| is a minimizer for n large.
- Nečas: analytic F(Dv), uniformly elliptic with quadratic growth, n ≥ 5, minimizer u_{ij} = x_i x_j/\|x\| − \|x\|δ_{ij}/n (M (3.9)), Lipschitz but not C¹.
- Šverák–Yan ([PNAS 99 (2002)](https://pmc.ncbi.nlm.nih.gov/articles/PMC137705)): smooth uniformly convex F with non-Lipschitz minimizers (n = 3, N = 5 and n = 4, N = 3) and unbounded minimizers (n ≥ 5, dimensionally optimal since minimizers are Hölder for n ≤ 4).
- For smooth uniformly convex F and failure of C¹ in dimension three, [Mooney–Savin, Theorem 1.2](https://arxiv.org/pdf/1503.00671#page=3) already need only **two** components. The map (1.4) is one-homogeneous and nonlinear, so differentiability at zero would force linearity. Append a zero component and add the squared norm of the last gradient row to F for a 3×3 example, by minimizing the two blocks separately. Its Jacobian determinant vanishes, so this extension fails orientation-preserving elasticity constraints.

## Free boundary problems

| Problem | Regular part | Singular set | Source |
|---|---|---|---|
| Obstacle problem in R^n | C^∞ outside singular points (Caffarelli) | Can be (n−1)-dimensional for particular data; generically H^{n−4}-null, so generically smooth for n ≤ 4 | [Figalli–Ros-Oton–Serra, arXiv:1912.00714](https://arxiv.org/abs/1912.00714) (2019), solving Schaeffer's conjecture |
| Fractional obstacle (−Δ)^s, s ∈ (0,1) | For almost every obstacle only regular points up to dimension 3 | — | [arXiv:2412.16066](https://arxiv.org/abs/2412.16066) (2024) |
| One-phase Bernoulli / Alt–Caffarelli, J(u) = ∫\|∇u\|² + 1_{u>0} | Minimizers Lipschitz; free boundary smooth outside a closed singular set | dim ≤ n − d*, d* = first dimension with a nonzero nonflat minimizing cone | below |

d* status as of 2026-12-09 ([AIM problem 157, reviewed 2026-10-13](https://github.com/MColbrook/AIM/blob/main/problems/157-one-phase-critical-dimension.md)):
- Refereed: 5 ≤ d* ≤ 7. Lower bound: Jerison–Savin (GAFA 25, 2015) flatness of stable cones in dimension 4 and below. Upper bound: De Silva–Jerison (Crelle 635, 2009), a minimizing nonflat cone in R^7. Recorded as 5 ≤ d* ≤ 7 by [Firester–Tsiamis–Wang, arXiv:2601.16966](https://arxiv.org/abs/2601.16966) (2026).
- Split the two directions of d* = 7. The [2026 Comparator target](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/BernoulliNonflatInSeven.lean#L63-L81) asks for a **nonzero** nonflat one-homogeneous global minimizer in dimension seven. Zero minimizes and differs from every unit half-space solution. The [scope statement](https://github.com/openai/math/blob/0a7d702ba75d/lean/docs/367.md#scope) explicitly excludes flatness through dimension six, needed for the matching lower bound claimed by the manuscript.
- The vectorial Bernoulli problem inherits the same d* ∈ {5,6,7} (Mazzoleni–Terracini–Velichkov, [Anal. PDE 13 (2020) 741–764](https://msp.org/apde/2020/13-3/apde-v13-n3-p05-p.pdf)).

Tools: Weiss's monotonicity (homogeneity of blow-ups), Almgren's frequency (singular and thin-obstacle points), Alt–Caffarelli–Friedman (two-phase), improvement of flatness (De Silva). The Monge–Ampère and obstacle PDE estimates live in `math-partial-differential-equations`.

### Reduce the Bernoulli test to one ball, keeping all competitors

For the [nonnegative H¹ comparison](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/BernoulliNonflatInSeven.lean#L43-L81), global minimality of an a.e. nonnegative one-homogeneous H¹_loc candidate is equivalent to minimality on B₁(0) against every nonnegative H¹ competitor with the same trace. Extend a perturbation in H¹₀ of any ball by zero into a centred B_R containing it. Send v to v(R·)/R. The gradient and positivity indicator rescale by composition, the energy by R^(−d) and the original function is unchanged a.e. Cancel the unchanged region after comparison. Keep all competitors. Without the sign check on u, the comparison for u = −|x| would be vacuous because no nonnegative competitor has trace −1.

- **Calibration.** For v ≥ 0 the density |∇v|²+1_{v>0} ≥ 2∂₁v since ∇v vanishes a.e. on {v=0}. The right integral depends only on the trace. Equality certifies (x₁)₊.
- **Even exact minimization over domain deformations misses a competitor.** Set u = |x₁| on B₁. For any smooth diffeomorphism Φ equal to the identity near the boundary, |Φ₁| still pays full volume. Its Dirichlet cost equals that of Φ₁, at least that of x₁ by harmonic extension. Yet v = u + c(1−|x|²), c = 1/(2d), preserves the trace and full positivity volume while

      J(v)−J(u) = 4∫(c²|x|² − c|x₁|) ≤ −|B₁|/(d(d+2)).

  Use |x₁| ≥ x₁² and ∫x₁² = |B₁|/(d+2). An interface search preserving the zero sheet cannot detect this improvement.

## Optimal transport as a variational problem
- On Polish spaces, fixed probability marginals give a tight closed class of plans, so a lower semicontinuous cost bounded below attains its infimum. A map cannot split a source atom. For optimality exhibit an equal-value feasible dual pair.
- Brenier ([CPAM 44 (1991), Thms 1.2–1.3](https://www.ceremade.dauphine.fr/~carlier/Brenier91.pdf)): quadratic cost, source absolutely continuous, finite second moments: the optimal plan is unique and given by ∇φ with φ convex; the paper's polar factorization u = ∇ψ∘s holds under its stated technical assumptions. Uniqueness and the map structure rely on strict convexity of the cost; for cost \|x − y\| maps are not unique, for concave costs the monotone matching is not optimal (snippet).
- Regularity of ∇φ (Caffarelli for convex targets, Ma–Trudinger–Wang for general costs): route to `math-partial-differential-equations`.
- Computation: exact discrete OT is an assignment problem or LP (`scipy.optimize.linear_sum_assignment`, run here; POT `ot.emd(a, b, M)` network simplex and `ot.emd2` for the value, doc-verified from the [POT quickstart](https://pythonot.github.io/quickstart.html), not installed). `ot.sinkhorn(a, b, M, reg)` solves the entropically regularized problem: its cost is biased by the regularization, an approximation, not the Wasserstein distance.

```python
# On the line, convex cost: the optimal matching is monotone (sorted to sorted), the 1D Brenier map;
# the 2-cycle condition (cyclical monotonicity) certifies it. Concave cost: the crossing matching wins.
import numpy as np
from scipy.optimize import linear_sum_assignment
rng = np.random.default_rng(0)
x, y = rng.normal(size=200), rng.exponential(size=200)
r, c = linear_sum_assignment((x[:, None] - y[None, :])**2)
mono = np.empty(200, int); mono[np.argsort(x)] = np.argsort(y)
assert np.array_equal(c[np.argsort(r)], mono)
X, Y = x[r], y[c]
assert np.all((X[:, None] - X[None, :]) * (Y[:, None] - Y[None, :]) >= -1e-12)
Cc = np.sqrt(np.abs(np.subtract.outer([0.0, 1.0], [1.0, 2.0])))   # x = (0,1), y = (1,2)
_, cc = linear_sum_assignment(Cc)
assert list(cc) == [1, 0] and abs(Cc[[0, 1], cc].sum() - np.sqrt(2)) < 1e-12   # sqrt(2) < 2
```

## Computing minimizers and Γ-limits

| Task | Method | Trust |
|---|---|---|
| Convex scalar minimization | Conforming FEM + convex solver; FEniCSx/Firedrake workflows in `math-partial-differential-equations` (doc-verified, not installed here) | For an upper bound reconstruct a feasible function and enclose its continuum energy from above. Convergence also requires recovery in the trial spaces and control of optimization and integration errors. |
| Nonconvex energy, microstructure | Minimize the relaxed integrand (computed envelope) instead of resolving oscillations | Discrete minimizers of the unrelaxed energy are mesh-dependent |
| Sharp interface / perimeter | Phase field: Modica–Mortola; Mumford–Shah by Ambrosio–Tortorelli (an auxiliary variable v ≈ 1 off the jump set; [Braides handbook §10.2](https://cvgmt.sns.it/media/doc/paper/57/Handbook.pdf)) | Resolve the interface: mesh h ≪ ε, compare several ε; one ε is evidence only |
| Lower bound / global optimality | Occupation-measure LP relaxed to a moment–SOS hierarchy of SDPs | Equivalent to the original problem under convexity conditions; in nonconvex settings at least as strong as the convex-envelope relaxation ([Henrion–Korda–Kružík–Rios-Zertuche, arXiv:2303.02434](https://arxiv.org/abs/2303.02434)); elasticity with energies convex in the Cauchy–Green tensor: [arXiv:2604.13566](https://arxiv.org/abs/2604.13566) (2026) |
| Area-minimality of a given surface | Calibration: closed form of comass ≤ 1 restricting to the volume form | A calibration is a certificate; a numerical minimal surface is not |

Modica–Mortola profile check (the constant convention matters, see [direct-method-and-relaxation.md](direct-method-and-relaxation.md)):

```python
# min of int eps*u'^2 + W(u)/eps, W(u) = (1-u^2)^2, u(-1) = -1, u(1) = 1, is close to
# sigma = 2*int_{-1}^{1} sqrt(W) = 8/3 for every small eps; the minimizer is close to tanh(x/eps).
import numpy as np
from scipy.optimize import minimize
eps, n = 0.1, 801
x = np.linspace(-1, 1, n); h = x[1] - x[0]
def E(v):
    u = np.concatenate([[-1.0], v, [1.0]]); du = np.diff(u) / h; um = (u[1:] + u[:-1]) / 2
    gdu = 2 * eps * du; gum = -4 * um * (1 - um**2) / eps
    grad = (gdu[:-1] - gdu[1:]) + h * (gum[:-1] + gum[1:]) / 2
    return np.sum(eps * du**2 + (1 - um**2)**2 / eps) * h, grad
r = minimize(E, x[1:-1].copy(), jac=True, method="L-BFGS-B", options={"maxiter": 20000, "gtol": 1e-10})
assert abs(r.fun - 8 / 3) < 2e-3
u = np.concatenate([[-1.0], r.x, [1.0]])
assert np.max(np.abs(u - np.tanh(x / eps))) < 1e-2
```

SDP relaxation smoke test (lab, CVXPY 1.9.4, 2026-12-09): the order-2 moment relaxation of min_p (p² − 1)² + 0.1p, with a 3×3 PSD Hankel matrix `cp.Variable((3, 3), PSD=True)` tied to moments y₀…y₄ and y₀ = 1, printed `1.9.4 optimal SCS -0.100617`; SciPy's bounded scalar minimizer gives −0.1006174, so the univariate relaxation is exact here. CVXPY picked SCS (first-order): the value is floating-point, not a certified bound.
