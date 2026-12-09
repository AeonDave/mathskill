---
name: math-harmonic-analysis
description: "Choose machinery and cite exact status for Fourier analysis on Euclidean spaces and groups: singular integrals and weights, maximal functions, restriction, Kakeya, decoupling, uncertainty principles, Fourier interpolation, Gabor and wavelet frames, and numerical Fourier transforms, with the trust level of each computation."
license: MIT
metadata:
  author: AeonDave
---

# Harmonic Analysis

## Triage by problem shape

| Shape | Machinery, theorem or call | What it certifies, or the barrier | Load |
|---|---|---|---|
| L^p bound for a convolution or kernel operator | Calderón–Zygmund: L^2 bound (Plancherel or T(1)) + size/Hörmander smoothness | 1<p<∞ and weak (1,1); fails into L^1 and L^∞: use H^1 → L^1, L^∞ → BMO | singular |
| Weighted bound, sharp constant in [w]_{A_p} | Sparse domination; A_2 theorem + sharp extrapolation | Linear dependence on [w]_{A_2} is sharp for every CZ operator | singular |
| Pointwise a.e. convergence | Maximal operator bound + dense class | Carleson–Hunt for L^p, p>1; Kolmogorov: an L^1 Fourier series can diverge a.e. | singular |
| Multiplier with curved singular set (ball, cone) | Restriction/Kakeya/decoupling; Bochner–Riesz | Ball multiplier unbounded on L^p, p≠2, d≥2 (Fefferman): not a CZ problem | restriction |
| Extension estimate ‖Ef‖_p for a curved surface | Stein–Tomas (L^2 data); polynomial partitioning; two-ends Furstenberg | Restriction conjecture open for d≥3; best range moves: re-check | restriction |
| Exponential sum mean values, Strichartz on tori | ℓ^2 decoupling (Bourgain–Demeter, BDG) | N^ε losses; constants ineffective in practice | restriction |
| Sign or support uncertainty, LP bounds | Bourgain–Clozel–Kahane, Cohn–Gonçalves, Cohn–Elkies | Sharp constant known only in special dimensions | restriction, groups |
| Fourier on a finite or LCA group | Pontryagin duality, Plancherel over irreducibles | Nonabelian: matrix-valued coefficients; `math-representation-theory` | groups |
| Recover f from samples of f and f̂ | Radchenko–Viazovska interpolation | Requires Schwartz class and the √n nodes | groups |
| Discrete transform in code | numpy/scipy FFT, NUFFT | Normalization and sign conventions differ; aliasing | groups |
| Window/lattice frame, Gabor or wavelet basis | Frame bounds, Zak transform, Balian–Low, Daubechies MRA | Frame set known for few windows | time-frequency |
| Sparse recovery from few measurements | RIP, ℓ^1 minimization | Random: probabilistic; deterministic: square-root barrier | time-frequency |
| Sampling or interpolation for band-limited functions | Landau densities, Beurling | Necessary density only; sufficiency needs more | time-frequency |

Siblings, optional: `math-real-analysis` (Riesz–Thorin, Marcinkiewicz, basic inequalities), `math-functional-analysis` (operator theory, spectral theorem), `math-partial-differential-equations` (dispersive and Strichartz estimates in PDE use), `math-additive-combinatorics` (finite-field Kakeya, Fourier on Z/N for density problems), `math-analytic-number-theory` (exponential sums, Vinogradov applications), `math-representation-theory` (characters, Peter–Weyl), `math-discrete-geometry` (packing bounds), `math-numerical-methods`, `math-lean-formalization` (formal statements), `math-rigorous-numerics` (interval certificates for numeric constants).

## Trust flags

- CZ boundedness needs the L^2 bound proved separately (Plancherel or T(1)); kernel estimates alone give nothing. A discretized operator is bounded on every L^p, so grid norms never decide a p-range or a weighted constant.
- Restriction (d≥3), Kakeya (d≥4) and Bochner–Riesz (d≥3) are open. Local smoothing (n≥3) has a Nov 2026 preprint claiming the full proof (arXiv 2611.30274, unchecked here): verify its status. Kakeya sets in R^3 have dimension 3 (Wang–Zahl, arXiv 2025). Exponent records carry an arXiv date: re-check before claiming an improvement. Decoupling N^ε constants are ineffective.
- Lean: `classical_carleson` (continuous f) and the metric-space Carleson theorem are axiom-clean in `fpvandoorn/carleson`; the L^p statement `carleson_hunt` still used `sorry` (README, read 2026-12-09). That repository is not mathlib.
- numpy/scipy `fft` default `norm="backward"` (forward unnormalized, inverse 1/n): Parseval needs `norm="ortho"`. FINUFFT type 1 defaults to sign +1 and `eps=1e-6`, a requested tolerance, not a bound.
- A numerically optimized test function (extension constant, sign uncertainty, Cohn–Elkies LP) proves only the one-sided bound it attains, and only after its constraints are checked rigorously; the sharp constant needs a proof or a dual certificate.
- Random-matrix RIP is probabilistic and uncertified for the matrix in hand; certifying RIP is NP-hard; coherence certificates stop near s ≈ √m.
- Gabor frames: stability of a truncated system proves nothing; use the Zak/Zibulski–Zeevi criterion (rational ab) or a theorem for the window.

## Load on demand

- Load [singular-integrals-and-maximal.md](references/singular-integrals-and-maximal.md) when proving L^p or weighted bounds for singular integrals, maximal or square functions, or citing Carleson-type and endpoint (H^1, BMO) results.
- Load [restriction-kakeya-decoupling.md](references/restriction-kakeya-decoupling.md) when a problem involves curved Fourier support, restriction, Kakeya, decoupling, Bochner–Riesz, local smoothing or a Fourier uncertainty principle, or a current exponent must be cited.
- Load [fourier-on-groups-and-computation.md](references/fourier-on-groups-and-computation.md) when working on finite or LCA groups, Poisson summation and packing bounds, Fourier interpolation, or computing transforms and extremizers numerically.
- Load [time-frequency-and-wavelets.md](references/time-frequency-and-wavelets.md) when building or testing Gabor frames, wavelets, sampling sets, or compressed-sensing guarantees.
