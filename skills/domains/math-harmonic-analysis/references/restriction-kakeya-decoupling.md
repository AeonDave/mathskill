# Restriction, Kakeya, decoupling, Bochner–Riesz, local smoothing, uncertainty

Status lines below were read on 2026-12-09 from arXiv abstracts; re-check arXiv (listing sorted by date) before citing an exponent as the current record or claiming an improvement.

## Implication chain: attack the weakest statement that suffices
Local smoothing (d+1) ⇒ Bochner–Riesz (d) ⇒ restriction (d) (Tao 1999) ⇒ Kakeya maximal (d) ⇒ Kakeya set dimension (d). Decoupling is a separate square-function-type tool; the restriction conjecture for the paraboloid in R^d implies ℓ^p decoupling for the paraboloid in R^{2d−1} ([arXiv 2503.14276, 2025](https://arxiv.org/abs/2503.14276)). A counterexample to a weaker statement (a Kakeya set of dimension < d) would kill everything upstream; a Kakeya bound alone does not give restriction.

## Restriction (extension) conjecture
Statement: for a compact C^2 hypersurface S ⊂ R^d with nonvanishing Gaussian curvature, ‖Ef‖_{L^p(R^d)} ≲ ‖f‖_{L^∞(S)} for all p > 2d/(d−1), E the extension operator ĝ dσ.

| d | Range proved | Source (check for newer) |
|---|---|---|
| 2 | full conjecture | Fefferman 1970, Zygmund 1974 |
| any, L^2 data | L^2(S) → L^p iff p ≥ 2(d+1)/(d−1) (Stein–Tomas; Knapp cap shows sharpness) | classical |
| 3 | p > 3.25, positive second fundamental form, polynomial partitioning | [Guth, arXiv 1407.1916](https://arxiv.org/abs/1407.1916) (2014; JAMS 2016) |
| 3 | p > 22/7 ≈ 3.143; implies Wolff's 5/2 hairbrush bound | [Wang–Wu, arXiv 2411.08871](https://arxiv.org/abs/2411.08871) (2024) |
| ≥ 4 | weak k-linear estimates, sharp in k and n, give improved ranges | [Guth, arXiv 1603.04250](https://arxiv.org/abs/1603.04250) (2016); Wang–Wu above also improve d ≥ 4 |

Method map: bilinear/multilinear restriction (Bourgain–Guth reduction) → polynomial partitioning (cell/wall dichotomy, transverse vs tangent tubes) → two-ends Furstenberg estimates plus refined decoupling (Wang–Wu pose a two-ends Furstenberg conjecture that implies restriction and prove it in the plane). Data in L^∞ vs L^q: state which; L^2-data bounds stop at Stein–Tomas. The finite-field analogue is a different problem (`math-additive-combinatorics`).

## Kakeya
- R^2: dimension 2 (Davies 1971); the maximal conjecture holds (Córdoba 1977).
- R^3: every Kakeya set has Minkowski and Hausdorff dimension 3 ([Wang–Zahl, arXiv 2502.17655](https://arxiv.org/abs/2502.17655), Feb 2025), via volume estimates for unions of δ-tubes not concentrated in convex sets. Expositions: [Bourbaki survey, arXiv 2604.03416](https://arxiv.org/abs/2604.03416); [streamlined proof, arXiv 2601.14411](https://arxiv.org/abs/2601.14411). The abstract claims the set statement: check the paper before asserting the R^3 Kakeya *maximal* conjecture or a restriction consequence. Refereed status: re-check.
- R^d, d ≥ 4: open. Finite fields: Dvir's polynomial method (`math-additive-combinatorics`) does not transfer to R^d directly; that transfer is the documented dead end that led to polynomial partitioning.

## Decoupling
- **ℓ^2 decoupling** ([Bourgain–Demeter, arXiv 1403.5335](https://arxiv.org/abs/1403.5335); Ann. of Math. 2015): for compact hypersurfaces with positive definite second fundamental form, and for the cone. For the paraboloid in R^d and Fourier support in its δ-neighbourhood split into δ^{1/2}-caps θ: ‖f‖_p ≲_ε δ^{−ε}(Σ_θ ‖f_θ‖_p²)^{1/2} for 2 ≤ p ≤ 2(d+1)/(d−1). Consequences in the abstract: discrete restriction and Strichartz estimates on rational and irrational tori up to N^ε losses; lattice points on spheres.
- **Moment curve → Vinogradov.** Decoupling for (t, t², …, t^k) at p = k(k+1) gives the main conjecture J_{s,k}(X) ≪_ε X^{s+ε} + X^{2s−k(k+1)/2+ε} for k ≥ 4 ([Bourgain–Demeter–Guth, arXiv 1512.01565](https://arxiv.org/abs/1512.01565); Ann. of Math. 2016); k = 3 is Wooley's efficient congruencing. Route the number-theoretic use (Waring, Weyl sums, zero-density) to `math-analytic-number-theory`.
- Trust: the δ^{−ε} (N^ε) constants come from induction on scales and are not usable for explicit numerical bounds. Decoupling is sharp only for ℓ^2 sums at the critical p; for p beyond the critical exponent the loss is polynomial (Knapp-type examples).

## Bochner–Riesz
Conjecture: S^λ f = (m_λ f̂)^∨, m_λ(ξ) = (1−|ξ|²)_+^λ, bounded on L^p(R^d) iff λ > max(d|1/p − 1/2| − 1/2, 0). Proved for d = 2 (Carleson–Sjölin 1972). λ = 0 is the ball multiplier, unbounded for p ≠ 2 (Fefferman 1971). For d ≥ 3 open; polynomial partitioning gives the sharp L^p range for Hörmander-type oscillatory integral operators with positive-definite phase ([Guth–Hickman–Iliopoulou, arXiv 1710.10349](https://arxiv.org/abs/1710.10349), 2017), the source of the current partial Bochner–Riesz ranges. Warning: that sharp range for general oscillatory operators is strictly smaller than the Bochner–Riesz conjecture (Bourgain's curved Kakeya examples), so this route alone cannot finish the conjecture.

## Local smoothing
Conjecture (spatial dim n): for p ≥ 2n/(n−1), ‖e^{it√−Δ}f‖_{L^p(R^n×[1,2])} ≲ ‖f‖_{W^{s,p}} for every s > (n−1)(1/2 − 1/p) − 1/p. For n = 2 it is a theorem: p ≥ 4, s > 1/2 − 2/p ([Guth–Wang–Zhang, arXiv 1909.10693](https://arxiv.org/abs/1909.10693), 2019; Ann. of Math. 2020, Thm 1.2). For n ≥ 3 decoupling gives p ≥ 2(n+1)/(n−1) (Bourgain–Demeter) and k-broad/FIO methods improve that range ([Gao–Liu–Miao–Xi, arXiv 2108.06870](https://arxiv.org/abs/2108.06870), 2021; [Gan–He–Li–Wu, arXiv 2502.05973](https://arxiv.org/abs/2502.05973), 2025; [Wang, arXiv 2609.34675](https://arxiv.org/abs/2609.34675), 2026). A Nov 2026 preprint ([Wang, arXiv 2611.30274](https://arxiv.org/abs/2611.30274)) presents a proof of the full conjecture via quaternionic Monge–Ampère equations; its status was not checked here — read it before calling the problem open or solved.

## Fourier uncertainty principles
| Principle | Exact statement | Status |
|---|---|---|
| Benedicks–Amrein–Berthier; Nazarov (d=1) | f and f̂ supported on finite-measure sets ⇒ f = 0; quantitatively ‖f‖_2² ≤ Ce^{C|S||Σ|}(‖f‖²_{L²(S^c)} + ‖f̂‖²_{L²(Σ^c)}) | theorem (Nazarov 1993; Jaming in d ≥ 1 with a different exponent) |
| Hardy | with f̂(ξ) = ∫f(x)e^{−2πixξ}dx: |f| ≲ e^{−πax²}, |f̂| ≲ e^{−πbξ²}: ab > 1 ⇒ f = 0; ab = 1 ⇒ f is a multiple of a Gaussian | theorem |
| Bourgain–Clozel–Kahane (2010), +1 sign | f, f̂ real, integrable, f(0) ≤ 0, f̂(0) ≤ 0, f ≥ 0 for |x| ≥ r₁, f̂ ≥ 0 for |ξ| ≥ r₂ ⇒ r₁r₂ ≥ c_d > 0 | sharp constant r₁r₂ ≥ 2 only in d = 12 ([Cohn–Gonçalves, arXiv 1712.04438](https://arxiv.org/abs/1712.04438)); "no sharp bound known, or even conjectured, in any other dimension" (their abstract, 2017); high-d lower bound improved in [arXiv 2505.15994](https://arxiv.org/abs/2505.15994) (2025) |
| −1 sign (Cohn–Gonçalves) | same with the sign pattern of the Cohn–Elkies linear program | tied to sphere-packing LP bounds; expect sharpness exactly where the LP bound is sharp (d = 8, 24 via the Viazovska and CKMRV functions); read the paper's theorems before citing — `math-discrete-geometry` |
| Generalised sign uncertainty | Fourier and Dini series, Hilbert transform, discrete Fourier and Hankel transforms, spherical harmonics, Jacobi polynomials | [Gonçalves–Oliveira e Silva–Ramos, arXiv 2003.10771](https://arxiv.org/abs/2003.10771) (2020); numerics there are evidence, not bounds |

A numerically optimised test function for a sign-uncertainty or LP problem proves only the bound it attains (upper bound on the optimal r₁r₂ or on the LP value); a lower bound needs a dual certificate. Write both sides with the normalization f̂(ξ) = ∫ f(x)e^{−2πi⟨x,ξ⟩}dx, under which Cohn–Gonçalves state r₁r₂ ≥ 2.
