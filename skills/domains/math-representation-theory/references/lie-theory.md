# Lie theory: root data, highest weights, branching, Kazhdan–Lusztig, characteristic p

Run versions: SageMath 10.10 (lab, 2026-12-09). LiE, Magma, Coxeter3 (optional Sage package, reported `FeatureNotPresentError` in the lab), GAP SLA and the atlas software were not run; their lines are doc-verified.

## Conventions first
- **Node labels.** Sage uses Bourbaki numbering; print it before reading any weight: `CartanType("E8").dynkin_diagram()` shows the chain 1-3-4-5-6-7-8 with node 2 on node 4; `CartanType("B3")` prints `O---O=>=O` and `"C3"` prints `O---O=<=O`. Texts and programs differ in numbering for E-types and in the arrow direction for B/C; identify a node by the dimension of its fundamental module, never by its index. In Sage's E8, ω₁ gives 3875 and ω₈ gives the adjoint 248.
- **Weight coordinates.** `WeylCharacterRing("A2")` has default `style="lattice"`: arguments are ambient coordinates, so `A2(1,0,0)` is the 3-dimensional module and `A2(1,0)` is not the same input. `style="coroots"` takes coordinates in fundamental weights. Results print in the ring's style.
- **Group vs algebra.** A Cartan type fixes the Lie algebra; the weight lattice in Sage's default is that of the simply connected group (for A_n, GL(n+1)-style ambient weights). Characters of SO(2n+1) versus Spin(2n+1) differ by which weights are allowed; spin modules like `B3(0,0,1)` (degree 8) exist only for Spin.

## Dimension, tensor products, branching

```sage
sage: A2 = WeylCharacterRing("A2", style="coroots")
sage: A2(1,0)*A2(0,1), A2(1,1).degree()
(A2(0,0) + A2(1,1), 8)
sage: B3 = WeylCharacterRing("B3", style="coroots"); G2 = WeylCharacterRing("G2", style="coroots")
sage: B3(0,0,1).branch(G2, rule="miscellaneous")
G2(0,0) + G2(1,0)
sage: A3 = WeylCharacterRing("A3", style="coroots"); C2 = WeylCharacterRing("C2", style="coroots")
sage: A3(0,1,0).branch(C2, rule="symmetric")
C2(0,0) + C2(0,1)
sage: B3(1,0,0)*B3(0,0,1)
B3(0,0,1) + B3(1,0,1)
```

- Rules: `"levi"`, `"automorphic"`, `"symmetric"`, `"extended"` (subgroups from the extended Dynkin diagram), `"orthogonal_sum"`, `"tensor"`, `"triality"` for D4, `"miscellaneous"`, `"plethysm"`, and `"custom"` from a lambda on ambient weights; compose with `*` ([Sage branching rules](https://doc.sagemath.org/html/en/thematic_tutorials/lie/branching_rules.html)). `"extended"` is wrong for SO(r)×SO(s) ⊂ SO(r+s) with r, s both odd; use `"orthogonal_sum"`.
- `E7.maximal_subgroups()` lists maximal subgroups with ready branching rules; Sage's documentation calls the database for rank ≤ 8 "believed to be complete up to outer automorphisms". The same subgroup type can embed non-conjugately (two C2's in C4, one through C2×C2, one through A3, branch the same module differently): name the embedding, not just the type.
- Weyl dimension formula by hand, as a check on a labeling: dim V(λ) = ∏_{α>0} ⟨λ+ρ, α^∨⟩/⟨ρ, α^∨⟩.

```python
from fractions import Fraction
from math import prod
# E8, Bourbaki labels: chain 1-3-4-5-6-7-8, node 2 attached to node 4
edges = {(1,3),(3,4),(4,5),(5,6),(6,7),(7,8),(2,4)}
A = [[2 if i == j else (-1 if (i+1, j+1) in edges or (j+1, i+1) in edges else 0) for j in range(8)] for i in range(8)]
simple = [tuple(int(i == j) for j in range(8)) for i in range(8)]
pos, frontier = set(simple), list(simple)
while frontier:                                     # close under simple reflections
    b = frontier.pop()
    for i in range(8):
        c = sum(b[j] * A[j][i] for j in range(8))   # <b, alpha_i^vee>
        r = tuple(b[k] - (c if k == i else 0) for k in range(8))
        if all(x >= 0 for x in r) and any(r) and r not in pos:
            pos.add(r); frontier.append(r)
assert len(pos) == 120
def dim(lam):                                       # simply laced, so coroots = roots
    return prod(Fraction(sum(a[i] * (lam[i] + 1) for i in range(8)), sum(a)) for a in pos)
dims = [dim([int(i == k) for i in range(8)]) for k in range(8)]
assert dims == [3875, 147250, 6696000, 6899079264, 146325270, 2450240, 30380, 248]   # Sage's .degree() agrees
```

- LiE ([homepage](http://wwwmathlabo.univ-poitiers.fr/~maavl/LiE/)): version 2.2.2, "more or less unchanged since about the year 2000"; fast for tensor products, plethysms and branching of reductive groups, but check its node numbering against the dimension test above before mixing its output with Sage's. Magma's Lie theory (root data, highest-weight modules) is an alternative; not checked here.

## Kazhdan–Lusztig polynomials, crystals

```sage
sage: from sage.combinat.kazhdan_lusztig import KazhdanLusztigPolynomial
sage: W = WeylGroup("A3", prefix="s"); s = W.simple_reflections()
sage: KL = KazhdanLusztigPolynomial(W, PolynomialRing(QQ,'q').gen())
sage: KL.P(W.one(), s[2]*s[1]*s[3]*s[2])
q + 1
sage: crystals.Tableaux(['A',2], shape=[2,1]).cardinality()
8
```
- P_{e,w} ≠ 1 signals that the Schubert variety X_w is singular (rationally smooth iff all P_{x,w} = 1): s2s1s3s2 in A3 is a singular case. Sage's pure-Python `KazhdanLusztigPolynomial` recursion is meant for small groups; for larger ones use Coxeter3 (`CoxeterGroup(..., implementation='coxeter3')`, optional) or du Cloux's Coxeter, and for real groups the atlas KLV polynomials.
- Crystals: `crystals.Tableaux(type, shape=...)` for type A–D shapes, `crystals.LSPaths(type, weight)`, `crystals.HighestWeight`, `crystals.KirillovReshetikhin(affine_type, r, s)` in Sage (all three answered in the lab). Tensor products of crystals decompose combinatorially; use them for multiplicities where character arithmetic is too large.

## Real forms, nilpotent orbits
- Real forms and their representations: the atlas software (structure, K-orbits on G/B, Langlands parameters, KLV polynomials, unitarity; [liegroups.org](http://www.liegroups.org/software/)). See [infinite-dimensional-and-geometric.md](infinite-dimensional-and-geometric.md).
- Nilpotent orbits of a complex simple Lie algebra: classical types by partitions (type A all partitions of n; B, C, D with parity conditions on parts, and very even partitions in D splitting into two orbits); exceptional types from tables by weighted Dynkin diagram. GAP package SLA (de Graaf) computes `NilpotentOrbits`, `WeightedDynkinDiagram`, `SL2Triple` ([SLA manual, ch. 4](https://docs.gap-system.org/pkg/sla/doc/chap0_mj.html)); not available in the lab.

## Characteristic p: the calibration case
- Steinberg's tensor product theorem reduces simple G-modules to p-restricted highest weights. Lusztig's conjecture (1980) predicts their characters from affine KL polynomials once p > h (his original restriction was equivalent to p ≥ 2h − 3; Kato reduced it to p > h: Williamson §1, footnote 1).
- It holds for p larger than an unspecified bound (Andersen–Jantzen–Soergel) and above an explicit but huge bound ([Fiebig, arXiv:0811.1674](https://arxiv.org/abs/0811.1674)). It fails for many p: [Williamson, arXiv:1309.5055](https://arxiv.org/abs/1309.5055) produces counterexamples for SL_n from torsion in intersection forms that grows exponentially in n, so no linear f(n) makes the conjecture hold for all p ≥ f(n) (§1); these also refute the James conjecture for symmetric groups. Do not assume "p > h" or "p > 2h" makes Lusztig's formula true.
- What replaces it: tilting characters are given by p-Kazhdan–Lusztig polynomials for p > h, and simple characters follow for p > 2h − 3 ([Achar–Makisumi–Riche–Williamson, arXiv:1706.00183](https://arxiv.org/abs/1706.00183)). p-KL polynomials are computable (Soergel bimodule intersection forms) but expensive; values are known only in small rank.
- Data: weight multiplicities of small-degree simple modules of Chevalley groups in defining characteristic, all types up to a degree bound, are tabulated by [Lübeck (LMS JCM 2001; updated 2016, data 2018)](http://www.math.rwth-aachen.de/~Frank.Luebeck/chev/WMSmall/index.html). Use these instead of recomputing for groups such as E6 in characteristic 2.
