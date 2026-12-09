# Optimality, lower bounds, likelihood ratios, multiple testing, permutation and conformal

Chapter locators "vdV n" refer to [van der Vaart, *Asymptotic Statistics*, 1998](https://www.cambridge.org/core/books/asymptotic-statistics/A3C7DAD3F7E66A1FA60E9C8FE132EE1D): Ch. 7 LAN, Ch. 8 efficiency, Ch. 16 likelihood ratio tests, Ch. 25 semiparametric models. "Tsybakov Ch. 2" refers to [*Introduction to Nonparametric Estimation*, 2009, Ch. 2 "Lower bounds on the minimax risk"](https://link.springer.com/book/10.1007/b13794).

## Efficiency: what each bound actually says

| Tool | Hypotheses | Conclusion | Where it stops |
|---|---|---|---|
| Cramér–Rao | Support free of θ; differentiation under the integral; 0 < I(θ) < ∞; **unbiased** estimator | Var ≥ ψ'(θ)²/(nI(θ)) at each n | Biased estimators beat it. U(0,θ): the support moves with θ and Var X₍ₙ₎ = θ²n/((n+1)²(n+2)), which is of order n⁻², so the n⁻¹ "bound" does not apply |
| Chapman–Robbins / Hammersley | Unbiasedness only, no differentiability | Var ≥ sup_h (ψ(θ+h)−ψ(θ))²/χ²(P_{θ+h}‖P_θ) | Still unbiased-only |
| van Trees (Bayesian CR) | Prior with finite Fisher information, vanishing at the boundary | Bound on the Bayes, hence minimax, risk of **any** estimator | Prior-dependent constant |
| LAN (vdV 7) | Quadratic mean differentiability ⇒ log-likelihood ratio = hᵀΔₙ − ½hᵀIh + o_P(1) | Local experiments converge to a Gaussian shift | Fails for moving support, boundaries, singular Fisher information |
| Hájek convolution (vdV 8) | LAN + **regular** estimator | Limit law = N(0, I⁻¹) ∗ (independent noise) | Hodges' estimator is superefficient at one point and not regular; superefficiency is possible only on a Lebesgue-null set |
| Local asymptotic minimax (vdV 8) | LAN; any estimator sequence; bowl-shaped loss | lim inf sup_{‖h‖≤c} risk ≥ E ℓ(N(0,I⁻¹)) | Asymptotic and local only; no finite-n content |
| Semiparametric efficiency (vdV 25) | Pathwise-differentiable functional on a tangent set | Efficient influence function and the variance bound | The bound depends on the model's tangent set; enlarging the model raises it |

"Efficient" without a stated model, loss and locality is not a claim. For finite n use a minimax lower bound.

## Minimax lower bounds (Tsybakov Ch. 2)

Reduce to testing among hypotheses θ₀, …, θ_M separated by 2δ in the loss metric d:

| Method | Construction | Bound |
|---|---|---|
| Le Cam two-point | Two hypotheses, d(θ₀,θ₁) ≥ 2δ | inf max_j P_j(d(θ̂,θ_j) ≥ δ) ≥ (1 − TV(P₀ⁿ,P₁ⁿ))/2; control TV by Pinsker √(KL/2) or by Hellinger. Sharp for functionals (a point value, a linear functional) |
| Fano | M+1 hypotheses, pairwise 2δ-separated, max KL(P_jⁿ‖P₀ⁿ) ≤ β | P(error) ≥ 1 − (β + log 2)/log(M+1); need β ≤ c log M. Pair with a Varshamov–Gilbert packing of 2^{m/8} binary strings at Hamming distance ≥ m/8 |
| Assouad | Hypercube {θ_ω : ω ∈ {0,1}^m}, d(θ_ω,θ_ω') ≥ δ·Hamming(ω,ω') | max_ω E d(θ̂,θ_ω) ≥ (mδ/2)(1 − max_{neighbours} TV). Natural for losses that add over coordinates, such as L² or ℓ₂² |

**Worked rate (Hölder-β regression, L² loss).** Model yᵢ = f(i/n) + σεᵢ, with f in a Hölder ball of radius L. Take m = 1/h bumps f_ω = Σⱼ ωⱼ L h^β φ((x−xⱼ)/h) with φ smooth and compactly supported. Then:
- each coordinate contributes ‖Δf‖₂² = L²h^{2β+1}‖φ‖₂² to the squared separation;
- neighbours differ on about nh design points, so KL ≈ nh·L²h^{2β}‖φ‖²_∞/(2σ²);
- choosing h ≍ n^{−1/(2β+1)} keeps that KL O(1), hence TV ≤ c < 1;
- Assouad then gives risk ≳ m·h^{2β+1} = h^{2β} ≍ n^{−2β/(2β+1)}, which matches the kernel estimator's upper bound.

In dimension d the same construction gives n^{−2β/(2β+d)}. For s-sparse vectors in ℝᵖ, the same Fano argument on a constant-weight packing gives order σ² s log(ep/s)/n. Check the lower bound before claiming that an upper bound is optimal.

## Likelihood ratio tests

- **Wilks (vdV 16).** 2 log Λ ⇝ χ²_{k} needs: the true value interior to both the null and the full parameter set, identifiability, LAN, and nested smooth manifolds. Each fails in common research models.
- **Boundary.** By Chernoff, the limit is the distance from a Gaussian vector to the **tangent cone** of the null (or the alternative) at θ₀. A polyhedral cone gives a χ̄² law Σⱼ wⱼ χ²ⱼ; one-sided in a single coordinate gives ½χ²₀ + ½χ²₁. Singular points (mixture order, factor-analysis rank, reduced-rank models) give non-χ² limits such as minima of χ² variables or Wishart eigenvalue functionals ([Drton 2009, Ann. Statist., arXiv:math/0703360](https://arxiv.org/abs/math/0703360)).
- **Irregular models without a computable limit.** Use the split LRT: estimate θ̂₁ on half D₁ and reject when L_{D₀}(θ̂₁)/sup_{θ∈Θ₀} L_{D₀}(θ) ≥ 1/α. Markov's inequality makes it valid at every n with no regularity; it is conservative and also gives anytime-valid versions ([Wasserman–Ramdas–Balakrishnan 2020, PNAS, arXiv:1912.11436](https://arxiv.org/abs/1912.11436)).

```python
# Wilks fails at a boundary: H0: mu = 0 vs H1: mu >= 0, X_i ~ N(mu, 1).
# LRT = n * max(xbar, 0)^2 -> 0.5*chi2_0 + 0.5*chi2_1 (chi-bar-squared), not chi2_1.
import numpy as np
from scipy import stats
rng = np.random.default_rng(1)
n, reps = 50, 200_000
xbar = rng.standard_normal(reps) / np.sqrt(n)           # sample means under H0
lrt = n * np.maximum(xbar, 0.0) ** 2
naive = np.mean(lrt > stats.chi2.ppf(0.95, 1))           # chi2_1 cut-off 3.841
cbar = stats.chi2.ppf(0.90, 1)                           # mixture 5% cut-off 2.706
exact = np.mean(lrt > cbar)
print(round(naive, 4), round(exact, 4), round(cbar, 3))  # 0.0248 0.0495 2.706
assert abs(naive - 0.025) < 0.002 and abs(exact - 0.05) < 0.002
```

## Multiple testing

| Procedure | Controls | Valid under | Note |
|---|---|---|---|
| Bonferroni, Holm | FWER ≤ α | Any dependence | Holm is uniformly more powerful; not in SciPy, so write it in 3 lines |
| BH step-up at q | FDR = (m₀/m)q exactly | Independent continuous null p-values | `scipy.stats.false_discovery_control(p, method='bh')` returns adjusted p-values |
| BH | FDR ≤ (m₀/m)q | PRDS on the true nulls (Benjamini–Yekutieli 2001, as summarized in the [SciPy docs](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.false_discovery_control.html)) | PRDS covers one-sided tests with positively correlated Gaussian statistics. Two-sided tests under arbitrary correlation are not covered |
| BY | FDR ≤ q | Any dependence (BY 2001 Thm 1.3) | Costs a factor Σᵢ≤ₘ 1/i ≈ log m + 0.58; `method='by'` |
| e-BH | FDR ≤ q | **Any** dependence, no correction | Reject the k̂ largest e-values with e ≥ m/(k̂q) ([Wang–Ramdas 2022, arXiv:2009.02824](https://arxiv.org/abs/2009.02824)) |

- An e-value is E ≥ 0 with E_{H₀}[E] ≤ 1. Averages of e-values are e-values under any dependence. Calibrate p → e with e = κ p^{κ−1}, κ ∈ (0,1) ([Vovk–Wang 2021, arXiv:1912.06116](https://arxiv.org/abs/1912.06116)).
- A nonnegative test supermartingale gives, by Ville's inequality, a test valid under optional stopping and continuous monitoring. A fixed-n p-value checked repeatedly is not valid ([SAVI survey, arXiv:2210.01948](https://arxiv.org/abs/2210.01948)).
- BH does not control FWER: in the seeded instance of [bootstrap-bayes-causal.md](bootstrap-bayes-causal.md) the FWER is 0.93 while the FDR is 0.079.

## Permutation tests

- **Exactness.** If the null law is invariant under a group G of transformations (the randomization hypothesis), the permutation test is exact at every n.
- **Monte Carlo p-value.** With B random permutations, p = (1 + #{T* ≥ T})/(1 + B) is exactly valid. Dropping the +1 understates p by about 1/B and matters after multiplicity correction ([Phipson–Smyth 2010, arXiv:1603.05766](https://arxiv.org/abs/1603.05766)).
- **Wrong null.** The two-sample permutation null is P = Q, not equal means. A difference of means with unequal variances and unequal sample sizes is not even asymptotically level α. A studentized statistic keeps exactness under P = Q and asymptotic validity for the parameter ([Chung–Romano 2013, arXiv:1304.5939](https://arxiv.org/abs/1304.5939)).
- `scipy.stats.permutation_test(data, statistic, permutation_type='independent'|'samples'|'pairings', n_resamples=9999)`. It is exact when `n_resamples` is at least the number of distinct permutations (use `np.inf`). Random runs report the conservative (1+b)/(1+B). A smoke run (SciPy 1.18.1) with sizes 6 and 5 enumerated 462 = C(11,5) splits, and B = 99 gave p = 0.18 = 18/100.

## Conformal prediction

- **Split conformal.** With exchangeable data and n calibration scores, the k = ⌈(n+1)(1−α)⌉-th smallest score gives P(Y ∈ C(X)) ≥ 1−α, and ≤ 1−α + 1/(n+1) when scores are a.s. distinct. The model can be arbitrarily wrong ([Lei et al. 2018, JASA, arXiv:1604.04173](https://arxiv.org/abs/1604.04173)). If (n+1)α < 1 the interval is infinite.
- **Variants.** Full conformal has the same guarantee and needs one refit per candidate y. Jackknife+ guarantees 1−2α in the worst case for symmetric algorithms; the plain jackknife has no guarantee and its coverage can vanish ([Barber et al. 2021, arXiv:1905.02928](https://arxiv.org/abs/1905.02928)).
- **Shift.** Covariate shift with a known likelihood ratio: weighted conformal ([arXiv:1904.06019](https://arxiv.org/abs/1904.06019)). Drift: nonexchangeable conformal, with a gap bounded by TV terms ([arXiv:2202.13415](https://arxiv.org/abs/2202.13415)).
- **Conditional coverage.** Distribution-free conditional coverage forces infinite expected length at non-atomic points ([arXiv:1903.04684](https://arxiv.org/abs/1903.04684)).
- **Conformal p-values for outliers.** They are PRDS, so BH on them controls FDR, marginally over the calibration set ([Bates et al. 2023, arXiv:2104.08279](https://arxiv.org/abs/2104.08279)).

```python
# Split conformal: marginal coverage is exactly ceil((n+1)(1-a))/(n+1) for continuous scores,
# whatever the model; here the model is deliberately wrong (linear fit to a sine).
import numpy as np
rng = np.random.default_rng(2)
n_train, n_cal, alpha, reps = 200, 19, 0.1, 20_000
k = int(np.ceil((n_cal + 1) * (1 - alpha)))              # 18th smallest score
hits = 0
for _ in range(reps):
    x = rng.uniform(-3, 3, n_train + n_cal + 1)
    y = np.sin(2 * x) + rng.standard_t(3, x.size)        # heavy-tailed noise
    b = np.polyfit(x[:n_train], y[:n_train], 1)
    s = np.abs(y[n_train:-1] - np.polyval(b, x[n_train:-1]))
    q = np.sort(s)[k - 1]
    hits += abs(y[-1] - np.polyval(b, x[-1])) <= q
cov = hits / reps
print(cov, k / (n_cal + 1))                              # 0.9021 0.9
assert abs(cov - k / (n_cal + 1)) < 0.007                 # MC sd 0.0021
```

Real-size scaling: the guarantee does not depend on n, the dimension or the model. Larger n_cal only shrinks the 1/(n+1) slack and the variance of the realized coverage, which is Beta-distributed given the calibration set.
