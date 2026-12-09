# Elliptic curves over Q and number fields, proof-grade

Every gp and Sage line below was run in Sage 10.10 with PARI 2.17.4 (2026-12). Magma statements are taken from its handbook and are not run. A result is proved only when every input to it is proved: an unproved rank makes the generators, the regulator, the integral points and the Sha quotient unproved too.

## Rank: what each tool establishes

| Tool | What it returns | What is proved |
|---|---|---|
| `ellrank(E,{effort})` | `[r1,r2,s,L]` | r1 ≤ rank ≤ r2. It runs a 2-descent and computes the 2-part of the Cassels pairing: with C the 2-Selmer rank, T the rank of E(Q)[2] and s the (even) rank of Sha[2]/2Sha[4], r2 = C − T − s. **r1 = r2 never happens when Sha has a point of order 4** ([PARI manual, `ellrank`](https://pari.math.u-bordeaux.fr/dochtml/html/Elliptic_curves.html)). A positive `effort` randomizes and lengthens the point search. Over Q only: a curve over a number field raises `incorrect type in checkell over Q` |
| Sage `E.rank()` | an integer or `RuntimeError` | Proved by mwrank 2-descent, "assuming no conjectures". It reads the Cremona database first (`use_database=True`), and database results count as proved. `only_use_mwrank=False` tries analytic methods first |
| Sage `E.rank_bounds()` over a number field | `(lower, upper)` | Simon's 2-descent. It gives bounds only, and the bounds are separated by Sha[2] |
| Magma `MordellWeilShaInformation`, `RankBounds`, `TwoDescent`, `FourDescent`, `ThreeDescent` | bounds, generators, Sha data | Over Q Magma implements n-descent for n = 2, 4, 8, 3, 9, 5, 6, 12. It has the only full 2-descent over number fields, the Cassels–Tate pairing on the 2-Selmer group over global fields, and on the 4-Selmer group over Q ([Magma overview](http://magma.maths.usyd.edu.au/magma/info/topic_num_thy_ellcrv)). A 4-descent separates Sha[2] from rank, and an 8-descent separates Sha[4] |

Runs:

```gp
ellrank(ellinit([0,-1,1,-929,-10595]))  \\ 571a1: [0, 0, 2, []]: rank 0 proved, Sha[2] = (Z/2)^2 detected
ellrank(ellinit([-113^2,0]))           \\ [0, 2, 0, []]; effort 1 gives the same: undetermined
ellrank(ellinit([0,0,1,-7,6]))          \\ 5077a1: [3, 3, 0, [[-3,0],[-1,3],[11,35]]]
```

In Sage on 571a1, `E.rank_bounds()` gives `(0, 2)`: Simon's descent misses the Cassels pairing. `E.rank()` gives 0 from the database, while `E.gens()` raises `RuntimeError: Unable to compute the rank ... This could be because Sha(E/Q)[2] is nontrivial`. If no database entry exists, `ellrank` settles this curve and mwrank alone does not.

**Analytic route.** For E/Q, which is modular, an order of vanishing r_an ≤ 1 implies rank = r_an and Sha finite (Gross–Zagier with Kolyvagin). That is the only range where an analytic computation determines the rank ([LMFDB reliability](https://www.lmfdb.org/EllipticCurve/Q/Reliability)). To certify:
- **r_an = 0**: show L(E,1)/Ω ≠ 0 exactly with modular symbols. Sage `E.sha().an()` returns that exact rational quotient: 4 for 571a1.
- **r_an = 1**: show the root number is −1 and the derivative L′(E,1) is nonzero. Then produce a point: `ellheegner(E)` assumes rank 1 and found a point of y² = x³ − 157²x with a 26-digit numerator where `ellrank(E,5)` had found none (manual example; reproduced: x = 69648970982596494254458225/166136231668185267540804). Check the point with `ellisoncurve` and a positive height.
- **r_an = 2 or 3**: the rank must come from descent; no theorem converts r_an into rank. LMFDB states its r_an is rigorous up to 3 for N ≤ 500000: order-3 vanishing needs L′(E,1) = 0 exactly, which Gross–Zagier supplies once the Heegner point is torsion.
- **r_an ≥ 4**: "It is an open problem to *prove* that *any* particular elliptic curve has analytic rank ≥ 4" (Sage `analytic_rank` docstring). Treat any such value as an upper bound.

`ellanalyticrank(E)` treats |value| < 2^(−bitprec/2) as zero. Sage `analytic_rank_upper_bound()` (Bober's zero sums) is conditional on GRH. For the rigour of the L-function package see [modular-forms-l-functions.md](modular-forms-l-functions.md).

## Generators: saturate, then prove the index bound

The points in `ellrank` are independent but need not generate E(Q)/E(Q)_tors:

```gp
F=ellinit([0,0,1,-7,6]); L=ellrank(F)[4]; S=ellsaturation(F,L,100)    \\ [[1,-1],[2,-1],[0,-3]]
matdet(ellheightmatrix(F,L))/matdet(ellheightmatrix(F,S))           \\ 9.000...: index 3
matdet(ellheightmatrix(F,S))                                         \\ 0.417143558758383969817..., LMFDB regulator of 5077.a1
```

`ellsaturation(E,V,B)` proves only that no prime below B divides the index. Sage `E.saturation(points)` with the default `max_prime=-1` computes an upper bound for the index (eclib) and saturates at every prime up to it. That closes the proof, given a proved rank. Sage `E.gens(proof=True)` proves its generators or raises an error. Heights: Sage `P.height()` and PARI `ellheight` agree in these versions (0.68666708330558658572 for (−1,1) on 389a1). To bound a search for generators, use the naive-minus-canonical height bounds in [higher-dimensional-heights.md](higher-dimensional-heights.md).

## Integral and S-integral points

- Sage `E.integral_points()` and `E.S_integral_points(S)` call `gens()` themselves. If you supply `mw_base` and it is not a basis, the docstring warns that points outside the subgroup "will almost certainly not be listed". `S_integral_points(..., proof=False)` skips the final check. Runs: 5077a1 has 18 integral points up to sign, 389a1 has 10, and the S-integral points of 11a1 for S = {2,3,5} are (5,−6) and (16,−61).
- PARI 2.17.4 has no integral-point command: `ellintegralpoints` raises "not a function". Magma's handbook has a section on integral and S-integral points.
- For Mordell equations y² = x³ + k, the reduction to cubic Thue equations in `math-number-theory` (Diophantine reference) is often faster.

## Torsion

- Over Q (Mazur): Z/n for 1 ≤ n ≤ 10 or n = 12, and Z/2 × Z/2m for 1 ≤ m ≤ 4 ([Dujella](https://web.math.pmf.unizg.hr/~duje/tors/rankhist.html)). `elltors` and Sage `torsion_subgroup()` are exact.
- Φ(d), the set of torsion groups over all fields of degree d: Φ(2) by Kenku–Momose and Kamienny; Φ(3) by Derickx–Etropolski–van Hoeij–Morrow–Zureick-Brown, with Z/21 the only sporadic group; Φ(4) by [Derickx–Najman](https://arxiv.org/abs/2412.16016) (Crelle 829, 2025), with no sporadic groups. Two preprints extend this. [Φ(5)](https://arxiv.org/abs/2609.12846) adds Z/28, Z/30 and Z/2×Z/18 to the families that occur infinitely often. [Φ(6)](https://arxiv.org/abs/2611.03933) adds Z/25, Z/37, Z/4×Z/12 and Z/2×Z/24, and Z/37 and Z/2×Z/24 each occur for a single curve over a single field. Both appeared in 2026 and were not refereed as of 2026-12.
- For E defined over Q and [K:Q] = d with no prime factor ≤ 7, E(K)_tors = E(Q)_tors (González-Jiménez–Najman, cited in [arXiv 1607.01920 §1](https://arxiv.org/abs/1607.01920)).

## Sha

- Sage `E.sha().an()` returns "the Birch and Swinnerton-Dyer conjectural order of Sha as a provably correct integer, unless the analytic rank is > 1". The docstring adds that the result "is proved correct if the order of vanishing is 0 and the Manin constant is ≤ 2". It returned 4 for 571a1, 1 for 37a1 and `1.00000000000000` for 389a1. This is the BSD value. The order of Sha itself is not proved.
- `ellbsd(E)` returns c such that BSD predicts L^(r)(E,1)/r! = c·R·#Sha.
- To prove the order when r_an ≤ 1: Kolyvagin's `E.sha().bound_kolyvagin()` returns the primes that can divide #Sha (`([2], 1)` for 571a1). Its docstring assumes Gross–Zagier under gcd(N,D) = 1 and surjectivity hypotheses. Then compute each remaining p-part by descent: here `ellrank`'s s = 2 gives Sha[2] = (Z/2)². In the PARI manual's example (`ellrank` rank 0, s = 0, BSD value 16), Sha ≅ (Z/4)², provided BSD holds.
- LMFDB computes Sha exactly at rank 0, exactly at rank 1 only for N < 5000, and as a rounded float above that.

## Local data, isogenies, CM

```gp
E=ellinit([0,-1,1,-10,-20]); ellglobalred(E)[1..3]   \\ [11, [1,0,0,0], 5]: conductor, change to minimal model, Tamagawa product
ellisomat(E,,1)[2]                                     \\ [1,5,5; 5,1,25; 5,25,1]
ellminimalmodel(ellinit([0,0,0,-16*27,64*27^2]))[1..5] \\ [0, 0, 0, -27, 729]
```

- Sage orders the isogeny class of 11a1 as `['11a1','11a3','11a2']`, the Cremona order. LMFDB numbers curves within a class by sorted minimal a-invariants, so the index differs.
- There are 13 rational CM j-invariants (`cm_j_invariants(QQ)`, from −262537412640768000 to 16581375). On a CM curve `non_surjective()` returns `[0]`. Sage `has_cm()` and `cm_discriminant()` (−3 for 27a1) are exact.

## Databases

- **LMFDB** ([completeness](https://www.lmfdb.org/EllipticCurve/Q/Completeness), as of 2026-12): every curve of conductor < 500000, every curve of 7-smooth conductor, and every curve of prime conductor ≤ 3·10^8, a total of 3,824,372 curves in 2,917,287 isogeny classes. The label `N.c i` (for example `10050.bf2`) uses a base-26 class index ordered by q-expansion and a curve index ordered by the sorted a-invariants of the minimal model ([labels](https://www.lmfdb.org/EllipticCurve/Q/Labels)).
- Live query:
  `curl "https://www.lmfdb.org/api/ec_curvedata/?Clabel=11a1&_fields=lmfdb_label,Clabel,ainvs,rank,torsion,sha&_format=json"` returned `"lmfdb_label": "11.a2", "Clabel": "11a1", "ainvs": [0,-1,1,-10,-20], "rank": 0, "torsion": 5, "sha": 1`. Full records also contain `manin_constant`, `adelic_level`, `adelic_index`, `elladic_images` and `modm_images`.
- **Cremona's tables** use the Cremona label `11a1`. Sage's default `CremonaDatabase()` prints "conductor at most 9999". The full tables are an optional package.

## Records and heuristics (recheck before citing)

- Rank records ([Dujella](https://web.math.pmf.unizg.hr/~duje/tors/rankhist.html), read 2026-12): ≥ 28 Elkies 2006; ≥ 29 Elkies–Klagsbrun 2024; ≥ 30 and ≥ 31 Alpöge–Howell 2026; ≥ 32 Elkies–Klagsbrun–Li 2026. The highest rank known exactly and unconditionally is 22 (Li, 2026). For the rank-29 curve, Elkies states the rank is exactly 29 under GRH ([MathOverflow 477849](https://mathoverflow.net/questions/477849)). Lab check of [rk29](https://web.math.pmf.unizg.hr/~duje/tors/rk29.html) and [rk32](https://web.math.pmf.unizg.hr/~duje/tors/rk32.html): all listed points satisfy `ellisoncurve`, torsion is trivial, and at `\p 120` the height-pairing determinants are 1.4337·10^36 and 7.1662·10^42. This is numerical evidence of independence, far from 0. Upper bounds are conditional: for the rank-32 curve (ICARM #4239) R. Jain (2026) proves rank = 32 from Brumer–Kramer, a class group computation in a totally real cubic field and the 2-parity theorem, assuming only GRH for Dedekind zeta functions of totally real fields, which uses neither BSD nor finiteness of Sha. A November 2026 preprint ([Liu, arXiv 2612.00545](https://arxiv.org/abs/2612.00545)) claims that GRH; Dujella's page says it has not been independently verified, so cite rank 32 as GRH-conditional.
- **Heuristic**: Park–Poonen–Voight–Wood model ranks and Sha together, and their model predicts only finitely many E/Q of rank > 21 ([arXiv 1602.01431](https://arxiv.org/abs/1602.01431)). Records above 21 do not contradict it.
- **Theorems on averages** (curves ordered by height): the 5-Selmer group has average size 6, so the average rank is < 1 ([Bhargava–Shankar](https://arxiv.org/abs/1312.7859)). More than 66% of curves satisfy the BSD rank conjecture ([Bhargava–Skinner–Zhang](https://arxiv.org/abs/1407.1826)). These statements concern density and decide no individual curve.
