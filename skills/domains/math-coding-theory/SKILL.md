---
name: math-coding-theory
description: "Bound, construct, decode and compute with error-correcting codes: limits on A_q(n,d) and best known linear codes, minimum distance and weight enumerators, code families and their capacity or list-decoding guarantees, and information-theoretic limits (capacity, finite blocklength, entropy inequalities), with the trust level of each answer."
license: MIT
metadata:
  author: AeonDave
---

# Coding Theory

## Triage by problem shape

| Shape | Machinery and call | What the answer certifies, or the barrier | Load |
|---|---|---|---|
| Upper bound on A_q(n,d) (any code) | Delsarte LP `codes.bounds.delsarte_bound_hamming_space(n,d,q)` (Sage); SDP (Schrijver 2005) for n ≤ ~28 | A dual polynomial checked in exact arithmetic is the proof; the solver's number alone is not | bounds |
| Is [n,k,d]_q a record / optimal? | codetables.de `BKLC/BKLC.php?q=&n=&k=` (q ≤ 9, n ≤ 256/243/256/130/100/130/130) | Lower bound = explicit code; upper bound = proof; gap means open | bounds |
| Rate vs relative distance as n → ∞ | GV (below), Elias/MRRW (above); TVZ AG codes for square q ≥ 49 | Binary GV not beaten in exponent (open; re-check) | bounds |
| Exact d of a given code | Sage `C.minimum_distance()`; GUAVA `MinimumWeight`; Magma | Exhaustive, so exact; NP-hard in general (Vardy 1997) | computation |
| d too costly: bracket it | low-weight word (ISD, GUAVA `DecreaseMinimumDistanceUpperBound`) ⇒ upper; BCH/designed distance, Griesmer ⇒ lower | A found word proves d ≤ w; random search never proves d ≥ w | computation |
| Weight enumerator, consistency, existence | `C.weight_distribution()`, MacWilliams, LP feasibility | Integral nonnegative dual distribution is necessary, not sufficient | computation |
| Decode RS/BCH/Goppa/AG | Berlekamp–Massey, Sugiyama, Berlekamp–Welch; Guruswami–Sudan to 1−√R | Unique decoding to ⌊(d−1)/2⌋; general decoding NP-hard (1978) | families |
| Which family achieves capacity / list-decoding capacity | Polar (Arıkan), spatially coupled LDPC, RM (Abbe–Sandon 2023), folded RS | Each theorem names channel, decoder, bit vs block error | families |
| Locally testable/decodable, quantum LDPC | c³-LTC and good qLDPC (2021–22); 2- and 3-query LDC lower bounds | Status table dated | families |
| Best rate at blocklength n, error ε | PPV normal approximation; RCU and meta-converse bounds | Approximation with O(log n) error; bounds are proofs | information |
| Is a linear entropy inequality valid? | Elemental-inequality LP (ITIP, psitip) | LP min 0 proves Shannon-type; negative min refutes only Shannon-provability | information |
| Zero-error capacity, network coding rates | Lovász ϑ, Haemers bound; max-flow multicast | Θ(C₅)=√5; linear codes insufficient beyond multicast | information |

Siblings, optional: `math-post-quantum-cryptography` (McEliece-type schemes, ISD attack costs), `math-combinatorial-designs` (designs from codewords, Assmus–Mattson), `math-fields-and-galois-theory` (finite-field arithmetic, cyclotomic cosets), `math-linear-algebra` (rank, kernels over F_q), `math-extremal-and-probabilistic-combinatorics` (random-code and entropy-compression arguments), `math-optimization` (LP/SDP solvers).

## Trust flags

- Sage `delsarte_bound_hamming_space(n,d,q)`: exact LP solve (PPL default), but `sage.coding.delsarte_bounds.krawtchouk` feeds it float coefficients, so the value can miss the LP optimum in the last digits (85.33333333333312, not 256/3, for (11,4,2) in Sage 10.10). Treat it as an estimate; the proof is the dual polynomial checked in exact arithmetic. Another `solver=` is floating point outright. `isinteger=True` forces integral distance distributions, valid for linear (distance-invariant) codes only: its documented 148 for (23,10) is not a bound on A_2(23,10).
- Sage `codesize_upper_bound(n,d,q)` default = min of Singleton, Hamming, Plotkin, Elias: proved but weak (93 for (10,3), true value 72). `algorithm='gap'` reads GUAVA tables frozen in 2006; `'LP'` gives Delsarte.
- codetables.de: lower bounds are constructed codes (Magma); upper bounds are mostly from Brouwer's tables and weak for GF(7), n > 50. Cite the entry with its fetch date.
- Sage `minimum_distance()`: exact (GAP enumeration), fields ≤ 256 only, exponential time. GUAVA `MinimumDistanceLeon` is probabilistic (upper bound with no proof of minimality).
- BCH designed distance is a lower bound; the true d can be larger. Sage `BCHCode(...).minimum_distance()` computes the true value.
- Sage decoders: `BerlekampWelch`, `Gao`, `KeyEquationSyndrome` raise `DecodingError` beyond ⌊(d−1)/2⌋; `GuruswamiSudan` returns a list (empty, or several codewords); `InformationSet` is randomized.
- Capacity theorems are asymptotic and decoder-specific (MAP vs BP vs SC); a finite code's performance needs simulation or finite-length bounds.
- An entropy LP with negative minimum does not refute the inequality: Zhang–Yeung is valid and not Shannon-type.

## Load on demand

- Load [bounds-and-tables.md](references/bounds-and-tables.md) when bounding A_q(n,d) or a linear code's d, computing or certifying an LP/SDP bound, reading codetables.de, or claiming a record or optimality.
- Load [families-and-decoding.md](references/families-and-decoding.md) when choosing a family, decoder or list decoder, citing a capacity or LTC/LDC/qLDPC result, or using MacWilliams identities.
- Load [information-theory.md](references/information-theory.md) when stating capacity with hypotheses, estimating finite-blocklength rates, checking an entropy inequality, or working with zero-error capacity or network coding.
- Load [computation.md](references/computation.md) when computing a minimum distance or weight distribution in Sage, GUAVA or Magma, choosing exact versus bounding methods, or producing a checkable certificate.
