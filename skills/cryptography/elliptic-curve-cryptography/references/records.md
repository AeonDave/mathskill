# Records, quantum estimates and the asymptotic frontier

Every statement here is dated: checked against the linked page on **2026-12-09**. Recheck before calling anything a record or a best estimate.

## Completed classical ECDLP computations

Compare **subgroup** bits, field type, automorphisms used, and whether the scalar ranged over the whole group.

| Computation | Group | Resources reported |
|---|---|---|
| [Bos et al., §2.1](https://infoscience.epfl.ch/bitstreams/27b0e38a-693a-46e8-8a6e-64f1072d1a69/download) | secp112r1, prime field | ~215 PS3s, 13 January to 8 July 2009 |
| [Wenger–Wolfger, SAC 2014](https://eprint.iacr.org/2014/368) | 113-bit **Koblitz** curve | 18-core Virtex-6 cluster, extrapolated 24 days |
| [Wenger–Wolfger, 2015](https://eprint.iacr.org/2015/143) | sect113r1, a different computation | 10 Kintex-7 FPGAs |
| [Bernstein et al., 2016](https://eprint.iacr.org/2016/382.pdf) | sect113r2, **and** a 117.35-bit prime subgroup of a curve over F_(2^127) (cofactor 802) | up to 576 XC6SLX150 FPGAs for ~6.5 months on the latter |
| [Kusaka et al., ICISC 2017, abstract (published 2018)](https://doi.org/10.1007/978-3-319-78556-1_13) | 114-bit BN curve, **prime field**; rho using the sextic-twist symmetry, not a pairing transfer | 2,000 CPU cores, ~6 months |

A web search on the date above found no completed full-group computation above 117.35 bits (binary field) or 114 bits (prime field); that is a search result, not a proof of absence. Interval-restricted "puzzle" keys on secp256k1 are kangaroo computations in a known range and belong in a separate column: the [2025 challenge survey, Fig. 3](https://arxiv.org/pdf/2508.14011) reports 114 bits in 2020 and 129 bits by 2025 on GPU clusters. A 129-bit interval costs on the order of `2√w ≈ 2^65.5` additions; it is not a 129-bit group order solved by rho.

## Quantum circuit estimates (no ECDLP of cryptographic size has been executed)

| Source | Logical qubits | Toffoli gates | Applies to |
|---|---|---|---|
| [Roetteler et al. (2017), abstract](https://arxiv.org/abs/1706.06752) | `9n+2⌈log₂ n⌉+10` (2,330 for n=256) | `448n³log₂n+4090n³` | any n-bit prime field |
| [Babbush et al., whitepaper v2 (April 2026), abstract](https://arxiv.org/abs/2603.28846) | <1,200 or <1,450 | <90 million or <70 million | 256-bit; circuits withheld, validated by a zero-knowledge proof |
| [Luo et al., v3 (September 2026), abstract and Table 2](https://arxiv.org/html/2607.13816v3) | 835 (`3n+6⌊log₂n⌋+O(1)`) | 2^30.88 (`1056n³/log₂n+O(n²)`) | secp256k1, space-optimized |
| [Häner et al., ePrint 2026/1916, abstract](https://eprint.iacr.org/2026/1916) | ~1,450 | 40·10^6 | secp256k1 on a trapped-ion architecture: 19,397 physical qubits, ~25.7 days, estimated success 63% |

Fewer qubits costs more gates: the 835-qubit circuit needs about 2·10^9 Toffolis against fewer than 9·10^7 at <1,200 qubits. Do not mix rows, and do not convert a logical count into wall time without the architecture: the Babbush et al. figure of "minutes" with under half a million physical qubits assumes superconducting hardware, planar connectivity and a 10^−3 physical error rate; the trapped-ion estimate needs 19,397 physical qubits but weeks. None of the four is a measurement, and the three 2026 entries are preprints.

## Asymptotic frontier for prime-field ECDLP: conditional claims only

As of 2026-12-09 **no unconditional** `2^o(b)` algorithm is known for the discrete logarithm on a general elliptic curve over a b-bit prime field, and nothing changes a concrete cost estimate. Two preprints claim `2^o(b)` conditionally:

- [Akshima, Bacho, Huang, Kiltz, Nishaburi, Nooripoor, Tittelbach, Wiedijk, version 1.0 of 2026-12-02, abstract and §§1.2, 1.4](https://github.com/bochum-crypto/subexponential-ecdl/blob/main/subexponential-ecdl.pdf): expected time `2^O(b/(log b)^(1/4))` by index calculus whose relation search is a Boolean tensor-network contraction; covers any cofactor and fixed-genus hyperelliptic Jacobians, given the order of the base point. The authors state that the result "is conditional on Theorem D.1" of an October 2026 OpenAI manuscript, "which has not been peer-reviewed", and that they did not verify that theorem. Their own crossover estimate against rho is `log₂ b ≈ 10^15`: "no improvement" at P-256, P-521 or Ed25519 sizes.
- [Liu–Zhang–Ren, ePrint 2026/3020, abstract (revised 2026-12-03)](https://eprint.iacr.org/2026/3020): deterministic worst-case time `2^O(b/√(log log b))`, space `2^O(b/(log b)^(1/4))`, for prime-order curves over F_p and for F_p^*, "assuming" the same construction. The bound is weaker than the randomized one.

How to use this: `2^O(b/(log b)^(1/4))` is not `L(α)` for any α<1, so neither claim is index calculus in the sense of the finite-field sieves, and neither supplies constants for a 256-bit curve. Keep the rho constants for every concrete estimate. Write "no unconditional `2^o(b)` algorithm is known" instead of "ECDLP requires `√r`", and cite the condition when quoting either bound. The generic-group lower bound `Ω(√r)` is untouched: both algorithms read point coordinates.
