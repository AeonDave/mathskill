---
name: math-public-key-cryptanalysis
description: "Match an RSA, finite-field Diffie-Hellman, DSA or ElGamal key, parameter set, transcript, oracle or leak to the published attack that applies, with its exact hypothesis, cost and tool call, or turn a key size into a dated attack cost."
license: MIT
metadata:
  author: AeonDave
---

# Public-key cryptanalysis

| Given | Attack | Must hold | Cost | Reference |
|---|---|---|---|---|
| Many RSA moduli | Batch GCD | Two moduli share one prime | Quasi-linear | RSA |
| One modulus, suspect generator | Fermat; ROCA fingerprint; p ± 1 | \|p−q\| = 2^k·N^{1/4}; N mod M ∈ ⟨65537⟩; p ± 1 smooth | 2^{2k−3} steps; 141 CPU-years at 2048 bits; O(B1) | RSA |
| Large e (small d?) | Wiener, then Boneh–Durfee | Balanced primes, φ-based RSA: d < N^{1/4}/3 proved; d < N^{0.292} heuristic | Milliseconds; lattice | RSA, `math-lattice-cryptanalysis` |
| Small e, several ciphertexts | Håstad; Franklin–Reiter; short pad | e copies of one unpadded m; known affine relation; pads below n/e² bits | Integer root; O(e²) gcd; lattice | RSA |
| Bits of p, d, d_p | Coppersmith; branch and prune | n/4 high or low bits of balanced p; 27% random bits across the five key components | Lattice; heuristic runtime model | RSA, `math-lattice-cryptanalysis` |
| Faulty RSA-CRT signature | gcd(s^e − m, N) | Error in one half only, m known | One gcd | RSA |
| Padding or range oracle | Bleichenbacher; Manger | `00 02` prefix visible; top byte visible | 10^4 to 10^6 queries; about log₂ N | RSA |
| Lax verifier, affine padding | e = 3 cube root; Desmedt–Odlyzko | Unchecked tail of 2n/3 bits; chosen messages | One root; digest-size dependent | RSA |
| DH or DSA parameters | Pohlig–Hellman; trapdoor checks | ord(g) has small factors; p unproved or unseeded | Σ √r_i | DL |
| Static key, unchecked peer value | Lim–Lee confinement | No test y^q = 1, small primes in (p−1)/q | One query per prime | DL |
| Short exponent | Kangaroo | x < 2^t | 2·2^{t/2} | DL |
| Shared prime up to 1024 bits | NFS precomputation | p fixed across users | Once per p, then core-days per log | DL, feasibility |
| DSA or ECDSA signatures | Nonce relations | Repeated r, known affine link; bias is a hidden number problem | Linear algebra; lattice | DL, `math-lattice-cryptanalysis` |
| ElGamal signatures | Bleichenbacher forgery | g smooth, g \| p−1, p ≡ 1 mod 4 | Two exponentiations | DL |
| Static DH oracle | Brown–Gallant, Cheon | d \| q ± 1 and d queries | √(q/d) + √d | DL |
| "Is n bits enough until year Y?" | Record-anchored extrapolation; tables; Shor estimates | Dated sources | — | feasibility |

## Trust flags

- **Theorem or heuristic.** Wiener, Håstad, Franklin–Reiter at e = 3, the CRT-fault gcd and univariate Coppersmith are theorems. The usual Boneh–Durfee bound relies on an independence heuristic; kangaroo and rho counts are heuristic averages. Failure of continued fractions neither certifies safety nor guarantees success of a lattice attack.
- **Asymptotic exponents.** A theorem's radius is not a particular solver's success radius. On 1024 bits with e = 3 Sage reached a 100-bit pad (limit 113) in 10 s with `epsilon=1/80`; the default `epsilon` finds nothing at degree 9.
- **Sage 10.10.** Polynomial `gcd` support over `Zmod(N)` depends on the ring implementation (works at N=35, unavailable at N=2^64+1); multivariate `resultant` refused both: write the Euclid loop with `.monic()`, eliminate over ℤ and reduce.
- **Batch GCD** returning N_i is not a factorization: duplicate moduli alone suffice to give this result.
- **`ecm -pm1 B1`** finding nothing does not certify nonsmoothness of p − 1. Its "prime factor" is a probable prime.
- **Discrete-log tools.** `gp` exits with status 0 after `znlog` overflows the stack; CADO-NFS `-dlp` returns logs modulo one prime in an unknown base. Verify g^x = h yourself.
- **L_N[1/3, c] with o(1) = 0 is not a cost**: 2^79 from the formula versus ≈2^67 cycles inferred from RSA-250 core-years at the reference clock. Quote core-years on named hardware, extrapolated from a named record.
- **Dated (2026-12-09).** SP 800-57 Part 1 Rev. 5 is final, Rev. 6 a draft. NIST IR 8547 (final, October 2026) replaces its 2031 cutoff: quantum-vulnerable public-key schemes deprecated after 2030, disallowed after 2035. Do not rank RSA-2048 designs by qubits alone: the 2026 neutral-atom estimate of 11,033 physical qubits assumes a 1 ms cycle and about 43,000 days (feasibility, Fig. 3b of Cain et al.).

## Load on demand

- Load [rsa-attacks.md](references/rsa-attacks.md) when the target is an RSA key, ciphertext, signature, oracle or leak and you need the condition, bound and source of the attack.
- Load [discrete-log-attacks.md](references/discrete-log-attacks.md) when the target is finite-field DH, DSA or ElGamal: group validation, shared or trapdoored primes, nonces, forgeries, static-key oracles.
- Load [feasibility-and-key-sizes.md](references/feasibility-and-key-sizes.md) when a bit length must become a cost, a recommendation or a quantum estimate, or before running CADO-NFS.
- Load [worked-attacks-rsa.md](references/worked-attacks-rsa.md) for runnable Wiener, Håstad, Franklin–Reiter and short pad, batch GCD, Fermat, CRT fault, e = 3 forgery and ROCA fingerprint.
- Load [worked-attacks-discrete-log.md](references/worked-attacks-discrete-log.md) for runnable Pohlig–Hellman, kangaroo, subgroup confinement, DSA nonce recovery and ElGamal forgery.

Siblings, optional: `math-lattice-cryptanalysis` (Coppersmith, Boneh–Durfee, hidden number problem), `math-number-theory` (factoring and discrete-log method selection, records, primality proofs, PARI and ECM flags), `math-elliptic-curve-cryptography` (ECDLP, curve validation), `math-post-quantum-cryptography` (replacements), `math-provable-security` (what a padding proof does and does not cover), `sagemath` (writing the attack in Sage).
