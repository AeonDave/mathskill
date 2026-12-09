# Density theorems: current bounds and open cases

All statuses as of 2026-12-09; every row is a moving target. Before quoting a bound as "best known", search arXiv for the problem name sorted by date and read the newest abstract.

## Roth: r_3(N) = max |A|, A ⊂ [N] with no non-trivial 3-AP

| Bound | Shape | Source, status |
|---|---|---|
| Upper | N / (log N)^{1+c} | [Bloom–Sisask 2020](https://arxiv.org/abs/2007.03528), first to pass the log barrier |
| Upper | N · 2^{-O((log N)^β)} for some β > 0 | [Kelley–Meka 2023](https://arxiv.org/abs/2302.05537): quasipolynomial, method first built in F_q^n then adapted to Z |
| Upper | N · exp(-c (log N)^{1/12}) | [Bloom–Sisask exposition 2023](https://arxiv.org/abs/2302.07211), with Bohr-set simplifications |
| Upper | N · exp(-c (log N)^{1/9}) | [Bloom–Sisask 2023](https://arxiv.org/abs/2309.02353), abstract |
| Upper | N · exp(-c (log N)^{1/6} / log log N) | [Raghavan 2026](https://arxiv.org/abs/2603.27045), arXiv preprint (v3); check refereeing before relying on it |
| Lower | N · 2^{-(C+o(1)) √(log₂ N)}, C = 2√(log₂(24/7)) < 2√2 | [Elsholtz–Hunter–Proske–Sauermann 2024, Thm 1.1](https://arxiv.org/abs/2406.12290): first improvement of Behrend's constant (Behrend gives C = 2√2 in this normalization) |
| Lower, formal | N · exp(-4 √(log N)) ≤ r_3(N) | mathlib `Behrend.roth_lower_bound` |

- The gap is exp(-c(log N)^{1/9}) (refereed) or exponent 1/6 (preprint) against Behrend's exp(-C √log N). A claimed upper bound N exp(-c (log N)^{1/2+ε}) contradicts Behrend and is wrong.
- Erdős sum-of-reciprocals conjecture: if Σ_{a∈A} 1/a = ∞ then A contains k-APs. The k = 3 case follows from any bound r_3(N) ≪ N/(log N)^{1+c}, so Bloom–Sisask 2020 settled it (abstract: "the first non-trivial case of a conjecture of Erdős"). For k ≥ 4 it is open: the best bounds below do not beat N/log N.
- The non-trivial 3-AP convention matters: x, x+d, x+2d with d ≠ 0. For x + y = 2z in other groups, trivial solutions are x = y = z only.

## Szemerédi for k ≥ 4

| k | Upper bound on r_k(N) | Source |
|---|---|---|
| 4 | N (log N)^{-c} | [Green–Tao 2017](https://arxiv.org/abs/1705.01703), "appears to be the limit of our methods" |
| ≥ 5 | N exp(-(log log N)^{c_k}) | [Leng–Sah–Sawhney 2024](https://arxiv.org/abs/2402.17995), from the quasipolynomial U^k inverse theorem ([LSS 2024](https://arxiv.org/abs/2402.17994)) plus the Heath-Brown–Szemerédi density increment as reformulated by Green–Tao |

- Lower bounds for k ≥ 4 come from Behrend-type constructions (Rankin); the Elsholtz et al. improvement is stated for 3-APs. Look up the current k-AP lower bound before quoting a shape or constant.
- For k = 4 the U^3 inverse theorem is the bottleneck; Fourier analysis alone cannot work (fourier reference).

## Finite-field model: cap sets and r_3(F_p^n)

| Quantity | Bound | Source |
|---|---|---|
| r_3(F_3^n) upper | O(c^n), c = 2.7551... (≈ 2.756^n) | [Ellenberg–Gijswijt 2016](https://arxiv.org/abs/1605.09223), slice-rank/polynomial method of Croot–Lev–Pach; constant per [Zeilberger's rendition](https://arxiv.org/abs/1607.01804) title |
| r_3(F_q^n) upper | c_q^n with c_q < q, any fixed prime power q | same |
| Cap-set growth Λ = lim r_3(F_3^n)^{1/n}, lower | 2.218 | [Tyrrell 2022](https://arxiv.org/abs/2209.10045), extendable triples on Edel's product construction |
| Λ lower | 2.2202 | [FunSearch, Romera-Paredes et al., Nature 2023-12-14](https://www.nature.com/articles/s41586-023-06924-6): admissible sets found by LLM-guided program search; also an 8-dimensional cap of size 512 |
| Λ lower | 2.2203 (Zhai et al.), 2.22175 (announced by Naslund) | as attributed in Lu's introduction (next row); primary sources not opened here |
| Λ lower | > 2.22920646813 | [Lu 2026](https://arxiv.org/abs/2611.30110), Thm 1.1, preprint; "certified by finite enumeration and exact integer comparisons", ancillary code on arXiv |
| r_3(F_p^n) lower, p fixed large n | (cp)^n with an absolute c > 1/2; any c < √(7/24) for Z_m^n | [Elsholtz et al. 2024, Thms 1.2–1.3](https://arxiv.org/abs/2406.12290); c = 1/2 was the 1940s barrier |

- The polynomial method gives an exponential saving in F_3^n because r_3(N) ≥ N^{1-o(1)} in Z forbids any power saving there: it does not transfer. Kelley–Meka did transfer (via Bohr sets).
- Exact small dimensions and how to check a cap: constructions reference.

## Corners, multidimensional and polynomial patterns

| Problem | Best bound (upper on density-free sets) | Source |
|---|---|---|
| Corners {(x,y),(x+d,y),(x,y+d)} in G × G, G finite abelian | \|A\| ≤ \|G\|² exp(-(log \|G\|)^{Ω(1)}) | [Jaber–Liu–Lovett–Ostuni–Sawhney 2025](https://arxiv.org/abs/2504.07006); also gives NOF communication lower bounds for Exactly-N |
| Corners, formal | qualitative, via triangle removal | mathlib `corners_theorem`, `roth_3ap_theorem_nat` (bound `cornersTheoremBound`, tower-type) |
| Polynomial progressions x, x+P_1(y), …, x+P_m(y), distinct degrees, P_i(0) = 0 | N / (log log N)^{c} | [Peluse 2020, Forum Math. Pi 8 e16](https://arxiv.org/abs/1909.00309); hypotheses (distinct degrees, zero constant term) are load-bearing |
| Sárközy (no two elements differ by a nonzero square) | N e^{-c √(log N)}; best construction ≫ N^{1/2+κ}, with κ ≈ 0.2334 (Lewko, Electron. J. Combin. 22 (2015) P1.32, refining Ruzsa's log 7/(2 log 65) ≈ 0.2331) | [Green–Sawhney 2024](https://arxiv.org/abs/2411.17448), introduction. The value matches log 12/(2 log 205); the base 265 printed in that introduction gives 0.2227, so open Lewko before quoting the formula |
| Density Hales–Jewett | first elementary and first quantitative proof | [Polymath 2009](https://arxiv.org/abs/0910.3926); Furstenberg–Katznelson's ergodic proof gives no bound |

- Beyond corners, quantitative multidimensional Szemerédi goes through hypergraph regularity and removal (owner: `math-extremal-and-probabilistic-combinatorics`); expect very weak bounds and check the latest before quoting one.

## Open, as of 2026-12-09 (re-check)

- Polynomial-type gap for Roth: is r_3(N) ≤ N exp(-c √log N)? Upper exponent 1/9 (refereed) or 1/6 (preprint) against Behrend's 1/2.
- Erdős–Turán reciprocals for k ≥ 4; any bound r_4(N) ≪ N/(log N)^{1+c}.
- Exact cap-set constant Λ ∈ [2.2292, 2.7552]; whether the slice-rank bound is sharp for cap sets.
- Quantitative multidimensional Szemerédi with reasonable (quasipolynomial) bounds beyond corners.
- Sárközy: whether a square-difference-free A ⊂ [N] must satisfy |A| ≪ N^{1-c} (Green–Sawhney call it a major open question); constructions reach N^{0.7334}.

## Proves-too-much tests

- A claimed upper bound r_3(N) ≤ N^{1-ε}: contradicts Behrend; reject.
- A claimed cap set larger than the Ellenberg–Gijswijt bound in some dimension n: compute the EG bound numerically first.
- A density-increment argument claimed to give exp(-c √log N) or better for 3-APs: check the Bohr-set rank loss per step; Kelley–Meka-type sifting is the only route that has reached quasipolynomial.
