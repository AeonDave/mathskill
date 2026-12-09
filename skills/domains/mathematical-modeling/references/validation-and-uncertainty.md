# Validation, uncertainty and model selection

## Validation designs that can fail a model

A validation counts only if a plausible wrong model would fail it. Fix the test and its pass criterion before looking at the validation data.

| Design | Fails a model when | Trap |
|---|---|---|
| Leave-one-experiment-out (whole trajectories, subjects, sites) | The model cannot transfer across conditions | Random points held out within one trajectory test interpolation of a smooth curve, nothing else |
| Prediction in the regime of intended use (new dose, temperature, intervention, later time) | Mechanism is wrong but was fitted well | Re-fitting on the new regime turns validation into calibration |
| Qualitative signature not used in fitting (period, threshold location, bifurcation, scaling exponent) | The fit reproduces values for the wrong reason | Choosing the signature after seeing it |
| Discrimination experiment between rival mechanisms | Models agree on existing data | Pick the input that maximizes the predicted difference relative to predictive variance; equal fits otherwise leave the mechanism open |
| Posterior/prediction-interval calibration | 95% intervals cover far from 95% of held-out data; PIT histogram not uniform | Coverage on fitting data is optimistic; with autocorrelated residuals, check coverage per independent block |

Model discrepancy: calibrating a simulator that is wrong by a structured amount biases the parameters and makes them over-confident. Adding a Gaussian-process discrepancy term (Kennedy–O'Hagan framework) fixes predictions within the data range, but the discrepancy is confounded with the parameters and only realistic priors on the discrepancy recover physical values ([Brynjarsdóttir & O'Hagan 2014, Inverse Problems 30:114007](https://www.tonyohagan.co.uk/academic/abs/simmach.html)). Do not report calibrated "physical" parameters from a model known to be misspecified without saying so.

## Forward uncertainty propagation

| Method | Cost and accuracy | Use when | Fails when |
|---|---|---|---|
| Monte Carlo | Error σ/√N, independent of dimension | Any model, rough output, many inputs | Rare-event probabilities (needs importance sampling or subset simulation) |
| Quasi-Monte Carlo (scrambled Sobol', `scipy.stats.qmc.Sobol`) | Close to N^(−1) for smooth integrands of low effective dimension; scrambling gives replicate-based error bars | Smooth output, moderate dimension | Discontinuous outputs; unscrambled points give no error estimate; non-power-of-2 N spoils balance |
| Polynomial chaos (orthogonal polynomials of the input law: Hermite for Gaussian, Legendre for uniform; Wiener–Askey scheme) | Spectral convergence for smooth response; C(p + d, d) terms at degree p in d inputs | Smooth response, d up to tens, many evaluations needed afterwards | Discontinuities or bifurcations inside the input range (Gibbs-type oscillation, slow convergence); dependent inputs need a transform first |
| Linearization (delta method, FIM) | One sensitivity solve | Small input uncertainty | Nonlinear response over the input range |

Sobol indices follow in closed form from PCE coefficients: sum the squared coefficients of the terms involving each input ([Sudret 2008, Reliab. Eng. Syst. Saf. 93:964-979](https://econpapers.repec.org/RePEc:eee:reensy:v:93:y:2008:i:7:p:964-979)). Validate a PCE surrogate on fresh model runs (leave-one-out error) before trusting its indices.

## Sobol sensitivity indices

S1ᵢ = Var(E[Y|Xᵢ])/Var Y (main effect), STᵢ = E[Var(Y|X₋ᵢ)]/Var Y (total effect, including interactions). Defined for independent inputs; with dependence use Shapley effects or a transform. ST ≈ 0 justifies fixing an input; S1 ≈ 0 does not.

SALib (doc-verified from source, version 1.6.0 on PyPI 2026-09; not installed here): `from SALib.sample import sobol as sobol_sample; X = sobol_sample.sample(problem, N, calc_second_order=False)` gives N·(D + 2) rows (N·(2D + 2) with second order), N ideally a power of 2; `SALib.sample.saltelli` is deprecated since 1.4.6. `Si = SALib.analyze.sobol.analyze(problem, Y, calc_second_order=False)` returns `S1`, `S1_conf`, `ST`, `ST_conf` with bootstrap `num_resamples=100`, `conf_level=0.95`. `problem = {'num_vars': D, 'names': [...], 'bounds': [[lo, hi], ...]}`. Other analyzers in the same package: `morris` (screening, many inputs, cheap), `fast`, `rbd_fast`, `delta`, `pawn`, `shapley`.

The estimators SALib uses, on the Ishigami function with its analytic indices:

```python
import numpy as np
from scipy.stats import qmc
a, b = 7.0, 0.1                                             # inputs iid U(-pi, pi)
f = lambda X: np.sin(X[:, 0]) + a*np.sin(X[:, 1])**2 + b*X[:, 2]**4*np.sin(X[:, 0])
V1, V2, V13 = 0.5*(1 + b*np.pi**4/5)**2, a**2/8, b**2*np.pi**8*(1/18 - 1/50)
V = V1 + V2 + V13
S_true, ST_true = np.array([V1, V2, 0])/V, np.array([V1 + V13, V2, V13])/V
N, d = 2**14, 3
AB0 = qmc.Sobol(2*d, scramble=True, seed=0).random(N)*2*np.pi - np.pi
A, B = AB0[:, :d], AB0[:, d:]
fA, fB = f(A), f(B); var = np.var(np.r_[fA, fB])
S1, ST = np.empty(d), np.empty(d)
for i in range(d):
    ABi = A.copy(); ABi[:, i] = B[:, i]; fABi = f(ABi)
    S1[i] = np.mean(fB*(fABi - fA))/var                     # Saltelli et al. 2010
    ST[i] = 0.5*np.mean((fA - fABi)**2)/var                 # Jansen
assert np.allclose(S1, S_true, atol=0.02) and np.allclose(ST, ST_true, atol=0.02)
assert S1[2] < 0.02 and ST[2] > 0.2                         # x3 acts only through interaction
```

Cost N·(d + 2) model runs; for expensive models fit a surrogate (PCE, GP) first. Indices depend on the input ranges and laws chosen: state them.

## Model selection

| Criterion | Hypotheses | Breaks when |
|---|---|---|
| AIC = 2k − 2 log L̂ | Estimates expected out-of-sample KL loss; regular model (identifiable, interior MLE), n ≫ k. Use AICc for small n | Singular models (mixtures, non-identifiable parameters); autocorrelated residuals treated as independent (effective n smaller, overfits) |
| BIC = k log n − 2 log L̂ | Laplace approximation to the marginal likelihood; consistent if the true model is in a fixed finite candidate set | Same singular cases (singular learning theory replaces k/2 by a learning coefficient: WBIC, sBIC); true model absent from the set |
| Likelihood-ratio test | Nested, null in the interior | Null on a boundary (a rate or variance = 0): reference law is the mixture ½χ²₀ + ½χ²₁ for one parameter, not χ²₁ |
| Cross-validation | Exchangeable folds | Time series: random K-fold is valid only for purely autoregressive models with uncorrelated errors ([Bergmeir, Hyndman, Koo 2018, Comput. Stat. Data Anal.](https://research.monash.edu/en/publications/a-note-on-the-validity-of-cross-validation-for-evaluating-autoreg)); otherwise rolling origin or blocked folds with a gap at least the dependence range: scikit-learn `TimeSeriesSplit(n_splits=5, gap=h)` |

All criteria rank only the candidates offered. Report ΔAIC/ΔBIC with the number of parameters counted (noise variance and initial conditions included) and check the winner's residuals; a winner with structured residuals is still inadequate.

## Equation discovery

SINDy ([Brunton, Proctor, Kutz 2016](https://arxiv.org/abs/1509.03580)) regresses estimated derivatives on a library Θ(X) with sequentially thresholded least squares. PySINDy (doc-verified from source, version 2.1.0; not installed here): `ps.SINDy(optimizer=ps.STLSQ(threshold=0.1, alpha=0.05, max_iter=20), feature_library=ps.PolynomialLibrary(degree=3))`, `model.fit(x, t=dt)`, `model.print()`, `model.simulate(x0, t)`; default derivative `FiniteDifference`. PySR ([Cranmer 2023](https://arxiv.org/abs/2305.01582); README): `PySRRegressor(niterations=40, binary_operators=["+", "*"], unary_operators=[...])`, `model.fit(X, y)`, `model.equations_` is the Pareto front of complexity versus loss, and `model_selection` picks one entry by a heuristic score.

What they establish: a model sparse in the given library (or short in the given grammar) that reproduces the training data. What they do not: mechanism, uniqueness (collinear library columns, e.g. data on a conserved manifold, admit many equally sparse models), long-time behaviour, or global optimality (evolutionary search). Both cases below run the same STLSQ:

```python
import numpy as np
from scipy.integrate import solve_ivp
def stlsq(Th, dX, thr, iters=10):
    Xi = np.linalg.lstsq(Th, dX, rcond=None)[0]
    for _ in range(iters):
        small = np.abs(Xi) < thr; Xi[small] = 0
        for j in range(dX.shape[1]):
            Xi[~small[:, j], j] = np.linalg.lstsq(Th[:, ~small[:, j]], dX[:, j], rcond=None)[0]
    return Xi
lib = lambda X: np.column_stack([X[:, 0]**i*X[:, 1]**j for i in range(4) for j in range(4 - i)])
t = np.linspace(0, 10, 2001)                                # 1. true model in the library
X = solve_ivp(lambda t, z: [-0.1*z[0] + 2*z[1], -2*z[0] - 0.1*z[1]], (0, 10), [2, 0],
              t_eval=t, rtol=1e-10, atol=1e-10).y.T
Xi = stlsq(lib(X), np.gradient(X, t, axis=0), thr=0.05)
true = np.zeros_like(Xi); true[1], true[4] = [2, -0.1], [-0.1, -2]   # rows y and x
assert (Xi != 0).sum() == 4 and np.allclose(Xi, true, atol=0.01)
t2 = np.linspace(0, 3, 601)                                 # 2. x' = -x/(1+x), polynomial library
x = solve_ivp(lambda t, z: -z/(1 + z), (0, 3), [2.0], t_eval=t2, rtol=1e-10, atol=1e-10).y[0]
Th = np.column_stack([x**p for p in range(4)]); dx = np.gradient(x, t2)
xi = stlsq(Th, dx[:, None], thr=0.01)[:, 0]
assert np.max(np.abs(Th @ xi - dx)) < 0.02                  # excellent in-sample fit
assert abs(np.polyval(xi[::-1], 6.0) + 6/7) > 0.5           # wrong at x = 6, outside the data
assert xi[0] < -0.01                                        # spurious constant: x' < 0 at x = 0
```

Before reporting a discovered equation: bootstrap the data and keep only terms selected in most resamples; sweep the threshold and show the support is stable; simulate the identified model (not just its derivative fit) from new initial conditions and in a new regime; compute the condition number of Θ on the data; with noisy data use smoothed or weak (integral) formulations instead of finite differences.

## Reproducibility record

Store with every reported fit: equations and observation map, noise model and priors, data version and hash, parameter transformation, integrator and tolerances, number of multistarts and how many reached the optimum, RNG seeds for sampling, SSA and MCMC chains, package versions, and the validation split.
