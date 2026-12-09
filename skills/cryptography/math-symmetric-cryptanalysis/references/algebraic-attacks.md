# Algebraic attacks: degree, cubes, polynomial systems, stream ciphers, S-box criteria

For FGLM and Gröbner-basis software use `math-algebraic-geometry`; for MQ signatures, `math-post-quantum-cryptography`.

## Degree and higher-order differentials

- A function of algebraic degree d sums to zero over every affine space of dimension d+1: a distinguisher with 2^(d+1) chosen inputs. Use a bound after r rounds, not the degree of one round.
- deg(G∘F) ≤ deg G · deg F overestimates. For a permutation F of F_2^n, deg(G∘F) < n − ⌊(n − 1 − deg G)/deg(F⁻¹)⌋ ([Boura–Canteaut](https://eprint.iacr.org/2011/503); statement as in [these slides, p. 29](https://christinaboura.wordpress.com/wp-content/uploads/2019/11/rennes-seminar-2012-boura.pdf)). For full Keccak-f the early [2^1590 zero-sum bound](https://eprint.iacr.org/2010/589) improves to 2^1575 (Boura, slide 22 above). That is a property of the permutation with chosen middle states and gives no attack on SHA-3.
- Over F_{2^n} with power maps, univariate degree and algebraic degree differ. MiMC's algebraic degree grows more slowly than the designers assumed and has plateaus ([Bouvier–Canteaut–Perrin](https://eprint.iacr.org/2022/366)). Consequence: key recovery on every full-round MiMC over F_{2^n} in under 2^(n − log₂ n + 1) cipher calls with half the codebook, chosen ciphertexts ([Eichlseder et al., ASIACRYPT 2020](https://eprint.iacr.org/2020/182)).
- Exact presence of a monomial: monomial prediction (`structural-attacks.md`). Lower bounds on the degree: [Hebborn et al.](https://eprint.iacr.org/2020/1051).

## Cube attacks and cube testers

- For a cube I of IV or plaintext bits, the sum of the output over the cube is the superpoly p_I(key). In the random degree-d model with n secret and more than d + log_d(n) public variables the attack costs 2^(d−1)·n + n² bit operations after preprocessing ([Dinur–Shamir](https://eprint.iacr.org/2008/385)). Cube testers detect nonrandom behaviour of p_I, such as imbalance, without extracting the key ([Aumasson–Dinur–Meier–Shamir](https://doi.org/10.1007/978-3-642-03317-9_1)).
- **Documented failures.** Division-property cube attacks bound which key bits a superpoly may involve. If the superpoly is constant, the "key recovery" is a distinguisher: this happened to Trivium results of CRYPTO 2017 and 2018 ([Ye–Tian](https://eprint.iacr.org/2019/381)), and the 855-round attack of CRYPTO 2018 has a flaw and does not work ([Hao et al., EUROCRYPT 2020](https://eprint.iacr.org/2020/441)). Different sums on two keys disprove constancy; neither that witness nor the exact ANF by itself supplies a key-recovery algorithm.
- **Trivium ([1152 initialization rounds](https://cr.yp.to/streamciphers/trivium/desc.pdf)), as of December 2026.** Exact superpolies: 842 rounds ([Hao et al.](https://eprint.iacr.org/2020/441)), 848 with a superpoly of over 500 million terms ([He et al., ASIACRYPT 2022](https://eprint.iacr.org/2022/1218)), 851 ([He et al., EUROCRYPT 2024](https://eprint.iacr.org/2024/342)). Practical key recovery: 840 rounds below 2^55 (success rate 77.8%), and 845 rounds below 2^56 with 98.1% success on a class comprising 59.1% of the keys; weak-key attack on 855 rounds for 2^74 keys ([Li et al., ToSC 2025](https://doi.org/10.46586/tosc.v2025.i4.308-356)). A weak-key superpoly for 852 rounds is a preprint ([2025/1330](https://eprint.iacr.org/2025/1330)). Evaluating a huge superpoly is part of the time complexity.

## Polynomial systems for arithmetization-oriented primitives

The target is usually CICO: find an input with some coordinates fixed whose output has some coordinates fixed. Cost has three parts: a Gröbner basis in a degree order, a change of order, and root extraction. For a zero-dimensional ideal its degree D counts geometric points **with multiplicity**, not necessarily D distinct base-field solutions. Designers typically bounded the first part by a degree-of-regularity heuristic that assumes a generic system. The attacks below avoid or shrink that part.

| Primitive | Published attack | What the design-time estimate missed |
|---|---|---|
| Jarvis, Friday | Gröbner-basis attacks: the proposed round numbers are insufficient ([Albrecht et al., ASIACRYPT 2019](https://eprint.iacr.org/2019/419)) | A high-degree affine polynomial does not hide the low-degree structure |
| GMiMC, HadesMiMC (Starkad, Poseidon) | Low-complexity permutation distinguishers; practical collision on round-reduced GMiMC; preimages for some HadesMiMC instances ([Beyne et al., CRYPTO 2020](https://eprint.iacr.org/2020/188)) | Certain MDS matrices admit subspaces avoiding all partial-round S-boxes ([Keller–Rosemarin](https://eprint.iacr.org/2020/179)) |
| Feistel–MiMC, Poseidon, Rescue–Prime, Ciminion | Feistel–MiMC: univariate roots solve challenges. Poseidon/Rescue–Prime: skip two full SPN rounds; Ciminion: faster via a different equation system ([Bariant–Bouvier–Leurent–Perrin, ToSC 2022](https://doi.org/10.46586/tosc.v2022.i3.73-101)) | Univariate root finding and round-skipping were not in the designers' model |
| Griffin, Arion, Anemoi, XHash8 | FreeLunch: for a chosen monomial order the CICO system is already a Gröbner basis, avoiding the initial GB computation (one must still extract a solution); 7 of 10 Griffin rounds in under four hours on one core (t=12, α=3, p=28407454060060787, Appendix C); full-round estimates are not runs ([Bariant et al., CRYPTO 2024](https://eprint.iacr.org/2024/347)) | The Gröbner-basis step that carried the security argument is free |
| Anemoi | Resultants: full-round instance in 2^110.10 against a 127-bit claim, 8 rounds over a 55-bit prime in practice; Rescue–Prime 5 rounds in practice ([Yang et al., ASIACRYPT 2024](https://eprint.iacr.org/2024/886)). "The security of Anemoi should not be relied upon the GB computation" ([Campa–Roy, EUROCRYPT 2025](https://eprint.iacr.org/2025/814)); see also the six cost models of [Koschatko et al.](https://eprint.iacr.org/2024/250) | Same |
| Poseidon, Poseidon2, Neptune | The original analysis under- or overestimates the rounds needed, depending on the instance; subspace trails linearize partial rounds ([Grassi–Koschatko–Rechberger, ToSC 2025](https://eprint.iacr.org/2025/954)). Reduced-round bounty instances were solved by Graeffe-based root finding, with memory access as the real barrier ([Sanso–Vitto](https://eprint.iacr.org/2025/937); [Zhao–Ding](https://eprint.iacr.org/2025/950)). 2026 preprints: [nonlinear subspace trails](https://eprint.iacr.org/2026/1792), [bivariate resultants for CICO-2, heuristic complexity](https://eprint.iacr.org/2026/1905), [Dixon resultants for reduced-round CICO-k](https://eprint.iacr.org/2026/3174) | Inaccuracies in the model used by the original evaluation |

- Before trusting a round-number formula, compute the ideal degree D of the actual system and measure the solving degree on reduced rounds; compare with the Macaulay bound and with the claimed degree of regularity. Survey of the algorithms and their costs: [Sauer–Szepieniec](https://eprint.iacr.org/2021/870).
- Over F_2, exhaustive search is not the baseline for quadratic systems: the polynomial method solves random systems in about n²·2^(0.815n) bit operations ([Dinur, EUROCRYPT 2021](https://eprint.iacr.org/2021/578)).
- XSL is not an attack on AES: "strong evidence that, in its current form, the XSL algorithm does not provide an efficient method for solving the AES system of equations" ([Cid–Leurent](https://doi.org/10.1007/11593447_18)).

## Stream ciphers

| Attack | Needs | Cost and source |
|---|---|---|
| Algebraic, linear feedback + filter f | A low-degree g ≠ 0 with f·g = 0 or (f⊕1)·g = 0. AI(f) ≤ min(deg f, ⌈n/2⌉) ([Carlet's slides, algebraic immunity](https://www1.spms.ntu.edu.sg/~ccrg/documents/NTU-2010.pdf)) | Linearize all monomials of degree ≤ AI. Toyocrypt: 2^49 CPU clocks with 20 kB of keystream; LILI-128: 2^57 CPU clocks ([Courtois–Meier](http://ntcourtois.free.fr/toyolili.pdf)) |
| Fast correlation | A biased linear approximation of the keystream in LFSR bits; many approximations help | Full Grain-128a, Grain-128 and Grain-v1 ([Todo et al., CRYPTO 2018](https://eprint.iacr.org/2018/522)) |
| Guess and determine | Relations that propagate after guessing few words | Minimum guess basis by solver: Autoguess (`automated-search.md`) |
| Time-memory-data trade-off | D keystream windows, state space N | T·M²·D² = N² for D² ≤ T ≤ N, preprocessing N/D ([Biryukov–Shamir](https://doi.org/10.1007/3-540-44448-3_1)); Babbage–Golić T·M = N for T ≤ D |
| Cube / division property | Low-degree initialization | Above |

- Separate state recovery (T = M = D = √N on the Babbage–Golić curve) from key recovery with public IVs. Equal IV and key lengths n do **not** preclude a trade-off: with tables for preselected IVs and sufficiently many streams, T=M=D=2^(4n/5), excluding preprocessing ([Dunkelman–Keller, abstract and §2](https://u.math.biu.ac.il/~nkeller/TMDTO-final.pdf)). State the per-key IV limit and whether preprocessing is amortized.
- In Sage: `BooleanFunction(tt).algebraic_immunity(annihilator=True)` returns the immunity and an annihilator; for the majority function in 5 variables it returns 3 and a cubic (run in Sage 10.10). `nonlinearity()`, `correlation_immunity()` and `algebraic_degree()` cover the other criteria. Run it on the filter's truth table, not a full-state truth table.

## S-box criteria and the APN problem

- No APN permutation exists in dimension 4 ([Clark–Hou–Mihailovs, introduction](https://arxiv.org/abs/math/0407148)). One is known in dimension 6, found by Browning, Dillon, McQuistan and Wolfe in 2009; it remains the only known example up to equivalence in even dimension ([Lisoněk, WCC 2026](https://wcc2026.inria.fr/assets/final_versions/WCC2026_paper_68.pdf)). Existence in even dimension n ≥ 8 is the big APN problem and is open. The dimension-6 example has a butterfly representation ([Perrin–Udovenko–Biryukov](https://eprint.iacr.org/2016/539)).
- Do not use the historical counts of [12,921 new 8-bit classes](https://arxiv.org/abs/2009.07204) or [26,525 known](https://eprint.iacr.org/2021/574) as a census. As of 2026-12-09 [Bellini, abstract (preprint)](https://eprint.iacr.org/2026/3106) reports 2,000,780 new quadratic EA classes beyond 3,812,868 published; the suggested total is a sampling estimate, not completeness. [Lisoněk §1.2](https://wcc2026.inria.fr/assets/final_versions/WCC2026_paper_68.pdf) excludes permutation equivalence for the corpus tested then, not subsequently discovered classes. The quadratic classification in dimension 7 is complete up to CCZ equivalence ([Kalgin–Idrisova](https://eprint.iacr.org/2020/1515)). Lists ship with sboxU.

```python
# The APN permutation in dimension 6, as tabulated in sage.crypto.sboxes.APN_6
D6 = [0, 54, 48, 13, 15, 18, 53, 35, 25, 63, 45, 52, 3, 20, 41, 33, 59, 36, 2, 34, 10, 8, 57, 37, 60, 19, 42, 14,
      50, 26, 58, 24, 39, 27, 21, 17, 16, 29, 1, 62, 47, 40, 51, 56, 7, 43, 44, 38, 31, 11, 4, 28, 61, 46, 5, 49,
      9, 6, 23, 32, 30, 12, 55, 22]

def mul(a, b):                       # GF(2^6) = GF(2)[x]/(x^6 + x + 1)
    r = 0
    while b:
        if b & 1: r ^= a
        a <<= 1
        if a & 64: a ^= 0b1000011
        b >>= 1
    return r

def uniformity(S):
    return max(sum(S[x] ^ S[x ^ a] == b for x in range(64)) for a in range(1, 64) for b in range(64))

def degree(S):                       # algebraic degree: Moebius transform of each output bit
    best = 0
    for bit in range(6):
        f = [(y >> bit) & 1 for y in S]
        for i in range(6):
            for x in range(64):
                if x >> i & 1: f[x] ^= f[x ^ (1 << i)]
        best = max(best, max(bin(u).count("1") for u in range(64) if f[u]))
    return best

cube = [mul(x, mul(x, x)) for x in range(64)]
inv = [0] + [next(y for y in range(1, 64) if mul(x, y) == 1) for x in range(1, 64)]
assert uniformity(cube) == 2 and len(set(cube)) == 22        # 3-to-1 on nonzero images; zero has one preimage: 3 divides 2^6 - 1
assert sorted(D6) == list(range(64)) and uniformity(D6) == 2 # APN and bijective
assert degree(cube) == 2 and degree(D6) == 4
assert uniformity(inv) == 4                                  # inversion in even dimension, as in AES
```
