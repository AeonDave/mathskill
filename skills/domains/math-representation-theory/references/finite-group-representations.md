# Finite group representations: tables, modules, blocks

Run versions: GAP 4.15.1 with ctbllib 1.3.11 and the MeatAxe (lab, 2026-12-09). wedderga, Magma and the Modular Atlas web data were not run; their lines are doc-verified.

## Character tables as data
- Two different objects. `CharacterTable("M11")` reads a **library table**: classes, power maps, irreducibles, fusions into and from other tables, typed from the ATLAS and later sources. `CharacterTable(G)` for a group G stores class data only; `Irr` then runs Dixon–Schneider (linear characters from G/G', the rest from eigenspaces of class matrices; [GAP Reference §71.16](https://docs.gap-system.org/doc/ref/chap71.html)). `IrrConlon` (supersolvable residuum in the kernel) and `IrrBaumClausen` exist for solvable groups (§71.14).
- Class order is the table's, not the group's. To use a library table on a concrete group, match classes with `CharacterTableWithStoredGroup(G, tbl)`; `CompatibleConjugacyClasses(CharacterTable("J2"))` shows that the identification can be ambiguous (§71.6). A value copied from a table into a group computation without this step can sit on the wrong class.
- Library coverage: `AllCharacterTableNames()` returned 2678 identifiers in the lab. The Monster's ordinary table is stored; its 2-modular table is not:

```gap
gap> t:=CharacterTable("M11");; Size(t); NrConjugacyClasses(t);
7920
10
gap> List(Irr(t), x->x[1]);
[ 1, 10, 10, 10, 11, 16, 16, 44, 45, 55 ]
gap> Indicator(t,2);
[ 1, 1, 0, 0, 1, 0, 0, 1, 1, 1 ]
gap> HasIrr(t); HasIrr(CharacterTable(MathieuGroup(11)));
true
false
gap> mm:=CharacterTable("M");; Length(Irr(mm)); mm mod 2;
194
fail
```
- Fusions and maxes are stored: `Maxes(t)` gives `[ "A6.2_3", "L2(11)", "3^2:Q8.2", "A5.2", "2.S4" ]`; `GetFusionMap(CharacterTable("L2(11)"), t)` gives `[ 1, 2, 3, 5, 5, 6, 9, 10 ]`. Induction and restriction along a stored fusion need no group: `InducedClassFunctions(Irr(s), t)` and `RestrictedClassFunctions(Irr(t), s)`. The trivial character of L2(11) induces to `1a + 11a` on M11, the 12-point action.
- Provenance: `InfoText(t)` names the source. The printed ATLAS and the ATLAS of Brauer Characters have published error lists (linked from the [Modular Atlas homepage](https://www.math.rwth-aachen.de/~MOC/)). For a proof-grade claim on a small group, recompute `Irr(CharacterTable(G))` and compare with `TransformingPermutationsCharacterTables(t1, t2)`; for large groups cite the table and its source.

## Indicators and Schur indices
- Frobenius–Schur `Indicator(t, 2)`: 1 realizable over R, 0 not real-valued, −1 real-valued but not realizable over R (real Schur index 2). In M11 the four zero indicators mark a non-real pair of degree 10 and another of degree 16.
- The indicator decides only the real Schur index. The rational Schur index m_Q(χ) needs local indices at all primes: Brauer–Speiser gives m_Q(χ) ≤ 2 for real-valued χ, and indicator +1 does not imply m_Q = 1. wedderga provides `SchurIndex` ([manual](https://docs.gap-system.org/pkg/wedderga/doc/chap0_mj.html); not run). For simple groups take indices from the literature and cite them.

## Induction, restriction, Mackey as decision tools
- Irreducibility of Ind_H^G ψ: by Mackey, iff ψ^s and ψ have no common constituent on H ∩ sHs⁻¹ for every double coset HsH ≠ H. Compute with `ScalarProduct(t, ind, ind) = 1` when the tables and fusion are available; for groups in hand, `InducedClassFunction` and `DoubleCosets(G,H,H)`.
- Clifford theory for N ⊴ G: restriction to N is a multiple of an orbit sum; extendibility of an invariant character is controlled by a class in H²(G/N, C^×). That obstruction is why McKay-type reductions go through projective representations.
- Monomiality: `IsMonomial(G)`, `TestMonomial(chi)` ([GAP Reference §75.4](https://docs.gap-system.org/doc/ref/chap75.html)). Supersolvable groups are monomial; solvable groups need not be: `IsMonomial(SL(2,3))` is `false`, `IsMonomial(SymmetricGroup(4))` is `true` (lab).

## Counting solutions of equations in G
- Frobenius: the number of (x,y) with [x,y] = g is |G| Σ_χ χ(g)/χ(1); the number of (x₁,…,x_k) in classes C₁,…,C_k with x₁⋯x_k = g is (|C₁|⋯|C_k|/|G|) Σ_χ χ(x₁)⋯χ(x_k) χ(g⁻¹)/χ(1)^{k−2}. This is how rigidity of generating triples (inverse Galois problem, Belyi maps) is checked from the table alone. GAP: `ClassMultiplicationCoefficient(t, i, j, k)` (M11: classes 2a·2a hit 2a in 12 ways; 2a·3a hit 8a in 4 ways).

```python
from fractions import Fraction
from itertools import product
from sympy.combinatorics.named_groups import SymmetricGroup
G = SymmetricGroup(4); els = list(G.elements)
def ctype(p): return tuple(sorted((k for k, v in p.cycle_structure.items() for _ in range(v)), reverse=True))
classes = [(1,1,1,1), (2,1,1), (2,2), (3,1), (4,)]
chars = [[1,1,1,1,1], [1,-1,1,1,-1], [2,0,2,-1,0], [3,1,-1,0,-1], [3,-1,-1,0,1]]
def frob(g):
    j = classes.index(ctype(g))
    return len(els) * sum(Fraction(c[j], c[0]) for c in chars)
count = {}
for x, y in product(els, repeat=2):
    c = x * y * x**-1 * y**-1
    count[c] = count.get(c, 0) + 1
for g in els:
    assert count.get(g, 0) == frob(g)          # 120 at 1, 56 at (2,2), 36 at 3-cycles, 0 off A4
assert frob(G.identity) == 24 * 5             # |G| * number of classes
```

## Brauer characters, decomposition matrices, blocks
- `t mod p` (equivalently `BrauerTable(t,p)`) may return `fail` even if the data exist. [GAP §71.3-2](https://docs.gap-system.org/doc/ref/chap71.html) distinguishes library lookup, computation and transfer from related tables. [The A₅ check](weights-and-blocks.md) contrasts a group table and a named library table in the same process. Verify the class and row correspondence before moving decomposition numbers across them.

```gap
gap> b:=CharacterTable("M11") mod 2;; List(Irr(b), x->x[1]);
[ 1, 10, 16, 16, 44 ]
gap> List(BlocksInfo(b), x->x.defect);
[ 4, 0, 0 ]
gap> DecompositionMatrix(b);
[ [ 1, 0, 0, 0, 0 ], [ 0, 1, 0, 0, 0 ], [ 0, 1, 0, 0, 0 ], [ 0, 1, 0, 0, 0 ], [ 1, 1, 0, 0, 0 ],
  [ 0, 0, 1, 0, 0 ], [ 0, 0, 0, 1, 0 ], [ 0, 0, 0, 0, 1 ], [ 1, 0, 0, 0, 1 ], [ 1, 1, 0, 0, 1 ] ]
```
- Where tables stop: the ATLAS of Brauer Characters (1995) and the Modular Atlas project extend coverage, but large sporadic groups in small characteristic still have missing tables or undetermined decomposition numbers. Before claiming a decomposition number unknown, check the [Modular Atlas homepage](https://www.math.rwth-aachen.de/~MOC/) and the latest ctbllib. For symmetric groups and groups of Lie type in non-defining characteristic, decomposition numbers are known only in ranges; the James conjecture is false in general ([Williamson, arXiv:1309.5055](https://arxiv.org/abs/1309.5055)).
- Defect zero: χ(1)_p = |G|_p makes χ a block by itself, irreducible and projective mod p. M11 at p = 2 (|G|₂ = 16): the two 16s are the defect-0 blocks; the principal block holds the other eight ordinary characters. A row with a single 1 (the 44 above) does not mean defect zero.

## Local-global conjectures, status as of 2026-12

| Conjecture | Status | Source |
|---|---|---|
| McKay (number of p'-degree irreducibles equals that of N_G(P)) | Proved for all primes, using CFSG, completing the Isaacs–Malle–Navarro 2007 reduction | [Cabanes–Späth, arXiv:2410.20392](https://arxiv.org/abs/2410.20392) (2024) |
| Brauer height zero | Proved; the last open implication (odd primes) settled | [Malle–Navarro–Schaeffer Fry–Tiep, arXiv:2209.04736](https://arxiv.org/abs/2209.04736) (2022) |
| Alperin–McKay | Compares height-zero counts in corresponding blocks. Neither the global McKay count nor a count of weights gives that refinement | [Chen, reduction of the Alperin–McKay–Navarro refinement](https://arxiv.org/abs/2609.33507) |
| Alperin weight | The numerical blockwise claim counts simple modules, including contributions from Q=1. Use [the two independent counts](weights-and-blocks.md) even when `t mod p` fails | [2026 manuscript, main theorem](https://github.com/openai/math/blob/0a7d702ba75d/preprints/The-Blockwise-Alperin-Weight-Conjecture-September-23-2026/build/sections/intro.tex#L24-L54) |
| Broué abelian defect group | Open in general; proved for symmetric groups, many sporadic and Lie-type cases | [Chuang–Rouquier, arXiv:math/0407205](https://arxiv.org/abs/math/0407205); [Craven–Rouquier, arXiv:1010.1378](https://arxiv.org/abs/1010.1378); [Koshitani–Müller–Noeske, arXiv:1011.4429](https://arxiv.org/abs/1011.4429) (Co₃) |

## MeatAxe for modules over finite fields
- `GModuleByMats(gens, F)` or `PermutationGModule(G, F)`; then `MTX.CompositionFactors`, `MTX.IsIrreducible`, `MTX.IsAbsolutelyIrreducible`, `MTX.BasesSubmodules`, `MTX.Homomorphisms(M, N)`, `MTX.IsomorphismModules`.

```gap
gap> M:=PermutationGModule(MathieuGroup(11), GF(2));;
gap> List(MTX.CompositionFactors(M), x->x.dimension); MTX.IsIrreducible(M);
[ 10, 1 ]
false
```
- The answers are exact over the given field. Irreducible over F_q need not be absolutely irreducible; splitting fields matter when comparing with Brauer character degrees. For dimensions in the thousands use the C MeatAxe (Ringe; GAP's `MeatAxe` package, not installed in the lab) or Magma, with condensation. GAP's library `MTX` is the Holt–Rees Smash MeatAxe ([GAP Reference §69.12](https://docs.gap-system.org/doc/ref/chap69.html)), and the order of `MTX.CompositionFactors` output varies between runs.
