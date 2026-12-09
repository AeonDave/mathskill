# Simulation that can support a probability claim

## What a simulation can and cannot say

- A Monte Carlo estimate supports "p ∈ [L, U] at confidence 1 − α, under the model and the generator", never "p = value" and never a proof. To state a probability as a theorem, compute it exactly (rational arithmetic, transfer matrices, generating functions) or bound it with explicit constants (`limit-theorems-and-concentration.md`).
- Report, with every simulated number: estimator, n (and effective n), interval method and level, seed, generator and library version, and the model code. Without the interval the number is a point with unknown error.
- Zero hits in n independent trials gives the exact one-sided bound p ≤ 1 − α^{1/n} ≈ 3/n at 95% ("rule of three"); it does not show p = 0, and for p ≈ 10⁻⁹ plain Monte Carlo needs ~10¹⁰ draws: switch to rare-event methods.

## Intervals for iid output

| Output | Interval | Pitfall |
|---|---|---|
| Bernoulli hits k of n | Clopper–Pearson `scipy.stats.binomtest(k, n).proportion_ci(confidence_level, method="exact")`; Wilson `method="wilson"` | Wald p̂ ± z√(p̂(1−p̂)/n) undercovers badly for small np and is degenerate at k = 0 |
| Mean with finite variance | p̂ ± z_{1−α/2} s/√n | Asymptotic; coverage error O(n^{−1/2}) for skewed output. For a guaranteed interval with bounded output use Hoeffding or empirical-Bernstein (Maurer–Pontil 2009) |
| Heavy-tailed output (infinite variance) | None from the CLT | The sample variance is unstable, the interval meaningless; detect with a tail-index plot or by doubling n and watching s jump |
| Quantile | Order-statistic binomial interval | Bootstrap intervals (`scipy.stats.bootstrap`) are asymptotic and fail for extremes and non-smooth functionals |

## Correlated output (MCMC, time series)

- The variance of the mean is σ²τ_int/n with τ_int = 1 + 2Σ_{k≥1} ρ_k; the iid formula underestimates the error by √τ_int (√19 ≈ 4.4 for AR(1) with φ = 0.9, example below).
- Estimate τ_int by batch means (batch length ≫ τ_int; 20–50 batches) or Geyer's initial-positive/monotone sequence; naive truncated autocorrelation sums are biased and noisy. ESS = n/τ_int.
- Rank-normalized split-R̂ and bulk/tail ESS ([Vehtari–Gelman–Simpson–Carpenter–Bürkner, arXiv:1903.08008](https://arxiv.org/abs/1903.08008), Bayesian Analysis 2021) recommend R̂ < 1.01 across at least 4 chains and ESS > 400; the classical Gelman–Rubin R̂ misses heavy tails and unequal variances (their abstract). ArviZ `az.rhat`, `az.ess` implement them (doc-verified, not run here).
- Limits: all diagnostics are computed from the samples you have. A multimodal target whose chains never left one mode passes every diagnostic. Only a proved mixing bound (`stochastic-processes.md`) or exact sampling certifies the law; burn-in chosen from a trace plot certifies nothing.

## Exact sampling

- Coupling from the past (Propp–Wilson 1996, Random Structures Algorithms 9): run coupled chains from time −T for doubling T, reusing the same randomness for the overlapping times, until all starts coalesce at time 0; the state is an exact stationary draw. Running forward until coalescence is biased; regenerating fresh randomness when T doubles is biased.
- Monotone CFTP needs a monotone update with top and bottom states: Ising/ferromagnetic random-cluster (heat bath), attractive spin systems, some queueing models. Antiferromagnets and hard-core models need bounding chains. Fill's algorithm is interruptible (no bias from impatience); CFTP is not: aborting long runs biases the output.
- Exact simulation of SDE paths without discretization: Beskos–Roberts exact algorithm for one-dimensional diffusions reducible to unit diffusion coefficient with bounded-type drift conditions.

## Rare events

- Importance sampling: the estimator E_q[f p/q] is unbiased, but its variance can be infinite while the sample variance looks small (the heavy-weight samples have not appeared yet). With a target ν and proposal μ, a sample of size about exp(D(ν‖μ)) is necessary and sufficient ([Chatterjee–Diaconis, arXiv:1511.01437](https://arxiv.org/abs/1511.01437)): the variance-based ESS = (Σw)²/Σw² can look healthy below that size.
- Exponential tilting to the large-deviation dominating point is asymptotically efficient for light-tailed sums over half-spaces (Siegmund 1976); for unions of half-spaces or non-convex rare sets a single tilt can have exponentially worse variance than plain MC (Glasserman–Wang 1997): use a mixture of tilts, one per dominating point. Heavy tails: use conditional MC (Asmussen–Kroese) instead of tilting.
- Splitting / subset simulation / adaptive multilevel splitting need a good importance function; their variance claims are asymptotic.

## Generators and reproducibility

- numpy: `np.random.default_rng(seed)` returns a `Generator` on PCG64. The policy guarantees the same stream only for the same bit generator, seed, call sequence, argument shapes, numpy build and machine; `default_rng` may change its bit generator, and `rng.random()` five times need not equal `rng.random(5)`. The legacy `RandomState` (MT19937) has the strictest version-to-version guarantee ([numpy compatibility policy](https://numpy.org/doc/stable/reference/random/compatibility.html), NEP 19, read for numpy 2.5 on 2026-12-09). For long-term reproducibility pin the bit generator class (`Generator(PCG64(seed))`) and the numpy version, and store the outputs that matter.
- Parallel streams: `SeedSequence(seed).spawn(k)` or `rng.spawn(k)`; never seed workers with seed + i of a weak generator or share one generator across processes.
- Python's `random` is MT19937, not for cryptographic use; sampling with `random.sample` over huge ranges and `numpy.random.choice` without replacement have different algorithms and streams. Quasi-Monte Carlo (`scipy.stats.qmc`) error bars need randomized QMC and independent replicates; a single Sobol sequence has no CLT interval.

## Seeded checks against exact values

```python
import numpy as np
from fractions import Fraction
from scipy.stats import binomtest, norm

# Exact P(sum of 10 fair dice >= 45) by convolution, then a seeded Monte Carlo check.
dist = {0: Fraction(1)}
for _ in range(10):
    new = {}
    for s, w in dist.items():
        for f in range(1, 7):
            new[s + f] = new.get(s + f, 0) + w / 6
    dist = new
exact = float(sum(w for s, w in dist.items() if s >= 45))          # 0.038995
rng = np.random.default_rng(12345)              # record numpy version + seed with the result
n = 400_000
hits = int((rng.integers(1, 7, size=(n, 10)).sum(axis=1) >= 45).sum())
ci = binomtest(hits, n).proportion_ci(confidence_level=0.999, method="exact")   # Clopper-Pearson
assert ci.low <= exact <= ci.high               # run: [0.038094, 0.040113]

# Correlated output: AR(1), phi = 0.9, mean 0; iid SE too small by sqrt((1+phi)/(1-phi)) = 4.36.
phi, m = 0.9, 200_000
e = rng.standard_normal(m); x = np.empty(m); x[0] = e[0] / np.sqrt(1 - phi**2)
for i in range(1, m):
    x[i] = phi * x[i - 1] + e[i]
naive_se = x.std(ddof=1) / np.sqrt(m)
bm = x.reshape(50, -1).mean(axis=1)            # 50 batches of length 4000 >> tau_int = 19
bm_se = bm.std(ddof=1) / np.sqrt(50)
assert 3.0 < bm_se / naive_se < 6.0             # run: 3.92
assert abs(x.mean()) < 3.5 * bm_se

# Rare event P(Z > 5) = 2.87e-7: plain MC with 1e5 draws sees nothing; tilting to N(5, 1) works.
assert (rng.standard_normal(100_000) > 5).sum() == 0
y = rng.standard_normal(100_000) + 5.0
w = np.exp(-5.0 * y + 12.5) * (y > 5)            # likelihood ratio phi(y)/phi(y - 5)
est, se = w.mean(), w.std(ddof=1) / np.sqrt(len(w))
assert abs(est - norm.sf(5)) < 4 * se and se / est < 0.01
```

Run 2026-12-09, numpy 2.5.1, scipy 1.18.1. The assertions hold for this seed; a different seed fails the 99.9% interval about once in a thousand runs, which is what the interval means. Scale: vectorize in blocks of 10⁶–10⁷ draws and accumulate counts; the interval width shrinks as n^{−1/2}, so each extra digit costs 100× more draws.
