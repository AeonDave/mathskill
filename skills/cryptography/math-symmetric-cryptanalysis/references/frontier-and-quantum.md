# Frontier tables (dated) and quantum attacks

Literature snapshot, 2026-12-09. Rows are published trade-offs or attributed preprint estimates, not joint optima; blank cells mean not specified here, not zero. Before claiming a record, compare the newest paper's table under the same goal, round convention, oracle model and cost unit.

## AES (10, 12, 14 rounds), single key unless stated

| Target | Attack | Data | Time | Memory | Source |
|---|---|---|---|---|---|
| 5 rounds | Retracing boomerang key recovery | 2^15 adaptive chosen texts (both directions) | 2^16.5 | 2^9 blocks | [Dunkelman–Keller–Ronen–Shamir, EUROCRYPT 2020](https://eprint.iacr.org/2019/1154) |
| 6 rounds | Partial sums + FFT, implemented | 2^33 chosen plaintexts | 2^46.4 additions | about 2^27 blocks (low-memory variant) | [Dunkelman et al., EUROCRYPT 2024, §3.5](https://link.springer.com/chapter/10.1007/978-3-031-58716-0_5) |
| AES-128, 7 rounds | Meet-in-the-middle | 2^97 | 2^99 | 2^98 | DFJ13 as tabulated by [Leurent–Pernot, Table 2](https://eprint.iacr.org/2020/1253) |
| AES-128, 7 rounds | Impossible differential | 2^104.9 | 2^110.9 | 2^71.9 | [Leurent–Pernot, Table 2](https://eprint.iacr.org/2020/1253) |
| 7 rounds | Key-independent secret-key distinguisher, no key recovery | 2^126.2 | 2^126.2 | 2^126.2 | [Shin et al., ASIACRYPT 2026](https://eprint.iacr.org/2026/980) |
| AES-192, 8 rounds | Meet-in-the-middle | 2^107 | 2^172 | 2^96 | [Derbez–Fouque–Jean](https://eprint.iacr.org/2012/477) |
| AES-192, 9 rounds | Corrected meet-in-the-middle | 2^121 chosen plaintexts | 2^187.6 encryptions | 2^172.3 **bytes** | [Lu–Zhou, CT-RSA 2024](https://doi.org/10.1007/978-3-031-58868-6_6): the 2014 distinguisher rotated the key-schedule word the wrong way |
| AES-256, 9 rounds | Meet-in-the-middle | 2^120 | 2^203 | 2^203 | [Derbez–Fouque–Jean](https://eprint.iacr.org/2012/477) |
| AES-128 / 192 / 256, full | Biclique (accelerated key search) | 2^88 / 2^80 / 2^40 | 2^126.18 / 2^189.74 / 2^254.42 | 2^8 | [Bogdanov–Khovratovich–Rechberger](https://eprint.iacr.org/2011/449) |
| Full AES, full codebook | Biclique trade-off | 2^128 | 2^125.56 / 2^189.51 / 2^253.87 | | [Bogdanov et al., ICISC 2014](https://eprint.iacr.org/2014/932) |
| AES-256, full, 4 related keys | Boomerang | 2^99.5 | 2^99.5 | 2^77 | [Biryukov–Khovratovich](https://eprint.iacr.org/2009/317) |

The non-biclique single-key recoveries tabulated here reach 7/9/9 rounds. Even at fewer rounds the data model changes the comparison: [Kölbl (2026), abstract](https://eprint.iacr.org/2026/1865) reports 4-round recovery with just 3 chosen plaintexts in 2^40 time.

## SHA-2 (SHA-256: 64 steps; SHA-512: 80 steps)

| Function | Result | Cost | Status, source |
|---|---|---|---|
| SHA-256 | 31-step collision | 2^65.5 (2013); practical pair (2024) | [Mendel–Nad–Schläffer](https://eprint.iacr.org/2015/350); table in [Zhang et al.](https://eprint.iacr.org/2026/232) |
| SHA-256 | 37-step collision; 36-step | estimated time 2^119.1, memory 2^39.9; time 2^94.4, memory 2^12.6 (approximately unbiased intermediate chaining value) | EUROCRYPT 2026, [Zhang et al., Table 1](https://eprint.iacr.org/2026/232) |
| SHA-256 | 38-step collision | earlier estimate 2^104.3; later standard-IV pair, **expected** 2^54.8 reduced compression calls plus 2^57.5 table accesses (7.4 GB) | Preprints [2026/1120](https://eprint.iacr.org/2026/1120), [2026/2913](https://eprint.iacr.org/2026/2913) |
| SHA-256 | 39-step collision | 2^108.8 scalar compressions per expected collision; not the expected waiting time to the first under clustering (model-dependent upper bound 2^124.6) | Preprint [2026/2867](https://eprint.iacr.org/2026/2867) |
| SHA-256 | 39-step semi-free-start collision | practical | [Li–Liu–Wang, EUROCRYPT 2024](https://eprint.iacr.org/2024/349) |
| SHA-224 | 40-step free-start collision | practical | [same](https://eprint.iacr.org/2024/349) |
| SHA-512 | 28-step collision practical, 31-step theoretical | | [same](https://eprint.iacr.org/2024/349) |
| SHA-512 | 38- and 39-step collisions, theoretical; 36-step standard-IV pair | 2^99.0 and 2^128.6 estimated online costs in the uniform chaining-value model; pair at 36, not 39 | Preprints [Yuan–Yu](https://eprint.iacr.org/2026/3005), [Huang](https://eprint.iacr.org/2026/2991) |
| SHA-256 / SHA-512 | Preimage, 45 / 50 steps | 2^255.5 / 2^511.5 | [Khovratovich–Rechberger–Savelieva, Table 1](https://eprint.iacr.org/2011/286) |
| SHA-256 / SHA-512 | Preimage, 47 / 51 steps | 2^255.6 / 2^511.7 | [Guo et al., EUROCRYPT 2026, Table 1](https://eprint.iacr.org/2026/353) |
| SHA-256 / SHA-512 | Pseudo-preimage, 52 / 57 steps | 2^255 / 2^511 | [Khovratovich et al., Table 1](https://eprint.iacr.org/2011/286) |

Do not conflate a paper's estimated per-collision work with measured work to its first pair, or omit offline table construction. Verify a claimed colliding pair yourself: it is a certificate (`hash-functions-and-macs.md`).

## SHA-3 / Keccak (24 rounds)

| Target | Result | Source |
|---|---|---|
| 5-round SHAKE128, SHA3-224, SHA3-256 | Real collisions | [Guo et al., J. Cryptology 2020](https://doi.org/10.1007/s00145-019-09313-3) |
| All six SHA-3 functions, up to 5 rounds | Collision attacks; 4-round SHA3-512 in 2^237, 5-round SHAKE256 in 2^185 | [Zhang–Hou–Liu, EUROCRYPT 2023](https://doi.org/10.1007/978-3-031-30634-1_8) |
| 6-round SHAKE128, 160-bit output | Practical collision reported at about 2^47.82; 6-round SHA3-224 and SHA3-256 results are **near**-collisions, not collisions | [Tu et al., 2026 preprint](https://eprint.iacr.org/2026/2107); theoretical 6-round SHAKE256 in [Zhang et al., 2026 preprint](https://eprint.iacr.org/2026/3041) |
| 4-round Keccak-512 / SHA3-512 | Meet-in-the-middle preimage: time 2^504.58, memory 2^108; includes padding (§4, remark) | [Qin et al., EUROCRYPT 2023](https://eprint.iacr.org/2022/1714) |
| 5 rounds of four SHA-3 instances; 4 rounds of five | Preimage attacks by internal differentials | [Zhang–Hou–Liu, EUROCRYPT 2025](https://eprint.iacr.org/2025/439) |
| Full Keccak-f permutation | Zero-sum sets of size 2^1575, not a hash collision attack | [Boura, slide 22](https://christinaboura.wordpress.com/wp-content/uploads/2019/11/rennes-seminar-2012-boura.pdf) |

## ChaCha (20 rounds, 256-bit key)

| Rounds | Result | Source |
|---|---|---|
| 7 | Key recovery 2^230.86 → 2^221.95 | [Beierle–Leander–Todo, CRYPTO 2020](https://eprint.iacr.org/2020/775); [Dey et al., EUROCRYPT 2022](https://eprint.iacr.org/2022/536) |
| 7 and 7.5 | Distinguishers 2^166.89 and 2^251.4; 7-round key recovery 2^206.8 | [Bellini et al., ToSC 2023](https://doi.org/10.46586/tosc.v2023.i2.189-223) |
| 7.5 | Key recovery below brute force: time 2^254.6, data 2^125.3 | [Wang et al., 2025 extension of CRYPTO 2023, Table I starred row](https://eprint.iacr.org/2025/2334) |
| 7 and 7.5 | Key recovery 2^142.08 and 2^242.02, stated as best known | [Wang et al., IEEE IoT Journal 2026](https://eprint.iacr.org/2026/1837) |
| 8 | Related-key attack on ChaCha8, time 2^253.3, data 2^99.2 | [2025/2334](https://eprint.iacr.org/2025/2334) |

These attacks combine a short differential, a linear extension and probabilistic neutral bits, and their correlations are partly measured and partly derived from linear approximations of modular addition. The theoretical biases used in earlier attacks have been revised ([Okada–Nagai–Miyaji, INDOCRYPT 2025](https://eprint.iacr.org/2025/2128)). Apply `statistical-attacks.md` before reusing a figure.

## Ascon (12-round permutation for initialization and hashing)

| Target | Result | Source |
|---|---|---|
| Ascon-128 key recovery, nonce-respecting, within the 2^64-block data limit | 7 of 12 initialization rounds: time 2^123, data 2^64, memory 2^101 bits | [Rohit et al., ToSC 2021](https://eprint.iacr.org/2021/194) |
| Same, without respecting the data limit (as noted by Rohit et al.) | 7 rounds in 2^103.9; 2^77 for a weak-key class of size 2^117 | [Li–Dong–Wang](https://eprint.iacr.org/2017/160) |
| Nonce misuse | Practical recovery of the capacity over the full 6-round encryption phase; no key recovery or forgery in this 2022 result | [Baudrin–Canteaut–Perrin, ToSC 2022](https://doi.org/10.46586/tosc.v2022.i4.120-144) |
| Ascon-128 key recovery, reduced initialization | Nonce-respecting: 7 rounds, time 2^95.96, data 2^64. Nonce misuse: 8/9 initialization rounds in 2^101/2^123.92; **not** full initialization | [CT-RSA 2025, abstract](https://eprint.iacr.org/2025/1029) |
| Ascon-Hash collision | 4 of 12 rounds, up from 2 | [Dong et al., CRYPTO 2024](https://eprint.iacr.org/2024/604) |
| Ascon-XOF preimage | 3 and 4 rounds | [Qin et al., EUROCRYPT 2023](https://eprint.iacr.org/2022/1714) |
| Permutation | Limited-birthday distinguishers for up to 7 rounds | [Gerault–Peyrin–Tan](https://eprint.iacr.org/2021/1103) |

Designers' index: [ascon.isec.tugraz.at/publications.html](https://ascon.isec.tugraz.at/publications.html); these Ascon-128 results predate [NIST SP 800-232, final August 2025](https://csrc.nist.gov/pubs/sp/800/232/final). Its AEAD derives from Ascon-128a and uses 8 intermediate rounds, not the 6 attacked above. The standard also changes IVs and endianness. Reduced-round Trivium and the arithmetization-oriented permutations are tracked in `algebraic-attacks.md`, MD5 and SHA-1 in `hash-functions-and-macs.md`.

## Quantum attacks

**State the query model first.** Q1: classical queries to the keyed oracle, quantum offline computation. Q2: the oracle is queried in superposition ([Kaplan et al., §1](https://arxiv.org/abs/1510.05836)). A Q2 break shows that a classical proof does not transfer. It does not show that a deployed classical implementation falls to a quantum computer.

| Problem | Result | Model and cost notes |
|---|---|---|
| Key search | Grover: about 2^(k/2) iterations | The iterations are sequential. Under a depth limit the search is parallelized and the gain shrinks; costs for AES under depth restrictions are in [Jaques et al.](https://eprint.iacr.org/2019/1146) |
| Collisions | Brassard–Høyer–Tapp: 2^(n/3) queries | Needs as much quantum-accessible memory; in Bernstein's circuit cost model its price-performance is worse than classical parallel collision search ([Bernstein](https://cr.yp.to/hash/collisioncost-20090823.pdf)). With O(n) qubits, suppressing polylog factors: time 2^(2n/5), classical memory 2^(n/5); multi-target preimage time 2^(3n/7), classical memory 2^(n/7) ([Chailloux–Naya-Plasencia–Schrottenloher](https://eprint.iacr.org/2017/847)) |
| Dedicated collisions | With qRAM and affordable preprocessing, an outbound probability p > 2^(−2n/3) can beat BHT in the rebound cost model: 7-round AES-MMO, 6-round Whirlpool ([Hosoyamada–Sasaki 2020](https://eprint.iacr.org/2020/213)); 38-step SHA-256 and 39-step SHA-512 ([2021](https://eprint.iacr.org/2021/292)) | The SHA-2 comparison is in the authors' time–space trade-off metric, not just query count |
| CBC-MAC, PMAC, GMAC, GCM, OCB and several CAESAR candidates | Forgery with O(n) queries by Simon's algorithm; slide attacks get an exponential speed-up | Q2 only ([Kaplan–Leurent–Leverrier–Naya-Plasencia](https://arxiv.org/abs/1602.05973)) |
| Even–Mansour | Time 2^(n/3) with 2^(n/3) classical queries and O(n²) qubits (offline Simon) | Q1 ([Bonnetain et al., ASIACRYPT 2019](https://eprint.iacr.org/2019/614)) |
| 2XOR-Cascade key-length extension | Time Õ(2^n) against a classical 2^(5n/2) security level: a 2.5-power speed-up with classical queries | Q1 ([Bonnetain–Schrottenloher–Sibleyras](https://eprint.iacr.org/2021/1348)) |
| Reduced-round AES | Q1 Demirci–Selçuk meet-in-the-middle reaches 8 rounds of AES-256 in this comparison | [Bonnetain–Naya-Plasencia–Schrottenloher](https://eprint.iacr.org/2019/272) |

- "Double the key length" is a rule for generic key search on a primitive. It is not a theorem for constructions: the 2XOR-Cascade result is a Q1 counterexample to the quadratic ceiling.
- The best classical attack does not always give the best quantum attack ([Kaplan et al.](https://arxiv.org/abs/1510.05836)); requantize each candidate attack instead of square-rooting the best classical figure.
- Resource estimates and standard security categories: `math-post-quantum-cryptography`.
