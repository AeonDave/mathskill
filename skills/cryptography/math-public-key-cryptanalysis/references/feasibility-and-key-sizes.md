# From a key size to an attack cost

Status checked 2026-12-09. `math-number-theory` owns the record list; distinguish the record for a bit length from the benchmark used to price it.

## The L-notation trap

L_N[1/3, c] = exp((c + o(1))·(ln N)^{1/3}·(ln ln N)^{2/3}) with c = (64/9)^{1/3} ≈ 1.923 for GNFS (factoring and prime-field logs) and (32/9)^{1/3} ≈ 1.526 for SNFS. The o(1) is not small at cryptographic sizes: it "easily swallows any speedup or slowdown that would be polynomial in log N" ([Boudot et al. 2020, §2](https://arxiv.org/abs/2006.06197)). Setting it to 0 does not give an operation count. Only ratios between nearby sizes are usable, anchored on a measured computation.

```python
from math import log, log2

def log2_L(bits, c=(64 / 9) ** (1 / 3)):                    # log2 of L_N[1/3, c] with the o(1) set to 0
    ln_n = bits * log(2)
    return c * ln_n ** (1 / 3) * log(ln_n) ** (2 / 3) / log(2)

raw = {b: round(log2_L(b), 1) for b in (829, 1024, 2048, 3072, 7680, 15360)}
assert raw == {829: 79.1, 1024: 86.8, 2048: 116.9, 3072: 138.7, 7680: 203.0, 15360: 269.4}

ratio = lambda b1, b0: 2 ** (log2_L(b1) - log2_L(b0))
assert round(ratio(795, 768), 2) == 2.25                    # the record paper's "DLP-240 is about 2.25 times harder than DLP-768"

core_years = lambda bits: 2700 * ratio(bits, 829)           # anchor: RSA-250, 2700 core-years (2.1 GHz Xeon Gold 6130)
assert 5.0e5 < core_years(1024) < 5.8e5 and 6.0e14 < core_years(2048) < 6.6e14

cycles = lambda bits: log2(core_years(bits) * 365.25 * 86400 * 2.1e9)
assert [round(cycles(b)) for b in (829, 2048, 3072)] == [67, 105, 127]

snfs = lambda bits: log2_L(bits, (32 / 9) ** (1 / 3))       # hidden-SNFS prime: 2048 against 1024 bits
assert 1.5e7 < 2 ** (snfs(2048) - snfs(1024)) < 1.7e7       # "about 16 million times harder" in the SNFS paper
print(raw, round(core_years(1024)), [round(cycles(b), 1) for b in (829, 2048, 3072)])
```

What the numbers say:

- The raw formula gives 2^79.1 at 829 bits; its reported core-years at the reference clock correspond to about 2^67 cycles (not a hardware-counter measurement). The same raw formula gives 116.9 at 2048 bits and 138.7 at 3072, while NIST's table assigns 112 and 128. Three different quantities: never mix them in one comparison.
- Anchored on RSA-250, 1024 bits is about 5·10^5 core-years of 2020 hardware and software, and 2048 bits about 6·10^14. These are L-ratio extrapolations, not measured workloads or lower bounds; they omit memory, matrix-size and communication limits.

## Measured computations

| Computation | Year | Cost as reported | Source |
|---|---|---|---|
| RSA-768 (232 digits) | 2009 | almost 2000 core-years on a 2.2 GHz Opteron, 1500 of them sieving | [Kleinjung et al. 2010](https://eprint.iacr.org/2010/006) |
| DL modulo a 768-bit safe prime | 2016 | 5300 core-years on a 2.2 GHz Xeon E5-2660 | [Kleinjung et al. 2017](https://eprint.iacr.org/2017/067) |
| RSA-240 (795 bits) | 2019 | 953 core-years: 76 polynomial selection, 794 sieving, 83 linear algebra | [Boudot et al. 2020, Table 1](https://arxiv.org/abs/2006.06197) |
| DL modulo a 795-bit safe prime | 2019 | 3177 core-years: 152, 2400, 625 | Same table |
| RSA-250 (829 bits) | 2020 | 2700 core-years: 2450 sieving, 250 linear algebra | Same paper, Appendix B |
| RSA-260; RSA-896 (270 digits) | 2026 | ≈13.5 GPU-years; ≈30 GPU-years on a preemptible H100 fleet over 10 days. Neither is in Xeon core-years | [Lu, factorization cost](https://cognition.com/blog/factoring-rsa-260); [Weis, RSA-896, Sept 19](https://saweis.net/posts/rsa-896.html) |
| DL modulo a 1024-bit hidden-SNFS prime, 160-bit subgroup | 2016 | 240 core-years sieving, under 150 linear algebra | [Fried et al. 2017, Table 2](https://eprint.iacr.org/2016/961) |
| DL modulo a 512-bit prime | 2015 | 10 core-years once, then 70 s per logarithm | [Adrian et al. 2015, Table 2](https://weakdh.org/imperfect-forward-secrecy-ccs15.pdf) |

The 2019 and 2020 figures use one reference core (Xeon Gold 6130, 2.1 GHz); the others use their own hardware and are not directly comparable. On identical hardware a safe-prime discrete log cost 3.3 times the factorization of the same size (3177 against 953), not the order of magnitude assumed earlier, and less for a small subgroup because the linear algebra shrinks (Boudot et al., §9). Benchmarking the 795-bit sieve on the earlier processor gave an estimated 3100 versus 4000 core-years for relation collection, despite an L-ratio of 2.25 for the full computations (§9): parameter and software progress outruns the asymptotics.

## Published recommendations (status on 2026-12-09)

| Document | Status | RSA modulus and DH/DSA prime |
|---|---|---|
| [NIST SP 800-57 Part 1 Rev. 5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-57pt1r5.pdf), Tables 2 and 4 | Final, May 2020. [Rev. 6](https://csrc.nist.gov/pubs/sp/800/57/pt1/r6/ipd) is an initial public draft of 2025-12-05 (comments closed 2026-02-05), no final found | Strength 80 / 112 / 128 / 192 / 256 ↔ 1024 / 2048 / 3072 / 7680 / 15360 bits; subgroup order 160 / 224 / 256 / 384 / 512 bits. Table 4: 112 bits acceptable for applying protection through 2030. Equivalence is not approval: [FIPS 186-5 §4](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.186-5.pdf) allows DSA only to verify signatures generated before the standard's implementation date |
| [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) | Final, 2026-10-27 | Overrides the 2031 cutoff of Table 4: all quantum-vulnerable signature and key-establishment schemes (RSA, finite-field and elliptic-curve DH, ECDSA, EdDSA) are deprecated after 2030 and disallowed after 2035, for the currently approved parameter sets (Tables 2 and 4). Earlier federal deadlines apply to high-value assets and high-impact systems: key establishment by end-2030, signatures by end-2031 (§4) |
| [BSI TR-02102-1](https://www.bsi.bund.de/SharedDocs/Downloads/EN/BSI/Publications/TechGuidelines/TG02102/BSI-TR-02102-1.pdf) | Version 2026-01, dated 2026-01-23, reissued yearly | n ≥ 3000 bits for RSA, p ≥ 3000 with q ≥ 250 for DH and DSA. Forecast limited to the end of 2032. Classical key agreement alone only until the end of 2031, classical signatures until the end of 2035, DSA until 2029 (§2.1, Table 1.1 note) |
| [ANSSI PG-083](https://messervices.cyber.gouv.fr/documents-guides/anssi-guide-mecanismes-crypto-3.00.pdf) | Version 3.00, 2026-03-20 | Rules: modulus ≥ 2048 bits for use ending by 2030, ≥ 3072 from 2031; d about the size of the modulus; 2^16 < e < 2^256 for encryption; subgroup order with a prime factor of at least 250 bits. Recommended: 3072 now (RègleFactorisation, RègleLogDiscretGFp). The [4 Dec 2026 advisory](https://cyber.gouv.fr/actualites/avis-de-lanssi-sur-avancees-permises-par-lia-et-leur-impact-sur-la-cryptographie) recommends PQ migration of sensitive systems by end-2030; a larger modulus is not that migration |
| [keylength.com](https://www.keylength.com/en/compare/) | Aggregator | Its NIST page already follows the Rev. 6 draft. Use it to find a document, cite the document |

[NIST SP 800-131A Rev. 3](https://csrc.nist.gov/pubs/sp/800/131/a/r3/ipd), the transition schedule itself, is still the draft of 2024-10-21. Tables equate sizes with symmetric strengths by a fixed model; they do not say what an attack costs today, and they attach no margin for a prime shared by many users (see [discrete-log-attacks.md](discrete-log-attacks.md)).

## Shor: published resource estimates

| Estimate | Claim for RSA-2048 | Assumes |
|---|---|---|
| [Gidney–Ekerå 2019](https://arxiv.org/abs/1905.09749) (Quantum, 2021) | 8 hours with 20 million noisy qubits; abstract circuit 3n + 0.002·n·lg n logical qubits and 0.3n³ + 0.0005·n³·lg n Toffolis | Planar nearest-neighbour grid, physical gate error 10^{−3}, surface-code cycle 1 µs, reaction time 10 µs |
| [Chevignard–Fouque–Schrottenloher 2024](https://eprint.iacr.org/2024/222) | 1730 logical qubits, 2^36 Toffolis per run, about 40 runs; n/2 + o(n) qubits in general | Logical circuit only, no error-correction layout |
| [Gidney 2025](https://arxiv.org/abs/2505.15917) | Under a week with under one million noisy qubits; Table 5: 1399 logical qubits, 6.5·10^9 expected Toffolis **per factorization**, not per shot; 9.2 expected shots of about 12 hours before logical-error retries | The 2019 assumptions unchanged. The gain comes from approximate residue arithmetic, yoked surface codes and magic-state cultivation |
| [Pinnacle architecture, arXiv 2602.11457](https://arxiv.org/abs/2602.11457) (v2, May 2026, preprint) | Under 100,000 physical qubits, about a month | Same error rate, cycle and reaction time, but quantum LDPC codes that need non-local connections between qubits |
| [Cain et al. 2026, Fig. 3b](https://arxiv.org/abs/2603.28627) | 11,033 physical qubits at ≈43,000 days; ≈102,000 at 97 days | Reconfigurable neutral atoms, 1 ms stabilizer cycle. The faster design assumes parallel Toffolis; the paper's sub-10,000-qubit point is for ECC, not RSA |

- No row is a demonstrated factorization. Compare error rates, connectivity, cycle times and space–time trade-offs, not just qubit counts.
- [Regev 2023](https://arxiv.org/abs/2308.06572): √n + 4 runs of a circuit with Õ(n^{3/2}) gates, then lattice post-processing; O(n^{3/2}) qubits; the original analysis is conditional. [Pilatte, Thm 1.1 and Rem. 1.7](https://arxiv.org/abs/2404.16450) (2024; v3, 2026) proves constant success probability for a **modified** algorithm using random prime bases and O(n log³ n) qubits. Space drops to O(n log n) qubits with [Ragavan–Vaikuntanathan](https://arxiv.org/abs/2310.00899); [Ekerå–Gärtner](https://arxiv.org/abs/2311.05545) extend it to discrete logarithms and show the post-processing tolerates corrupted runs. Regev's abstract states that it is unclear whether this improves physical implementations, so its gate-count bound is not a physical-resource estimate.
- Finite-field Diffie–Hellman is no refuge: with the Ekerå–Håstad variant the qubit count follows the exponent length, and a 224-bit exponent in a 2048-bit safe-prime group is estimated at 684 logical qubits and 20 runs of 2^32 Toffolis (Chevignard et al., abstract), below their RSA-2048 figure.

## Running the classical attack: CADO-NFS

Documentation, not benchmarks: [`README.md`](https://gitlab.com/cado-nfs/cado-nfs/-/raw/cf9a87f1/README.md) and [`README.dlp`](https://gitlab.com/cado-nfs/cado-nfs/-/raw/cf9a87f1/README.dlp) at commit `cf9a87f1` (2026-12-07).

```
./cado-nfs.py 90377629292003121684002147101760858109247336549001090677693 -t 2    # README's 59-digit example
./cado-nfs.py <N> workdir=/path/to/wd            # resumable: repeat the line, or pass wd/<name>.parameters_snapshot.<k>
./cado-nfs.py -dlp -ell <ell> target=<h> <p>     # log of h modulo the prime ell | p-1
```

- Factoring: "optimized only for numbers above 85 digits", no support below 60. Strip small factors first with ECM. Parameter files `parameters/factor/params.c30` … `params.c320` are selected by size. From 200 digits the build needs the large-prime settings of `local.sh` (bounds above 2^32), and for much larger computations the README calls the script "only of moderate use": the individual binaries are the entry points.
- Discrete logs: the answer is modulo one prime ell and **in an unknown base**. Compute the log of the generator with a second `target=` run (only the descent is redone) and divide modulo ell. Get x modulo the other prime factors of ord(g) by Pohlig–Hellman and combine by CRT. At this commit `README.dlp` and the parameter tree agree: `params.p30` to `params.p100` in steps of 5, plus `params.p155`, with matching hints. Other sizes need interpolated parameter and hint files. `jlpoly=true` selects Joux–Lercier polynomials, the GF(p²) parameter files cover 20- and 30-digit p, not arbitrary fields of that size (`README.dlp` requires p ≡ 7 mod 8).
- Below about 60 digits use PARI `factorint` or `znlog`, or YAFU; their trust flags are in `math-number-theory`.
