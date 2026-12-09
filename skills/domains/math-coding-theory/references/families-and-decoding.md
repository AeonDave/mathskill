# Code families, decoders and what their theorems prove

Sage outputs below were run in SageMath 10.10 (lab, 2026-12-09). Each capacity theorem is about a specific channel class, decoder and error notion. Quote all three, or the claim is wrong.

## Algebraic families: parameters, decoders, Sage support

| Family | Guaranteed parameters | Decoders (unique → list) | Sage (`decoders_available()`) |
|---|---|---|---|
| Reed–Solomon / GRS [n,k]_q, n ≤ q | d = n−k+1 (MDS) | Berlekamp–Welch, Gao, syndrome key equation (Berlekamp–Massey or Sugiyama = extended Euclid) to ⌊(n−k)/2⌋; Guruswami–Sudan to n − √(n(k−1)) | `['BerlekampWelch','ErrorErasure','Gao','GuruswamiSudan','InformationSet','KeyEquationSyndrome','NearestNeighbor','Syndrome']` |
| BCH, designed distance δ | d ≥ δ (BCH bound); true d may exceed δ | via the underlying GRS code; Berlekamp–Massey | `codes.BCHCode(GF(2),31,7)` gives d = 7; decoders `['InformationSet','NearestNeighbor','SurroundingBCH','Syndrome','UnderlyingGRS']` |
| Reed–Muller RM(r,m) | length 2^m, d = 2^{m−r} | majority logic (Reed), recursive and list decoders (outside Sage) | `codes.BinaryReedMullerCode(1,5).weight_distribution()` gives 62 words of weight 16 and one of weight 32 |
| Binary Goppa Γ(L,g), g squarefree of degree t | L ⊆ F_{2^m}, n = \|L\|, k ≥ n − mt, d ≥ 2t+1 | Patterson ([IEEE IT 21 (1975) 203–207](https://doi.org/10.1109/TIT.1975.1055350)) corrects t errors | `codes.GoppaCode(g,L)` exists; decoders only `['InformationSet','NearestNeighbor','Syndrome']`: no Patterson in Sage |
| AG codes on a curve of genus g | d ≥ n − k + 1 − g | GS applies to AG codes | `codes.EvaluationAGCode`, `codes.DifferentialAGCode` |

```sage
sage: C = codes.GeneralizedReedSolomonCode(GF(16,'a').list()[1:], 5)    # [15,5,11]
sage: C.decoder('GuruswamiSudan', tau=6)
Guruswami-Sudan decoder for [15, 5, 11] Reed-Solomon Code over GF(16) decoding 6 errors with parameters (2, 3)
sage: C.decoder('BerlekampWelch').decoding_radius()
5
```

With 6 errors, `decode_to_code` of the GS decoder returned a one-element list containing the sent word. `BerlekampWelch` raised `DecodingError: Decoding failed because the number of errors exceeded the decoding radius`. GS output is a list: an empty list means no codeword within τ, and several entries are possible, so the caller must pick one (by maximum likelihood, a CRC or side information). Source: [Guruswami–Sudan, IEEE IT 45 (1999) 1757–1767](https://doi.org/10.1109/18.782097), for RS and AG codes.

Goppa codes carry McEliece-type cryptosystems; attack costs belong to `math-post-quantum-cryptography`.

## Capacity results: what each one proves

| Result | Channel | Decoder / error notion | Source |
|---|---|---|---|
| Polar codes achieve the symmetric capacity I(W) | any binary-input DMC (B-DMC) | successive cancellation, block error O(N^{−1/4}), encode/decode O(N log N); I(W) = capacity only for symmetric W | [Arıkan 2009, arXiv:0807.3917](https://arxiv.org/abs/0807.3917) |
| Spatially coupled LDPC: BP threshold = MAP threshold of the base ensemble | BEC (arXiv 2010); all binary memoryless symmetric (BMS) channels (arXiv 2012) | belief propagation, ensemble average, in the limit of coupling length and degrees | [Kudekar–Richardson–Urbanke, arXiv:1001.1826](https://arxiv.org/abs/1001.1826); [arXiv:1201.2999](https://arxiv.org/abs/1201.2999) |
| Doubly transitive codes (RM, extended BCH) achieve capacity | BEC | blocklengths increasing, rates converging to r ∈ (0,1): bit-MAP for any doubly transitive sequence (Thm 20); block-MAP needs in addition log d_n/log N_n → 1, which RM and extended primitive narrow-sense BCH satisfy | [Kudekar et al. 2016, arXiv:1601.04689](https://arxiv.org/abs/1601.04689) |
| RM codes: vanishing bit error at all rates below capacity | BMS | bit-MAP | [Reeves–Pfister 2021, arXiv:2110.14631](https://arxiv.org/abs/2110.14631) |
| RM codes achieve capacity (block error → 0) | symmetric channels | codeword recovery with high probability; existential about the code, no efficient decoder | [Abbe–Sandon 2023, arXiv:2304.02509](https://arxiv.org/abs/2304.02509) |

- Barrier: none of the RM results gives a polynomial-time decoder at capacity. "RM codes achieve capacity" is not a decoding algorithm.
- A good LDPC threshold is an ensemble statement, so a particular finite graph still needs simulation or finite-length analysis (`information-theory` reference for finite-blocklength limits).

## List decoding

- Johnson radius: GS decodes RS to a fraction 1 − √R of errors in polynomial time, with polynomial list size.
- List-decoding capacity 1 − R − ε: folded RS codes, polynomial-time, with alphabet polynomial in n (constant via expander-based list recovery). Concatenation gives binary codes list-decodable up to the Zyablov bound ([Guruswami–Rudra, arXiv:cs/0511072](https://arxiv.org/abs/cs/0511072)).
- Random codes reach list-decoding capacity non-constructively; explicit binary codes at binary list-decoding capacity 1 − h(p) are a different question. Check current literature before claiming them.

## Locality: LTC, LDC, quantum LDPC (as of 2026-12; re-check)

| Object | Status | Source |
|---|---|---|
| c³-LTC (constant rate, distance, locality) | exists; left-right Cayley complexes | [Dinur–Evra–Livne–Lubotzky–Mozes 2021, arXiv:2111.04808](https://arxiv.org/abs/2111.04808) |
| Good classical LTC LDPC codes and asymptotically good quantum LDPC codes | exist (lifted products over non-abelian groups); proves the qLDPC conjecture | [Panteleev–Kalachev 2021, arXiv:2111.03654](https://arxiv.org/abs/2111.03654) |
| Good qLDPC, simpler construction | quantum Tanner codes | [Leverrier–Zémor 2022, arXiv:2202.13641](https://arxiv.org/abs/2202.13641) |
| Good qLDPC with linear-time decoders | exist | [Dinur–Hsieh–Lin–Vidick 2022, arXiv:2206.07750](https://arxiv.org/abs/2206.07750) |
| 2-query LDC | n = 2^{Θ(k)}: lower bound for all codes (quantum argument) | [Kerenidis–de Wolf 2003, arXiv:quant-ph/0208062](https://arxiv.org/abs/quant-ph/0208062) |
| 3-query LDC | constructions n = exp(k^{o(1)}); lower bound n ≥ Ω̃(k³) | [Alrabiah–Guruswami–Kothari–Manohar 2023, arXiv:2308.15403](https://arxiv.org/abs/2308.15403) |

The gap between k³ and exp(k^{o(1)}) for 3-query LDCs is wide open. Do not present a polynomial-length constant-query LDC as known.

## Decoding complexity

- Maximum-likelihood decoding of a general linear code, and deciding whether a codeword of given weight exists, are NP-complete ([Berlekamp–McEliece–van Tilborg, IEEE IT 24 (1978) 384–386](https://doi.org/10.1109/TIT.1978.1055873)). Computing the minimum distance is NP-hard ([Vardy, IEEE IT 43 (1997) 1757–1766](https://doi.org/10.1109/18.641542)). Structure (algebraic, sparse, polar) is what makes decoding efficient.
- Generic decoding is information-set decoding (Prange, Stern and successors), exponential in n. Its concrete costs belong to `math-post-quantum-cryptography`.
- Algebraic syndrome decoding: compute 2t syndromes, then find the error-locator Λ with Berlekamp–Massey (O(t²)) or Sugiyama (extended Euclid on x^{2t} and S(x)); find roots by Chien search, and values by Forney. A decoder that finds deg Λ ≠ number of roots must report failure, not a codeword.

## Weight enumerators and MacWilliams

- W_{C⊥}(x,y) = |C|^{−1} W_C(x + (q−1)y, x − y) for linear C over F_q. Equivalently B_k = |C|^{−1} Σ_i A_i K_k(i) with Krawtchouk polynomials. The runnable check is in the `computation` reference.
- Uses: derive the dual distribution without enumerating C⊥ (choose the smaller of k and n−k to enumerate); refute a hypothetical code when some B_k is negative or non-integral; feed the Delsarte LP (`bounds-and-tables`).
- Necessary, not sufficient: a nonnegative integral MacWilliams transform does not imply that a code exists.
