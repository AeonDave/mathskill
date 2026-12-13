---
name: math-group-theory
description: "Identify, enumerate, compare and compute with specific groups or classes of groups in GAP or Magma: finite-group databases and isomorphism, permutation, matrix and finitely presented groups, group algebra certificates, decidability and open problems for infinite groups, orbit counting, extensions and cohomology, with the trust level of each answer."
license: MIT
metadata:
  author: AeonDave
---

# Group Theory

## Triage by problem shape

| Shape | Machinery and call (GAP unless stated) | What the answer certifies, or the barrier | Load |
|---|---|---|---|
| Which group of order n is this; all groups of order n | SmallGroups: `IdGroup(G)`, `AllSmallGroups(n, prop, val)` | Proved within the library. Order 1024 is absent; `IdGroup` fails for 512, 1536 and p^5–p^7 above 2000 | finite |
| Transitive or primitive group of degree n | `TransitiveIdentification(G)`, `PrimitiveGroup(n,k)` | Up to conjugacy in S_n. Degree 32 and 48 transitive, primitive 4096–8191 need separate downloads | finite |
| Are G and H isomorphic | `IsomorphismGroups(G,H)`; invariants that differ | A returned map is checkable; `StructureDescription` equality proves nothing | finite |
| Existence of Sylow/Hall subgroups, complements | Sylow, Hall, Schur–Zassenhaus; `HallSubgroup` | Hall subgroups for all π only for solvable G | finite |
| Order or membership, permutation group | Schreier–Sims: `Size`, `StabChain` | Proved by default in GAP; Magma needs `Verify` after `RandomSchreier` | computing |
| Matrix group over a finite field | Composition tree: `RecognizeGroup` (recog), Magma `CompositionTree` | Monte Carlo unless verified | computing |
| Finitely presented: finite? order? quotients? | `Size` (coset enumeration), `LowIndexSubgroupsFpGroup`, `EpimorphismPGroup`, `EpimorphismNilpotentQuotient` | A number is a proof; non-termination is no information | computing |
| One-sided inverse or zero divisor in K[G] | Component sums for equations, protect one coefficient for nonvanishing | All finite quotients can erase the witness | group algebra |
| Word, conjugacy or isomorphism problem for a class | Decidability table by class | Undecidable for finitely presented groups in general | infinite |
| Burnside, growth, amenability, Tits alternative, "random group" | Status table; Kourovka notebook | Many statuses moved in 2025–2026: re-check | infinite |
| Count orbits, colourings, G-sets | Burnside/Pólya, `CycleIndex`, `TableOfMarks` | Exact counts | actions |
| Extensions of G by M, H², Schur multiplier | `TwoCohomologyGeneric`, `Extensions`, `AbelianInvariantsMultiplier`; cohomolo, HAP | Equivalence classes of extensions, not isomorphism types | actions |
| Mod-p cohomology ring | Sage `p_group_cohomology` (King–Green) | A ring only after a completeness criterion fires | actions |

Siblings, optional: `math-representation-theory` (character tables, ctbllib, Lie theory), `math-fields-and-galois-theory` (Galois groups of polynomials, which use the transitive-group labels), `math-homological-algebra`, `math-low-dimensional-topology` (3-manifold and knot groups), `math-graph-theory` (graph automorphisms with nauty/bliss), `math-combinatorics`, `math-computer-algebra-systems` (running GAP, Magma, Sage).

## Trust flags

- GAP `Size`/`StabChain` for permutation groups: proved; `DefaultStabChainOptions.random = 1000` means guaranteed correct. `StabChain(G, rec(random:=x))` with x < 1000 is correct with probability at least x/1000; a wrong chain gives a too-small group. Magma `RandomSchreier` gives a probable BSGS; `Verify(G)` proves it. SymPy `order()` is deterministic; `is_alt_sym()` is one-sided Monte Carlo (True is proved, False may be wrong).
- recog `RecognizeGroup` and Magma `CompositionTree` are Monte Carlo. Magma upgrades with `CompositionTree(G : Verify := true)` or `CompositionTreeVerify`; recog describes presentation-based verification as largely missing.
- Finitely presented groups: `Size` that returns is proved; trivial abelianization does not imply finiteness (the (2,3,7) triangle group is perfect and infinite). GAP's library `EpimorphismNilpotentQuotient` handles only finite quotients ("infinite quotients currently impossible"); use the nq package for infinite ones. `LowIndexSubgroupsFpGroup(G,n)` is exhaustive up to index n.
- `IdGroup` on a group built by `SmallGroup` returns a stored ID even where identification is unavailable; the same group in another representation raises an error.
- `StructureDescription` is not an isomorphism invariant (GAP manual §39). `Extensions(G,M)` lists extensions up to equivalence, not isomorphism, and needs a solvable G (pc groups).
- A truncated cohomology computation is not the ring. Problems marked ♯ in the Kourovka notebook have AI-proposed solutions not yet confirmed. Records (counts of groups, Burnside exponents) carry a date: re-check.

## Load on demand

- Load [finite-groups.md](references/finite-groups.md) when identifying, enumerating or comparing finite groups, choosing a database, citing CFSG, or checking Sylow/Hall/complement hypotheses.
- Load [computing-with-groups.md](references/computing-with-groups.md) when computing with permutation, matrix, polycyclic or finitely presented groups and judging whether the output is proved.
- Load [infinite-groups-and-decidability.md](references/infinite-groups-and-decidability.md) when a decision problem, Burnside, growth, amenability, residual finiteness, profinite rigidity or a random-group statement is at stake, or an open problem must be cited.
- Load [group-algebra-witnesses.md](references/group-algebra-witnesses.md) to verify sparse products or refute a finite-model or support-radius claim.
- Load [actions-cohomology-extensions.md](references/actions-cohomology-extensions.md) when counting orbits, building extensions, computing H², Schur multipliers, cohomology rings, or using fusion and transfer.
