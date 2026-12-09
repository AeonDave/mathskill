# Computing with groups: representations, algorithms, trust

Run versions: GAP 4.15.1 in the lab (2026-12-09). Packages recog, nq, anupq, kbmag, cohomolo and HAP were not installed there; their calls below are doc-verified only. Magma is doc-verified only.

## Permutation groups
- Order, membership `g in G`, `Stabilizer` and `RepresentativeAction` flow from a base and strong generating set built by Schreier–Sims.
- GAP default is deterministic: `DefaultStabChainOptions` is `rec( random := 1000, reduced := true, tryPcgs := true )`, and random value 1000 means guaranteed correct. `StabChain(G, rec(random := x))` with x < 1000 runs randomized verification correct with probability at least x/1000; a wrong chain describes a proper subset of G, so membership can return `false` for elements of G (GAP Reference ch. 43, stabilizer chain options). The manual reports similar running time for x = 1000 and x = 900; lower values only pay off when screening many subgroups.
- Magma: `RandomSchreier(G : Max := 50, Run := 20)` gives a probable BSGS; `Verify(G)` proves it. The handbook's Rudvalis example in degree 4060 returns `Order(G)` = 145926144000 before and after `Verify` (Handbook, "Base and strong generator functions", example GrpPerm_BSGS). The usual strategy for hard cases is random Schreier–Sims followed by Sims–Cannon–Brownie verification, applied to short-base groups of degree up to 10^8 ([Magma permutation groups overview](https://magma.maths.usyd.edu.au/magma/info/topic_grp_thy_perm)).
- SymPy (Python fallback, small degree):

```python
from sympy.combinatorics import PermutationGroup
from sympy.combinatorics.generators import rubik
from sympy.combinatorics.named_groups import SymmetricGroup, DihedralGroup
G = PermutationGroup(rubik(3))                     # 3x3x3 cube acting on 54 facelets
assert G.order() == 43252003274489856000           # deterministic incremental Schreier-Sims
assert SymmetricGroup(12).is_alt_sym()             # one-sided Monte Carlo: True is proved
assert not DihedralGroup(12).is_alt_sym()          # False is always returned for non-Alt/Sym input
```

- Backtrack problems (centralizer, normalizer in S_n, intersection, set stabilizer, conjugacy of subgroups) are exponential in the worst case even with a BSGS. `Normalizer(SymmetricGroup(n), G)` for large n is the usual stall. Recast a symmetry or canonical-form question as a coloured graph and use nauty/bliss (`math-graph-theory`) when the group is only a means.

## Matrix groups over finite fields
- Without recog, GAP computes `Size` of a matrix group through a nice monomorphism, i.e. a permutation action on vectors or lines; this is proved but feasible only if some orbit is small (the manual's example acts with SL(4,7) on lines).
- Composition-tree recognition is the scalable method: recog `RecognizeGroup(G)` returns `fail` or a recognition node ([recog ch. 3](https://docs.gap-system.org/pkg/recog/doc/chap3_mj.html)). Its algorithms are Monte Carlo, and the package description states that verification using presentations is still largely missing. Report a recog order as "Monte Carlo, unverified".
- Magma `CompositionTree(G)` builds the tree; pass `Verify := true` or call `CompositionTreeVerify` to verify it. Centralizers of involutions and normal closures computed from the tree are Monte Carlo ([Magma handbook, composition trees](https://magma.maths.usyd.edu.au/magma/handbook/text/745)).
- To certify an order without verification code, find a permutation representation of moderate degree (action on an orbit of vectors or subspaces) and rerun deterministic Schreier–Sims there; or match the group against a known overgroup and its order.

## Polycyclic presentations
- Finite solvable groups: pc groups (`IsomorphismPcGroup`, `Pcgs`); collection is fast and most algorithms (conjugacy classes, automorphisms of p-groups via autpgrp, cohomology via `TwoCocycles`) are deterministic. `Extension(G,M,c)` checks consistency; `ExtensionNC` does not (GAP Reference §46.8).
- Infinite polycyclic groups: the polycyclic package's pcp groups. `Image(IsomorphismPcpGroup(SmallGroup(24,12)))` prints `Pcp-group with orders [ 2, 3, 2, 2 ]`; an infinite factor shows as 0.

## Finitely presented groups
- Coset enumeration (Todd–Coxeter) can terminate only if the subgroup has finite index (and does, given enough memory and a fair strategy); for an infinite group `Size` runs until memory or a limit stops it. Non-termination is no evidence. A returned order is a proof and the coset table is the certificate.
- Prove infiniteness by a quotient or subgroup: a 0 in `AbelianInvariants(G)`; a low-index subgroup with infinite abelianization (`AbelianInvariants(H)` for `H` from `LowIndexSubgroupsFpGroup`); an infinite nilpotent quotient (nq); or geometry (hyperbolic triangle groups, small cancellation). Perfect presentations defeat the first test. GAP packages two of these: `IsInfiniteAbelianizationGroup(U)` (stops once a 0 invariant is found) and `NewmanInfinityCriterion(G, p)` for p dividing |G/G'|, which returns `true` (a proof) or `fail` (no information); simplify the presentation first, since the criterion counts generators and relators (GAP Reference §47.16; its example proves the Fibonacci group F(2,9) infinite through a kernel of index 152).

```gap
gap> F:=FreeGroup("a","b");; a:=F.1;; b:=F.2;;
gap> G:=F/[a^2,b^3,(a*b)^5];; Size(G); Length(LowIndexSubgroupsFpGroup(G,6));
60
3
gap> T:=F/[a^2,b^3,(a*b)^7];; AbelianInvariants(T); Length(LowIndexSubgroupsFpGroup(T,7));
[  ]
3
```

`Size(T)` on the infinite (2,3,7) triangle group never returns: GAP prints `#I  Coset table calculation failed -- trying with bigger table limit` repeatedly (killed after 20 s in the lab).

- `LowIndexSubgroupsFpGroup(G, n)` returns conjugacy-class representatives of all subgroups of index ≤ n: exhaustive, so an empty answer beyond the trivial subgroup proves "no proper subgroup of index ≤ n". The (2,3,7) result counts G itself and two classes of index 7 (from the quotient PSL(2,7)).
- Knuth–Bendix: GAP's library completes rewriting systems of fp monoids, `KnuthBendixRewritingSystem(M)` then `MakeConfluent`; the S3 example gives 5 rules. A finite confluent system solves the word problem; completion may not terminate, and the ordering decides whether it does. kbmag (`KBMAGRewritingSystem`, `AutomaticStructure`; [kbmag manual](https://docs.gap-system.org/pkg/kbmag/doc/chap0.html)) computes automatic structures, which give a quadratic-time word problem.
- Quotient algorithms:

| Quotient | GAP library | Package | Limits |
|---|---|---|---|
| p-quotient of class c | `EpimorphismPGroup(G, p, c)` | ANUPQ: `EpimorphismPqStandardPresentation`, `PqDescendants` ([manual](https://docs.gap-system.org/pkg/anupq/doc/chap0.html)) | Finite by construction |
| Nilpotent quotient | `EpimorphismNilpotentQuotient(G, c)` | nq: `NilpotentQuotient`, `NqEpimorphismNilpotentQuotient`, `LowerCentralFactors` ([manual](https://docs.gap-system.org/pkg/nq/doc/chap0.html)) | Library version errors with "infinite quotients currently impossible"; use nq |
| Solvable quotient | `EpimorphismSolvableQuotient(G, n)` | — | `param` as in `SolvableQuotient` (size bound or primes) |

```gap
gap> F:=FreeGroup("a","b");; a:=F.1;; b:=F.2;;
gap> H:=F/[a^4,b^4,(a*b)^4];; Size(Image(EpimorphismPGroup(H,2,4)));
1024
gap> Size(Image(EpimorphismSolvableQuotient(F/[a^2,b^3,(a*b)^6], 432)));
216
```

`EpimorphismNilpotentQuotient(F/[], 3)` stops with `Error, infinite quotients currently impossible`: the library handles finite quotients only.

- Going the other way, `IsomorphismFpGroup(G)` gives a presentation of a finite group; check a hand-made presentation by enumerating its order and comparing with |G| before using it.
