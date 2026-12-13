# Geometric graph certificates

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

### Spend the next two crossings

At C = 7 the two extra crossings in `bad` must be an opposite-sign pair on the **same** pair of independent edges. Mark these crossings 5 and 6. The five forced ones are numbered 0 to 4. Enumerate the order of the three marks on each affected edge. Planarization is necessary even after forgetting orientations, rotations and parallel copies. Keeping labels of original vertices as strings separates them from integer crossing labels.

```python
from itertools import combinations, permutations, product
import networkx as nx

pairs = [("01","34"),("02","14"),("03","12"),("04","23"),("13","24")]
hit = {e:i for i,pair in enumerate(pairs) for e in pair}
tested = 0
for e,f in combinations(hit,2):
    if set(e) & set(f):
        continue
    for p,q in product(permutations((hit[e],5,6)), permutations((hit[f],5,6))):
        H = nx.Graph()
        order = {e:p, f:q}
        for g,i in hit.items():
            nx.add_path(H, [g[0], *order.get(g,(i,)), g[1]])
        assert not nx.check_planarity(H)[0]
        tested += 1
assert tested == 540
```

Here every order fails, so C ≥ 9 even with repeated crossings, conditional on realization without adjacent crossings. For larger budgets distribute extra pairs over edge pairs and interleave their marks. A planar result still needs alternating strands at every crossing and the prescribed original rotations in the same embedding.

## From a finite obstruction to a density of conflicts

The [lower target](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/EuclideanFiveColor.lean#L7-L11) rules out an arbitrary proper five-colouring of the plane. The [upper target](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/PlaneColoring.lean#L9-L15) gives seven. Neither supplies a finite six-chromatic graph. The [manuscript transfer](https://github.com/openai/math/blob/0a7d702ba75d/preprints/The-Euclidean-plane-is-not-five-colorable-September-23-2026/build/sections/introduction.tex#L79-L113) uses a measurable colouring avoiding conflicts for almost every **(base point, unit direction)** in product measure. A prescribed pair can be recoloured on a null set. Yet the avoidance holds for **every** direction at almost every base point for that direction. In fact the [density-one representatives](https://github.com/openai/math/blob/0a7d702ba75d/preprints/The-Euclidean-plane-is-not-five-colorable-September-23-2026/build/sections/transfer.tex#L266-L304) are disjoint, conull in union and proper there. If x,y of the same colour had full density and |x−y| = 1, perturb x uniformly by less than h and the direction independently by less than h on the unit circle. Each endpoint misses the colour with probability o(1) by density in balls of radii h and 2h. This gives a positive-measure family of conflicts.

For a measurable k-colouring put p(x) equal to the normalized angular fraction of u with c(x) = c(x+u). Let a finite unit-distance graph fit inside a disk of radius R. Weight its edges by nonnegative numbers summing to one. If every k-labelling leaves monochromatic weight at least β, then for any L > 0

    average of p over B_{L+R} ≥ β · (L/(L+R))².

Rotate the whole configuration uniformly and translate its centre over B_L. Every placement costs at least β. For each oriented edge and fixed rotation, enlarge the translated tail domain to B_{L+R} before averaging its direction. This removes the dependence between tail location and direction and costs just the disk area ratio. Use Borel representatives, since null changes affect a null family of placements.

Thus the [Moser spindle check](open-problems-and-records.md) gives liminf conflict density ≥ 1/11 for three labels. Every edge occurs as the unique conflict in some labelling, so β can never exceed the smallest edge weight. Uniform weights are optimal here. For another graph maximize β subject to one inequality per labelling, adding the minimum-weight conflicting labelling whenever it violates the proposed bound. Check the final weights exactly. For k fixed, p = 0 almost everywhere would therefore preclude any finite obstruction (use uniform weights). This yields a proper colouring of every finite subset and hence an unrestricted colouring by compactness. The reverse bridge from an arbitrary colouring to a measurable condition is the substantive extra step in the manuscript.

**Test a circle-density shortcut.** The [π/3 strict bound discussed in the introduction](https://github.com/openai/math/blob/0a7d702ba75d/preprints/The-Euclidean-plane-is-not-five-colorable-September-23-2026/build/sections/introduction.tex#L69-L78) fails even more strongly. On the unit circle take alternating half-open arcs in the partition into six equal arcs. The union has angular measure π and no chord of length one. Rotation by π/3 sends it to its complement. More generally, for a forbidden angular step 2πa/b in lowest terms, b ≥ 2, the maximum measurable fraction is ⌊b/2⌋/b. Each orbit is a b-cycle (a pair for b = 2). Choose a maximum independent set of orbit positions above the transversal [0,2π/b), giving measurable half-open arcs.
