# Crossing certificates

## Reject a crossing pattern from the rotations alone

First match the model. The [complete](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/CompleteCrossing.lean#L39-L84) and [complete bipartite](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/BipartiteCrossing.lean#L17-L60) targets in the 2026 release count **points**. They require simple continuous edges, no vertex on an edge interior, finitely many proper crossings and no triple crossing. Two crossings of one pair cost two even with opposite signs. The independent odd crossing number needs a [different argument](https://arxiv.org/abs/2611.21516).

For the rotation test on a complete graph take polygonal edges, straight near vertices and crossings, with no adjacent edge crossings. A [minimum can be normalized](https://github.com/openai/math/blob/0a7d702ba75d/preprints/The-crossing-number-of-complete-bipartite-graphs-September-23-2026/build/sections/normalization.tex#L1-L18) this way. Normalization can change prescribed rotations, so impose the condition explicitly in a search with fixed data.

On a four-set relabel the vertices in increasing order as 0,1,2,3. Write a,b,c,d for the four signs of the cyclic orders of the other three vertices seen counterclockwise, + for a cyclic shift of increasing, − for its reverse. Orient each edge towards the larger label. Let I(e,f) sum signed interior crossings, positive for a positively oriented pair of tangents. Then

    4 I(01,23) = −a+b+c−d
    4 I(02,13) =  a+b+c+d
    4 I(03,12) = −a−b+c+d.

To recover the signs use the [cycle pairing lemma](https://github.com/openai/math/blob/0a7d702ba75d/preprints/The-crossing-number-of-complete-graphs-September-23-2026/build/main.tex#L187-L245). For the three pairs in lexicographic order among cycles 0120, 0130, 0230, add half the signed spoke order at common vertices to the interior pairing to get zero. Writing x,y,z for the three I's gives 2(z−y, x+z, x−y) = (−a−b, −a+c, −a−d). In particular an odd number of reversals forces half-integers. Otherwise only alternating signs have zero cost. Each other pattern forces at least one crossing, on the unique pair with nonzero I.

Before searching for a realization apply a global test. Suppose r > 0 distinct edges on v endpoints are forced to cross. Planarize the drawing with C crossing points and retain just the first segment from **each end** of each forced edge to its first crossing. These 2r segments give a simple planar bipartite graph on at most v+C vertices (adjacent edges cannot cross). Hence 2r ≤ 2(v+C)−4. Also C and the sum of absolute signed counts have the same parity since opposite signs cancel in pairs.

```python
from itertools import combinations

def forced(rot):
    pos = {v: {u:i for i,u in enumerate(row)} for v,row in rot.items()}
    for v,row in rot.items():
        assert len(row) == len(rot)-1 and set(row) == set(rot)-{v}
    crossings, hit = 0, set()
    for Q in combinations(sorted(rot),4):
        def orientation(v):
            a,b,c = (pos[v][w] for w in Q if w != v)
            return 1 if a<b<c or b<c<a or c<a<b else -1
        a,b,c,d = map(orientation,Q)
        if a*b*c*d == -1:
            return None
        x,y,z,t = Q
        for num,e,f in [(-a+b+c-d, (x,y), (z,t)),
                        (a+b+c+d, (x,z), (y,t)),
                        (-a-b+c+d, (x,t), (y,z))]:
            if num:
                crossings += 1
                hit.update((e,f))
    if not hit:
        return 0
    gap = max(0, len(hit) - len(set().union(*hit)) + 2 - crossings)
    return crossings + gap + (gap % 2)

# CCW rows at (0,0), (7,0), (0,7), (2,1), (1,2)
one = {0:[1,3,4,2], 1:[2,4,3,0], 2:[0,4,3,1], 3:[2,4,0,1], 4:[2,0,3,1]}
assert forced(one) == 1
convex = {v:[u for u in range(5) if u != v] for v in range(5)}
assert forced(convex) == 5
convex[0].reverse()
assert forced(convex) is None
bad = {i:list(map(int,t)) for i,t in enumerate(("1234","0243","0314","0421","0132"))}
assert forced(bad) == 7   # first bound, strengthened below
```

Each independent pair belongs to one four-set. With at most one crossing per pair the local sum must already be exact. For `bad` it demands the five pairs 01×34, 02×14, 03×12, 04×23, 13×24. All ten edges occur, forcing C ≥ 10−5+2 = 7. Reject this rotation in the single-crossing-per-pair model. The bound gives no realization with repeated crossings. On arbitrary abstract rotations [Salazar, Theorem 4 (2026)](https://arxiv.org/html/2611.03515#S1) bounds the count of crossing four-sets **plus three times** the count of impossible four-sets from below by Hill's formula. Do not silently drop the latter term in a relaxation.

For deletion bounds on normalized drawings every crossing survives exactly n−4 vertex deletions, yielding cr(Kₙ) ≥ ⌈n cr(Kₙ₋₁)/(n−4)⌉ for n > 4. This transfers [Hill at odd n−1 to even n](https://github.com/openai/math/blob/0a7d702ba75d/preprints/The-crossing-number-of-complete-graphs-September-23-2026/build/main.tex#L696-L705). Starting at cr(K₅) = 1 gives 3 at six and then only 7 at seven, short of 9. On K_{m,n}, deleting from the m-side replaces n/(n−4) by m/(m−2) for m > 2.

### Certify the exact cost of a prescribed rotation

For `bad` the minimum is **15**. Compare the exceptional semi-simple drawing in [Aichholzer et al., Fig. 1 left and §3](https://dmat.ua.es/en/egc17/documentos/book-of-abstracts.pdf#page=26). From the upper right, label the black vertices clockwise 0,2,1,3,4. The following independent lower test avoids guessing all orders of repeated crossings.

1. Reserve one crossing of the required sign for each of the five forced pairs. The rest split into opposite-sign pairs on the same pair of edges. If C < 15, they involve at most four distinct edge pairs. Pad their support to four arbitrarily.
2. For **every** way of deleting one edge from each of these four pairs, the residual drawing must exist. It has only the surviving reserved crossings. Each edge occurs in exactly one base pair here, so no order needs guessing. One failed deletion refutes the support. With multiple mandatory marks per edge try all their orders before declaring failure.
3. At a positive crossing of oriented edges e,f the CCW order of outgoing half-edges is e,f,−e,−f. Restrict the original rotations to surviving edges. Discard isolated vertices. The remainder is connected here since separating two sets each of size ≥ 2 in K₅ costs six deletions. Count faces as orbits of reversal followed by one turn in the rotation. The [sphere test](https://jeffe.cs.illinois.edu/teaching/comptop/2023/notes/19-surface-maps.pdf#page=1) is exact for this connected map. Alternation at a mark lets us replace its disk by a proper crossing. Parallel segments retain distinct half-edges.

Encode ij by 10i+j for i < j. The ordered pairs in `base` include the signs computed above (swap the two entries for a negative sign). Number the crossings from 5 in list order. A word along an edge lists these labels towards its larger endpoint.

```python
from functools import cache
from itertools import combinations, product

R = ["1234","0243","0314","0421","0132"]
base = [(12,3),(2,14),(34,1),(23,4),(24,13)]  # positive ordered pairs
edges = sorted(e for p in base for e in p)
options = [(a,b) for a,b in combinations(edges,2)
           if len(set(divmod(a,10)+divmod(b,10))) == 4]

def sphere(X, drop, words):
    E = set(edges) - set(drop)
    rows = [[10*i+j if i<j else -10*j-i for j in map(int,row)]
            for i,row in enumerate(R)]
    rows = [[e for e in row if abs(e) in E] for row in rows]
    rows += [[a,b,-a,-b] if {a,b} <= E else [] for a,b in X]
    turn = {(v,a):(v,b) for v,row in enumerate(rows)
            for a,b in zip(row,row[1:]+row[:1])}
    rev = {}
    for e in E:
        marks = [i for i,row in enumerate(rows[5:],5) if e in row]
        path = words.get(e,marks)
        assert sorted(path) == marks
        a,b = divmod(e,10)
        for u,v in zip([a,*path],[*path,b]):
            rev[u,e], rev[v,-e] = (v,-e), (u,e)
    assert rev.keys() == turn.keys()
    faces = 0
    while rev:
        x = next(iter(rev))
        faces += 1
        while x in rev:
            x = turn[rev.pop(x)]
    return sum(map(bool,rows)) - len(turn)//2 + faces == 2

@cache
def residual(drop):
    return sphere(base,drop,{})

assert len(options)==15
for P in combinations(options,4):
    assert any(not residual(frozenset(S)) for S in product(*P))

P = [(1,23),(1,24),(3,14),(3,24),(14,23)]
X = base + [p for a,b in P for p in ((a,b),(b,a))]
words = {1:[11,13,7,10,12], 3:[14,16,5,15,17], 14:[15,18,6,14,19],
         23:[18,11,8,19,10], 24:[16,12,9,17,13]}
assert sphere(X,(),words)
assert not sphere(X,(),{**words,1:list(reversed(words[1]))})
```

Every one of the 1,365 padded supports fails. At 15, `words` gives ten triangular, ten quadrilateral and two pentagonal faces, so 20−40+22 = 2. Merely reversing one word keeps every signed total and destroys this certificate. For a disconnected residual, test each component separately.
