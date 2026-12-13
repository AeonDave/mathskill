# Turán- and Ramsey-type frontier (as of 2026-12-09)

Every row was read from the linked abstract on 2026-12-09. Entries marked *preprint* were unrefereed when read; several 2026 items are days or weeks old, and some were AI-assisted. Before citing a bound as best known, run an arXiv listing query on the title words (`export.arxiv.org/api/query?search_query=ti:Ramsey&sortBy=submittedDate&sortOrder=descending`) and read the newest abstracts. Small exact Ramsey numbers and cages live in `math-graph-theory`.

## Ramsey numbers

| Quantity | Best bounds known to this check | Source |
|---|---|---|
| R(k,k) upper | (4−ε)^k, first exponential gain over Erdős–Szekeres | [Campos–Griffiths–Morris–Sahasrabudhe 2023](https://arxiv.org/abs/2303.09521) |
| | (3.8)^{k+o(k)} (3.7992…), with a short inductive proof and off-diagonal/multicolour versions | [Gupta–Ndiaye–Norin–Wei 2024](https://arxiv.org/abs/2407.19026) |
| | 3.4986238^k (Zhao–Booth-Clibborn–Schwahn), cited by the next row; not opened here | via [arXiv:2612.04894](https://arxiv.org/abs/2612.04894) |
| | 3.4451^k for large k, computer-assisted, *preprint 2026-12-03* | [Chen–Fan–Wang](https://arxiv.org/abs/2612.04894) |
| R(k,k) lower | Still (√2+o(1))^k up to polynomial factors; no exponential improvement found in this check | — |
| R(ℓ, Cℓ) lower, C > 1 fixed | (p_C^{−1/2}+ε)^ℓ, first exponential gain over Erdős, where C = log p_C / log(1−p_C) | [Ma–Shen–Xie 2025](https://arxiv.org/abs/2507.12926); simplified by Hunter–Milojević–Sudakov; sharper exponent [arXiv:2605.25843](https://arxiv.org/abs/2605.25843) (*preprint*) |
| R(3,k) | (1/2+o(1))k²/log k ≤ R(3,k) ≤ (1+o(1))k²/log k; ½ conjectured sharp | lower: [Hefty–Horn–King–Pfender 2025](https://arxiv.org/abs/2510.19718), before it 1/3 [CJMS 2025](https://arxiv.org/abs/2505.13371) and 1/4 (triangle-free process); upper: Shearer |
| R(3,3,k) | Θ(k³/log²k); also R_r(3,…,3,k) up to constants | [arXiv:2609.28455](https://arxiv.org/abs/2609.28455) (*preprint 2026*) |
| R(4,t) | Ω(t³/log⁴t), so determined up to log²t | [Mattheus–Verstraete 2023](https://arxiv.org/abs/2306.04007) |
| R(s,t), s ≥ 5 fixed | polynomial order in t open | survey [arXiv:2601.05221](https://arxiv.org/abs/2601.05221) lists the recent breakthroughs |
| 3-uniform R(H,n) | polynomial in n iff H is iteratively 3-partite | [Gishboliner–Hajebi–Li](https://arxiv.org/abs/2610.32644) (*preprint 2026*) |
| r_k(s,n) for k ≥ 4 | ≥ twr_{k−1}(Ω(n)) (Erdős–Hajnal conjecture) verified for s ≥ k+3 by Mubayi–Suk and by Conlon–Fox–Sudakov, and for s = k+2 by the cited *preprint 2026* (Du–Hu–Liu–Wang, via r_4(6,n) ≥ 2^{2^{cn}}); s = k+1 open | [arXiv:2609.26563](https://arxiv.org/abs/2609.26563) |

- A diagonal upper bound with base below 4 is no longer news; compare with the base in the newest row, and say whether your argument is computer-assisted.
- Exponential lower-bound constructions for R(ℓ,Cℓ) do not extend to C = 1 in the cited papers.

## Turán numbers of bipartite graphs

| Graph | Status | Source |
|---|---|---|
| K_{s,t}, s ≤ t | O(n^{2−1/s}) (Kővári–Sós–Turán); matching lower order for K_{2,2}, K_{3,3} and for t > (s−1)! (norm graphs) and t ≥ t_0(s) (random algebraic); K_{4,4} open | [Füredi–Simonovits survey](https://arxiv.org/abs/1306.5167); [Bukh](https://arxiv.org/abs/1409.3856) |
| C_4 | (1/2+o(1))n^{3/2}; small values exhaustive, e.g. ex(10,C_4) = 16 | survey above; nauty run in `SKILL.md` |
| C_{2k} | O(n^{1+1/k}) (Bondy–Simonovits); order n^{1+1/k} attained only for k = 2, 3, 5; C_8 open | Füredi–Simonovits |
| Families | every rational r ∈ [1,2] is ex(n,𝓗_r) = Θ(n^r) for a finite family | [Bukh–Conlon 2015](https://arxiv.org/abs/1506.06406) |
| Single graph (rational exponents conjecture) | proved for 1+a/b with b > a² (Jiang–Qiu), 2−a/b with b > max(a,(a−1)²) (Conlon–Janzer), a central range ([Jiang–Longbrake–Yepremyan 2026](https://arxiv.org/abs/2607.19607)); a full proof "claimed by Epoch AI" is written up by Conlon et al. as a *preprint 2026-10* | [arXiv:2610.18713](https://arxiv.org/abs/2610.18713) |
| Zarankiewicz z(m,n;s,t) | same KST upper bound with unbalanced sides; tight for the same (s,t) | Füredi–Simonovits |

- Erdős–Stone–Simonovits: ex(n,H) = (1 − 1/(χ(H)−1) + o(1)) n²/2. For bipartite H it only says o(n²); every question about bipartite H is a degenerate problem in the table above.
- Before claiming a lower bound for K_{s,t} or C_{2k}, compare with the algebraic constructions (`algebraic-and-geometric-methods.md`); random deletion gives only n^{2−(s+t−2)/(st−1)}.

## Hypergraph Turán densities
- Tetrahedron K_4^{(3)}: π ≥ 5/9 (Turán's construction, conjectured exact). Upper bounds: (3+√17)/12 ≈ 0.5936 (Chung–Lu), then 0.561666 (Razborov; independently re-verified) ([Keevash survey](https://people.maths.ox.ac.uk/keevash/papers/turan-survey.pdf), section on K_4^3), then 0.5615 (Baber, as cited in the next link), then 14993367693127837/26880000000000000 < 0.557789 by an exact seven-vertex certificate with a Lean 4 proof ([Jeong–Park–Im–Lee–Yang](https://arxiv.org/abs/2609.27495), *preprint 2026-09*; certificate not re-verified here). Unsolved; the 2026-12-09 title search for "tetrahedron" covers arXiv only, not journals. An upper bound weaker than 0.5578 is not a record.
- Flag algebras settled several 3-graph densities exactly, e.g. π(K_4^−, C_5, F_{3,2}) = 12/49 and π(K_4^−, F_{3,2}) = 5/18 ([Falgas-Ravry–Vaughan 2011](https://arxiv.org/abs/1110.1623), the paper that introduced Flagmatic); π(K_4^−) itself (conjectured 2/7) is not among them.

## Set-system problems

| Problem | Status | Source |
|---|---|---|
| Erdős–Rado sunflower | Fixed petals and varying set size, see the search reduction below. For an alternative quantitative bound use [Bell–Chueluecha–Warnke](https://arxiv.org/abs/2009.09327) | [Fixed-base statement](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/Sunflower.lean#L13-L17) |
| Erdős–Szemerédi sunflower (subsets of [n], size ≤ c_k^n, c_k < 2) | k = 3 from cap sets (Alon–Shpilka–Umans reduction); all k ≥ 3 claimed by Bucić–He–Lee, *preprint 2026-10* | [arXiv:2610.26686](https://arxiv.org/abs/2610.26686) |
| Union-closed sets | Gilmer 2022 gave 0.01; iid-coupling limit (3−√5)/2 ≈ 0.38197; Sawin and Yu/Cambie ≈ 0.38234; Liu > 0.3823455 ([2023](https://arxiv.org/abs/2306.08824)); 0.38288525 ([Jiang, computer-assisted](https://arxiv.org/abs/2609.08291)) and 0.3828852549667978 with a proof that this inequality cannot pass 0.38288526 ([Costa–Sadhu](https://arxiv.org/abs/2610.02295)), both *preprints 2026*; 1/2 open | [Gilmer](https://arxiv.org/abs/2211.09055) |
| Erdős–Hajnal | paths: two independent *preprints 2026* ([Nguyen](https://arxiv.org/abs/2610.24887), [Huang–Zhou–Zhou](https://arxiv.org/abs/2611.01963)); bounded VC-dimension classes have the property (Nguyen–Scott–Seymour) | [arXiv:2607.09049](https://arxiv.org/abs/2607.09049) |

- The union-closed entropy method has a proven ceiling just above 0.3828; a new constant from the same inequality is not progress toward 1/2.
- An Erdős–Hajnal claim for a new H must cite whether H is covered by the 2026 path results, by substitution closure (Alon–Pach–Solymosi) or by the VC-dimension theorem.

## Sunflowers as a search problem

[November 2026 fixed-base target](https://github.com/openai/math/blob/0a7d702ba75d/lean/OAI/Combinatorics/Sunflower/FixedBase.lean#L38-L51). For each r≥3 choose C_r **before** k and the ground type. Strictly more than `C_r^k` distinct k-sets force r members with identical pairwise intersections. The same constant works for sizes ≤k by padding each set to k with **private** new elements. Pair intersections are unchanged. This gives no numerical C_r. The [paper's quantitative dependence on r](https://github.com/openai/math/blob/0a7d702ba75d/preprints/An-exponential-bound-for-sunflowers-November-24-2026/build/intro.tex#L16-L26) is [outside that target](https://github.com/openai/math/blob/0a7d702ba75d/lean/docs/379.md#sunflowers).

- For an upper bound reduce k-sets to words by keeping rainbow sets under a k-coloring. Pay `k^k/k!`, the reciprocal survival probability. The [transversal argument](https://github.com/openai/math/blob/0a7d702ba75d/preprints/An-exponential-bound-for-sunflowers-November-24-2026/build/words.tex#L3-L29) needs a word bound uniform in alphabet size. Conversely the full (r−1)-letter cube is sunflower-free, forcing `C_r ≥ r−1`.
- To search a given family directly, seed A,B and freeze K=A∩B. Each unused candidate must contain K and avoid (A∪B)∖K. Intersect incidence bitsets for these filters. For r>3 select r−2 survivors with disjoint remainders after deleting K. Merely counting survivors fails when their petals overlap.
- For words, label symbols by position. In each column of a partial solution of size ≥2, a constant forces all later entries, a column of distinct symbols forbids its used symbols, and a mixed collision kills the branch. For r=3 over F₃ this is exactly zero sum. For r=5 over F₅, (0,0,1,1,3) already breaks the converse.

```python
from itertools import combinations
def check(rows):
    assert len(set(rows)) == len(rows) >= 3 and len(set(map(len,rows)))==1
    sets = [set(enumerate(w)) for w in rows]
    intersections = [a & b for a,b in combinations(sets,2)]
    witness = all(k==intersections[0] for k in intersections)
    assert witness == all(len(set(col)) in (1,len(rows)) for col in zip(*rows))
    return witness

assert not check(["000","110","101"])       # all pair distances are 2
assert check(["01","02","03"])
assert not check(["00","01","12","13","34"]) # sum zero in both columns mod 5
```
