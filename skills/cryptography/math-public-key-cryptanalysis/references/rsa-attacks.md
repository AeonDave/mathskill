# RSA attacks by structure or leak

Notation: N = pq with n bits, public exponent e, private exponent d, CRT exponents d_p, d_q. "Proved" means the bound is a theorem; "heuristic" means the published method relies on an unproved step. Records and scan figures carry their year: recheck before quoting them as current. Runnable versions of the starred attacks are in [worked-attacks-rsa.md](worked-attacks-rsa.md).

## Factor N from the public key alone

| Structure | Attack and exact condition | Cost | Source |
|---|---|---|---|
| Many keys from related generators | Batch GCD*: P = ∏N_i by product tree, z_i = P mod N_i² by remainder tree, output gcd(N_i, z_i/N_i). Finds every N_i sharing a prime with another key. Deduplicate first: repeated copies alone give N_i and reveal no factor. With distinct semiprimes, N_i means both primes occur elsewhere | Quasi-linear; 11,170,883 **distinct** moduli took 5.5 h on one core, the product tree was 24 levels of about 2 GB | [Heninger–Durumeric–Wustrow–Halderman 2012, §3.3 Alg. 1](https://factorable.net/weakkeys12.extended.pdf): RSA keys of 0.50% of TLS hosts. [Lenstra et al. 2012](https://eprint.iacr.org/2012/064): 12720 of 4.7 million 1024-bit moduli |
| Close primes | Fermat*: a = ⌈√N⌉, a+1, … until a² − N is a square. Steps = (p+q)/2 − ⌈√N⌉ ≈ (p−q)²/(8√N). Since p lies within \|p−q\| of √N, guessing about k more bits of p brings the n/4-known-bits theorem below into range instead | \|p−q\| = 2^k·N^{1/4} costs 2^{2k−3} steps. [FIPS 186-5, A.1.3 step 5.5](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.186-5.pdf) rejects \|p−q\| ≤ 2^{n/2−100}, which leaves 2^{n/2−203} steps | Keys in the wild came from one library and fell in one or two steps: [Böck 2023](https://eprint.iacr.org/2023/026) |
| Primes p = k·M + (65537^a mod M), M = P_j# (ROCA, Infineon RSALib) | Fingerprint*: log_65537(N) mod M exists. j = 39, 71, 126, 225 for key sizes 512–960, 992–1952, 1984–3936, 3968–4096. Factoring: Coppersmith on a divisor M′ of M, enumerating a | Worst-case **estimates**: 1.93 CPU-hours (512), 97.1 CPU-days (1024), 140.8 CPU-years (2048); 2.84·10^25 years (3072) and 1.28·10^9 years (4096) with the published parameters; expected time is half | [Nemec–Sys–Svenda–Klinec–Matyas 2017, §2.2, Table 1](https://crocs.fi.muni.cz/_media/public/papers/nemec_roca_ccs17_preprint.pdf) |
| p−1 or p+1 smooth | Pollard p−1, Williams p+1: every prime power of p−1 below B1 except one prime below B2. `ecm -pm1 B1` and `-pp1`; flags and exit status are in `math-number-theory` | O(B1) multiplications mod N | The authors argue for a negligible gain over random primes of the same size, not zero: [Rivest–Silverman](https://people.csail.mit.edu/rivest/pubs/RS01.version-1999-11-22.pdf) |
| r > 2 balanced primes | ECM cost depends on the smallest prime, NFS on N. Largest "safe" r: 3 at 1024 and 2048 bits, 4 at 4096, 5 at 8192 (2006 estimate from ECM and NFS heuristics, recompute for today) | — | [Hinek, Table 1](https://cacr.uwaterloo.ca/techreports/2006/cacr2006-16.pdf) |
| N = p^r·q | Lattice factoring: polynomial time when r ≈ log p, asymptotically faster than ECM from r ≈ √(log p) (r ≈ 23 for 512-bit primes) | — | [Boneh–Durfee–Howgrave-Graham 1999](https://link.springer.com/content/pdf/10.1007/3-540-48405-1_21.pdf) |

Nothing above applies: the cost is general factoring. See [feasibility-and-key-sizes.md](feasibility-and-key-sizes.md).

## Exponent choices

| Given | Result | Status |
|---|---|---|
| d small, q < p < 2q, ed ≡ 1 mod φ(N) (not merely mod λ(N)) | Wiener*: d < N^{1/4}/3 is recovered from the convergents of e/N ([Boneh, Thm 2](https://crypto.stanford.edu/~dabo/pubs/papers/RSA-survey.pdf)). The method provably works up to d ≤ N^{1/4}/18^{1/4} ≈ N^{1/4}/2.06 and a counterexample exists at d = ⌊N^{1/4}/2⌋ + 1 ([Susilo–Tonien–Yang 2019](https://link.springer.com/chapter/10.1007/978-3-030-21548-4_21)) | Proved. "d < N^{1/4}" without the constant is false as a guarantee |
| d < N^{0.292} | Boneh–Durfee lattice attack: route to `math-lattice-cryptanalysis` | Heuristic |
| r-prime modulus, balanced | Continued fractions recover d < N^{1/(2r)}/√(2(2r−1)) ([Hinek, Attack 1](https://cacr.uwaterloo.ca/techreports/2006/cacr2006-16.pdf)) | Proved |
| d_p, d_q small, d large | Not covered by Wiener or Boneh–Durfee: `math-lattice-cryptanalysis` holds the CRT-exponent bounds | Heuristic |
| Any (e, d) pair | N factors in expected polynomial time ([Boneh, Fact 1](https://crypto.stanford.edu/~dabo/pubs/papers/RSA-survey.pdf))*. A modulus shared by users with different exponents is broken by each user | Proved (Las Vegas) |
| Same m under coprime e₁, e₂, same N | m = c₁^u·c₂^v with u·e₁ + v·e₂ = 1* | Identity |
| e small | ⌊(kN+1)/e⌋ for the right k ≤ e matches the top half of d: half of d is public ([Boneh, §4.5](https://crypto.stanford.edu/~dabo/pubs/papers/RSA-survey.pdf)) | Proved |

## Small public exponent, message side

| Given | Condition | Source |
|---|---|---|
| Same unpadded m to k recipients, exponent e | Håstad*: pairwise coprime N_i, m < min N_i, k ≥ e: CRT gives m^e over ℤ, then an exact root | Elementary |
| c_i = f_i(m)^{e_i} mod N_i with public polynomials f_i | k > max_i(e_i·deg f_i) and m < min N_i. Needs Coppersmith; Håstad's own proof needed d(d+1)/2 equations. Fixed public padding does not help; randomized padding does | [Boneh, Thm 6](https://crypto.stanford.edu/~dabo/pubs/papers/RSA-survey.pdf) |
| m₁ = a·m₂ + b known, same (N, e) | Franklin–Reiter*: gcd(x^e − c₂, (ax+b)^e − c₁) over ℤ/N is x − m₂. Always linear for e = 3; for larger e a nonlinear gcd is possible but rare. Naive Euclid is quadratic in e, so e = 65537 needs a half-gcd | [Boneh, Lemma 7](https://crypto.stanford.edu/~dabo/pubs/papers/RSA-survey.pdf); [Coppersmith–Franklin–Patarin–Reiter 1996](https://link.springer.com/content/pdf/10.1007/3-540-68339-9_1.pdf) for degree-δ relations among k messages |
| Same m, two random pads of ≤ ⌊n/e²⌋ bits appended | Coppersmith short pad*: Δ = r₂ − r₁ is a small root of Res_x(x^e − c₁, (x+y)^e − c₂), degree e² in y; then Franklin–Reiter. For e = 3 pads below n/9 bits; useless at e = 65537 | [Boneh, Thm 8](https://crypto.stanford.edu/~dabo/pubs/papers/RSA-survey.pdf); [Coppersmith 1996](https://link.springer.com/content/pdf/10.1007/3-540-68339-9_14.pdf) |
| e = 3, high bits known, unknown low part below N^{1/3} | Stereotyped message: the unknown part is a root below N^{1/3} | [Coppersmith 1996, abstract](https://link.springer.com/content/pdf/10.1007/3-540-68339-9_14.pdf) |
| Unpadded m of at most b bits (a session key) | Meet in the middle on m = m₁m₂: 2·2^{b/2} exponentiations, 2^{b/2}·b bits of memory, succeeds for 18% of plaintexts | [Boneh–Joux–Nguyen 2000](https://link.springer.com/content/pdf/10.1007/3-540-44448-3_3.pdf) |

Do not confuse the univariate theorem bound (Coppersmith, Cor. 2) with the radius obtained in one fixed lattice run. Measured on a 1024-bit N with e = 3 (bound 113 bits): Sage `small_roots` found an 80-bit pad difference with `epsilon=1/40` in 0.6 s and a 100-bit one with `epsilon=1/80` in 10 s. With the default `epsilon` (β/8 > 1/9) it returned no root at degree 9, even for a 20-bit pad.

## Partial knowledge and faults

- **Known bits.** n/4 high or low bits of p factor N ([Boneh, Thm 10](https://crypto.stanford.edu/~dabo/pubs/papers/RSA-survey.pdf), Coppersmith). ⌈n/4⌉ low bits of d give d in time linear in e·log e, so only for small e ([Thm 9](https://crypto.stanford.edu/~dabo/pubs/papers/RSA-survey.pdf); [Boneh–Durfee–Frankel 1998](https://link.springer.com/content/pdf/10.1007/3-540-49649-1_3.pdf): for prime e in [N^{1/4}, N^{1/2}] half the bits). Random bit positions with small e: fractions 0.27 of (p, q, d, d_p, d_q), 0.42 of (p, q, d) or 0.57 of (p, q) are thresholds for the paper's random-bit model and heuristic runtime analysis, not guarantees for every mask ([Heninger–Shacham 2009](https://eprint.iacr.org/2008/510)). Bounds for other leak shapes and the lattice constructions belong to `math-lattice-cryptanalysis`: state which quantity is known and where the known bits sit before quoting any of them.
- **CRT fault***. One signature s′ correct modulo q and wrong modulo p, on a known padded m: gcd(s′^e − m, N) = q (Lenstra's variant). With a correct s for the same m and unknown m: gcd(s − s′, N) = q. The fault model is "any error confined to one half" ([Boneh–DeMillo–Lipton 1997, §2](https://link.springer.com/content/pdf/10.1007/3-540-69053-0_4.pdf); [Joye–Lenstra–Quisquater 1999, §2, Prop. 1](https://link.springer.com/content/pdf/10.1007/s001459900055.pdf)). Deterministic padding makes m known: passive collection of failed TLS handshakes with PKCS#1 v1.5 signatures yielded private keys ([Sullivan et al. 2022](https://www.usenix.org/system/files/sec22-sullivan.pdf)). When part of m is unknown to the observer (SSH, IKE) the remainder is a small-root problem ([Ryan–He–Sullivan–Heninger 2023](https://eprint.iacr.org/2023/1711)).

## Oracles

| Oracle | Queries | Source |
|---|---|---|
| PKCS#1 v1.5 conformance (P), not merely its two-byte prefix (A) | Paper's estimate 3/Pr(P) + 16k/Pr(P\|A), k the byte length (k ≥ 64 for the quoted bounds), 0.18·2^{−16} < Pr(P) < 0.97·2^{−8}: about 2^20 for 1024 bits. Returns m^d for any chosen value, so it also signs | [Bleichenbacher 1998, §3.2](https://archiv.infsec.ethz.ch/education/fs08/secsem/bleichenbacher98.pdf) |
| Same, improved search | 1024-bit key, unknown valid ciphertext: median 14,500 (mean 49,000) against 163,000 (215,000) for the original; 3,800 median with the most permissive device oracle | [Bardou et al. 2012](https://eprint.iacr.org/2012/417) |
| "Decryption is below B = 2^{8(k−1)}" (OAEP leading byte) | A little over log₂ N: about 1100 for 1024 bits | [Manger 2001, §3](https://link.springer.com/content/pdf/10.1007/3-540-44647-8_14.pdf) |
| SSLv2 export oracle against TLS (DROWN) | 2048-bit: 1,000 recorded handshakes, 40,000 connections, 2^50 offline work | [Aviram et al. 2016](https://drownattack.com/drown-attack-paper.pdf) |

The oracle strength decides the count: one that also checks padding length or the payload answers "valid" less often and multiplies the queries ([Böck–Somorovsky–Young 2018, §3.3](https://eprint.iacr.org/2017/1189)). Measure Pr(valid) on random multiples before estimating.

## Signature forgery and malleability

- **Lax PKCS#1 v1.5 verification, e = 3***. If the verifier accepts `00 01 FF…FF 00 ‖ DigestInfo ‖ hash` followed by unchecked bytes, an integer cube with that prefix is a valid signature and no modular reduction occurs ([Bleichenbacher's 2006 rump-session attack, reported by Finney](https://mailarchive.ietf.org/arch/msg/openpgp/5rnE9ZRN1AokBVj3VqblGlP63QE/)). Consecutive cubes near 2^{n−15} are 3·2^{2(n−15)/3} apart, so a prefix of h bits can be hit when n > 3h − 25 (checked numerically: 1296 bits for SHA-256 and 912 for SHA-1 with a single FF byte). For exponent e the room needed is about n(1 − 1/e).
- **ISO/IEC 9796-2 and other affine paddings.** Desmedt–Odlyzko: ask for signatures on messages whose padded values μ(m_i) are smooth, then combine them multiplicatively into μ(m*) ([Coron–Naccache–Stern 1999](https://link.springer.com/content/pdf/10.1007/3-540-48405-1_1.pdf)). The cost is governed by the size of the part of μ(m) the attacker cannot control (the digest), not by n. For the amended standard (digest ≥ 160 bits, 2^61 by the original method) a forgery on a 2048-bit modulus took two days on 19 servers and 800 USD (computed for e = 2; odd e costs no more) ([Coron–Naccache–Tibouchi–Weinmann 2009](https://link.springer.com/content/pdf/10.1007/978-3-642-03356-8_25.pdf)).
- **Blinding.** For any r, a signature on r^e·m yields one on m ([Boneh, §2.2](https://crypto.stanford.edu/~dabo/pubs/papers/RSA-survey.pdf)); the same identity turns every decryption oracle into a chosen-ciphertext attack on unpadded RSA and is the engine of the oracle attacks above.
