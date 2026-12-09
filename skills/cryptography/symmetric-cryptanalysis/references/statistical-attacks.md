# Statistical attacks: accounting, assumptions and where they failed

Audit the trail probability, the test's error rates and the key-recovery cost separately.

## The assumptions, and the cases that broke them

| Assumption | What it licenses | Documented failure | What to do |
|---|---|---|---|
| Markov cipher with independent uniform round keys (Lai–Massey–Murphy) | Key-averaged probability of a characteristic = product of round probabilities | It says nothing about one key, a key schedule, a keyless permutation or a hash function | Call the product the expected probability, never the probability |
| Stochastic equivalence: fixed-key ≈ key-averaged ([Beyne–Rijmen §2.1](https://eprint.iacr.org/2022/837)) | Using the product for the key under attack | [Beyne–Rijmen, CRYPTO 2022](https://eprint.iacr.org/2022/837): the original 18-round RECTANGLE attack using differential i does not beat exhaustive search (Result 1); a modified filter succeeds on average 39.5%; five KNOT-256 characteristics of average probability 2^-56 have probability 0 with the real round constants; the Speck-32 attacks on 13 and 14 rounds work for 1/4 and 1/2 of the keys. [Peyrin–Tan, ToSC 2022](https://eprint.iacr.org/2022/1734): characteristics from 8 papers on SKINNY and GIFT, most impossible or valid for a tiny key fraction | Compute quasidifferential trails (Thm 4.1: sum signed correlations over **all** trails with these intermediate differences and zero endpoint masks) or run the checks below |
| One characteristic dominates the differential | probability(differential) ≈ probability(best characteristic) | Skinny-64, 8 rounds: differential 2^-56.93 against 2^-72 for the best characteristic ([Ankele–Kölbl](https://eprint.iacr.org/2018/689)); the same paper finds a bimodal key distribution for Speck-64 and a large weak-key class for Midori-64 | Enumerate the cluster; bound the tail |
| Independent modular additions (ARX) | Trail weight = sum of per-addition weights | Salsa20: characteristic C has weight 20, not the independent-addition weight 21 ([Mouha–Preneel §5.4, Fig. 4](https://eprint.iacr.org/2013/328)) | Model consecutive additions jointly, or count solutions with a SAT solver |
| The two halves E0, E1 of a boomerang or differential-linear distinguisher are independent | p²q² and the piling-up estimate | Murphy's incompatible trails; switches that raise the probability ([BCT paper](https://eprint.iacr.org/2018/161)); DL attacks whose real bias differs ([DLCT paper](https://eprint.iacr.org/2019/256)) | Treat the middle rounds exactly (below) |
| Right-key equivalence (linear) | One correlation c for every key | The fixed-key correlation is a signed sum over all trails; model it as N(±c, ELP − c²) ([Blondeau–Nyberg, Hypothesis 2](https://eprint.iacr.org/2015/935), conditional on the dominant trail's sign/key half-space) | Distinguish ELP (mean square) from variance over keys |
| Wrong-key randomization | Wrong guesses give correlation 0, or random-permutation counts | Under the revised wrong-key hypothesis the normal law is approximate: empirical variance ≈ B/N + 2^-n, B=1 with replacement and B=(2^n−N)/(2^n−1) without ([Blondeau–Nyberg Thm 2](https://eprint.iacr.org/2015/935)); the success probability is not monotone in the data ([Bogdanov–Tischhauser](https://doi.org/10.1007/978-3-662-43933-3_2)). The studied PRESENT and GIFT differentials have a large zero-probability wrong-key class; this does not by itself invalidate Wang's 14-round PRESENT attack ([Beyne et al., ToSC 2026](https://eprint.iacr.org/2026/1848)) | Budget false alarms from the revised model; verify the key-recovery step on a reduced cipher |

Two-round AES characteristics already show the pattern: their fixed-key probability is 0 or 2^h with h independent of the key (plateau characteristics, Daemen–Rijmen, quoted in [Beyne–Rijmen §1](https://eprint.iacr.org/2022/837)).

## Differential family

| Technique | Distinguisher cost | Key recovery and its traps |
|---|---|---|
| Differential, probability p | About c/p chosen pairs; plaintext structures share pairs | The success probability depends on signal-to-noise, data and the number of key bits attacked ([Selçuk](https://doi.org/10.1007/s00145-007-9013-7)). Eliminating every high-probability differential of the whole cipher does not give security ([Wagner](https://doi.org/10.1007/3-540-48519-8_12)) |
| Truncated | For nonzero input difference, count allowed nonzero outputs and divide by 2^n−1 for a random permutation | A word-level model gives patterns, not probabilities: instantiate |
| Impossible | Under independent pairs and the stated filter-bit model, a wrong key survives N pairs with probability (1 − 2^-(c_in+c_out))^N, so N ≈ g·ln 2·2^(c_in+c_out) pairs cut the key space by 2^g | The generic formula of [Boura–Naya-Plasencia–Suder](https://eprint.iacr.org/2014/699) underestimates some attacks: the 25-round TWINE-128 attack costs more than exhaustive search ([Derbez](https://eprint.iacr.org/2016/349)). The 7-round AES-128 time 2^106.88 of Boura et al. is 2^113 ([Leurent–Pernot, Table 2 note](https://eprint.iacr.org/2020/1253)). A multi-trail related-tweakey technique misjudged a filter and was reused in three later papers ([Bonnetain–Lallemand](https://eprint.iacr.org/2024/563)) |
| Boomerang | Right quartet with probability p²q², adaptive chosen plaintext and ciphertext; COCONUT98 falls to 2^16 texts ([Wagner](https://doi.org/10.1007/3-540-48519-8_12)) | The formula holds only for independent trails |
| Rectangle | Chosen plaintext only: under the independence model N pairs give on the order of N²·2^-n·p̂²q̂² right quartets, so N ≈ 2^(n/2)/(p̂q̂), with p̂ and q̂ the square roots of sums of squared differential probabilities ([Biham–Dunkelman–Keller](https://doi.org/10.1007/3-540-45661-9_1)) | Quartet filtering dominates the time |
| Sandwich E1∘Em∘E0 | p²q²r, with r the exact probability of the middle part; KASUMI: 7 of 8 rounds at 2^-14, full key with 4 related keys, 2^26 data and 2^32 time ([Dunkelman–Keller–Shamir](https://eprint.iacr.org/2010/013)) | r must be computed or measured, not assumed |
| Differential-linear | Piling-up over three assumed-independent parts gives correlation c_δ·c_L², where c_δ is the correlation of the truncated differential of E0 on the mask and c_L that of the linear part; the exact value under independence of E0 and E1 sums over all intermediate masks ([Blondeau–Leander–Nyberg](https://doi.org/10.1007/s00145-016-9237-5)) | Dependency at the junction changes the bias: use the DLCT |

**Middle-round tables.** For one S-box layer, use the normalized count BCT/2^m for an m-bit permutation S (not the raw entry) in the boomerang connectivity table BCT(Δ,∇) = #{x : S⁻¹(S(x)⊕∇) ⊕ S⁻¹(S(x⊕Δ)⊕∇) = Δ}. BCT ≥ DDT entrywise ([Cid et al., Lemma 1](https://eprint.iacr.org/2018/161)), for the two outer differences. Extra constraints on intermediate differences can still exclude the quartet. Dependencies reach further: up to 6 rounds on SKINNY ([Delaune–Derbez–Vavrille](https://eprint.iacr.org/2021/020)). For several rounds use the BDT ([Wang–Peyrin](https://doi.org/10.46586/tosc.v2019.i1.142-169)), the general E_m framework of [Song–Qin–Hu](https://eprint.iacr.org/2019/146), or the DBCT and modified lower/upper tables ([Hadipour–Bagheri–Song](https://eprint.iacr.org/2020/1317)). Feistel ciphers need the FBCT, which counts zeros of a second-order derivative ([Boukerrou et al.](https://doi.org/10.46586/tosc.v2020.i1.331-362)). The DLCT plays the same role for differential-linear attacks; it equals half the autocorrelation table and is computed by a fast Walsh transform of the DDT rows ([Bar-On et al.](https://eprint.iacr.org/2019/256)). `automated-search.md` computes these tables.

## Linear family

- **Data.** In the single-dominant-trail, right/wrong-key model, order c^-2 known plaintexts at fixed advantage and success probability ([Selçuk](https://doi.org/10.1007/s00145-007-9013-7); [Blondeau–Nyberg Thm 1](https://eprint.iacr.org/2015/935)). The correlation of a trail is not the correlation of the approximation: the latter is the key-dependent signed sum over the linear hull. With independent uniform round keys the cross terms cancel: ELP = Σ(trail correlation)² is the key-averaged squared correlation, and expect weak and strong keys.
- **Key recovery.** Matsui's Algorithm 2 with k guessed key bits costs O(k·2^k) instead of 2^(2k) with the FFT ([Collard–Standaert–Quisquater](https://doi.org/10.1007/978-3-540-76788-6_7)). The matrix form handles several key-recovery rounds and key-schedule relations, giving 28-round PRESENT ([Flórez-Gutiérrez–Naya-Plasencia](https://doi.org/10.1007/978-3-030-45721-1_9)); Walsh-spectrum puncturing is the 2025 refinement ([Flórez-Gutiérrez–Todo](https://doi.org/10.1007/s00145-025-09554-5)).
- **Multiple and multidimensional approximations** reduce data through the capacity; the statistic and its key variance are in [Blondeau–Nyberg](https://eprint.iacr.org/2015/935).
- **Zero correlation.** A space of zero-correlation masks gives a multidimensional distinguisher; the converse conversion from integrals needs a special integral ([Bogdanov–Leander–Nyberg–Wang](https://doi.org/10.1007/978-3-642-34961-4_16)). At the level of structures, an impossible differential of E is a zero-correlation hull of the dual structure, and a zero-correlation hull always yields an integral ([Sun et al., CRYPTO 2015](https://eprint.iacr.org/2015/181)). Search one, convert to the form whose key recovery is cheapest.

## Verifying a trail before building on it

1. **Reduce and sample.** Budget the prefix/suffix experiment in expected hits per key: N≈8/p is a diagnostic with only eight expected hits, not a precision guarantee. Ankele and Kölbl used 2^30 pairs for each of 10000 keys ([Beyne–Rijmen §8.1](https://eprint.iacr.org/2022/837)). Report the distribution over keys. Compare the zero fraction with the sampling model before inferring a key condition.
2. **Do not multiply verified pieces.** Checking rounds 1–6 and 7–12 separately assumes the independence under test. Overlap the windows or model the junction.
3. **Full-length trails.** Ask a solver for one right pair. MILP and SAT models that fix the trail and the key relations find a pair or prove that none exists; some published rotational-XOR trails of SIMECK and SPECK have none ([Sadeghi–Rijmen–Bagheri](https://eprint.iacr.org/2020/632)). SMT models for quasidifferential trails: [repository](https://github.com/TimBeyne/quasidifferential-trails) (RECTANGLE, KNOT, Speck, Simon; last commit 2024).
4. **Keyless primitives.** In a permutation or hash function the round constants play the key's role and are fixed: one bad constant relation makes the probability zero (KNOT above). Always test with the real constants.
5. **Boomerangs and differential-linear.** Measure the middle part on the real cipher with random keys; compare with the table-based value.
6. **Key recovery.** Run the full attack on a version with fewer rounds or a smaller block and count false positives against the model.

A witness of key dependence: two PRESENT S-boxes with a key addition between them.

```python
from fractions import Fraction
S = [0xC, 5, 6, 0xB, 9, 0, 0xA, 0xD, 3, 0xE, 0xF, 8, 4, 7, 1, 2]       # PRESENT S-box
N = 16
DDT = [[sum(S[x] ^ S[x ^ a] == b for x in range(N)) for b in range(N)] for a in range(N)]
E = lambda k, x: S[S[x] ^ k]                                            # S-box, key addition, S-box

def right_inputs(a, b, c, k):    # inputs following the characteristic a -> b -> c under the fixed key k
    return sum(S[x] ^ S[x ^ a] == b and E(k, x) ^ E(k, x ^ a) == c for x in range(N))

for a in range(1, N):
    for b in range(1, N):
        for c in range(1, N):
            if DDT[a][b] and DDT[b][c]:
                counts = [right_inputs(a, b, c, k) for k in range(N)]
                # Markov cipher, uniform key: the key-averaged probability is the product
                assert Fraction(sum(counts), N * N) == Fraction(DDT[a][b] * DDT[b][c], N * N)
                if DDT[a][b] == 2 and DDT[b][c] == 2:
                    # product rule says 2^-6; every key gives 0 (14 keys) or 2^-3 (2 keys)
                    assert sorted(counts) == [0] * 14 + [2, 2]
```

