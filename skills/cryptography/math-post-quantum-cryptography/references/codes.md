# What a decoding cost actually prices

**Choose the success event.** For binary SD the certificate is a vector with `H eᵀ = sᵀ` over F₂ and the specified weight (exactly `w` or at most `w`, as the problem states). It need not be the planted error. Low-weight codeword search instead needs `s=0` **and** `e≠0`. Neither certificate recovers a decoder or distinguishes the key distribution. For code invariants rather than cryptographic costs use `math-coding-theory`.

## Random-code baseline

For one fixed weight-`w` error and a uniformly drawn set of `r=n−k` columns, the probability of containing the support is `C(r,w)/C(n,w)`. Prange also needs an invertible `r`-column minor and pays to solve the restricted system. The ratio alone is not a gate count or even the probability of joint success on an arbitrary fixed matrix. More solutions change the success event. In [Esser–Bellini, *Syndrome Decoding Estimator*](https://eprint.iacr.org/2021/1243), compare the following families with the **same** solution count, elimination cost and RAM bound:

| ISD variant | Change relative to selecting an error-free information set | Resource to price |
|---|---|---|
| Stern / Dumer | Allow nonzero error in the information set; meet two lists on a partial syndrome, with more freedom in the split for Dumer. | Sorting, collisions that pass the partial test but fail the remaining weight test. |
| MMT / BJMM | Multiple representations of one solution in a merge tree; BJMM also allows introduced ones to cancel in pairs. | List sizes at **each** level and probability a representation survives all filters. A restricted BJMM search can miss the MMT choice. |
| May–Ozerov / Both–May | Replace exact matching with Hamming near-neighbor searches; vary where distance constraints enter the tree. | Preprocessing and querying depend on list length **and** distance. A better leading exponent need not win at finite length. |

**Concrete reversal of scale.** For `(3488,2720,64)` the [2021 team response, second parameter table](https://classic.mceliece.org/mceliece-20211119.txt) quotes a minimum near 2^141 bit operations with free access (over 2^80 memory), versus 2^158.6 with square-root-cost access. These are historical **generic decoding** estimates, not current key-security ratings. Charging every operation for the entire memory and charging only for the memory actually addressed are different models; the [2026 structural estimates](https://eprint.iacr.org/2026/1984) give both. Do not mix the cheapest time in one run with the smallest space in another.

**Quantum ISD.** Amplitude amplification reduces the number of coherent success tests from order `1/p` to `1/√p`; it does not square-root the cost of reversible elimination or list lookups. [Kirshanova, Table 1 and correction on p. 1](https://elenakirshanova.github.io/Papers/quantumISD.pdf) gives full-distance binary decoding exponents (in the code length, not claimed bits): Prange about 0.121 classical / 0.060 quantum, polynomial space; the Kachigar–Tillich BJMM quantum-walk row gives 0.058696 time **and 0.01877 space**. Do not quote the smaller Section 3 MMT/BJMM exponents: the author's correction explicitly retracts that improvement. Such asymptotics do not price a depth-limited circuit for a specified `(n,k,w)`.

## Structure can dominate decoding

- **Binary Goppa.** [Faugère et al. (2010)](https://eprint.iacr.org/2010/331) distinguish high-rate alternant/Goppa codes in polynomial time, notably in the CFS regime. Do not apply a high-rate result at arbitrary rates. Conversely, do not stop the literature search there: [GIJS (2026)](https://eprint.iacr.org/2026/1630) give a classical `n^O(log n)` distinguisher for extension degree `m=Θ(log n)`, Goppa degree `t=Θ(n/log n)` and dimension `k=Θ(n)`. Their extensions to decrypt or recover an equivalent key are **heuristic**. As of 2026-12-09, [follow-up, v0.5, abstract and Appendix H](https://eprint.iacr.org/2026/1984) estimates **one run** (one large sparse linear-algebra computation) at 2^89–2^98 free-access bit operations across the five parameter sets, 2^107–2^117 charging square-root access to the memory addressed, and 2^117–2^128 charging every operation for the whole memory (generic decoding under that last rule: 2^159–2^316). Key recovery takes one run by the heuristic GIJS route, or 100–1400 runs by the variant resting on a proved theorem. Full-size costs depend on four heuristics; the demonstrated instance cited there has `n=214,t=9`, not `n=3488,t=64`. Real Goppa keys, unlike the random codes of the board below, are the object of the [TII McEliece challenges](https://www.herox.com/TIIMcElieceChallenges) (recover `g` and `L`); a 2026-11 preprint reports recoveries up to `mt=153` (`n=511,m=9,t=17`) by harvesting weight-`2t+1` codewords ([ePrint 2026/2993](https://eprint.iacr.org/2026/2993)), against `mt≥768` for the Classic McEliece sets. Recheck revisions before using an ISD-only comparison.
- **Disguised families.** A plain generalized Reed–Solomon generator up to equivalence is not a random code: Sidelnikov–Shestakov recover equivalent parameters; [Couvreur et al., §§III–IV](https://arxiv.org/abs/1307.6458) use componentwise products to distinguish and recover several modified constructions. For Sidelnikov's Reed–Muller proposal the relevant invariant is the minimum-weight words, not the GRS square; [Minder–Shokrollahi, slide 18](https://www.iacr.org/conferences/eurocrypt2007/slides/s09t1.pdf) report 5 min 20.8 s for `RM(3,11)`. [Faugère et al., *Folding Alternant and Goppa Codes*](https://eprint.iacr.org/2014/353) reduce recovery for specific automorphism groups to a smaller structured code. This is not a result about all quasi-cyclic codes. A QC rotation yielding more decoding targets and an algebraic folding theorem are different effects.
- **BIKE vs HQC.** A DFR is a probability over keys *and* honest encapsulation randomness; typical-key simulations can miss the tail `Pr[weak key] × DFR|weak`. With zero failures in `N` independent trials, the one-sided 95% upper confidence limit is `1−0.05^(1/N)`, not zero. [NIST IR 8545 §§3.1–3.3](https://nvlpubs.nist.gov/nistpubs/ir/2025/NIST.IR.8545.pdf) reports a gathering-key contribution of at least 2^−117 for a BIKE category-1 decoder and discusses **subsequent** BIKE-flip changes; attach a decoder revision to the estimate. HQC's concatenated-code DFR analysis was more stable, but its bound assumes independence of coordinates of the effective error (footnote 2). [Annechini–Barenghi–Pelosi (ISIT 2026)](https://eprint.iacr.org/2026/795) remove this independence approximation in their HQC DFR model and find the older estimates conservative at the studied parameters. This is not a worst-key guarantee. In March 2025 NIST selected HQC, not BIKE or Classic McEliece; [current status](estimation.md) includes the separate ISO decision.
- **Rank metric.** Over F_(q^m), expand an error in a base-field basis: rank weight `r` is the rank of the resulting `m×n` matrix over F_q. Test rank and syndrome, not nonzero-coordinate count. [Bardet et al. (2020), §§3–7](https://arxiv.org/abs/2002.08322) use maximal minors of a support matrix as unknowns; sufficiently many independent linear constraints can replace a generic Gröbner computation. Do not assume achieving the expected rank just because equations outnumber unknowns. In the underdetermined regime compare hybrid and support-minors MinRank estimates. `RankSDEstimator(q=2,m=127,n=118,k=48,r=7).table()` (CryptographicEstimators v2.1.1, run 2026-12-09; see [contracts](estimation.md)) prints log₂ time 102.4 for `MaxMinors` against 283.4 for the best combinatorial rows (`ImprovedGRS`, `GuessingEnhancedGRS`), and `--` for `SupportMinors`: no estimate returned for that model on this input, which is not a lower bound. The authors report ROLLO-I-128/192/256 work exponents **70/86/158**, against **117/144/197** for the preceding algebraic analysis; [§7](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=930046) proposes larger parameters for ROLLO-I and RQC, not a practical recovery for every rank code. NIST reports that revised RQC keys and ciphertexts were each more than twice their initial round-two sizes. Neither advanced in 2020 ([NIST IR 8309 §§3.14, 3.16](https://nvlpubs.nist.gov/nistpubs/ir/2020/NIST.IR.8309.pdf)).

## Read the right leaderboard

Top listed rows checked 2026-12-09; recheck the linked **Hall of Fame** for each track, not just the news date. The [organizers](https://decodingchallenge.org) explicitly test generic decoding, not structural recovery, on the NIST-like tracks.

| Track | Top listed result | Record date |
|---|---|---|
| [Uniform binary SD, rate 1/2](https://decodingchallenge.org/syndrome/halloffame) | `n=580`, weight 71; [record 62](https://decodingchallenge.org/syndrome/record/62), seed 0, 107.69 GH200 GPU-hours vs 2 h 49 min 36 s elapsed | 2026-11-24 |
| [Goppa-like SD](https://decodingchallenge.org/goppa/halloffame) | `n=1409`, weight 26; **random linear code with Goppa-like parameters** | 2023-11-13 |
| [QC SD](https://decodingchallenge.org/q-c/halloffame) | `n=4098`, weight 64 | 2026-09-30 |
| [Low-weight codeword](https://decodingchallenge.org/low-weight/halloffame) | weight 204 in fixed length 1280; **smallest**, not largest | 2024-09-02 |
| [Large-weight ternary SD](https://decodingchallenge.org/large-weight/halloffame) | `n=250`, weight 247; inequality goes the other way | 2026-11-02 |

For record 62, [SD format](https://decodingchallenge.org/syndrome) omits the identity: the stored rows of `M` are the **columns** of the right block of `H=[I | Mᵀ]`. Split the published bit string `u || v` at 290; XOR `u` with the stored rows selected by `v`. This yields the file's syndrome, and the published string has 71 ones. That verifies the witness, not the hardware time.

## Prange support check on a shuffled Hamming code

This fixed example counts **invertible** candidate minors. It is not a random-code runtime benchmark. The planted weight-one error is unique because the nonzero columns are distinct. At large lengths solve only sampled minors by elimination; exhaustive enumeration here buys a check on the success probability.

```python
from itertools import combinations
from fractions import Fraction
from random import Random
from functools import reduce
from operator import xor

cols = list(range(1, 16))  # all nonzero binary columns of height 4
rng = Random(31)
rng.shuffle(cols)
plant = rng.randrange(15)
s = cols[plant]
good = bases = 0
for J in combinations(range(15), 4):
    # Tiny inverse table: subset of columns -> syndrome, stored in reverse.
    inv = {reduce(xor, (cols[j] for j in S), 0): S
           for k in range(5) for S in combinations(J, k)}
    if len(inv) != 16:
        continue
    bases += 1
    S = inv[s]
    if len(S) == 1:
        assert S == (plant,) and cols[S[0]] == s
        good += 1
assert (good, bases) == (224, 840) and Fraction(good, bases) == Fraction(4, 15)
```
