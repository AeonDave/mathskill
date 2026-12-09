# Actions, extensions and cohomology

Run versions: GAP 4.15.1 with tomlib (lab, 2026-12-09). cohomolo, HAP and the Sage `p_group_cohomology` package were not installed in the lab; their calls are doc-verified only.

## Orbit counting
- Burnside's lemma counts orbits of a finite action as the average number of fixed points; Pólya substitutes into the cycle index for colourings. GAP `CycleIndex(G)` returns the polynomial; substitute values per variable for weighted counts.

```gap
gap> CycleIndex(DihedralGroup(IsPermGroup,12));
1/12*x_1^6+1/4*x_1^2*x_2^2+1/3*x_2^3+1/6*x_3^2+1/6*x_6
```

```python
from fractions import Fraction
from sympy.combinatorics.named_groups import DihedralGroup
D = DihedralGroup(6)                                   # symmetries of a hexagon, order 12
assert D.order() == 12
k = 2                                                  # colours
count = Fraction(sum(k**len(g.full_cyclic_form) for g in D.elements), D.order())
assert count == 13                                     # 2-colour bracelets of length 6
```

- Counting orbits on large structured sets (graphs, designs, codes) is better done by orbit-stabilizer on canonical forms (`math-graph-theory`, nauty) or by double cosets than by enumerating the set. For orbits of G on subsets of a G-set at scale, compute with `Orbits(G, Combinations(...), OnSets)` only for tiny cases.
- Table of marks: the marks of a finite group decompose any G-set, from its fixed-point counts on class representatives of subgroups, into transitive G-sets G/H. tomlib supplies tables for many almost simple groups. `DecomposedFixedPointVector(t, fix)` returns the multiplicities:

```gap
gap> t:=TableOfMarks("A5");; OrdersTom(t);
[ 1, 2, 3, 4, 5, 6, 10, 12, 60 ]
gap> # fixed points on the 5 moved points, per subgroup class
gap> DecomposedFixedPointVector(t, [ 5, 1, 2, 1, 0, 0, 0, 1, 0 ]);
[ 0, 0, 0, 0, 0, 0, 0, 1 ]
```
The natural action is one copy of A5/A4 (class 8, order 12). Use the table of marks for Möbius inversion on the subgroup lattice (counting generating tuples, Hall's Eulerian functions).

## Extensions and H²
- `TwoCohomologyGeneric(G, M)` works for an arbitrary finite group G. The module generators must correspond to generators of G; the result is a record with `coboundaries`, `cocycles`, `cohomology` (bases), on a presentation chosen by the routine; build the extension of a cocycle c with `FpGroupCocycle(r, c)`, as an fp group (GAP Reference §39.25).
- `Extensions(G, M)` returns the extensions as pc groups, so G must be solvable; they are listed up to equivalence, not isomorphism (GAP Reference §46.8). `ExtensionRepresentatives(G, M, P)` reduces modulo a group P of compatible pairs (`CompatiblePairs(G, M)`), still not to isomorphism types. Finish with `IdGroup` or `IsomorphismGroups`.

```gap
gap> K:=SmallGroup(4,2);;   # C2 x C2
gap> M:=GModuleByMats(List(GeneratorsOfGroup(K), g->IdentityMat(1,GF(2))), GF(2));;
gap> List(Extensions(K,M), IdGroup);
[ [ 8, 5 ], [ 8, 2 ], [ 8, 3 ], [ 8, 3 ], [ 8, 2 ], [ 8, 2 ], [ 8, 3 ], [ 8, 4 ] ]
gap> Length(TwoCohomologyGeneric(K,M).cohomology);
3
```
Eight cohomology classes (H² = F₂³) give four isomorphism types; counting classes as groups overcounts.

- cohomolo (Holt; [manual](https://docs.gap-system.org/pkg/cohomolo/htm/CHAP001.htm)) needs G as a permutation group: `chr := CHR(G, p)`, then `SchurMultiplier(chr)` gives the p-part of the multiplier, `CoveringGroup(chr)` a presentation of the covering extension, plus dimensions of H¹ and H² over F_p and split/nonsplit extensions of a module. It scales to permutation groups of large order where pc methods do not apply.

## Schur multipliers and covers
- `AbelianInvariantsMultiplier(G)` in GAP; `SchurCover`/`Epicentre` for covers. Exceptional multipliers are the standard trap: A_n has multiplier C2 for n ≥ 8 but C6 for n = 6, 7.

```gap
gap> List([6,7,8], n->AbelianInvariantsMultiplier(AlternatingGroup(n)));
[ [ 2, 3 ], [ 2, 3 ], [ 2 ] ]
```
- For simple groups take multipliers and covers from the ATLAS/AtlasRep and cite them; for p-groups compute `AbelianInvariantsMultiplier` directly (pc methods). A Schur cover is unique up to isomorphism for perfect groups, not in general: C2² has multiplier C2 and both D8 and Q8 are covers. `SmallGroup(16,14)` = C2⁴ has multiplier C2⁶ (`[ 2, 2, 2, 2, 2, 2 ]`).

## Group cohomology computations
- HAP ([tutorial ch. 7](https://docs.gap-system.org/pkg/hap/tutorial/chap7.html)): `GroupHomology(G, n)` returns the abelian invariants of H_n(G, Z), `GroupCohomology(G, n)` of H^n(G, Z); the manual's examples include `GroupHomology(MathieuGroup(23),7)` = `[ 16, 3, 5 ]` and `GroupCohomology(MathieuGroup(24),4)` = `[ 4, 3 ]`. Degrees and orders are limited by the size of the free resolution HAP builds.
- Mod-p cohomology rings: Sage optional package `p_group_cohomology` (King, Green; [documentation, version 3.3.2](https://users.fmi.uni-jena.de/cohomology/documentation)) follows Carlson's approach: compute ring approximations in increasing degree, then prove that an approximation is the ring with completeness criteria of Benson, Green, King and Symonds. Until a criterion succeeds the output is a truncation, not the ring. For non-prime-power groups see [King, arXiv:1004.0736](https://arxiv.org/abs/1004.0736).
- Benchmarks: the mod-2 cohomology rings of all 2328 groups of order 128 were computed; all groups of order < 256 satisfy the strong form of Benson's regularity conjecture ([Green–King 2011, arXiv:1001.2577](https://arxiv.org/abs/1001.2577)).

## Fusion and transfer as tools
- Decide p-nilpotence without building the group's normal structure: Burnside's transfer theorem (a Sylow p-subgroup central in its normalizer gives a normal p-complement) and Frobenius's criterion (N_G(Q)/C_G(Q) is a p-group for every p-subgroup Q). GAP: `IsPNilpotent(G, p)`; inspect `Normalizer(G, P)` and `Centralizer(G, P)` for P = `SylowSubgroup(G, p)`.
- The focal subgroup theorem computes P ∩ G' from G-conjugacy inside P, so H¹(G, F_p) and the p-part of G/G' are visible from fusion in P. Alperin's fusion theorem reduces G-fusion in P to normalizers of tame intersections, which is how a fusion system determines mod-p cohomology (Cartan–Eilenberg stable elements).
- To show two groups have isomorphic mod-p cohomology, show they have the same Sylow p-subgroup and the same fusion; this is the route for groups too large for direct resolution.
