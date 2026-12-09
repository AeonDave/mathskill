# Finite groups: databases, identification, isomorphism, counting

## The classification as a tool
- Use CFSG as a black box that turns "every composition factor" statements into a finite list of checks: cyclic of prime order, A_n (n ≥ 5), groups of Lie type, 26 sporadic groups. Say "by CFSG" at each step that uses it. Typical CFSG-dependent inputs: the Schreier conjecture (Out(S) solvable for simple S), the list of 2-transitive groups, 2-generation of finite simple groups, the O'Nan–Scott analysis behind the primitive-groups library. A result that avoids CFSG is worth stating as such.
- Cite the second-generation proof as Gorenstein–Lyons–Solomon, *The Classification of the Finite Simple Groups*, AMS Surveys 40; Number 10 appeared in 2023 and the series is still in progress ([AMS book page](https://www.ams.org/bookpages/surv-40)). Re-check the volume count before quoting it.
- Feit–Thompson enters silently. Schur–Zassenhaus: if N ⊴ G with gcd(|N|, |G:N|) = 1, a complement exists; all complements are conjugate when N or G/N is solvable, and one of them always is because one of the two coprime orders is odd. Write "by Feit–Thompson" for the conjugacy part.
- Hall π-subgroups exist for every π iff G is solvable (P. Hall). For nonsolvable G they can fail to exist or fail to be conjugate. GAP 4.15.1, `HallSubgroup(AlternatingGroup(5),[2,5])` returns `fail`, and `HallSubgroup(PSL(2,7),[2,3])` returns a list of two class representatives (two classes of S4 in PSL(2,7)), not a group: test the return type.

## Databases and their exact limits
GAP 4.15.1 with smallgrp 1.5.4, transgrp 3.6.5, primgrp 4.0.1 (lab, 2026-12-09):

| Library | Coverage | Calls | Pitfalls |
|---|---|---|---|
| SmallGroups ([manual ch. 1](https://gap-packages.github.io/smallgrp/)) | Order ≤ 2000 except 1024 (423 164 062 groups); cubefree ≤ 50 000; p^7 for p = 3, 5, 7, 11; p^n for n ≤ 6; q^n·p for q^n dividing 2^8, 3^6, 5^5 or 7^4; squarefree orders; orders with at most 3 prime factors | `SmallGroupsAvailable(n)`, `NrSmallGroups(n)`, `SmallGroup(n,i)`, `AllSmallGroups(n, IsAbelian, false)`, `IdGroup(G)` | `IdGroup` unavailable for 512, 1536 and p^5, p^6, p^7 above 2000 (`IdGroupsAvailable`). 1024 excluded. Library ids are the LMFDB and literature convention "n.i" |
| TransitiveGroups (transgrp README) | Degree ≤ 47 shipped except degree 32 (~300 MB download); degree 48 (~30 GB, Zenodo 5935751) | `NrTransitiveGroups(d)`, `TransitiveGroup(d,k)`, `TransitiveIdentification(G)` | Up to conjugacy in S_d, not isomorphism. Degree 48 has 195 826 352 classes ([Holt–Royle–Tracey 2021](https://arxiv.org/abs/2102.07183)). Labels "dTk" index Galois groups |
| PrimitiveGroups (primgrp README) | Degree < 8192; 4096–8191 separate download (doi 10.5281/zenodo.10411366) | `NrPrimitiveGroups(d)`, `PrimitiveGroup(d,k)`, `PrimitiveIdentification(G)` | `PrimitiveGroupsAvailable(4096)` is `false` without the download |
| Perfect groups (GAP Reference ch. 50, "Finite perfect groups") | Order < 2·10^6: Holt–Plesken up to 10^6, Hulpke the rest | `SizesPerfectGroups()`, `NumberPerfectGroups(n)`, `PerfectGroup(n,k)` | Stored as presentations; permutation representations come from coset enumeration and can be slow |
| AtlasRep | ATLAS of Group Representations: standard generators, permutation and matrix representations of almost simple groups | `DisplayAtlasInfo("M11")`, `AtlasGroup("M11")` | The table of contents ships with the package (`DisplayAtlasInfo` ran offline); representation files are fetched from servers unless installed locally. Use standard generators to compare words across papers |
| LMFDB abstract groups ([labels](https://www.lmfdb.org/Groups/Abstract/Labels), [completeness](https://www.lmfdb.org/Groups/Abstract/Completeness)) | Orders ≤ 2000 except orders > 500 divisible by 128; transitive groups of degree ≤ 47 (with exceptions in degree 32); groups of Lie type, perfect groups, sporadics up to stated bounds | Web search and API | Label `N.i` is the SmallGroups id; outside SmallGroups `i` is a letter code assigned in order of addition, so it carries no structure |

Real output (GAP 4.15.1):
```gap
gap> List([1024,1536,2000,2048,3^7,5^8], SmallGroupsAvailable);
[ false, true, true, false, true, false ]
gap> List([256,512,1536,3^6,3^7], IdGroupsAvailable);
[ true, false, false, true, false ]
gap> [NrSmallGroups(512), NrSmallGroups(1536), NrTransitiveGroups(30), NrTransitiveGroups(40)];
[ 10494213, 408641062, 5712, 315842 ]
gap> List([30,32,40,47,48], TransitiveGroupsAvailable);
[ true, false, true, true, false ]
gap> Maximum(SizesPerfectGroups());
1980000
```

## Identification pitfalls
- `IdGroup` uses invariants and is proved within its range. Outside it, the error is the answer: `IdGroup(Image(IsomorphismPermGroup(SmallGroup(512,7))))` raises "the group identification for groups of size 512 is not available", while `IdGroup(SmallGroup(512,7))` succeeds from a stored attribute.
- `StructureDescription` names are not invariants (GAP Reference §39). Among the 51 groups of order 32, "(C4 x C4) : C2" names 5 non-isomorphic groups, "(C8 x C2) : C2" 4, "C8 : C4" 3 (GAP run, `Collected(List(AllSmallGroups(32), StructureDescription))`).
- Element-order statistics, order and abelianization do not determine a group; C4×C4 and C4⋊C4 agree on the first:

```python
from itertools import product
from collections import Counter
def mul_abel(x, y): return ((x[0]+y[0]) % 4, (x[1]+y[1]) % 4)
def mul_semi(x, y): return ((x[0] + (-1)**x[1]*y[0]) % 4, (x[1]+y[1]) % 4)   # b inverts a
E = list(product(range(4), repeat=2))
def order(g, mul):
    k, h = 1, g
    while h != (0, 0):
        h, k = mul(h, g), k+1
    return k
stats = [Counter(order(g, m) for g in E) for m in (mul_abel, mul_semi)]
assert stats[0] == stats[1] == Counter({1: 1, 2: 3, 4: 12})
assert any(mul_semi(x, y) != mul_semi(y, x) for x in E for y in E)   # nonabelian
```

## Isomorphism testing
- Certificate for "isomorphic": the map. Check that generator images satisfy the defining relators of G and generate H, and |G| = |H|. Certificate for "not isomorphic": one invariant that differs (abelian invariants of characteristic subgroups, class numbers, power maps, `IdGroup`). `IsomorphismGroups(G,H)` returning `fail` is the algorithm's proof but is not independently checkable; when you need a checkable statement, extract a distinguishing invariant.
- For orders inside the `IdGroup` range compare ids instead of running pairwise isomorphism. For p-groups the ANUPQ package offers `IsPqIsomorphicPGroup` via standard presentations (doc-verified; not in the lab).
- Cost: from Cayley tables, generator enumeration gives n^{O(log n)} ([Grochow–Qiao](http://www.cs.utoronto.ca/~jgrochow/grochow,qiao-gpiso.pdf), introduction). p-groups of class 2 and exponent p are the believed-hardest case: [Sun, STOC 2023, Thm 1.1](https://dl.acm.org/doi/pdf/10.1145/3564246.3585250) gives n^{O((log n)^{5/6})}. Groups with no abelian normal subgroup are polynomial-time from tables (Babai et al., ICALP 2012, cited by Grochow–Qiao). For groups given by generators, expect practical cost to be dominated by automorphism groups of large p-subgroups.

## Counting groups
- Pyber (Annals 1993): the number of groups of order n is at most n^{(2/27+o(1))μ(n)²}, μ(n) the largest exponent in n, with the sharp leading term set by p-groups ([survey, §1](https://arxiv.org/abs/1911.01924)). In the library, orders 512 and 1536 alone hold 419 135 275 of the 423 164 062 groups of order ≤ 2000 except 1024; any search "over all small groups" is a search over 2-groups.
- Order 1024: 49 487 367 289 groups, correcting the earlier 49 487 365 422 of Eick–O'Brien ([Burrell, homepage and GRPS1024 package](https://davidburrell.github.io)). Order 2048: unknown; only the class-2 count 1 774 274 116 992 170 is known ([MathOverflow 349355](https://mathoverflow.net/questions/349355/has-gnu2048-been-found), as of the answer). Re-check before quoting either.
- Higman's PORC conjecture (number of groups of order p^n is polynomial on residue classes in p, for fixed n): known for n ≤ 7, with p^7 by O'Brien–Vaughan-Lee, LMS J. Comput. Math. 15 (2012) (not arXiv 0710.0394, which is Evseev's PORC proof for groups with central Frattini subgroup). [du Sautoy–Vaughan-Lee 2012](https://arxiv.org/abs/1106.5530): the number of immediate descendants of order p^10 of a specific group of order p^9 (encoding y² = x³ − x) is not PORC, so the descendant-by-descendant route cannot prove PORC; the conjecture itself was open at that source. Re-check its status.

## Counterexample search
- Search order by order with property filters: `AllSmallGroups(n, IsNilpotentGroup, false, g -> ..., true)` (pairs of function and required value). Search smallest witnesses in increasing order and stop at 512 unless 2-groups are necessary.
- For a degree-bounded action question, search `AllTransitiveGroups(NrMovedPoints, d)` or `AllPrimitiveGroups(...)` instead of SmallGroups: classes up to conjugacy in S_d are the right objects for permutation statements.
- Before claiming a "smallest group with property P", state the library range covered and whether IdGroup-unavailable orders were checked by another invariant.
