# Fourier analysis, Gowers norms and transference

Use this file to decide which harmonic analysis a counting or density problem needs, and what each inverse theorem actually delivers quantitatively. Statuses as of 2026-12-09.

## Step 1: compute the complexity of the pattern

| Pattern (system of linear forms) | Cauchy–Schwarz complexity s | Controlling norm | Consequence |
|---|---|---|---|
| 3-AP, x + y = 2z, x + y = z + w, Schur x + y = z | 1 | U^2 (Fourier) | Density increment on Fourier coefficients works; Bohr sets in Z |
| k-AP | k − 2 | U^{k−1} | 4-APs need U^3: quadratic Fourier analysis, 2-step nilsequences |
| General system | s (Gowers–Wolf) | U^{s+1}, but the *true* complexity can be smaller | Test true complexity before paying for U^{s+1} |

- True complexity: Gowers–Wolf found systems of Cauchy–Schwarz complexity 2 controlled by U^2 ([Gowers–Wolf 2007](https://arxiv.org/abs/0711.0185)) and conjectured the characterization (true complexity = least s such that the (s+1)-st powers of the forms are linearly independent). [Manners 2021](https://arxiv.org/abs/2109.05731) proves polynomial bounds for the true-complexity problem using only Cauchy–Schwarz. For polynomial progressions in F_p see [Kuca 2020](https://arxiv.org/abs/2001.05220).
- Discriminating example (below): a Fourier-uniform set whose 4-AP count is far from random. If an argument controls 4-APs by max |Â(ξ)| it is wrong.

## Step 2: pick the inverse theorem and know its bounds

| Setting | Statement | Quantitative status | Source |
|---|---|---|---|
| U^2, any finite abelian group | large U^2 norm ⇒ large Fourier coefficient | polynomial (exact identity ‖f‖_{U^2}^4 = Σ\|f̂\|^4) | classical |
| U^{s+1}[N] | correlation with an s-step nilsequence of bounded complexity | qualitative | [Green–Tao–Ziegler 2012](https://arxiv.org/abs/1009.3998) (with a 6-page erratum, per abstract) |
| U^{s+1}(Z/NZ), N prime | same | double-exponential | [Manners 2018](https://arxiv.org/abs/1811.00718): no regularity, no nonstandard analysis |
| U^{s+1}[N] | same | quasipolynomial | [Leng–Sah–Sawhney 2024](https://arxiv.org/abs/2402.17994), using Leng's nilsequence equidistribution |
| U^{s+1}(F_p^n), any p | correlation with e(P), P a *non-classical* polynomial of degree ≤ s | qualitative | [Tao–Ziegler 2011](https://arxiv.org/abs/1101.1469); high-characteristic case (p ≥ s) earlier, with Bergelson |

- Low characteristic: when p < s (for example F_2^n with U^4 and above) the inverse theorem needs non-classical polynomials, maps to R/Z rather than F_p. Phases of classical polynomials are not enough there; budget for this when working in F_2^n.
- Quantitative consequences flow from the bound in the inverse theorem: LSS quasipolynomial U^k inverse ⇒ r_k(N) ≪ N exp(−(log log N)^{c_k}) for k ≥ 5 ([LSS 2024](https://arxiv.org/abs/2402.17995)). A better r_k bound needs either a better inverse theorem or a better increment strategy.

## Step 3: pick the strategy

| Strategy | Use when | Yields | Watch for |
|---|---|---|---|
| Density increment (Roth, Szemerédi, Heath-Brown) | best upper bounds for pattern-free sets | iterate: no pattern ⇒ density gain on a structured piece | in Z the structured piece is a Bohr set whose rank grows each step; this rank loss limited all bounds before Kelley–Meka |
| Kelley–Meka sifting + almost periodicity | 3-APs, quasipolynomial bounds | exp(−c(log N)^{1/9}) ([Bloom–Sisask 2023](https://arxiv.org/abs/2309.02353)) | established for 3-APs; corners also have quasipolynomial bounds ([Jaber et al. 2025](https://arxiv.org/abs/2504.07006)); no quasipolynomial bound is known for 4-APs |
| Energy increment / arithmetic regularity | counting lemma for systems of complexity ≤ s that have the flag property (translation-invariant and complexity-1 systems do), structure of all sets at once | f = nilsequence + L² small + U^{s+1}-tiny ([Green–Tao 2010](https://arxiv.org/abs/1002.2028)) | without the flag property the counting lemma fails (revision of Nov 2020, per the abstract); bounds come from the regularity iteration and are very weak; avoid when a density bound is the goal |
| Ergodic (Furstenberg correspondence) | qualitative existence | no bounds | owner `math-dynamical-systems` |

## Bohr sets and the finite-field model

- Dictionary: subspace of F_p^n of codimension d ↔ Bohr set B(Γ, ρ) with |Γ| = d in Z/NZ; polynomial phase ↔ nilsequence. Regular Bohr sets (size stable under small radius changes) are the technical replacement for subgroups; the [Bloom–Sisask exposition of Kelley–Meka](https://arxiv.org/abs/2302.07211) shows the current Bohr-set technology in a complete proof.
- Prototype in F_p^n first: Kelley–Meka built their method in F_q^n and then adapted it to [N] ([abstract](https://arxiv.org/abs/2302.05537)).
- Results that do not transfer: the polynomial (slice-rank) method gives r_3(F_3^n) ≤ 2.756^n ([Ellenberg–Gijswijt](https://arxiv.org/abs/1605.09223)), but r_3(N) ≥ N exp(−C√log N) (Behrend) excludes any power saving in Z. A finite-field argument transfers only if every subspace step has a Bohr-set version with polylogarithmic rank cost.

## Transference to primes and sparse sets

- Green–Tao ([2004](https://arxiv.org/abs/math/0404188)): relative Szemerédi for A ⊂ primes with positive relative density, given a pseudorandom majorant ν ≥ 1_A (normalized) satisfying linear forms and correlation conditions; the majorant comes from Goldston–Yıldırım truncated divisor sums. Input you must supply for a new sparse set: such a majorant and the relative density.
- Linear equations in primes: asymptotics for primes in a system of affine-linear forms with no two forms affinely dependent ([Green–Tao](https://arxiv.org/abs/math/0606088)), originally conditional on the inverse conjecture and a Möbius–nilsequence estimate; GTZ's abstract records that the inverse theorem completes the finite-complexity case. Twin primes, Goldbach-type binary problems (two forms differing by a constant, or equivalent rank deficiency) have infinite complexity and are not covered. Circle-method treatment of primes: `math-analytic-number-theory`.

## Discriminating example: Fourier-uniform, wrong 4-AP count

A = {x ∈ Z_p : x² mod p ∈ [0, p/5)}. The identity x² − 3(x+d)² + 3(x+2d)² − (x+3d)² = 0 correlates the four quadratic phases, so 4-APs are over-represented while every nontrivial Fourier coefficient is small.

```python
import numpy as np
p = 1009                                     # prime
x = np.arange(p)
A = ((x * x) % p < p // 5).astype(np.int64)  # A = {x : x^2 mod p in [0, p/5)}
delta = A.sum() / p
bias = np.abs(np.fft.fft(A)[1:]).max() / p   # largest nontrivial Fourier coefficient
def count(k):                                # exact number of (x, d) in Z_p^2 with x, ..., x+(k-1)d in A
    total = 0
    for d in range(p):
        prod = np.ones(p, dtype=np.int64)
        for j in range(k):
            prod *= np.roll(A, -j * d)
        total += int(prod.sum())
    return total
c3, c4 = count(3) / p**2, count(4) / p**2
assert bias < delta / 5                      # Fourier-uniform at this scale
assert abs(c3 / delta**3 - 1) < 0.1          # 3-APs near the random count, as U^2 control predicts
assert c4 / delta**4 > 1.5                   # 4-APs far from random: U^2 does not control them
print(round(delta, 4), round(bias, 4), round(c3 / delta**3, 3), round(c4 / delta**4, 3))
# 0.2071 0.0357 1.065 1.767
```

The counts include trivial progressions (d = 0); at p = 1009 they shift c3 and c4 by δ/p, negligible here. For a proof-grade count use exact integers, as above, not the FFT.
