---
name: math-post-quantum-cryptography
description: "Assess non-lattice post-quantum constructions, interpret decoding and multivariate records, and compare concrete classical or quantum resource estimates with NIST security categories."
license: MIT
metadata:
  author: AeonDave
---

# Post-quantum cryptography

| Instance or claim | Cost to examine first | Tool or comparator | What the comparison assumes |
|---|---|---|---|
| Binary syndrome, bounded Hamming weight | Information-set decoding (ISD); price both the permutations and the lists | CryptographicEstimators `SDEstimator` | Random-code baseline, specified weight, solution count, memory cap and access price. Not a model of key structure or decoder failures. |
| Error of small **rank** over a base field | Rank syndrome decoding, support-minors or MaxMinors | CryptographicEstimators `RankSDEstimator`, `MREstimator` | Extension degree is not a Hamming weight; field expansion changes the equation count. |
| MQ preimage vs hidden oil space | Hybrid elimination for the former; structural and MinRank comparisons for the latter | `MQEstimator` for the solve, `UOVEstimator` / `MAYOEstimator` for structural rows; compare like tracks of the Fukuoka challenge | Finite field, equation/variable ratio, field equations, semi-regularity. An equivalent key and one valid signature are different outcomes. |
| Hash-tree signature | Multi-target hash properties, FORS subset resilience or one-time leaf reuse | FIPS 205 vs SP 800-208 | Number of keys and signatures; address separation. Is the next leaf chosen randomly or tracked in persistent state? |
| Proof of knowledge made noninteractive | Cheapest of solving the public relation and beating protocol soundness | Exact revision's Fiat–Shamir analysis | Repetitions, challenge space, classical/quantum oracle queries; AES cost alone does not price the transcript. |
| Isogeny claim | SIDH auxiliary torsion-point result vs abelian hidden shift vs quaternion/isogeny signatures | Check the actual public data; `math-elliptic-curve-cryptography` | These are not three estimates for the same problem. |
| A claimed NIST category | AES key search or SHA collision at comparable depth, width and success probability | NIST criteria §4.A.5; for lattice inputs use `math-lattice-cryptanalysis` | An operation, a logical gate and a physical qubit-cycle are not interchangeable. |

**Trust flags.** A verified syndrome or polynomial root certifies one instance, not a work factor. A measured challenge time is not a lower bound. CryptographicEstimators (v2.1.1, 2026-01-06) and lattice-estimator print **heuristic model minima** over the attacks they implement, under random-code, semi-regularity or GSA assumptions: no flag turns one into a bound, a `--` cell is a missing estimate, and that release predates the later 2026 UOV-family and Goppa-code results. A Grover query count excludes reversible oracle construction. A NIST selection is not a final standard; a candidate's advancement need not endorse its earlier parameters.

**Status checked 2026-12-09; recheck.** Final: FIPS 203, 204, 205 (2024-08-13). In development, no final text: FN-DSA (FIPS 206) and HQC-KEM (FIPS 207; HQC selected 2025-03-11). Additional signatures: nine round-three candidates announced 2026-05-14, HAWK withdrawn 2026-07-29, none selected. Classic McEliece: not selected by NIST, in an ISO amendment published June 2026, and subject to 2026 structural estimates below generic decoding. Sources are in the [status ledger](references/estimation.md).

- Load [Decoding and structured codes](references/codes.md) for a Hamming/rank estimate, decoding-challenge claim, or failure-rate argument. For code invariants as mathematics use `math-coding-theory`.
- Load [Multivariate estimates](references/multivariate.md) for an MQ record, MinRank model or oil-and-vinegar parameter claim. For Gröbner computation itself use `math-algebraic-geometry`.
- Load [Hash trees and proof-based signatures](references/signatures.md) when auditing signature limits, signer state, multi-target loss or the relation proved in a transcript. For reductions use `math-provable-security`; for primitive analysis use `math-symmetric-cryptanalysis`.
- Load [Costs, standards and calibration](references/estimation.md) when converting a resource estimate, dating a selection or distinguishing a parameter shortfall from a practical break.
