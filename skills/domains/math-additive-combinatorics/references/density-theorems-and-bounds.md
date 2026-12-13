# Density theorems: current bounds and open cases

## Roth: r_3(N) = max |A|, A ⊂ [N] with no non-trivial 3-AP

| Bound | Shape | Source, status |
|---|---|---|
| Upper | N / (log N)^{1+c} | [Bloom–Sisask 2020](https://arxiv.org/abs/2007.03528), first to pass the log barrier |
| Upper | N · 2^{-c (log N)^β} for some β > 0 | [Kelley–Meka 2023](https://arxiv.org/abs/2302.05537): quasipolynomial, method first built in F_q^n then adapted to Z |
| Upper | N · exp(-c (log N)^{1/12}) | [Bloom–Sisask exposition 2023](https://arxiv.org/abs/2302.07211), with Bohr-set simplifications |
| Upper | N · exp(-c (log N)^{1/9}) | [Bloom–Sisask 2023](https://arxiv.org/abs/2309.02353), abstract |
| Upper | N · exp(-c (log N)^{1/6} / log log N) | [Raghavan 2026](https://arxiv.org/abs/2603.27045), arXiv preprint (v3); check refereeing before relying on it |
| Lower | N · 2^{-(C+o(1)) √(log₂ N)}, C = 2√(log₂(24/7)) < 2√2 | [Elsholtz–Hunter–Proske–Sauermann 2024, Thm 1.1](https://arxiv.org/abs/2406.12290): first improvement of Behrend's constant (Behrend gives C = 2√2 in this normalization) |
| Lower, formal | N · exp(-4 √(log N)) ≤ r_3(N) | mathlib `Behrend.roth_lower_bound` |

- The gap is exp(-c(log N)^{1/9}) (refereed) or exponent 1/6 (preprint) against Behrend's exp(-C √log N). A claimed upper bound N exp(-c (log N)^{1/2+ε}) contradicts Behrend and is wrong.

## Fixed lengths and reciprocal weights

For fixed k≥3 and positive step, separate three September 2026 inputs before inverting a bound. Constants may depend on k.

| Source | Claim | What it licenses |
|---|---|---|
| [Manuscript, first theorem](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/build/sections/00-introduction.tex#L7-L30) | `r_k(N) ≤ C N exp(−c (log N)^ε)` for N≥2 | A quasipolynomial threshold in inverse density for fixed k |
| [Lean density declaration](https://github.com/openai/math/blob/0a7d702ba75d/lean/OAI/Combinatorics/Progressions/Results/Conclusions.lean#L26-L39) with [its actual definition](https://github.com/openai/math/blob/0a7d702ba75d/lean/OAI/Combinatorics/Progressions/Model.lean#L31-L38) | `r_k(N) ≤ C N exp(−c (log log N)^(1+η))` for N≥3 | Beats each fixed power of 1/log N in density. The extra log prevents quoting the manuscript's rate from this declaration |
| [Comparator target](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/ErdosReciprocal.lean#L7-L32) | Divergence of the reciprocal sum implies progressions of every finite length | Qualitative only. No explicit cutoff or prescribed growth rate in N follows from this target |

For a k-AP-free positive integer set, a dyadic block [2ʲ,2ʲ⁺¹) has at most r_k(2ʲ) elements by translation. The **weaker** rate already makes its harmonic mass eventually ≤1/j², since `(log j)^(1+η)/log j → ∞`. It even handles weights `(log n)^B/n` for every fixed B by demanding j^(−B−2) for B≥0. For `exp((log n)^δ)/n` the same test needs the first rate with 0<δ<ε. Neither existential estimate supplies numerical constants for a finite instance.

### Turn finite capacities into a checkable weighted bound

Replace disjoint dyadic blocks by overlapping arithmetic progressions P of any positive step. A k-AP-free set meets each P in at most `r_k(|P|)` by pulling back its indices. Give P nonnegative price λ_P. If every point i receives price at least w_i, summing the capacity inequalities proves `Σ_{i∈A} w_i ≤ Σ_P λ_P r_k(|P|)`. Minimize the right side by LP. Check only the nonzero rational prices and the short capacity proofs. Singletons can pay residual deficits after rounding.

Here k=3 and w_i=1/i. Every triple constraint admits the fractional vector f/6 below, with score above 2. A single additional length-eight window suffices to certify 143/72.

```python
from fractions import Fraction as Q
from itertools import combinations
def free(S):
    return all(2*b-a not in S for a,b in combinations(sorted(S),2))

assert not any(free(S) for S in combinations(range(1,9),5))
f = [0,6,4,2,3,4,5,3,4,2]
assert all(f[a]+f[a+d]+f[a+2*d]<=12
           for d in range(1,5) for a in range(1,10-2*d))
assert sum(Q(f[i],6*i) for i in range(1,10)) > 2
assert sum(f[1:9])>6*4
v = [0]*18                     # dilate onto the odd positions in [17]
v[1::2] = f[1:]
assert max(sum(v[i:i+8]) for i in range(1,11))==16
assert sum(v[1:17:2])==31>6*4

# (first, step, length, price times 2520)
rows = [(1,1,1,875), (1,1,3,931), (2,2,3,105), (4,2,3,91),
        (1,3,3,210), (1,4,3,280), (1,1,8,224)]
paid = [0]*10
cost = 0
for a,d,m,p in rows:
    assert a>=1 and d>0 and p>=0 and a+(m-1)*d<=9
    for j in range(m):
        paid[a+j*d] += p
    cost += p*{1:1,3:2,8:4}[m]
assert all(i*paid[i]>=2520 for i in range(1,10))
A = {1,2,4,8,9}
assert free(A) and sum(Q(1,i) for i in A)==Q(cost,2520)==Q(143,72)
```

To find a violated length-m window in a fractional candidate, scan each residue class modulo d with a running sum. Check all d≤(N−1)/(m−1) for m≥2. Using only step 1 misses concentrations on sparse progressions.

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

## Gaps to check against newer results

- Polynomial-type gap for Roth: is r_3(N) ≤ N exp(-c √log N)? Upper exponent 1/9 (refereed) or 1/6 (preprint) against Behrend's 1/2.
- Exact cap-set constant Λ ∈ [2.2292, 2.7552]; whether the slice-rank bound is sharp for cap sets.
- Quantitative multidimensional Szemerédi with reasonable (quasipolynomial) bounds beyond corners.
- Sárközy: whether a square-difference-free A ⊂ [N] must satisfy |A| ≪ N^{1-c} (Green–Sawhney call it a major open question); constructions reach N^{0.7334}.

## Proves-too-much tests

- A claimed upper bound r_3(N) ≤ N^{1-ε}: contradicts Behrend; reject.
- A claimed cap set larger than the Ellenberg–Gijswijt bound in some dimension n: compute the EG bound numerically first.
- In an iterated density increment, record the old widths as well as the new rank. Even a single loss of a fixed fraction of **log width** per step gives exponential deterioration in the number of steps. For example, `L_{j+1}=√L_j` gives `log L_t=2^(−t) log L_0`. A polynomial cost for each new direction alone cannot keep `L_t≥2` unless `log L_0≥2^t log 2`.
