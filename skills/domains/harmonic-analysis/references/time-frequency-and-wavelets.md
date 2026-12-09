# Time-frequency analysis, Gabor frames, wavelets, compressed sensing, sampling

Normalization throughout: f̂(ξ) = ∫ f(t)e^{−2πitξ}dt; G(g, a, b) = {e^{2πibmt} g(t − ak) : k, m ∈ Z}; V_g f(x, ξ) = ∫ f(t) ḡ(t − x) e^{−2πitξ} dt.

## Short-time Fourier transform
- Moyal: ‖V_g f‖_{L²(R^{2d})} = ‖f‖₂‖g‖₂, so V_g is an isometry up to ‖g‖₂; for f, g ≠ 0, V_g f is never supported on a set of finite measure, so "perfect time-frequency localization" claims are false.
- Window choice changes the space of admissible f: modulation spaces M^{p,q} are window-independent for g in the Feichtinger algebra S₀ = M¹; use S₀ windows (Gaussian; B-splines of order ≥ 2) when a statement must hold for all windows. The box 1_[0,1] is not in M¹ and breaks most continuity statements.

## Gabor frames: decision steps
1. **Density.** A frame needs ab ≤ 1 (density of the lattice ≥ 1); a Riesz basis needs ab = 1; ab > 1 is never complete. For non-lattice sets the analogue uses Beurling lower density (Ramanathan–Steger).
2. **Critical density ab = 1: Balian–Low.** If G(g, a, b) with ab = 1 is a Riesz basis then ‖tg‖₂‖ξĝ‖₂ = ∞. So no well-localized window gives an orthonormal or Riesz Gabor basis; use Wilson bases or wavelets instead. Discriminating example: the Gaussian at a = b = 1 is complete but not a frame (its Zak transform has a zero).
3. **Rational ab = p/q (lowest terms, p ≤ q).** The frame property is equivalent to the singular values of the q × p Zibulski–Zeevi matrix of Zak-transform values lying in [√A, √B] for a.e. (x, ξ) ([Gröchenig–Koppensteiner, arXiv 1803.05271](https://arxiv.org/abs/1803.05271), Thm 7.2): a finite-dimensional, checkable criterion. Irrational ab needs a theorem for the window.
4. **Check the window against the table**, not against numerics on a truncated lattice (a finite section is always "stable" or never; it does not decide the frame bounds).

| Window | Frame set | Source (re-check) |
|---|---|---|
| Gaussian | ab < 1 | Lyubarskii; Seip–Wallstén (1992) |
| Hyperbolic secant, e^{−|t|}, one-sided exponential | ab < 1 | Janssen; Janssen–Strohmer |
| Totally positive of finite type | ab < 1 | [Gröchenig–Stöckler, arXiv 1104.4894](https://arxiv.org/abs/1104.4894) (2011; then "only six windows" fully known) |
| Totally positive, ab rational | ab < 1 | [Gröchenig, arXiv 2301.00857](https://arxiv.org/abs/2301.00857) (2023) |
| Every continuous integrable totally positive g | ab < 1 | [de Dios Pont–Gröchenig–Liehr–Shafkulovska–Taylor, arXiv 2608.04992](https://arxiv.org/abs/2608.04992) (Aug 2026, preprint) |
| Hermite h_n, n ≥ 1 | frame if density 1/(ab) > n + 1 (Gröchenig–Lyubarskii); asymptotic improvements | open in general; [arXiv 2609.01296](https://arxiv.org/abs/2609.01296) (2026) |
| B-splines | the B-spline conjecture is false: hyperbolic slits lie outside the frame set | [Lemvig, arXiv 2601.07642](https://arxiv.org/abs/2601.07642) (2026) and Lemvig–Nielsen |
| Polynomial × Gaussian, rational windows | sufficient regions only | [arXiv 2611.05337](https://arxiv.org/abs/2611.05337), [arXiv 2609.19232](https://arxiv.org/abs/2609.19232) (2026) |

The frame set of a window is not monotone in ab and need not be connected (hyperbolic slits for B-splines; for the rational window of arXiv 2609.19232 the hyperbolas ab ∈ {1/3, 1/2, 2/3, 3/4} carry non-frame points, while ab = p/(3p−1), p ≥ 2, lies inside the frame set). Do not interpolate between checked lattice points.

## Wavelets and multiresolution
- Daubechies (1988): for each N ≥ 1 an orthonormal wavelet with support length 2N − 1 and N vanishing moments; N = 1 is Haar. The only compactly supported, real, orthonormal, symmetric wavelet is Haar: symmetric compact filters need biorthogonal (CDF) or non-orthogonal designs.
- Naming: PyWavelets `pywt.Wavelet('db2')` has 2 vanishing moments and filter length 4 (attributes `vanishing_moments_psi`, `dec_len`, [docs](https://pywavelets.readthedocs.io/en/latest/ref/wavelets.html), doc-verified, not installed here); many texts call the same filter "D4". State the convention.
- Vanishing moments give decay |⟨f, ψ_{j,k}⟩| ≲ 2^{−j(N+1/2)} only where f is C^N; near a singularity coefficients reflect its Hölder order. Unconditional bases: wavelets are unconditional in L^p (1<p<∞), H¹, Besov and Triebel–Lizorkin spaces; the trigonometric system is not unconditional in L^p, p ≠ 2.

```python
import numpy as np
s3 = np.sqrt(3)
h = np.array([1+s3, 3+s3, 3-s3, 1-s3])/(4*np.sqrt(2))      # Daubechies N=2 low-pass ('db2')
g = np.array([(-1)**k*h[3-k] for k in range(4)])            # quadrature-mirror high-pass
k = np.arange(4)
assert np.isclose(h.sum(), np.sqrt(2)) and np.isclose(h @ h, 1) and np.isclose(h[:2] @ h[2:], 0)
assert np.isclose(g.sum(), 0) and np.isclose((k*g).sum(), 0)  # 2 vanishing moments
assert not np.isclose((k**2*g).sum(), 0)                      # not 3
```

## Compressed sensing: what is proved for which matrix
- Uniform recovery of all s-sparse x by ℓ¹ minimization holds iff A has the null space property of order s; RIP (δ_{2s} small) is a sufficient condition. A sharp sufficient constant is δ_{2s} < 1/√2 (Cai–Zhang 2014).
- **Random matrices:** Gaussian or Bernoulli A with m ≥ C s log(eN/s) satisfy RIP with probability ≥ 1 − e^{−cm} (Baraniuk–Davenport–DeVore–Wakin 2008). Random partial Fourier and bounded orthonormal systems need extra log factors; the best exponent has improved several times: cite the current paper. A drawn matrix has RIP only with high probability: nothing certifies it.
- **Certification is hard:** deciding RIP is NP-hard ([Bandeira–Dobriban–Mixon–Sawin, arXiv 1204.1580](https://arxiv.org/abs/1204.1580); [Tillmann–Pfetsch, arXiv 1205.2081](https://arxiv.org/abs/1205.2081)); approximate certification (RIP versus far from RIP, any accuracy) is NP-hard even on instances that are one or the other, with no extra assumptions ([Weed, arXiv 1704.00468](https://arxiv.org/abs/1704.00468), 2017).
- **Deterministic: the square-root barrier.** Gershgorin gives δ_s ≤ (s − 1)μ with coherence μ, and the Welch bound μ ≥ √((N − m)/(m(N − 1))) caps every coherence-based certificate at s ≲ √m. Bourgain–Dilworth–Ford–Konyagin–Kutzarova ([arXiv 1008.4535](https://arxiv.org/abs/1008.4535), Duke 2011) construct explicit RIP matrices of order s ≈ m^{1/2+c} for N^{1−c} < m < N, using sum-product estimates; c is tiny. Later improvements to c exist; constructions reaching s ~ m/polylog are open.

```python
import numpy as np
rng = np.random.default_rng(0); m, N = 64, 256
A = rng.standard_normal((m, N)); A /= np.linalg.norm(A, axis=0)
G = np.abs(A.T @ A); np.fill_diagonal(G, 0); mu = G.max()
welch = np.sqrt((N - m)/(m*(N - 1)))
assert mu >= welch                         # Welch bound
assert 1 + 1/welch < 2*np.sqrt(m)          # coherence certificates stop near sqrt(m)
assert int(1 + 1/mu) <= 2                  # this Gaussian draw certifies only s <= 2 by coherence
```

## Sampling and interpolation of band-limited functions
PW_Ω = {f ∈ L² : supp f̂ ⊂ Ω}, Λ uniformly discrete, D^± the upper/lower Beurling densities.
- **Landau (1967), necessary, any bounded Ω ⊂ R^d:** sampling ⇒ D^−(Λ) ≥ |Ω|; interpolating ⇒ D^+(Λ) ≤ |Ω|. With e^{−2πitξ} the Nyquist density is |Ω|, not |Ω|/2π; convert before comparing.
- **Beurling (d = 1, Ω an interval of length |Ω|):** D^−(Λ) > |Ω| suffices for sampling, D^+(Λ) < |Ω| for interpolation. At equality anything can happen: Z is a Riesz basis set for Ω = [−1/2, 1/2], while other sets of density exactly 1 are neither. Kadec: |λ_n − n| ≤ L < 1/4 gives a Riesz basis of exponentials on [0,1]; 1/4 is sharp.
- For disconnected Ω or d ≥ 2, density is necessary but not sufficient; a Riesz basis of exponentials need not exist even for a bounded Ω ⊂ R ([Kozma–Nitzan–Olevskii, arXiv 2110.02090](https://arxiv.org/abs/2110.02090), 2021); existence is known for specific classes (finite unions of intervals, some polytopes): check the specific theorem.
