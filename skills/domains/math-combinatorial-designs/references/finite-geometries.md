# Finite geometries: planes, ovals, arcs, generalized polygons, spreads

Checked 2026-12-09. Data pages were reachable on that date.

## Projective planes: status by order (re-check before citing)

| Order n | Known planes | Completeness | Source |
|---|---|---|---|
| 2, 3, 4, 5, 7, 8 | PG(2,n) only | Proved unique | classical and computer |
| 6 | None | Tarry (via 36 officers; Bose 1938 link) | |
| 9 | 4: PG(2,9), Hall, dual Hall, Hughes | Complete (Lam–Kolesova–Thiel, Discrete Math. 92 (1991) 187–195; Moorhouse cites the 1988 preprint) | [Moorhouse](http://ericmoorhouse.org/pub/planes/) |
| 10 | None | Lam–Thiel–Swiercz 1989; certified by SAT in 2021 | computation reference |
| 11, 13, 17, 19, 23, 29, 31 | PG(2,p) only known | Open | Moorhouse |
| 12 | None known | Open: the smallest order with unknown existence; results exclude planes with certain collineation groups | Moorhouse |
| 16, 25, 27, 32 | 22, 193, 13, 12 (32: Dempwolff's list) known | Not classified | Moorhouse table, revised November 2017 |
| 49 | "hundreds of thousands" | Not classified | same |

- Moorhouse's files: for each plane, one text file lists for each of the N = n²+n+1 points its n+1 lines (integers 0..N−1); a second lists automorphism-group generators as permutations of 0..2N−1 (points 0..N−1, then lines shifted by N). Automorphism data were computed with nauty. Check `Last-Modified` (2017-11-29 on 2026-12-09) before calling the list current. Generalized quadrangles, hexagons and octagons of small order are on the sibling page `ericmoorhouse.org/pub/genpoly/`, same format.
- Non-Desarguesian plane of prime order: none known; open ([Bagchi 2019 via Wikipedia](https://en.wikipedia.org/wiki/Projective_plane)).
- Bruck (1955): a proper subplane of order m in a plane of order n forces n = m² (Baer subplane) or n ≥ m² + m. Use it to prune searches for planes containing a given configuration.
- Identify a plane up to isomorphism by canonical labelling of its Levi graph; invariants such as |Aut| and orbit lengths (in Moorhouse's table) separate the order-9 planes. Sage: `designs.projective_plane(9)` has |Aut| = 84 913 920, `designs.HughesPlane(Integer(9))` has 33 696 and `is_isomorphic` returns `False` (run, Sage 10.10).

## Ovals, hyperovals, ovoids

| Result | Exact scope | What it does not say |
|---|---|---|
| Segre (1955) | In PG(2,q), q odd, every oval (q+1 points, no three collinear) is a conic | Nothing for non-Desarguesian planes or even q |
| Even q | Every oval has a nucleus; oval + nucleus is a hyperoval (q+2 points). Many non-conic families (translation, Segre, Glynn, Payne, Cherowitzo, Subiaco, Adelaide) | Hyperovals classified for q ≤ 32 (PG(2,32): six classes, Penttila–Royle 1994); Wikipedia's oval article (read 2026-12) still says "classified only for q < 64": check the literature for q = 64 |
| Ovoids in PG(3,q), q odd | Every ovoid is an elliptic quadric ([Block design article, inversive planes](https://en.wikipedia.org/wiki/Block_design)) | For q = 2^(2e+1) the Suzuki–Tits ovoid also exists; classification for even q is not complete |

Discriminating check in PG(2,4): the conic is an arc, adding the nucleus gives a 6-point arc, and nothing extends it (q+2 is the maximum for even q):

```python
from itertools import combinations
# GF(4) = {0,1,w,w^2} encoded 0..3 with w=2, w^2=3; addition is XOR
MUL = [[0,0,0,0],[0,1,2,3],[0,2,3,1],[0,3,1,2]]
def det3(a, b, c):
    t = lambda x, y, z: MUL[MUL[x][y]][z]
    return (t(a[0],b[1],c[2]) ^ t(a[1],b[2],c[0]) ^ t(a[2],b[0],c[1]) ^
            t(a[2],b[1],c[0]) ^ t(a[1],b[0],c[2]) ^ t(a[0],b[2],c[1]))
conic = [(1, t, MUL[t][t]) for t in range(4)] + [(0, 0, 1)]      # q+1 = 5 points
is_arc = lambda S: all(det3(*T) != 0 for T in combinations(S, 3))
assert is_arc(conic)
hyperoval = conic + [(0, 1, 0)]                                   # add the nucleus: q+2 = 6 points
assert is_arc(hyperoval)
pts = [(a, b, c) for a in range(4) for b in range(4) for c in range(4) if (a, b, c) != (0, 0, 0)
       and next(x for x in (a, b, c) if x) == 1]                  # normalized points of PG(2,4)
assert len(pts) == 21 and not any(is_arc(hyperoval + [p]) for p in pts if p not in hyperoval)
```

## Arcs and the MDS conjecture

- An n-arc in PG(k−1,q) (n points, any k independent) is the column set of a generator matrix of a linear [n,k,n−k+1]_q MDS code; the dual is also MDS. Questions about the longest MDS code and about the largest arc are the same question. Route code-side machinery to `math-coding-theory`.
- MDS conjecture (Segre 1955): for k ≤ q an arc in F_q^k has at most q+1 vectors, except q even and k ∈ {3, q−1}, where the bound is q+2 ([statement, Chowdhury arXiv:1511.03623](https://arxiv.org/abs/1511.03623)).
- Proved cases: Ball (J. Eur. Math. Soc. 2012) for k ≤ p, q = p^h, hence for every k when q is prime; Ball–De Beule for k ≤ 2p−2 when q is not prime ([arXiv:1201.5994](https://arxiv.org/abs/1201.5994), which also reproves k ≤ p for all q). Do not quote "the MDS conjecture is proved for prime q" as covering prime powers.
- Unrefereed claims to check before citing (both October 2026 preprints): Chen–Huang, the linear MDS conjecture in characteristic two ([arXiv:2610.28208](https://arxiv.org/abs/2610.28208)); Fan, all k ≤ B(p,q) = ⌊((p−2)q + 6p − 10)/(2p−3)⌋ and the dual range for odd p ([arXiv:2610.03740](https://arxiv.org/abs/2610.03740)).
- Caps (no three collinear) in AG(n,3) and the cap-set bounds are owned by `math-additive-combinatorics`; in PG(3,q) the maximal caps are the ovoids above (q > 2).

## Generalized polygons

- Feit–Higman (1964): a finite generalized n-gon of order (s,t) with s,t ≥ 2 has n ∈ {2,3,4,6,8}. With Haemers–Roos and Higman: GQ (n = 4) has t^(1/2) ≤ s ≤ t²; hexagon: st is a square and t^(1/3) ≤ s ≤ t³; octagon: 2st is a square and t^(1/2) ≤ s ≤ t² ([summary](https://en.wikipedia.org/wiki/Generalized_polygon)). If s or t is 1, n = 12 is also possible.
- The collinearity graph of a GQ(s,t) is strongly regular with parameters ((s+1)(st+1), s(t+1), s−1, t+1); W(2) gives srg(15,6,1,3) (checked by direct construction). An SRG feasibility test (`math-graph-theory`) thus prunes GQ existence questions.
- Small-order lists with incidence and automorphism files: Moorhouse's genpoly page; reference texts there: Payne–Thas census, Van Maldeghem's monograph.

## Spreads and translation planes

- A spread of PG(3,q) (q²+1 pairwise skew lines covering all points) gives a translation plane of order q² by the André/Bruck–Bose construction (Bruck–Bose, J. Algebra 1 (1964)); a regular spread gives PG(2,q²). Reversing a regulus in a regular spread gives the Hall plane (order 9: Hall(9) in the table above).
- Translation planes and planes derived from them account for many of the known planes of prime-power order; a plane found by search should be tested for being a translation plane (transitive translation group, via `AutGroupBlockDesign` or Sage `automorphism_group`) before being called new, and compared against Moorhouse's list by canonical form.
