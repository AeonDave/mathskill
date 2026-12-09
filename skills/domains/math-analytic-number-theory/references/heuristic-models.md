# Heuristic models: predictions, evidence, known failures

Use a model to predict a main term or a size before proving anything, and to see whether data is surprising. A model's agreement with data up to 10^N is not evidence at the scale where the conjecture lives; the calibration cases at the end failed far beyond any reasonable search.

| Model | Predicts | Evidence | Known failure or correction |
|---|---|---|---|
| Cramér: n prime independently with probability 1/log n | max gap in [1,x] ~ log² x; PNT in [x, x+(log x)^λ] for λ > 2 | gap statistics roughly Poisson at moderate scales | Ignores divisibility by small primes. Maier (1985): for every λ > 1, π(x+(log x)^λ) − π(x) is infinitely often larger and infinitely often smaller than (log x)^{λ−1} by constant factors ([Pintz, "Cramér vs. Cramér"](https://projecteuclid.org/journals/functiones-et-approximatio-commentarii-mathematici/volume-37/issue-2/Cram%C3%A9r-vs-Cram%C3%A9r-On-Cram%C3%A9rs-probabilistic-model-for-primes/10.7169/facm/1229619660.pdf)) |
| Granville: sieve out small primes first, then randomize | largest gap at least ξ log² x, ξ = 2e^{−γ} ≈ 1.1229, infinitely often | captures the Hardy–Littlewood local densities, which Cramér's model misses | Banks–Ford–Tao's random-residue sieve model ties the largest gap to the interval-sieve extremal problem and to Hardy–Littlewood for the set ([arXiv 1908.08613](https://arxiv.org/abs/1908.08613), Invent. Math. 2023) |
| Hardy–Littlewood k-tuples | π_H(x) ~ 𝔖(H) ∫₂^x dt/(log t)^k, 𝔖(H) = ∏_p (1 − ν_H(p)/p)(1 − 1/p)^{−k} | matches published tuple counts (twin check below) | none known; unproved for every admissible H with k ≥ 2. Maynard–Tao give m+1 primes in a positive proportion of admissible k-tuples, not a fixed one |
| Bateman–Horn (f₁…f_k irreducible, no fixed prime divisor of the product) | count of n ≤ x with all f_i(n) prime ~ C/(∏ deg f_i) ∫₂^x dt/(log t)^k, C = ∏_p (1 − ω(p)/p)(1 − 1/p)^{−k} | n² + 1 and similar counts | proved only for a single linear polynomial (Dirichlet). Multiply the Euler product in increasing p: its convergence is only conditional in general |
| Random multiplicative f (Steinhaus or Rademacher) as a model for μ, λ, χ(n)n^{it} | size of Σ_{n≤x} f(n) | E\|Σ f(n)\| ≍ √x/(log log x)^{1/4}, better than square root ([Harper, arXiv 1703.06654](https://arxiv.org/abs/1703.06654)); almost surely \|Σ\| ≥ √x (log log x)^{1/4+o(1)} infinitely often ([Harper, arXiv 2012.15809](https://arxiv.org/abs/2012.15809)) | the Gaussian/CLT intuition is wrong for the full sum: critical multiplicative chaos governs it; high moments in [Harper II, arXiv 1804.04114](https://arxiv.org/abs/1804.04114) |
| Random matrix theory (CUE for ζ, symmetry types for families) | pair correlation 1 − (sin πu/(πu))² (Montgomery, proved for restricted test functions under RH); moment constants (Keating–Snaith); full main terms ([CFKRS, arXiv math/0206018](https://arxiv.org/abs/math/0206018)) | Odlyzko's zero statistics; CFKRS numerics | RMT gives only the "geometric" factor; the arithmetic factor a_k must be inserted by hand. Lower-order terms are arithmetic, so match the model with an arithmetic recipe, not with raw RMT. Survey: [Goldston, arXiv math/0412313](https://arxiv.org/abs/math/0412313) |
| Prime races (Rubinstein–Sarnak) | logarithmic density of {x : π(x;4,3) > π(x;4,1)} = 0.9959… | first reversal at x = 26861 (checked below) | conditional on GRH and LI (linear independence of zero ordinates) ([Devin, arXiv 1706.06394, §1](https://arxiv.org/abs/1706.06394)); the value is a logarithmic density, not a proportion of primes |
| Cohen–Lenstra and class-group statistics | distribution of p-parts of class groups | numerics, function-field theorems | owner: `math-algebraic-number-theory` |

## Hardy–Littlewood check: the local factor is not optional

The singular series is where Cramér-type models go wrong. For twin primes the naive model predicts ∫ dt/log² t; the truth is 2C₂ times that, C₂ = ∏_{p>2}(1 − 1/(p−1)²) = 0.6601618….

```python
import numpy as np, mpmath as mp
N = 10**7
s = np.ones(N + 3, dtype=bool); s[:2] = False
for i in range(2, int((N + 2)**0.5) + 1):
    if s[i]: s[i*i::i] = False
pi2 = int(np.count_nonzero(s[:N + 1] & s[2:N + 3]))      # pairs (p, p+2) with p <= N
P = np.flatnonzero(s[3:]) + 3                            # odd primes
C2 = float(np.prod(1 - 1.0 / (P - 1.0)**2))              # truncated at 10^7; tail < 1e-7
assert abs(C2 - 0.6601618158468696) < 1e-6
Li2 = mp.quad(lambda t: 1 / mp.log(t)**2, [2, N])
hl, naive = 2 * C2 * Li2, Li2                            # singular series 2*C2 versus 1
print(pi2, round(float(hl)), round(float(naive)))       # 58980 58754 44500
assert pi2 == 58980
assert abs(pi2 / hl - 1) < 0.01 and pi2 / naive > 1.3
```

A 0.4% match at 10⁷ supports the constant, not the conjecture. To test a new k-tuple constant, compute 𝔖(H) with the product over p up to a large bound plus a tail estimate (the factors are 1 + O(1/p²) once p > max ν), then compare with counts at several scales. A drift in the ratio is the signal.

## Prime races: data mislead even when the theorem is known

```python
import numpy as np
N = 10**7
s = np.ones(N + 1, dtype=bool); s[:2] = False
for i in range(2, int(N**0.5) + 1):
    if s[i]: s[i*i::i] = False
P = np.flatnonzero(s)
lead = np.cumsum(np.where(P % 4 == 1, 1, np.where(P % 4 == 3, -1, 0)))  # pi(x;4,1) - pi(x;4,3) at primes
first = int(P[np.argmax(lead > 0)])
print(first, int((lead > 0).sum()), len(P))              # 26861 239 664579
assert first == 26861 and (lead > 0).sum() < 300         # 1 mod 4 leads at only 239 of 664579 primes
```

Littlewood proved that both races (mod 4, and π(x) versus li(x)) change leader infinitely often, yet li(x) > π(x) for every 2 ≤ x ≤ 10¹⁹ ([Büthe, arXiv 1511.02032](https://arxiv.org/abs/1511.02032)). One-sided data to 10¹⁹ is compatible with the opposite being true infinitely often.

## Calibration: conjectures that held numerically and failed

- **Mertens**, |M(x)| < √x: disproved in 1985 (Odlyzko–te Riele: liminf M(x)/√x < −1.009, limsup > 1.06). Improved to −1.837625 and 1.826054, with M(x) computed for all x ≤ 10¹⁶ ([Hurst, arXiv 1610.08551](https://arxiv.org/abs/1610.08551)). No explicit counterexample is known. The least one is below exp(1.96·10¹⁹) ([Kim–Nguyen, arXiv 2502.21021](https://arxiv.org/abs/2502.21021), 2025; earlier exp(1.017·10²⁹)), against a predicted size around exp(5.15·10²³) (Kotnik–van de Lune, quoted there).
- **Pólya**, L(x) = Σ_{n≤x} λ(n) ≤ 0 for x ≥ 2: the first failure is x = 906 150 257 ([OEIS A189229](https://oeis.org/A189229); Tanaka 1980).
- **π(x) < li(x)**: true up to 10¹⁹ and false infinitely often (above).

Lessons: (1) a conjecture about the sign or size of a sum governed by zeros of ζ can fail at heights that only the explicit formula can reach, so a search to 10^N is no evidence; (2) state a numerical check as "no counterexample with x ≤ B"; (3) a disproof can be non-constructive (Mertens), so do not ask for the counterexample.

## Unrefereed 2026 claims touching these models

The [openai/math](https://github.com/openai/math) collection claims (family 026) that for every C > 0 a positive proportion of prime gaps exceed C log p_n. That is qualitatively what Cramér's model predicts (proportion about e^{−C}). It also claims parity-sensitive results (families 007, 011; see `sieves.md`). Cite them as unrefereed preprints and check whether a refereed version exists.
