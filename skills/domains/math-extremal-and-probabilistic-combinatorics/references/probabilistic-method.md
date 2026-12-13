# The probabilistic method: which tool, which hypothesis breaks

Chapter numbers refer to Alon–Spencer, *The Probabilistic Method* (4th ed., 2016) unless a paper is linked.

## Decision map

| Goal | Tool | Hypothesis most often violated | What it yields |
|---|---|---|---|
| Existence with E[#bad] < 1 | First moment (ch. 1–2) | None; but it is weak whenever bad events cluster | R(k,k) > k2^{k/2}/(e√2)(1+o(1)) |
| Few bad events, delete them | Alteration (ch. 3) | Deletion must not create new bad events: deleting vertices keeps "no monochromatic K_k" and "α small"; deleting edges to kill short cycles can raise α, which is why the girth proof deletes vertices | Gains a constant factor or a power (girth + chromatic number) |
| Show X > 0 w.h.p. | Second moment: Var X = o(E[X]²) (ch. 4) | **Lottery effect**: E[X] → ∞ driven by rare graphs with many copies. For H with a denser subgraph H', the threshold is set by max density m(H), not by e(H)/v(H) | Thresholds for balanced H; fails for unbalanced H until you count the densest subgraph |
| Avoid all of many rare, locally dependent events | Lovász local lemma (ch. 5) | The dependency graph must make A_i **mutually** independent of all non-neighbours; pairwise independence is not enough | P(no A_i) > 0 (exponentially small) |
| Construct the LLL object | [Moser–Tardos](https://arxiv.org/abs/0903.0544) resampling | Events must be determined by independent variables (variable setting); expected resamplings ≤ Σ x_i/(1−x_i) | Expected polynomial time under the asymmetric LLL condition |
| P(no copy) when copies overlap weakly | Janson inequality (ch. 8) | Needs events that are up-sets in a product space (Harris/FKG); Δ = Σ_{i~j} P(A_i∧A_j) must be O(μ) for the exp(−μ+Δ) form; when Δ ≥ μ use exp(−μ²/2Δ) | Poisson-type lower tail; Suen's inequality replaces both the product space and the up-set hypothesis by a dependency graph on the events, with weaker constants (Suen 1990, Random Structures Algorithms 1(2), 231–242; summary [here](https://en.wikipedia.org/wiki/Janson_inequality)) |
| Concentration of a function of independent inputs | Azuma/McDiarmid (ch. 7) | Bounded differences c_i must be **worst case**; a rare large change kills it | Window ≈ √(Σc_i²) |
| Same, but changes are small only typically or certificates are short | Talagrand (ch. 7.7) | Needs Lipschitz + r-certifiable; concentrates around the median | Window ≈ √(median), e.g. χ(G(n,1/2)) |
| Polynomials of independent indicators (subgraph counts at low p) | Kim–Vu | Needs control of all expected partial derivatives E_j; gives polylog losses | Concentration where Lipschitz constants are useless |
| Upper tail of subgraph counts | — | Neither Janson nor Kim–Vu is sharp; large deviations are a separate theory | Do not trust a Chernoff-type upper tail for X_H |

### Local lemma variants
- Symmetric: each A_i has P ≤ p and depends on at most d others; e·p·(d+1) ≤ 1 suffices. Asymmetric: x_i ∈ [0,1) with P(A_i) ≤ x_i Π_{j~i}(1−x_j).
- Shearer's bound (1985) is the exact region for a given dependency graph; symmetric form p ≤ (d−1)^{d−1}/d^d, i.e. about 1/(ed), so the symmetric LLL is optimal up to (d+1) vs d. The link with the hard-core partition function is in [Scott–Sokal](https://arxiv.org/abs/cond-mat/0309352); doc-level citation, not opened here.
- Lopsided LLL allows negative dependence (Latin transversals, permutations); Moser–Tardos does not apply verbatim outside the variable setting.

```python
from fractions import Fraction as F
from math import comb
E_UP = F(27183, 10000)            # e < 2.7183, so the LLL test below is rigorous
def largest(ok, lo=1):
    hi = lo
    while ok(hi * 2): hi *= 2
    hi *= 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        lo, hi = (mid, hi) if ok(mid) else (lo, mid)
    return lo
k = 20
p = F(2, 2 ** comb(k, 2))         # P(a fixed k-set is monochromatic)
first = largest(lambda n: comb(n, k) * p < 1)
alter = max(n - comb(n, k) * p for n in range(first, 3 * first, max(1, first // 2000)))
lll = largest(lambda n: E_UP * p * (comb(k, 2) * comb(n - 2, k - 2) + 1) <= 1)
print(first, int(alter), lll)     # 5817 7446 7741
assert first < alter < lll        # R(20,20) > 7741 by the symmetric local lemma
```

All three are far below the true scale question: no exponential improvement over √2^k is known for diagonal Ramsey lower bounds (see `turan-ramsey-frontier.md`).

## Thresholds and spread measures
- **Park–Pham (Kahn–Kalai conjecture, 2022)**: for every increasing property F on a finite set X, p_c(F) ≤ K·q(F)·log ℓ(F), with K universal, q the expectation threshold and ℓ(F) = max(2, largest size of a minimal member) ([arXiv:2203.17207](https://arxiv.org/abs/2203.17207), abstract). The fractional version, p_c ≤ K q_f log ℓ, is [Frankston–Kahn–Narayanan–Park 2019](https://arxiv.org/abs/1910.13433).
- Working form: exhibit a q-spread probability measure on the minimal elements (μ(S ⊆ e) ≤ q^{|S|} for all S); then p = K q log ℓ suffices. Use it for perfect matchings, Hamilton cycles, F-factors, bounded-degree spanning trees in G(n,p).
- Hypothesis most often missed: ℓ is the size of a minimal element (n/2 for a perfect matching), and the log ℓ factor is only an upper bound. When no coupon-collector obstruction exists the true threshold is often q without the log; Park–Pham does not give it.

## Constructions by random processes
- **Rödl nibble / semi-random method**: almost-perfect matchings in near-regular hypergraphs with small codegrees (Pippenger–Spencer). Violated hypothesis: codegree o(degree); without it, the nibble stalls.
- **Absorption**: turns "almost spanning" into "spanning" (designs, Hamilton cycles, factors). Build the absorber first, cover the rest by the nibble, absorb the leftover. The failure is a parity or divisibility obstruction that the absorber must already encode.
- **Random greedy processes and the differential-equation method** (Wormald): track a few statistics as trajectories of an ODE. Violated hypothesis: the tracked variables must have bounded one-step change and drift that is a Lipschitz function of the tracked quantities only; the triangle-free process needs many auxiliary statistics. The triangle-free process gives R(3,k) ≥ (1/4+o(1))k²/log k, and that constant is not sharp: (1/3) by a different construction in 2025 ([Campos–Jenssen–Michelen–Sahasrabudhe](https://arxiv.org/abs/2505.13371)) and (1/2) by a "two bites" random construction ([Hefty–Horn–King–Pfender, arXiv:2510.19718](https://arxiv.org/abs/2510.19718)). Do not assume a process is optimal.

## Structure finding inside dense or sparse graphs
- **Dependent random choice** ([Fox–Sudakov survey](https://arxiv.org/abs/0909.3271)): pick a few random vertices, keep their common neighbourhood; most small subsets of it have many common neighbours. Gives ex(n,H) = O(n^{2−1/r}) for bipartite H with one side of max degree r, and embeddings of sparse bipartite graphs in dense ones. Violated hypothesis: the embedded graph must be bipartite with bounded degree on one side.
- **Entropy method and Shearer's lemma**: H(X) ≤ Σ_F H(X_F)/k for a cover in which every coordinate lies in at least k members. Use it for counting homomorphisms (Sidorenko for some H, Kahn's independent-set bound for regular bipartite graphs), projections (Loomis–Whitney) and the union-closed constant (Gilmer). The cover multiplicity k must hold for **every** coordinate.
- **Hypergraph containers** ([Balogh–Morris–Samotij](https://arxiv.org/abs/1204.6530); Saxton–Thomason; [short proof 2024](https://arxiv.org/abs/2408.08514)): every independent set of a uniform hypergraph with well-distributed edges lies in one of few containers, each nearly independent. Combine with a **supersaturation** theorem for the target (many copies of H once e(G) exceeds ex(n,H)+εn²); this is the input most often missing. Yields counts of H-free graphs (2^{(1+o(1))ex(n,H)} for non-bipartite H; bipartite cases need balanced supersaturation) and sparse random Turán and Szemerédi theorems.

## Round a fractional cover to one choice per cell

The [common fundamental domain construction](https://github.com/openai/math/blob/0a7d702ba75d/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L2005-L2099) uses a partition of unity as a distribution on lifts. Choosing exactly one lift per cell preserves the tiling. For a finite analogue, let independent cells each choose **one** option. Its nonnegative integer vector g contributes simultaneously to tests j with required integer totals t_j (round thresholds upward).

For rational b>1 keep `P_j = b^(t_j−1−fixed_j) ∏ E[b^(−g_j)]` over remaining cells. This bounds failure probability because a failed integer total is ≤ t_j−1. If `Σ P_j < 1`, remove one cell's expectation factor and try each actual choice. The average new sum is the old sum, so a minimizing option preserves the strict bound. At the end any failed test would contribute ≥1. Dependence **between tests** is harmless. Options in one cell are mutually exclusive.

```python
from fractions import Fraction as Q
from math import ceil, prod

def round_cover(cells, target, b=Q(3)):     # uniform options in each cell
    b = Q(b)
    assert b > 1
    target = tuple(map(ceil,target))
    cells = [tuple(map(tuple, cell)) for cell in cells]
    assert all(c and all(len(g)==len(target) and all(isinstance(x,int) and x>=0
                       for x in g) for g in c) for c in cells)
    ix = range(len(target))
    means = [[sum(b**(-g[j]) for g in cell)/len(cell) for j in ix]
             for cell in cells]
    p = [b**(target[j]-1)*prod(m[j] for m in means) for j in ix]
    if sum(p) >= 1:
        return None                        # inconclusive
    result = []
    for cell,m in zip(cells, means):
        def update(g):
            return [p[j]*b**(-g[j])/m[j] for j in ix]
        g = min(cell, key=lambda a: sum(update(a)))
        p = update(g)
        result.append(g)
    return result

unit = [(1,0,0), (0,1,0), (0,0,1)]
cells = [unit]*9
out = round_cover(map(iter, cells), (2,2,2))
assert len(out)==9 and all(g in c for g,c in zip(out,cells))
assert all(sum(col)>=2 for col in zip(*out))
assert round_cover([unit]*6, (2,2,2)) is None  # unit repeated twice works
assert round_cover([[(0,)]], (Q(1,2),)) is None
```

Even expected totals at target can be infeasible. One fair choice between (2,0) and (0,2) has mean (1,1) and cannot cover (1,1). To extend a finite grid to all parameters, first count only hits with twice the required boundary margin. Prove displacement to a nearest grid point costs at most one margin. A dense grid alone can miss every boundary loss.
