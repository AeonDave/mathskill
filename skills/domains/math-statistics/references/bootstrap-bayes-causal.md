# Bootstrap, Bayesian asymptotics, MCMC trust, causal identification, seeded checks

## Bootstrap: when it is consistent

- **Consistency.** The empirical bootstrap is consistent for T_n = √n(φ(F̂_n) − φ(F)) when φ is Hadamard-differentiable at F (functional delta method, [van der Vaart 1998, Ch. 23](https://www.cambridge.org/core/books/asymptotic-statistics/A3C7DAD3F7E66A1FA60E9C8FE132EE1D)). Consistency is a statement about the limit law; it says nothing about the coverage at a given n.
- **Accuracy.** BCa and studentized intervals improve the coverage error only for smooth functionals. Where the first-order bootstrap fails, they fail too.
- **SciPy.** `scipy.stats.bootstrap(data, statistic, n_resamples=9999, method='BCa')` is the default; it warns `DegenerateDataWarning` and can return NaN when the bootstrap distribution is degenerate (SciPy 1.18.1 docs; a smoke run gave (0.747, 1.155) for the mean of 50 Exp(1) draws).

| Failure ([Bickel–Götze–van Zwet 1997, Statistica Sinica 7, §2.3](https://www3.stat.sinica.edu.tw/statistica/oldpdf/A7n11.pdf)) | Why | Repair |
|---|---|---|
| Example 3: endpoint of the support, n(X₍₁₎ − F⁻¹(0)) with positive density at the endpoint | The bootstrap law has an atom: P*(resampled min = sample min) → 1 − e⁻¹ = 0.632, while the true limit is continuous | m-out-of-n, or the parametric (exponential) limit |
| Example 4: extremes of unbounded distributions | Normalized maxima converge to an extreme-value law; the resampled maximum does not | m-out-of-n; extreme-value (GPD/GEV) fit |
| Example 5: degenerate or improperly centred U/V-statistics (testing) | The limit is a weighted χ² sum; naive resampling recentres wrongly | Recentred (degenerate) bootstrap |
| Example 6: |X̄| at μ = 0; any φ not differentiable at F, including parameters on a boundary | The limit depends on the local parameter, so no consistent plug-in exists | m-out-of-n or subsampling; for testing, a test-inversion construction |
| Mean with infinite variance, F in the domain of attraction of an α-stable law, 1 < α < 2 (Athreya 1987, cited there) | The bootstrap law converges to a random distribution | m-out-of-n with m/n → 0 |

- **Remedies.** The m-out-of-n bootstrap with replacement (m → ∞, m/n → 0) has worked in all known realistic failures. Subsampling without replacement needs only that a limit law exists. Both lose efficiency when the plain bootstrap works, and m has to be chosen (BGvZ §1, §3).
- **Dependence.** Resampling iid rows of a time series or a clustered sample destroys the dependence. Resample blocks or clusters instead.

## Bayesian asymptotics

- **Bernstein–von Mises** ([van der Vaart 1998, Ch. 10](https://www.cambridge.org/core/books/asymptotic-statistics/A3C7DAD3F7E66A1FA60E9C8FE132EE1D)). Hypotheses: fixed finite d, a correctly specified model differentiable in quadratic mean at an interior θ₀ with nonsingular I(θ₀), uniformly consistent tests, and a prior with continuous positive density at θ₀. Conclusion: the posterior is within o_P(1) in total variation of N(θ̂, (nI)⁻¹), so credible sets are asymptotic confidence sets.
- **Where BvM breaks.**
  - Boundary θ₀ or moving support: the posterior is not normal (U(0,θ) gives an exponential-shaped posterior at rate n⁻¹).
  - Singular models (mixtures with too many components, reduced rank): not normal, and BIC-type dimension counts are wrong.
  - Misspecification: the posterior centres at the KL projection with spread J⁻¹ instead of the sandwich, so credible sets are miscalibrated. This is a consequence of the LAN expansion; check the specific model.
- **Growing dimension.** For generalized linear models and multinomials, n ≫ d² (up to a model-dependent coefficient) suffices for a nonasymptotic BvM, improving on the earlier n ≫ d³ ([Katsevich 2023, arXiv:2308.06899](https://arxiv.org/abs/2308.06899)). Treat d² as the current sufficient condition, not a known necessary one, and re-check the literature (as of 2026-12).
- **Nonparametric.**
  - BvM holds in weaker norms (negative Sobolev H⁻ˢ) and for smooth functionals, which gives credible sets with exact asymptotic coverage at near-minimax diameter for product priors in white noise ([Castillo–Nickl 2013, arXiv:1208.3862](https://arxiv.org/abs/1208.3862)).
  - In L², L^∞ or with adaptive priors coverage can fail: empirical-Bayes adaptive credible sets cover "polished-tail" truths and grossly undercover others ([Szabó–van der Vaart–van Zanten 2015, arXiv:1310.4489](https://arxiv.org/abs/1310.4489)). This mirrors the frequentist impossibility of honest adaptive bands.
- **Rule.** A credible interval is a confidence interval only after a BvM-type theorem has been checked for that model, prior, dimension regime and norm.

## MCMC convergence: what the diagnostics allow

- **Thresholds.** [Vehtari–Gelman–Simpson–Carpenter–Bürkner 2021, Bayesian Analysis, arXiv:1903.08008, §1](https://arxiv.org/abs/1903.08008) recommend using the sample only if rank-normalized split-R̂ < 1.01, with at least four chains and bulk and tail ESS > 400. The 1.01 cut is "much tighter" than Gelman–Rubin's original 1.1. Classical R̂ misses heavy tails and unequal chain variances.
- **Limits.** Passing the diagnostics is necessary, not sufficient. Chains stuck in the same mode pass, and no diagnostic certifies the stationary law. Error bars, batch means and proved mixing bounds are owned by `math-probability-theory`.

## Causal identification: what is identifiable from what

| Data and assumptions | Identified | Not identified |
|---|---|---|
| P(Y,T,X) + consistency/SUTVA + conditional exchangeability Y(t) ⫫ T given X + positivity 0 < P(T=1 given X) < 1 | ATE = E[E(Y given T=1,X) − E(Y given T=0,X)] (g-formula), by IPW or AIPW | Anything if positivity fails on a set of positive mass. There the effect is extrapolation, not identification |
| P(Y,T) only, Y ∈ [0,1], no assumptions | Manski bounds on the ATE, width exactly 1 | Point value. The sign is never identified |
| Causal DAG with latent variables + P(observed) | P(y given do(x)) iff the do-calculus derives it; the ID algorithm decides and outputs the formula. Do-calculus is complete for (conditional) interventional distributions ([Shpitser–Pearl 2006, arXiv:1206.6876](https://arxiv.org/abs/1206.6876)) | X → Y with a latent confounder X ↔ Y and no mediator or covariate (the "bow" graph). With a mediator M shielded from the confounder, the front-door formula identifies it |
| Binary instrument Z + independence, exclusion, relevance, **monotonicity** (no defiers) | Wald ratio = LATE for compliers ([Imbens–Angrist 1994, Econometrica 62(2), 467–475](https://econpapers.repec.org/RePEc:ecm:emetrp:v:62:y:1994:i:2:p:467-75)) | The ATE, and the effect for always- or never-takers. Without monotonicity only bounds |
| IV with covariates, 2SLS with a misspecified first stage | Weighted average of conditional LATEs, where weights can be **negative** under weak monotonicity ([Słoczyński, arXiv:2011.06695](https://arxiv.org/abs/2011.06695)) | A causal interpretation of the 2SLS coefficient without saturation or rich covariates |

- **Estimation after identification.** Plug-in ML for nuisances biases the target. Double/debiased ML uses a Neyman-orthogonal score plus K-fold cross-fitting and gives √n-normal, near-unbiased estimates with valid CIs ([Chernozhukov et al. 2018, arXiv:1608.00060](https://arxiv.org/abs/1608.00060)). The usual sufficient condition is that the product of the nuisance L² rates is o(n^{−1/2}), for example each o(n^{−1/4}).
- **Discriminating check.** Before estimating, state the estimand as a functional of the observed law and verify it on a simulated structural model with known effect. Two structural models that agree on the observed law and disagree on the estimand prove non-identifiability.

## Seeded self-checks

Each check states the guarantee, simulates with a fixed seed and asserts the outcome within a Monte Carlo tolerance (about 3 standard errors). For a real procedure, raise reps until the tolerance is below the gap you claim, and report the seed, reps and standard error.

```python
# (a) Coverage of the percentile bootstrap for a mean (smooth functional): near nominal.
# (b) Bootstrap failure for the maximum of U(0, theta): the resampled max equals the sample
#     max with probability 1 - (1 - 1/n)^n -> 1 - 1/e = 0.632, while n(theta - max)/theta
#     has a continuous Exp(1) limit. Any bootstrap interval for theta built this way undercovers.
import numpy as np
rng = np.random.default_rng(4)
n, B, reps = 100, 1000, 1000
cov_mean = cov_max = 0
ties = []
for _ in range(reps):
    x = rng.exponential(1.0, n)                          # true mean 1
    idx = rng.integers(0, n, (B, n))
    m = x[idx].mean(axis=1)
    lo, hi = np.quantile(m, [0.025, 0.975])
    cov_mean += lo <= 1.0 <= hi
    u = rng.uniform(0, 1, n)                             # theta = 1
    mx = u[idx].max(axis=1)
    ties.append(np.mean(mx == u.max()))
    # basic bootstrap upper limit for theta: 2*max - q_0.05 of the bootstrap max
    cov_max += 1.0 <= 2 * u.max() - np.quantile(mx, 0.05)
cov_mean /= reps; cov_max /= reps
atom = 1 - (1 - 1 / n) ** n
print(cov_mean, cov_max, round(np.mean(ties), 3), round(atom, 3))  # 0.937 0.802 0.633 0.634
assert abs(cov_mean - 0.95) < 0.025                      # MC sd 0.007; skewness costs ~1% at n = 100
assert cov_max < 0.9 and abs(np.mean(ties) - atom) < 0.01   # nominal 0.95
```

```python
# Benjamini-Hochberg on independent p-values: FDR <= (m0/m) q, not just q; FWER is not controlled.
import numpy as np
from scipy import stats
rng = np.random.default_rng(5)
m, m1, q, reps = 200, 40, 0.1, 4000
fdp, fwer, fdp_by = [], 0, []
for _ in range(reps):
    z = rng.standard_normal(m); z[:m1] += 3.0           # first m1 hypotheses are false nulls
    p = stats.norm.sf(z)
    rej = stats.false_discovery_control(p, method='bh') <= q
    v, r = rej[m1:].sum(), max(rej.sum(), 1)
    fdp.append(v / r); fwer += v > 0
    rej_by = stats.false_discovery_control(p, method='by') <= q
    fdp_by.append(rej_by[m1:].sum() / max(rej_by.sum(), 1))
fdr, bound = np.mean(fdp), (m - m1) / m * q
print(round(fdr, 4), bound, fwer / reps, round(np.mean(fdp_by), 4))  # 0.0787 0.08 0.92775 0.0131
assert abs(fdr - bound) < 0.005                          # BH is exact at m0 q / m under independence
assert fwer / reps > 0.5 and np.mean(fdp_by) < fdr
```

At real sizes (m ~ 10⁶ tests, n ~ 10⁴ resamples) the same checks stay cheap if vectorized. A 2-sigma agreement on one seed does not establish a guarantee; it can refute one.
