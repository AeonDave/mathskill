# Restriction, Kakeya, decoupling, Bochner–Riesz, local smoothing, uncertainty

## Read the two extension exponents separately

Write E g(x) = ∫ exp(2πi x·ξ)g(ξ) dσ(ξ), data exponent a, output b. For the unit sphere in Rⁿ compare these independent tests.

- Constant data force b > 2n/(n−1) for finite b by stationary phase. A cap of radius r gives size ≳ r^(n−1) on a box of volume ≍ r^(−n−1), forcing b ≥ (n+1)a′/(n−1). For a = 2 **equality works** by [Stein–Tomas, Mattila Theorem 3.1](https://cms.dm.uba.ar/actividades/congresos/cimpa2017/course-notes-mattila.pdf#page=10).
- The [2026 sphere target](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/LocalSmoothing.lean#L107-L118) takes 1 < a ≤ ∞, b finite, both inequalities strict. At n = 3 and b = 7/2 one needs a > 7/3 there. Asking only whether b > 3 would wrongly admit L² data. For other compact smooth surfaces in R³ the [diagonal manuscript](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Diagonal-Fourier-extension-for-positively-curved-surfaces-in-three-dimensions-September-24-2026/build/sections/00-introduction.tex#L9-L27) takes 3 < a = b < ∞ and a definite second fundamental form. A saddle patch misses this hypothesis.

The sphere target uses exp(i x·ξ), so the output norm in the displayed convention picks up (2π)^(−n/b). The six [solution declarations](https://github.com/openai/math/blob/0a7d702ba75d/lean/OAI/Analysis/Fourier/LocalSmoothing/Comparator.lean#L82-L145) identify the precise scope to audit. For formal reliance inspect the imported proofs and run the matching comparator (`math-lean-formalization`). Lean challenge files state the obligations.

## Kakeya densities

The [R⁴ set manuscript](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Every-four-dimensional-Kakeya-set-has-full-Hausdorff-dimension-September-24-2026/build/sections/01-introduction.tex#L8-L21) requires a unit segment in every direction, even for nonmeasurable sets. Full Hausdorff dimension alone gives no uniform control of **partial** tubes. The [R³ maximal argument](https://github.com/openai/math/blob/0a7d702ba75d/preprints/The-Kakeya-maximal-conjecture-in-three-dimensions-September-23-2026/build/sections/introduction.tex#L46-L64) needs a cubic density power beyond the [Wang–Zahl set result](https://arxiv.org/abs/2502.17655). For all n ≥ 2 the [maximal and set targets](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/LocalSmoothing.lean#L120-L132) are separate.

Stress test a bound for δ-separated directions and unit tubes T shaded on Y(T) of volume ≥ λ|T|. The maximal scale asks for

    |⋃ Y(T)| ≳_ε δ^ε λ^n Σ |T|        uniformly for 0 < λ ≤ 1.

Take ≍ δ^(1−n) tubes through the origin and shade only a common ball of radius δ/2. Then λ ≍ δ and Σ |T| ≍ 1. A smaller density exponent fails for small enough ε. A larger one loses a polynomial factor when λ = δ^c, c > 0. Testing only λ fixed misses both.

For a finite incidence computation, assign weights w_T ≥ 0, m = Σ w_T 1_T and B = Σ w_T |Y(T)|. Integrate m over the union. For every τ > 0 this certifies

    |⋃ Y(T)| ≥ (B − ∫(m−τ)₊)/τ.

For fixed weights try positive cell multiplicities as τ (piecewise affine in 1/τ). With unit cells and required mass one each on {0,1,2}, {0,1,3}, {4,5,6}, equal weights give at best 3/2. Weights (1/2,1/2,1) and τ = 1 certify 2, attained by cells 0 and 4. In a voxel model keep cell volumes and certify which cells a tube can occupy. This checks a given family. The optimal bound over weights is the fractional covering LP dual (scale τ to 1). For {0,1},{0,2},{1,2} with unit demands it stops at 3/2, witnessed by half of each cell and weight 1/2 per pair, while whole cells cost 2.

## Decoupling
- **ℓ^2 decoupling** ([Bourgain–Demeter, arXiv 1403.5335](https://arxiv.org/abs/1403.5335); Ann. of Math. 2015): for compact hypersurfaces with positive definite second fundamental form, and for the cone. For the paraboloid in R^d and Fourier support in its δ-neighbourhood split into δ^{1/2}-caps θ: ‖f‖_p ≲_ε δ^{−ε}(Σ_θ ‖f_θ‖_p²)^{1/2} for 2 ≤ p ≤ 2(d+1)/(d−1). Consequences in the abstract: discrete restriction and Strichartz estimates on rational and irrational tori up to N^ε losses; lattice points on spheres.
- **Moment curve → Vinogradov.** Decoupling for (t, t², …, t^k) at p = k(k+1) gives the main conjecture J_{s,k}(X) ≪_ε X^{s+ε} + X^{2s−k(k+1)/2+ε} for k ≥ 4 ([Bourgain–Demeter–Guth, arXiv 1512.01565](https://arxiv.org/abs/1512.01565); Ann. of Math. 2016); k = 3 is Wooley's efficient congruencing. Route the number-theoretic use (Waring, Weyl sums, zero-density) to `math-analytic-number-theory`.
- Trust: the δ^{−ε} (N^ε) constants come from induction on scales and are not usable for explicit numerical bounds. Decoupling is sharp only for ℓ^2 sums at the critical p; for p beyond the critical exponent the loss is polynomial (Knapp-type examples).

## Bochner–Riesz and local smoothing

For n ≥ 2 separate three claims.

1. For the multiplier (1−|ξ|²/R²)₊^λ the [uniform target](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/LocalSmoothing.lean#L98-L106) takes Schwartz data, 1 ≤ p ≤ ∞ and λ > max(n|1/p−1/2|−1/2,0), including the [three-dimensional strict range](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Bochner-Riesz-Multipliers-in-Three-Dimensions-September-24-2026/build/sections/01-introduction.tex#L32-L45). At p = ∞ extension to every input requires an argument beyond Schwartz density. The constant may diverge as λ ↓ 0. At order zero specify the **indicator**. In the Lean [symbol](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/LocalSmoothing.lean#L45-L51), substituting 0 gives 0⁰ = 1 (`Real.rpow_zero`) even outside the ball. The actual ball projection is an L² contraction and [fails for p ≠ 2, Fefferman](https://www.math.uni-bonn.de/ag/ana/SoSe2024/S4B1%20Polynomial%20Methods/Handout%20Zhang.pdf#page=1).
2. A uniform norm over radii leaves the supremum *outside* Lᵖ. Moving it inside requires more. For example, on [R,2R], bound the variation from R by √(log 2) times the square function of r∂ᵣ in dr/r by Cauchy–Schwarz. This costs a derivative. The [Stein square function target](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/LocalSmoothing.lean#L133-L141) takes Schwartz data, finite p ≥ 2 and order α > max(1/2,n(1/2−1/p)).
3. The [Euclidean half-wave target](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/LocalSmoothing.lean#L82-L97) for e^(−it|D|) on [1,2] takes Schwartz data, 2 ≤ p < ∞, Sobolev order s > max(0,(n−1)/2−n/p), also s = 0 at p = 2. See [Wang (2026), Theorem 1.1](https://arxiv.org/pdf/2611.30274#page=1) for an exposition. Variable coefficient phases need a new argument.

### Extract a quantitative loss at critical p = 2n/(n−1)

The [2026 critical annular estimate](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Local-smoothing-for-the-Euclidean-wave-equation-October-25-2026/build/sections/introduction.tex#L88-L116) is stronger than an unspecified ε loss. For a smooth shell at 2ʲ, j ≥ 1, use a cutoff equal to one on the shell to pay (1+j)^(2/p) on its Lᵖ norm. The focusing example there costs at least a logarithm to the power 1/p, leaving a gap.

For high-frequency f, write fⱼ = Pⱼ f using smooth dyadic projections of bounded overlap. The wave preserves spatial frequency support. Apply spatial Littlewood–Paley at each t, then Minkowski in L^(p/2) and the annular estimate. This gives

    ‖U f‖_{Lᵖ(x,t)} ≲ (Σ (1+j)^(4/p) ‖fⱼ‖_p²)^(1/2).

To price 0 < s ≤ 1, use 1/q = 1/2−1/p and Hölder in j. The ℓᵖ norm of 2^(sj)‖fⱼ‖_p is bounded by the W^{s,p} square function (uniform smooth annular multipliers for s ∈ [0,1]). The other factor is

    ‖(1+j)^(2/p) 2^(−sj)‖_{ℓ^q} ≲ s^(−2/p−1/q) = s^(−1/2−1/p).

Thus in R³ this route pays s^(−5/6) as s ↓ 0. It does not sum the annuli at s = 0. Use the weighted square sum itself when the data give that information.

## Fourier uncertainty principles
| Principle | Exact statement | Status |
|---|---|---|
| Benedicks–Amrein–Berthier; Nazarov (d=1) | f and f̂ supported on finite-measure sets ⇒ f = 0; quantitatively ‖f‖_2² ≤ Ce^{C|S||Σ|}(‖f‖²_{L²(S^c)} + ‖f̂‖²_{L²(Σ^c)}) | theorem (Nazarov 1993; Jaming in d ≥ 1 with a different exponent) |
| Hardy | with f̂(ξ) = ∫f(x)e^{−2πixξ}dx: |f| ≲ e^{−πax²}, |f̂| ≲ e^{−πbξ²}: ab > 1 ⇒ f = 0; ab = 1 ⇒ f is a multiple of a Gaussian | theorem |
| Bourgain–Clozel–Kahane (2010), +1 sign | f, f̂ real, continuous, integrable, f nonzero, f(0) ≤ 0, f̂(0) ≤ 0, f ≥ 0 for |x| ≥ r₁, f̂ ≥ 0 for |ξ| ≥ r₂ ⇒ r₁r₂ ≥ c_d > 0 | sharp constant r₁r₂ ≥ 2 only in d = 12 ([Cohn–Gonçalves, arXiv 1712.04438](https://arxiv.org/abs/1712.04438)); "no sharp bound known, or even conjectured, in any other dimension" (their abstract, 2017); high-d lower bound improved in [arXiv 2505.15994](https://arxiv.org/abs/2505.15994) (2025) |
| −1 sign (Cohn–Gonçalves) | same with the sign pattern of the Cohn–Elkies linear program | tied to sphere-packing LP bounds; expect sharpness exactly where the LP bound is sharp (d = 8, 24 via the Viazovska and CKMRV functions); read the paper's theorems before citing — `math-discrete-geometry` |
| Generalised sign uncertainty | Fourier and Dini series, Hilbert transform, discrete Fourier and Hankel transforms, spherical harmonics, Jacobi polynomials | [Gonçalves–Oliveira e Silva–Ramos, arXiv 2003.10771](https://arxiv.org/abs/2003.10771) (2020); numerics there are evidence, not bounds |

For an upper bound on the optimum, certify the signs on the full unbounded tails of the numerical candidate. A matching lower bound needs a separate argument. Write both sides with the normalization f̂(ξ) = ∫ f(x)e^{−2πi⟨x,ξ⟩}dx, under which Cohn–Gonçalves state r₁r₂ ≥ 2.
