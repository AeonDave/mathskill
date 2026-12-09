# Identifiability and calibration

Order of work: structural identifiability (model + observation map, before data) -> practical identifiability (with the actual design and noise) -> calibration -> sampler diagnostics. Skipping the first step turns a symmetry of the model into a "difficult optimization".

## Structural identifiability: decision map

| Situation | Method and call | What a returned answer means | Where it stops |
|---|---|---|---|
| Rational ODE, outputs y = g(x, θ), known inputs; want global answer per parameter | StructuralIdentifiability.jl: `ode = @ODEmodel(x1'(t) = ..., y(t) = ...)`, `assess_identifiability(ode)` -> `:globally` / `:locally` / `:nonidentifiable` per parameter and state ([tutorial](https://docs.sciml.ai/StructuralIdentifiability/stable/tutorials/identifiability/)) | Correct with probability >= `prob_threshold` (default 0.99, documented as conservative); generic in parameters and initial conditions | Single experiment by default; `type = :ME` for multi-experiment (local query); `known_ic = [...]` is marked experimental |
| Want the identifiable combinations, not just a verdict | `find_identifiable_functions(ode, with_states = true)`; `funcs_to_check = [beta + delta, beta*delta]` to test a guess ([docs](https://docs.sciml.ai/StructuralIdentifiability/stable/tutorials/identifiable_functions/)) | Generators of the field of identifiable functions; reparametrize the model in them | Same probabilistic guarantee |
| Local answer for a large model quickly | `assess_local_identifiability(ode)` (Sedoglavic-type randomized rank test) | Local identifiability, probabilistic | Says nothing about finitely many alternative values (`:locally` vs `:globally`) |
| Same question from Julia/Maple, including initial conditions | SIAN ([Hong, Ovchinnikov, Pogudin, Yap, arXiv 1812.10180](https://arxiv.org/abs/1812.10180)); Julia: `identifiability_ode(ode, get_parameters(ode); p = 0.99, p_mod = 0)` ([README](https://github.com/alexeyovchinnikov/SIAN-Julia)) | Global/local/non per parameter, probability >= p | `p_mod > 0` computes Groebner bases modulo a prime: faster, adds failure probability |
| Polynomial or rational model, characteristic-set approach | DAISY (REDUCE; [Bellu et al. 2007, Comput. Methods Programs Biomed. 88:52-61](https://pubmed.ncbi.nlm.nih.gov/17707944)) | Input-output equations and global identifiability | Restricted to polynomial/rational right-hand sides; slow on medium models |
| Small model, no Julia | Taylor-series method in SymPy: Jacobian of y(0), y'(0), ... with respect to θ | Full rank proves generic local identifiability | Deficient rank of a truncation is evidence only; prove non-identifiability by exhibiting the symmetry |

Status: none of these tools ran in this collection's lab (no Julia, no REDUCE as of 2026-12); calls above are doc-verified from the linked pages. Recheck the keyword names against the installed version.

Pitfalls that change the verdict:
- Declaring an initial condition known, an input measured, or an extra output changes the answer; state all three.
- Rate constants entering only through products or ratios (c·x0, k1/k2), unobserved compartments scaled freely, and exchangeable rates (β, δ only as β+δ and βδ) are the usual causes. Fix by reparametrizing in the identifiable functions, by adding a measurement, or by fixing one parameter from an independent experiment; report which.
- Non-polynomial terms (exp, Hill with unknown exponent) must be made rational, for example by adding a state z = exp(·) with its own ODE, before these tools apply.

## Practical identifiability

- **Profile likelihood** ([Raue et al. 2009, Bioinformatics 25:1923](https://pubmed.ncbi.nlm.nih.gov/19505944)): PL(θi) = min over the other parameters of −2 log L. Pointwise 95% interval: {θi : PL − min PL <= χ²(1, 0.95) = 3.84}; simultaneous over p parameters uses χ²(p). Flat profile: structural non-identifiability. Profile that rises but stays below the threshold on one side: practical non-identifiability, cured by more or different data. Re-optimize at each grid point warm-started from the neighbour; the profile path shows which other parameters compensate.
- **Fisher information** F = Sᵀ Σ⁻¹ S with S the output sensitivity matrix (forward sensitivity equations or finite differences in log-parameters). Eigenvectors with tiny eigenvalues are the poorly determined combinations. It is local at θ̂, assumes Gaussian noise and linearization; the Cramér–Rao bound is not an interval for a nonlinear model. Use F for optimal design (D-optimal: maximize det F over sampling times and inputs), then confirm with profiles.
- **Sloppiness** ([Gutenkunst et al. 2007, PLoS Comput. Biol.](https://arxiv.org/abs/q-bio/0701039); [Transtrum et al. 2015, J. Chem. Phys.](https://arxiv.org/abs/1501.07668)): FIM eigenvalues spread roughly evenly over many decades in every systems-biology model they examined. Consequence: collective fits leave individual parameters poorly constrained while predictions can still be tight. Judge the prediction's interval, not the parameters'; to simplify, the manifold boundary approximation removes the sloppiest combination by taking a limit (a rate to 0 or ∞).

Detect the non-identifiable pair c, x0 in y = c·x(t), x' = −k x, three ways:

```python
import numpy as np, sympy as sp
from scipy.optimize import least_squares
k, c, x0 = sp.symbols('k c x0', positive=True)
coeffs = [c*x0*(-k)**j for j in range(4)]                 # y^(j)(0) of y = c*x, x' = -k*x
J = sp.Matrix(coeffs).jacobian([k, c, x0])
assert J.rank() == 2                                      # 3 parameters, rank 2
null = J.nullspace()[0]                                   # symmetry direction (0, c, -x0): c -> l*c, x0 -> x0/l
assert sp.simplify(null[0]) == 0 and sp.simplify(null[1]/null[2] + c/x0) == 0
t = np.linspace(0, 5, 40); th0 = np.array([0.7, 2.0, 3.0]); sig = 0.05
f = lambda th: th[1]*th[2]*np.exp(-th[0]*t)
y = f(th0) + sig*np.random.default_rng(0).standard_normal(t.size)
S = np.column_stack([(f(th0 + 1e-6*e) - f(th0 - 1e-6*e))/2e-6 for e in np.eye(3)])
ev = np.linalg.eigvalsh(S.T @ S / sig**2)
assert ev[0]/ev[-1] < 1e-10                               # FIM singular to rounding
def profile(i, val):                                      # min SSE with parameter i fixed
    free = [j for j in range(3) if j != i]
    def r(p):
        th = np.empty(3); th[i] = val; th[free] = p; return f(th) - y
    return 2*least_squares(r, th0[free], method='lm').cost
pc = [profile(1, v) for v in (0.5, 1.0, 2.0, 4.0, 8.0)]
pk = [profile(0, v) for v in (0.5, 0.6, 0.7, 0.8, 0.9)]
assert max(pc) - min(pc) < 1e-6*min(pc)                   # profile of c flat: non-identifiable
assert max(pk) - min(pk) > 100*sig**2                     # profile of k crosses 3.84*sig^2: identifiable
```

The fit residual is equally good for every c; only A = c·x0 and k are identifiable. Reparametrize before fitting.

Sloppy but identifiable: for y = Σ exp(−kᵢ t) with five rates 0.25·2^i on t ∈ [0, 5], the FIM in log-rates is full rank, yet its eigenvalues fall by factors of about 6 to 22 per step, spanning more than 10^3.8 (finite-difference run, 2026-12). Every rate is identifiable in principle (up to permutation); in practice only two or three combinations are.

## Calibration

| Noise / question | Objective | Watch for |
|---|---|---|
| Additive Gaussian, known constant σ | Least squares = MLE | Heteroscedastic data need weights 1/σᵢ²; unknown σ: profile it out (n·log SSE) |
| Multiplicative or positive data | LSQ on log y | Zeros in data; bias of back-transformed predictions |
| Counts (cases, cells) | Poisson / negative binomial likelihood | Overdispersion makes Poisson intervals too narrow |
| Correlated residuals (time series) | AR noise model or state-space likelihood (Kalman filter, particle filter for nonlinear) | i.i.d. LSQ understates uncertainty when residuals autocorrelate; check residual ACF |
| Need full uncertainty, priors meaningful | Bayesian posterior via HMC/NUTS (Stan, PyMC) | Non-identifiable directions show as ridges, divergences, posterior marginal equal to prior marginal |

- Fit positive rates in log scale; bound only with physically justified limits, and report any estimate on a bound (likelihood theory then fails).
- ODE least squares is multimodal for oscillatory or long-horizon data. Use multistart (Latin hypercube in log space, dozens to hundreds of starts) and report how many reach the best value; multiple shooting or fitting to short windows reduces spurious minima. Global methods are in `math-optimization`.
- Integrator tolerances must be well below the noise level, or finite-difference sensitivities are noise; prefer forward sensitivity or adjoint equations (`math-numerical-methods`).
- Sampler diagnostics ([Vehtari, Gelman, Simpson, Carpenter, Bürkner 2021](https://arxiv.org/abs/1903.08008)): run at least four chains from dispersed starts; use draws only if rank-normalized split-R-hat < 1.01 and bulk and tail ESS > 400; inspect rank plots rather than trace plots. HMC divergences indicate geometry the sampler cannot explore (funnels, ridges): reparametrize (non-centred hierarchy, identifiable combinations) rather than raise `adapt_delta` alone.
- Report the fitted model with: parameter estimates and profile intervals or posterior intervals, the identifiable combinations, residual diagnostics (ACF, QQ), and the prediction interval on held-out data (validation reference).

## Check the fitting code before trusting a fit

- Run the solver on the [NIST StRD nonlinear regression](https://www.itl.nist.gov/div898/strd/nls/nls_main.shtml) problems, which come with certified parameters and starting values: measure the log relative error against the certified values. `success=True` means a termination test passed, not that the minimum was found. On BoxBOD from the first start, MINPACK `lm` stops where exp(−b₂x) has underflowed, the gradient vanishes, and it reports `gtol` success with a residual sum of squares 8 times the certified one; `trf` finds the certified values.
- `curve_fit` rescales `pcov` by the reduced χ² unless `absolute_sigma=True`. With the default, multiplying every σ by 10 leaves the reported standard errors unchanged. Use `absolute_sigma=True` when σ are known measurement errors; otherwise the errors describe the residual scatter, not your σ.

```python
import numpy as np
from scipy.optimize import curve_fit, least_squares
x = np.array([1., 2., 3., 5., 7., 10.]); y = np.array([109., 149., 149., 191., 213., 224.])  # NIST BoxBOD
certified, rss_certified = np.array([213.80940889, 0.54723748542]), 1168.0088766
res = lambda b: b[0] * (1 - np.exp(-np.minimum(b[1] * x, 700))) - y
lm = least_squares(res, [1., 1.], method="lm")
assert lm.success and 2 * lm.cost > 5 * rss_certified           # "success" at a plateau, b2 ~ 111
trf = least_squares(res, [1., 1.], method="trf")
assert np.allclose(trf.x, certified, rtol=1e-4) and abs(2 * trf.cost - rss_certified) < 1e-3

rng = np.random.default_rng(0)
t = np.linspace(0, 1, 20); z = 2 * t + 1 + rng.normal(0, 0.1, 20)
line = lambda t, a, b: a * t + b
se = lambda s, absolute: np.sqrt(np.diag(curve_fit(line, t, z, sigma=np.full(20, s), absolute_sigma=absolute)[1]))
assert np.allclose(se(0.1, False), se(1.0, False))              # default: sigma scale ignored
assert np.allclose(se(1.0, True), 10 * se(0.1, True))           # absolute: errors scale with sigma
```
