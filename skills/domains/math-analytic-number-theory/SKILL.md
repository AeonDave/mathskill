---
name: math-analytic-number-theory
description: "Estimate arithmetic sums and count primes: choose sieve, circle-method, exponential-sum or L-function machinery, state what it can and cannot reach, and certify explicit prime-counting inequalities."
license: MIT
metadata:
  author: AeonDave
---

# Analytic number theory

## Triage

| Must estimate or show | Machinery | Input it needs | Barrier or best exponent (recheck) | Load |
|---|---|---|---|---|
| Upper bound for primes or almost primes in a sequence | Selberg, beta or large sieve | Densities g(d) and level of distribution D | On primes, parity can force a factor-two loss | [sieves](references/sieves.md) |
| Lower bound for primes in a thin sequence | Sieve + bilinear (Type II) input | Bilinear sums with both factors in a range | Parity: sieve axioms alone give 0 | [sieves](references/sieves.md) |
| Primes in APs on average over q | Bombieri–Vinogradov; Zhang/Maynard beyond 1/2 | Large sieve, Type I/II, Kloosterman | 1/2 with a log loss for all reduced classes; 5/8−ε for fixed a and triply well-factorable weights | [sieves](references/sieves.md) |
| Bounded gaps, prime k-tuples in part | Maynard–Tao weights | Level θ | H₁ ≤ 246 with BV alone; 186 in a 2026 preprint; 12 under EH, 6 under GEH | [sieves](references/sieves.md) |
| Representations as sums (Waring, Goldbach, forms) | Circle method | Minor-arc saving, s large vs degree | Binary problems: square-root barrier | [circle method](references/circle-method-exponential-sums.md) |
| Liouville or Möbius on two linear forms | Ordinary correlations and periodic masks | Fixed nonproportional forms, local square obstructions | A growing modulus can lose the saving | [two-point](references/two-point-correlations.md) |
| Cancellation in Σ e(f(n)), Σ n^{it} | Weyl, van der Corput, VMVT, exponent pairs | Derivative or degree structure | μ(1/2) ≤ 13/84 | [circle method](references/circle-method-exponential-sums.md) |
| PNT error, primes in short intervals, zeros | Explicit formula + zero-free region + zero density | Zero data | Density exponent 30/13; asymptotic in [x, x+x^{17/30+ε}] | [zeta and L](references/zeta-l-functions.md) |
| Uniformity in the modulus q | Siegel–Walfisz, Page, Linnik | Exceptional-zero analysis | Siegel's constant is ineffective | [zeta and L](references/zeta-l-functions.md) |
| An inequality for every x ≥ x₀ | Published explicit bound + computation below x₀ | Exact counts, ball arithmetic | Thresholds in papers can be wrong | [explicit](references/explicit-estimates.md) |
| A conjectural count to test against data | Hardy–Littlewood, Bateman–Horn, random models | Local densities | Cramér-type models fail (Maier) | [heuristics](references/heuristic-models.md) |

Siblings, optional: `math-number-theory` (elementary and Diophantine questions, PARI trust flags for `isprime`, `factor`, class groups), `math-algebraic-number-theory` (Dedekind zeta, class numbers as field invariants, Chebotarev setup), `math-arithmetic-geometry` (modular forms and elliptic curves as objects, LMFDB L-function data), `math-additive-combinatorics` (Roth/Szemerédi density, transference), `math-harmonic-analysis` (decoupling, restriction), `math-experimental` (guessing constants from data), `math-rigorous-numerics` (interval methods in general).

## Trust flags

- **Ineffective constants.** An unspecified constant need not be ineffective. The standard Siegel–Walfisz proof and the BV bound using it supply no computable threshold; an effective variant must handle the possible exceptional conductor separately.
- **Conditional inputs.** Label GRH, EH, GEH, LI and pair correlation where they enter. Rubinstein–Sarnak's 0.9959 assumes GRH and LI. The Polymath8b bound 6 assumes GEH, not EH.
- Match the [December 2026 zero-location input](references/zeta-l-functions.md) to the L-function. The Artin statement allows poles on the line. No claim there supplies LI or general automorphic GRH. The weaker 7/8 half-plane and explicit real-zero gap have their own applications.
- **Numerics.** python-flint `acb.zeta_zero`, `arb.zeta_nzeros` and `acb.dirichlet_l` return proven balls. PARI `lfun` is floating point with no error ball. `lfunzeros` "may miss some zeros" (its own help text): for ζ, count against `zeta_nzeros`; for other L-functions use an independent count for that L-function. PARI `primepi` is exact.
- **Heuristics are not bounds.** A singular-series prediction matching data to 1% proves nothing; Mertens and Pólya held numerically far past where people stopped checking.
- **Records move.** Quote zero-free constants, density exponents and gap bounds with year and source, and check the [ANTEDB](https://teorth.github.io/expdb) and arXiv before claiming an improvement.

## Load on demand

- Load [sieves.md](references/sieves.md) when choosing a sieve, a level of distribution, Type I/II decompositions, bounded-gap weights, or when a lower bound for primes runs into parity.
- Load [circle-method-exponential-sums.md](references/circle-method-exponential-sums.md) when counting representations, bounding Weyl, Kloosterman or zeta sums, or deciding whether a problem has enough variables.
- Load [zeta-l-functions.md](references/zeta-l-functions.md) when a proof needs zero-free regions, zero density, Siegel zeros, subconvexity, moments, a GRH consequence or isolation of an oscillation without a rightmost zero.
- Load [explicit-estimates.md](references/explicit-estimates.md) when an inequality must hold for every x in a range, or when computing π(x), zeros or L-values with certified error.
- Load [heuristic-models.md](references/heuristic-models.md) when predicting a count, checking data against a conjecture, or judging whether numerical evidence means anything.
