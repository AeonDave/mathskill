---
name: mathematical-statistics
description: "Decide what a statistical procedure guarantees and under which assumptions (finite-sample, asymptotic or none): optimality and minimax lower bounds, testing and multiple testing, conformal, high-dimensional and nonparametric rates, bootstrap, Bayesian asymptotics, post-selection and causal identification."
license: MIT
metadata:
  author: AeonDave
---

# Mathematical Statistics

## Triage by inference task

| Task | Procedure | Exact assumptions | Guarantee | Load |
|---|---|---|---|---|
| Is my estimator optimal | Cramér–Rao, Hájek–Le Cam convolution and local asymptotic minimax | Regular (QMD/LAN) model, regular estimator | Asymptotic, local; superefficiency on a null set | testing |
| Lower bound on a rate | Le Cam two-point, Assouad, Fano with a packing | Bounded KL/χ²/TV between hypotheses | Finite-sample minimax bound, up to constants | testing |
| Test a nested parametric hypothesis | LRT with Wilks χ²_k | Interior true value, identifiability, regularity | Asymptotic; fails at boundaries and singularities | testing |
| Test in an irregular model (mixture, boundary) | Split LRT (universal inference) | iid, computable likelihood | Finite-sample; conservative | testing |
| Many hypotheses | Holm (FWER), BH (FDR), BY, e-BH | BH: independence or PRDS; BY and e-BH: any dependence | Finite-sample | testing |
| Model-free two-sample/independence test | Permutation test, `scipy.stats.permutation_test` | Exchangeability under H0 | Finite-sample exact, p = (1+b)/(1+B) | testing |
| Prediction interval for any black-box model | Split/full conformal | Exchangeable data, symmetric fit | Finite-sample marginal coverage, never conditional | testing |
| Sparse regression, p ≫ n | Lasso, Dantzig; debiased lasso for CIs | RE/compatibility for rates; irrepresentability + beta-min for support | Non-asymptotic oracle inequalities | high-dim |
| Covariance or PCA with p/n not small | Marchenko–Pastur, BBP, nonlinear shrinkage | p/n → γ > 0 | Asymptotic in proportional limit | high-dim |
| Smooth function estimation, adaptivity, bands | Kernel/wavelet/Lepski; Assouad for the rate | Hölder/Sobolev class, smoothness known or not | Minimax rate; honest adaptive bands need self-similarity | high-dim |
| Interval for a functional by resampling | Bootstrap (percentile, basic, BCa), m-out-of-n | Hadamard-differentiable functional, non-degenerate limit | Asymptotic; fails at extremes, kinks, heavy tails | bootstrap |
| Posterior as a confidence set | Bernstein–von Mises | Fixed d, LAN, prior positive and continuous at θ₀ | Asymptotic; n ≫ d² in recent high-d versions | bootstrap |
| Causal effect from observational data | do-calculus/ID algorithm; IV; potential outcomes + DML | The graph or unconfoundedness, positivity; IV: exclusion, monotonicity | Identification is exact or absent; estimation asymptotic | bootstrap |

Siblings, optional: `probability-theory` (concentration, rates in limit theorems, simulation error bars, MCMC diagnostics), `mathematical-modeling` (calibrating mechanistic models), `optimization`, `functional-analysis` (RKHS).

## Trust flags

- **p-values under misspecification.** Under misspecification the MLE targets the KL projection with sandwich variance J⁻¹KJ⁻¹, not J⁻¹ (van der Vaart 1998, Ch. 5), so Wald and LRT χ² calibrations break. Use sandwich (robust) standard errors, a permutation test whose null is exchangeability, or the split LRT ([Wasserman–Ramdas–Balakrishnan 2020, arXiv:1912.11436](https://arxiv.org/abs/1912.11436)).
- **Bootstrap.** It is consistent for smooth functionals with a non-degenerate limit only. Known failures: n(θ − X₍ₙ₎), |X̄| at μ = 0, degenerate U-statistics and the mean with infinite variance ([Bickel–Götze–van Zwet 1997, §2.3, Examples 3–6](https://www3.stat.sinica.edu.tw/statistica/oldpdf/A7n11.pdf)). The m-out-of-n bootstrap with m = o(n) repairs these to first order. `scipy.stats.bootstrap` defaults to `method='BCa'` with `n_resamples=9999` and still returns an asymptotic interval.
- **Boundary.** With θ₀ on the boundary of Θ, the MLE is not asymptotically normal and the LRT limit is a χ̄² mixture determined by the tangent cone. For one constrained coordinate it is ½χ²₀ + ½χ²₁, whose 5% cut-off is 2.706, not 3.841 ([Drton 2009, arXiv:math/0703360](https://arxiv.org/abs/math/0703360)). Singular points such as mixture orders or factor rank give non-χ² limits.
- **Post-selection.** A CI computed after choosing the model on the same data is invalid, and the conditional law of a post-selection estimator cannot be estimated uniformly ([Leeb–Pötscher, arXiv:math/0702703](https://arxiv.org/abs/math/0702703)). Valid: sample splitting or data fission, PoSI ([Berk et al. 2013](https://arxiv.org/abs/1306.1059)), conditional selective inference ([Lee–Sun–Sun–Taylor 2016](https://arxiv.org/abs/1311.6238)) and the debiased lasso.
- **Conformal.** Coverage is marginal, averaged over test points and calibration data. Distribution-free conditional coverage is impossible without infinite-length intervals ([Barber et al. 2021, arXiv:1903.04684](https://arxiv.org/abs/1903.04684)). Under drift (independent points), plain conformal has a coverage gap of at most twice the average TV distance from the data to the test-point law; the weighted variant by 2ΣᵢwᵢTV(Zᵢ,Zₙ₊₁)/(1+Σᵢwᵢ), small when the weight sits on recent points ([Barber et al. 2023, arXiv:2202.13415](https://arxiv.org/abs/2202.13415)).
- **"Optimal" claims.** Minimax optimality holds up to constants over a stated class, and adaptation can cost a log factor. Name the class, the loss and the lower-bound method.

## Load on demand

- Load [estimation-and-testing.md](references/estimation-and-testing.md) when proving efficiency or a minimax lower bound, testing with likelihood ratios at a boundary, controlling FWER/FDR, building a permutation test or a conformal set.
- Load [high-dimensional-and-nonparametric.md](references/high-dimensional-and-nonparametric.md) when p grows with n, analysing the lasso, covariance spectra, interpolation and double descent, nonparametric rates and adaptivity, RKHS/MMD arguments, Wasserstein estimation or a differential-privacy constraint.
- Load [bootstrap-bayes-causal.md](references/bootstrap-bayes-causal.md) when trusting a bootstrap interval, a posterior credible set or an MCMC run, deciding whether a causal effect is identifiable, or checking a coverage or FDR claim by seeded simulation.
