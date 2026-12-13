# Intersecting words, Ryser covers and monochromatic components

Represent an edge of an r-partite r-uniform hypergraph by a word e of length r. Symbols are **local to their column**. A vertex is a cell (i,eᵢ). Rows intersect iff they agree somewhere. For a nonempty pairwise intersecting family F, ν = 1 and a whole row covers, so violating τ ≤ (r−1)ν means τ = r. In that case at least r distinct symbols occur in each column, since each column covers.

## Choose a search space

The [2026 balanced target](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/BalancedRyser.lean#L19-L42) uses **exactly** r active symbols per column and r = q+1 for all sufficiently large primes q. It provides no numerical threshold. The [odd extension target](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/RyserOddExtensions.lean#L48-L69) uses r = pⁿ+1 for sufficiently large primes p ≡ 2 mod 3 and sufficiently large odd n **depending on p**, without the part-size constraint. This is a covering problem. For a Latin transversal use `math-combinatorial-designs`.

The [affine starting point](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Balanced-Counterexamples-to-Rysers-Conjecture-at-Prime-Orders-September-27-2026/build/paper.tex#L93-L100) explains two design traps. Encode each point of the affine plane of order q by its line in each direction. Every pair agrees exactly once, but a parallel class already covers in q. When [splitting a block with four retained points into opposite pairs](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Balanced-Counterexamples-to-Rysers-Conjecture-at-Prime-Orders-September-27-2026/build/paper.tex#L184-L213), list the four lost agreements along the cycle. Each needs a replacement by merging blocks elsewhere. Recheck covers mixing columns after the repair.

**Reject a regular template.** In a balanced array of N rows over r symbols per column write dᵥ for cell counts and A(e,f) for the number of agreements. Double counting ordered pairs gives

    Σᵥ (dᵥ−N/r)² = (r−1)N + 2 Σ_{e<f}(A(e,f)−1).

Uniform frequencies are impossible for r > 1. This also excludes searching only vertex-transitive balanced examples.

## Force witnesses before solving

1. For each selected e and coordinate i, the r−1 other cells of e must miss some selected row. Such a partner agrees with e **only** at i. Two rows differing in just one coordinate cannot coexist, since the partner at that coordinate would miss the second row.
2. More generally, delete from e all cells indexed by a nonempty proper subset J. At least 2|J|−1 rows must avoid what remains. Otherwise pair those missed rows, take a common cell per pair and a cell of a possible singleton. This completes a forbidden cover. In particular for r ≥ 3 two degree-two cells cannot occur on one row.
3. Fix a row 0ʳ and one partner per coordinate. In column j of this r-row partner table only row j has zero. Enumerate set partitions of its other entries instead of actual names. The remaining coordinate symmetry permutes partner rows and columns **together**. The bit mask of equal pairs within each column completely determines its partition because the zero position is fixed.
4. Branch on a smallest unmet requirement. Each bit marks an available row. When all local requirements hold, try a mixed cover of size ≤ r−1. If found, every extension of interest must add a row outside it. A negative result from the cover search proves τ = r for the selected rows. In `cut` a zero mask means the cover even hits the full universe. Only `None` means there is no cover.

```python
from functools import cache
from itertools import combinations, permutations, product

def partitions(n, prefix=()):
    if len(prefix)==n:
        yield prefix
        return
    for a in range(1,2+max(prefix,default=0)):
        yield from partitions(n,prefix+(a,))

def seeds(r):
    # Column j has zero in witness row j. Its other entries form a partition.
    pairs = list(combinations(range(r),2))
    def code(t):
        return sum(1<<k for k,(i,j) in enumerate(pairs) if t[i]==t[j])
    @cache
    def rename(c,p):
        return sum(1<<k for k,(i,j) in enumerate(pairs)
                   if c & (1<<pairs.index(tuple(sorted((p[i],p[j]))))))
    columns = []
    for j in range(r):
        part = [t[:j]+(0,)+t[j:] for t in partitions(r-1)]
        columns.append([(a,code(a)) for a in part])
    seen = set()
    for block in product(*columns):
        hit = 0
        for a,c in block:
            hit |= c
        if hit != (1<<len(pairs))-1:
            continue
        a,C = zip(*block)
        if C in seen:
            continue
        for p in permutations(range(r)):
            seen.add(tuple(rename(C[p[i]],p) for i in range(r)))
        yield ((0,)*r,*zip(*a))

def bits(U):
    while U:
        t = U & -U
        yield t.bit_length()-1
        U -= t

def cut(parts,H,b):
    # Return all rows missed by some b-cover of H, or None if none exists.
    if not H: return (1<<len(parts))-1
    if b==0: return None
    for t in parts[next(bits(H))]:
        M = cut(parts,H & ~t,b-1)
        if M is not None: return M & ~t
    return None

def search(r):
    assert r>=3
    rows = list(product(range(r),repeat=r))
    index = {x:i for i,x in enumerate(rows)}
    allrows = (1<<len(rows))-1
    cells = {(j,a):sum(1<<i for i,x in enumerate(rows) if x[j]==a)
             for j in range(r) for a in range(r)}
    parts = [[cells[v] for v in enumerate(x)] for x in rows]
    partners, allowed = [],[]
    for P in parts:
        once = twice = 0
        for t in P:
            twice |= once&t
            once |= t
        partners.append([t & ~twice for t in P])
        # Delete words at Hamming distance one as well as disjoint words.
        bad = 0
        for i in range(r):
            mask = allrows ^ P[i]
            for j in range(r):
                if i!=j: mask &= P[j]
            bad |= mask
        allowed.append(once & ~bad)

    def go(H,U,need):
        if not need:
            M = cut(parts,H,r-1)
            if M is None: return H
            need = [M]
        R = U
        for t in need:
            q = U & t
            if not q: return 0
            if q.bit_count() < R.bit_count(): R = q
        for i in bits(R):
            b = 1<<i
            req = [t for t in need if not t&b]+[t for t in partners[i] if not t&H]
            A = go(H|b,U & allowed[i],req)
            if A: return A
            U ^= b
        return 0

    count = 0
    for seed in seeds(r):
        count += 1
        H = sum(1<<index[x] for x in seed)
        U = allrows
        need = list(cells.values())
        for i in bits(H):
            U &= allowed[i]
            need.extend(partners[i])
        if H & ~U: continue
        A = go(H,U,[t for t in need if not t&H])
        if A: return count,[rows[i] for i in bits(A)]
    return count,None

assert search(3)==(1,None)
assert search(4)==(7,None)
assert search(5)==(503,None)

# The four even binary words form an intersecting triple system of cover number 2.
F = ["000","011","101","110"]
parts = [[sum(1<<j for j,y in enumerate(F) if x[i]==y[i]) for i in range(3)] for x in F]
assert cut(parts,15,1) is None and cut(parts,15,2)==0
assert cut(parts,1,1)==12  # outside the cell (0,"0")
```

This tests the **balanced** universe at each displayed r. Pool size rʳ and the initial B_{r−1}^r choices of partitions (B denotes a Bell number) make this a small-rank tool. For fixed larger constructions use `cut` directly on their rows. A truncated search cannot exclude a rank. The general intersecting cases through rank five were [already known](https://arxiv.org/pdf/1705.10024#page=1).

**Orbit check.** For r = 5, count valid partition tuples fixed under one simultaneous permutation per cycle type. For types 1⁵, 2·1³, 2²·1, 3·1², 3·2, 4·1, 5 respectively, the fixed counts are 49,296, 636, 224, 27, 9, 16, 6. Weight by class sizes 1, 10, 15, 20, 20, 30, 24 and divide by 120 to recover 503. Counting all tuples before requiring pairwise intersection would average over the wrong set.

**Independent SAT check.** For each canonical seed use one variable per compatible word, require the seed, ban disjoint pairs, require each cell to occur and impose `selected(e) → OR(selected(f) for f agreeing only at i)` for every i. Even these necessary conditions alone give UNSAT on the 503 rank-five seeds. Check proof files against each CNF (`math-research`). A proof checker does not verify the orbit reduction. If SAT, use the same mixed-cover cuts, retaining the original words for a direct witness check.

## Preserve an arbitrary cover number under transfer

The [tree-cover reduction](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Balanced-Counterexamples-to-Rysers-Conjecture-at-Prime-Orders-September-27-2026/build/paper.tex#L152-L181) colours each pair of rows by any agreeing coordinate. Every monochromatic connected subgraph stays in one cell. This gives a **lower** bound τ on the number of monochromatic trees covering the vertices, with equality at τ = r by the r stars at a fixed vertex. Trees may overlap. For τ < r an arbitrary tie rule can increase the answer. On 0000, 0110, 1010, 1100 the last column covers alone but first agreement gives three perfect matchings and tree-cover number two.

To force equality for every F, replace each word by 2r copies labelled modulo 2r. Within a group colour the pair a,b by i ∈ {0,…,r−1} when a+b is 2i−1 or 2i modulo 2r. The order i, i−1, i+1, i−2, i+2, …, i−r is a spanning path of colour i. Between two groups, for **each** shared column i colour the edge between their copies labelled i by i. Give every remaining edge any shared colour. Each active cell now induces a connected colour class and no component can cross cells of that column. The minimum number of monochromatic trees covering the enlarged graph is exactly τ. For a group of m > 1 copies required to be internally connected in every colour, the factor 2r is best possible since m(m−1)/2 ≥ r(m−1).
