# High-dimensional and nonparametric inference

Each section gives the condition a theorem needs and the shortcut that fails without it. The SciPy 1.18.1 calls below were run; glmnet, scikit-learn, POT and the conformal and selective-inference packages were not installed locally or in the lab and are not used here.

## Sparse regression (y = Xβ + σε, β s-sparse, p ≫ n)

| Goal | Condition on X | Result | Fails without it |
|---|---|---|---|
| Prediction and ℓ₁/ℓ₂ estimation | Restricted eigenvalue RE(s) or compatibility on the cone ‖Δ_{Sᶜ}‖₁ ≤ 3‖Δ_S‖₁; λ ≍ σ√(log p/n) | ‖β̂−β‖₂² ≲ sσ² log p/(nκ²), ‖β̂−β‖₁ ≲ sσ√(log p/n)/κ²; lasso and Dantzig satisfy parallel oracle inequalities ([Bickel–Ritov–Tsybakov 2009, arXiv:0801.1095](https://arxiv.org/abs/0801.1095)) | Highly correlated columns: κ → 0 and the bound is void, though prediction can still be fine ("slow rate" ‖β‖₁σ√(log p/n) without RE) |
| Exact support recovery (sign consistency) | Irrepresentable: ‖X_{Sᶜ}ᵀX_S(X_SᵀX_S)⁻¹ sign(β_S)‖_∞ ≤ 1−η, plus beta-min, min|β_j| ≫ λ√s or similar | "Almost necessary and sufficient" for the lasso to select the true model ([Zhao–Yu 2006, JMLR 7](https://www.jmlr.org/papers/v7/zhao06a.html)) | Irrepresentability fails easily under correlation. RE can hold while support recovery fails, so do not infer the support from a good ℓ₂ rate |
| Sample size for support recovery, Gaussian design | Uniform Gaussian ensemble | Sharp threshold n = 2 s log(p−s) + s + 1: above it recovery succeeds w.p. → 1, below it fails ([Wainwright 2009, arXiv:math/0605740](https://arxiv.org/abs/math/0605740)) | The constant changes with the covariance (θ_ℓ ≤ θ_u in general) |
| Confidence interval for β_j | Debiased/desparsified lasso: β̂ + M̂Xᵀ(y − Xβ̂)/n with M̂ a node-wise lasso or QP inverse | √n-normal and semiparametrically efficient under sparsity of β (s = o(√n/log p)) and of the precision matrix ([van de Geer et al. 2014, arXiv:1303.0518](https://arxiv.org/abs/1303.0518); [Javanmard–Montanari 2014, arXiv:1306.3171](https://arxiv.org/abs/1306.3171)) | A naive CI from the lasso or from OLS on the lasso-selected set is post-selection invalid (see the router's trust flags) |

The minimax rate over s-sparse vectors is of order σ² s log(ep/s)/n (Fano on a constant-weight packing; see [estimation-and-testing.md](estimation-and-testing.md)). The lasso attains it up to log factors under RE, so "the lasso is optimal" needs RE stated.

## Random-matrix effects on covariance estimation (p/n → γ ∈ (0,∞))

- **Marchenko–Pastur.** With Σ = I the spectrum of the sample covariance S spreads over [(1−√γ)², (1+√γ)²], so the eigenvalues of S are not consistent for those of Σ even though each entry of S is. S is singular when p > n.
- **Spiked model (BBP).** With one spike ℓ above 1, the top sample eigenvalue separates from the bulk only if ℓ > 1 + √γ, and then converges to ℓ(1 + γ/(ℓ−1)). Below the threshold the spike is undetectable from the top eigenvalue and the sample eigenvector is asymptotically orthogonal to the truth. The phase transition is proved for complex Gaussian data in [Baik–Ben Arous–Péché 2005, arXiv:math/0403022](https://arxiv.org/abs/math/0403022). A seeded run with γ = 0.5 (threshold 1.707) gave a top eigenvalue of 2.901 for ℓ = 1.5 (bulk edge 2.914) and 3.801 for ℓ = 3 (prediction 3.75).
- **Consequence.** PCA, Hotelling T², LDA and Markowitz weights built on S are biased in the proportional regime. Use shrinkage or structural assumptions (sparsity, banding, factor models) and prove a rate under that assumption.

```python
# Marchenko-Pastur: identity covariance, p/n = 0.5. The top sample eigenvalue sits near
# (1 + sqrt(0.5))^2 = 2.914 and the bottom near (1 - sqrt(0.5))^2 = 0.086, not near 1.
import numpy as np
rng = np.random.default_rng(3)
n, p = 2000, 1000
X = rng.standard_normal((n, p))
ev = np.linalg.eigvalsh(X.T @ X / n)
g = p / n
print(round(ev.max(), 3), round(ev.min(), 3), round((1 + g**0.5)**2, 3))  # 2.884 0.091 2.914
assert abs(ev.max() - (1 + g**0.5)**2) < 0.05 and abs(ev.min() - (1 - g**0.5)**2) < 0.02
```

## Interpolation, double descent, benign overfitting

- **Ridgeless least squares, isotropic features.** Take xᵢ ~ N(0, I_p), ‖β‖² = r², noise σ² and γ = p/n. The min-norm estimator has asymptotic risk σ²γ/(1−γ) for γ < 1 and r²(1 − 1/γ) + σ²/(γ−1) for γ > 1. The risk diverges at γ = 1 and descends again past it ([Hastie–Montanari–Rosset–Tibshirani 2022, Ann. Statist., arXiv:1903.08560](https://arxiv.org/abs/1903.08560)). A seeded run with n = 200 gave 0.247 against 0.25 (γ = 0.5) and 0.757 against 0.75 (γ = 2) for r² = 1, σ² = 0.25. In this isotropic model, optimally tuned ridge beats every interpolator. Double descent shows that the classical U-curve is incomplete; it does not show that interpolation is optimal.
- **Benign overfitting.** Define r_k(Σ) = Σ_{i>k}λᵢ/λ_{k+1}, R_k(Σ) = (Σ_{i>k}λᵢ)²/Σ_{i>k}λᵢ² and k* = min{k : r_k ≥ bn}. Then the variance term of the min-norm interpolator is of order σ²(k*/n + n/R_{k*}), with high probability and with matching lower bounds ([Bartlett–Long–Lugosi–Tsigler 2020, PNAS, arXiv:1906.11300, Thm 4](https://arxiv.org/abs/1906.11300)). Benign means r₀ = o(n), k*/n → 0 and n/R_{k*} → 0 (sufficient; necessary only with r₀/(n log(1 + r₀)) → 0 in place of the first). It requires many small, slowly decaying eigenvalues, and never holds for isotropic Σ with p ≍ n. The result is for linear regression with sub-Gaussian features; transfer to neural networks is a separate claim.
- **Empirical double descent.** It has been observed across models in [Belkin et al. 2019, PNAS, arXiv:1812.11118](https://arxiv.org/abs/1812.11118). That paper is evidence of the phenomenon, not a theorem.

## Nonparametric rates and adaptivity

- **Rates.** For β-Hölder regression or density in dimension d, the minimax L² risk is n^{−2β/(2β+d)} (lower bound by Assouad in [estimation-and-testing.md](estimation-and-testing.md); [Tsybakov 2009, Ch. 2](https://link.springer.com/book/10.1007/b13794)). Additive or single-index structure, or a low intrinsic dimension of the design, replaces d by the effective dimension. Claim that only with the structural assumption stated.
- **Adaptive estimation.** For L² risk over a Hölder scale, adaptive estimation costs nothing (Lepski's method, wavelet thresholding). Pointwise adaptation costs a log factor, and practical thresholds need calibration ([Spokoiny–Vial 2009, arXiv:0908.3596](https://arxiv.org/abs/0908.3596)).
- **Adaptive confidence sets.** Honest adaptive confidence bands are impossible even for two Hölder balls Σ(r), Σ(s). They exist under a distinguishability (self-similarity type) condition, which is necessary and sufficient ([Hoffmann–Nickl 2011, Ann. Statist., arXiv:1202.5145](https://arxiv.org/abs/1202.5145); [Giné–Nickl 2010, arXiv:1002.4801](https://arxiv.org/abs/1002.4801)). A band "adaptive to unknown smoothness" without such a condition is wrong.

## Kernel methods: facts used in proofs

- **Representer theorem.** A regularized empirical risk over an RKHS H with penalty g(‖f‖_H), g increasing, has a minimizer in span{k(xᵢ,·)}, which reduces the problem to n dimensions.
- **Characteristic kernels.** A bounded continuous strictly positive definite kernel is characteristic, so MMD_k is a metric on probability measures. A bounded continuous translation-invariant kernel on ℝᵈ is characteristic iff its spectral measure has full support: Gaussian and Laplace are, sinc is not. Distinct distributions can still be arbitrarily close in MMD, and metrizing the weak topology needs extra conditions ([Sriperumbudur et al. 2010, JMLR, arXiv:0907.5309](https://arxiv.org/abs/0907.5309)).
- **MMD estimation.** The empirical MMD converges at n^{−1/2}, free of dimension in the rate. The constant and the power against local alternatives degrade with d and the bandwidth. Calibrate the MMD two-sample test by permutation for finite-sample exactness.

## Optimal transport in statistics

| Quantity | Rate from n samples | Source |
|---|---|---|
| E W_p(μ̂_n, μ) on ℝᵈ | n^{−1/d} for d > 2p, n^{−1/(2p)} for d < 2p, n^{−1/(2p)}(log n)^{1/p} at d = 2p; Thm 1 bounds E W_p^p by n^{−p/d}, n^{−1/2}, n^{−1/2}log n, plus a moment term n^{−(q−p)/q} when M_q(μ) < ∞, q > p | [Fournier–Guillin 2015, arXiv:1312.2128](https://arxiv.org/abs/1312.2128) |
| Same, general compact space | Governed by an intrinsic (upper Wasserstein) dimension; multi-scale behaviour at finite n | [Weed–Bach 2019, arXiv:1707.00087](https://arxiv.org/abs/1707.00087) |
| Sinkhorn divergence with regularization ε | n^{−1/2}, constant growing as ε → 0 | [Genevay et al. 2019, arXiv:1810.02733](https://arxiv.org/abs/1810.02733) |
| Smooth transport map | Near-minimax rates with matching lower bound | [Hütter–Rigollet 2021, arXiv:1905.05828](https://arxiv.org/abs/1905.05828) |

So plug-in W₂ in high d suffers the curse of dimension. Entropic OT buys n^{−1/2} at the price of a bias in ε. In one dimension W_p is a quantile-function integral: `scipy.stats.wasserstein_distance([0,1,3],[5,6,8])` returns `5.0`. `scipy.stats.wasserstein_distance_nd` (W₁ in ℝᵈ via an LP) returned `1.0` for the two-point sets {(0,0),(1,1)} and {(1,0),(0,1)}.

## Differential privacy as a constraint

- **Central (ε,δ)-DP mean estimation in ℝᵈ.** The squared ℓ₂ risk gains a privacy term of order d² log(1/δ)/(n²ε²) on top of d/n (fingerprinting lower bound). Regression gains d²/(n²ε²). For sparse problems the effective entropy is min{s log(ed/s), log((e^ε − 1)/δ)} ([Cai–Wang–Zhang, Ann. Statist. 2021, arXiv:1902.04495, v6 abstract](https://arxiv.org/abs/1902.04495)). The ratio of privacy to statistical term is d log(1/δ)/(nε²), so privacy is nearly free only when nε² ≫ d log(1/δ).
- **Local DP.** An ε-locally private channel contracts the symmetrized KL to at most min{4, e^{2ε}}(e^ε − 1)²TV² (their Thm 1): a factor of order (e^ε − 1)² relative to the input KL when ε ≤ 1, not for large ε. Le Cam, Fano and Assouad bounds then give matching rates for mean, multinomial, regression and density estimation ([Duchi–Jordan–Wainwright 2018, JASA, published as "Minimax Optimal Procedures for Locally Private Estimation", arXiv:1302.3203](https://arxiv.org/abs/1302.3203)). In the 1-D mean problem with ε ≤ 1 this acts as replacing n by about nε², a polynomial loss that the central model avoids.
- **Pitfall.** Lower bounds hold for every ε-DP mechanism. An upper bound from a specific mechanism (Laplace, Gaussian, clipping) must account for clipping bias under heavy tails, and its privacy accounting must be composed correctly across adaptive queries.
