# Existence and constructions

Checked 2026-12-09 against the sources linked at each line; Sage calls run in SageMath 10.10 (2026-09-28).

## What settles existence

| Tool | Exact content | Proves | Does not |
|---|---|---|---|
| Divisibility | A t-(v,k,λ) design needs λ·C(v−i,t−i)/C(k−i,t−i) ∈ Z for i = 0..t (block counts of i-subsets) | Nonexistence when one fails | Existence: (36,6,1) and (46,6,1) pass and do not exist |
| Fisher | A 2-(v,k,λ) design with v > k has b ≥ v; equality is a symmetric design | Nonexistence of (21,6,1): b = 14 < 21 | Anything for b ≥ v |
| Bruck–Ryser–Chowla | Symmetric (v,k,λ), k−λ = n. v even: n is a square. v odd: x² = n y² + (−1)^((v−1)/2) λ z² has a nonzero integer solution ([statement](https://en.wikipedia.org/wiki/Bruck%E2%80%93Ryser%E2%80%93Chowla_theorem); Bruck–Ryser 1949 for planes, Chowla–Ryser 1950) | Nonexistence; for planes: n ≡ 1,2 mod 4 must be a sum of two squares | Existence. The conditions are exactly those for a rational incidence matrix (Hasse–Minkowski), so they cannot see integrality: order 10 passes and fails |
| Wilson (1972–75) | For fixed k, λ, a 2-(v,k,λ) design exists for all large v satisfying λ(v−1) ≡ 0 mod (k−1) and λv(v−1) ≡ 0 mod k(k−1) (the graph case r = 2 of [GKLO](https://arxiv.org/abs/1611.06827)) | Asymptotic existence | Any small case; v₀ is not effective in practice |
| Keevash 2014 | Existence conjecture: natural divisibility suffices for t-(n,k,λ) for n ≥ n₀(t,k,λ); more generally clique decompositions of pseudorandom (or extendable with a robust fractional decomposition) complexes ([arXiv:1401.3665](https://arxiv.org/abs/1401.3665)) | Steiner systems with every t exist | An explicit design: randomised algebraic construction, n₀ astronomically large |
| Glock–Kühn–Lo–Osthus 2016 | F-designs for every r-uniform F: divisibility suffices for large complete hypergraphs, by iterative absorption, purely probabilistic and combinatorial ([arXiv:1611.06827](https://arxiv.org/abs/1611.06827)) | New proof of Keevash, plus F-decompositions | Same: no construction at a given n |

Consequence: for a concrete small parameter set, existence is settled only by a construction or by a nonexistence proof specific to it (BRC, a code argument, or an exhaustive search). Quote the asymptotic theorems only for "all sufficiently large v".

Plane-order filter, with the discriminating case that BRC leaves alive:

```python
from math import isqrt
def two_squares(n):
    return any(isqrt(n - a * a) ** 2 == n - a * a for a in range(isqrt(n) + 1))
def brc_excludes_plane(n):            # Bruck-Ryser: n = 1,2 mod 4 must be a sum of two squares
    return n % 4 in (1, 2) and not two_squares(n)
excluded = [n for n in range(2, 60) if brc_excludes_plane(n)]
assert excluded[:6] == [6, 14, 21, 22, 30, 33]
assert not brc_excludes_plane(10) and not brc_excludes_plane(12)   # 10 needed Lam's search; 12 is open
```

## Direct constructions

| Shape | Construction | Hypotheses | Tool |
|---|---|---|---|
| Symmetric design from PG(n,q) | Singer difference set in Z_v, v = (q^(n+1)−1)/(q−1) | q a prime power | `designs.difference_family`, `designs.DesarguesianProjectivePlaneDesign` |
| (q, (q−1)/2, (q−3)/4) difference set | Paley: nonzero squares of GF(q) | q ≡ 3 mod 4 prime power | Gives Paley I Hadamard of order q+1 |
| 2-(v,k,1) by development | (v,k,1) difference family in a group G of order v: base blocks whose differences cover G∖{0} once | Search or cyclotomy over GF(q) | Sage `designs.difference_family(31,6,1)` returned `(GF(31), [[0, 1, 3, 12, 18, 8]])`, `is_difference_family(G,D,31,6,1)` (in `sage.combinat.designs.difference_family`, not the `designs` catalog) → `True` |
| STS(v) | Bose (v ≡ 3 mod 6) on Z_{2n+1} × Z_3; Skolem (v ≡ 1 mod 6) | v ≡ 1,3 mod 6 (Kirkman) | `designs.steiner_triple_system(v)` |
| Larger k from smaller | PBD closure: if v ∈ B(K) and each k ∈ K has a (k,k',1) design, then (v,k',1) exists; Sage's BIBD code uses "TD(k,v) and a (v,k,1)-BIBD give a (kv,k,1)-BIBD" ([Sage bibd docs](https://doc.sagemath.org/html/en/reference/combinat/sage/combinat/designs/bibd.html)) | Needs the TD (= k−2 MOLS) | `designs.balanced_incomplete_block_design(v,k)` |
| t ≥ 3 with symmetry | Kramer–Mesner: prescribe G ≤ S_v, solve the orbit matrix system | Choice of G is the whole art | See computation reference |

Bose construction, checked independently by pair counts (scales to any v ≡ 3 mod 6; the pair check is O(v²)):

```python
from itertools import combinations
def bose_sts(v):                      # v = 6n + 3: Bose construction on Z_{2n+1} x Z_3
    m = v // 3
    half = (m + 1) // 2               # inverse of 2 mod m
    pt = lambda x, i: 3 * x + i
    B = [frozenset(pt(x, i) for i in range(3)) for x in range(m)]
    for x, y in combinations(range(m), 2):
        z = (x + y) * half % m
        for i in range(3):
            B.append(frozenset({pt(x, i), pt(y, i), pt(z, (i + 1) % 3)}))
    return B
def is_2_design(v, blocks, k, lam):   # every pair in exactly lam blocks
    cnt = {}
    for b in blocks:
        assert len(b) == k
        for p in combinations(sorted(b), 2):
            cnt[p] = cnt.get(p, 0) + 1
    return len(cnt) == v * (v - 1) // 2 and set(cnt.values()) == {lam}
for v in (9, 15, 21, 27):
    B = bose_sts(v)
    assert len(B) == v * (v - 1) // 6 and is_2_design(v, B, 3, 1)
```

## Hadamard matrices

- Constructions in use: Sylvester (Kronecker), Paley I (q ≡ 3 mod 4, order q+1), Paley II (q ≡ 1 mod 4, order 2(q+1)), Williamson and Goethals–Seidel arrays from supplementary difference sets, T-sequences, orthogonal designs. Twenty-nine orders ≤ 10 000 are reached only by computer-found matrices ([Egan–Kotsireas–London–Ó Catháin, arXiv:2610.27175v2, §4](https://arxiv.org/abs/2610.27175)).
- Status, re-check before use: 428 constructed by Kharaghani–Tayfeh-Rezaie (2005), after which 668 was the smallest open order. On 12 August 2026 Alpöge, Voinov and Reynolds-Haertle announced matrices for the twelve open orders below 2000 (668, 716, 892, 1132, 1244, 1388, 1436, 1676, 1772, 1916, 1948, 1964), given without method; the survey above verified them (each a Goethals–Seidel array over an abelian group), constructed sixteen more, and states that the smallest open order is now 2396 = 4·599, with 95 open orders ≤ 10 000 in its Table 5 (the arXiv abstract says 85; read the table). All its matrices are at `https://www.math74.com/Hadamard/`, verified by exact H Hᵀ.
- Sage implements known constructions up to order 1208 (Cati–Pasechnik, cited there); Sage 10.10 `hadamard_matrix(668, existence=True)` returns `Unknown`, `hadamard_matrix(428)` builds and the module function `is_hadamard_matrix(H)` returns `True` (there is no matrix method; `hadamard_matrix(2396, existence=True)` is `Unknown`). Import from `sage.combinat.matrices.hadamard_matrix`; it is not in the `designs` catalog.

## Data

- Handbook of Combinatorial Designs, 2nd ed. (Colbourn–Dinitz, CRC 2007): existence tables for BIBDs with small k, MOLS (N(n) table), Hadamard, difference sets. Many entries have moved since 2007.
- La Jolla Combinatorics Repository ([dmgordon.org/ljcr](https://dmgordon.org/ljcr/)): retired. The covering-design database froze after 2026-03-01 and its servers shut down in August 2026; every database (covering designs with v ≤ 100, k ≤ 25, t ≤ 8; abelian difference sets; relative and signed difference sets; circulant weighing matrices) is JSON on GitHub (`github.com/dmgordo/LJCR`, `dmgordo/difference-sets`, ...) and Zenodo, CC BY 4.0. The old `ljcr.dmgordon.org` host no longer resolves. Newer covering improvements: coveringrepository.com (Acerbi). The difference-set table lists every abelian parameter set with v < 100 000 passing counting, Schützenberger and BRC tests, and omits Paley sets for v > 1000.
- Sage `balanced_incomplete_block_design(..., use_LJCR=True)` was written against the old server. With (25,4) it still returned a design in 10.10 because a built-in construction applies; a case that really needs the server was not tested, so load the GitHub JSON instead.

## Open and recently settled cases (as of 2026-12-09; re-check)

| Case | Status | Source |
|---|---|---|
| Projective plane of order 12 | Open; BRC allows it; many partial nonexistence results under assumed collineations | [Moorhouse](http://ericmoorhouse.org/pub/planes/): completeness known only for n ≤ 10 |
| Plane of non-prime-power order | None known; 10 excluded by computer (Lam–Thiel–Swiercz 1989) | computation reference |
| Non-Desarguesian plane of prime order | Open | finite-geometries reference |
| Hadamard conjecture | Smallest open order 2396 since the August–October 2026 work; 668 is settled | arXiv:2610.27175v2 |
| Three MOLS of order 10 | Open; N(10) ∈ [2,6] | latin reference |
| Biplanes (symmetric, λ = 2) | 18 known, largest k = 13 (two of order 11, Aschbacher 1971); orders 5, 6, 8, 10 excluded by BRC; whether infinitely many exist is open | [Hall 1986 via Wikipedia](https://en.wikipedia.org/wiki/Block_design#Biplanes) |
| Symmetric designs with fixed λ ≥ 2 | Projective planes are the only known infinite family with constant λ (Hughes–Piper p. 109) | same page |
| Extendable symmetric design, Cameron case 3, (495,39,3) | None known | Handbook p. 114, Remarks 6.35 (via Wikipedia) |
| Steiner systems t = 5 | Finitely many known (Witt designs S(5,6,12), S(5,8,24) and a short list in the Handbook) | Handbook II |
| Steiner systems t ≥ 6 | Exist for large v (Keevash 2014); no explicit nontrivial example was known before Keevash and none is cited as found since | Wikipedia "Steiner system", note dated 2019 |
| S(2,6,91) | New systems via Kramer–Mesner and exact-cover solvers (2025) | [arXiv:2504.04293](https://arxiv.org/abs/2504.04293) |
