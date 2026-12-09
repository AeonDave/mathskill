---
name: math-category-theory
description: "Use category theory as a research tool: decide whether a limit, adjoint, Kan extension or monadic description exists and under which hypotheses, strictify or refuse to strictify by coherence, move an argument to (infinity,1)-categories, toposes or condensed objects, and check categorical claims in mathlib or by finite computation."
license: MIT
metadata:
  author: AeonDave
---

# Category Theory

## Triage by problem shape

| Shape | Machinery, theorem or call | What it certifies, or the barrier | Load |
|---|---|---|---|
| Does this limit/colimit exist in my concrete category | Compute in Set and lift (monadic, reflective, topological functors) | Field has no products, coproducts, initial object; Ban needs short maps for infinite products | universal |
| Free object / left adjoint exists? | GAFT (solution set), SAFT (cogenerator, well-powered), presentable AFT (accessible) | Limit preservation alone fails: no free complete Boolean algebra on ℵ₀ generators (Gaifman, Hales 1964) | universal |
| Extend a functor along another; induction, realization, data migration | Pointwise Lan/Ran as a (co)limit over a comma category | Pointwise only if representables preserve it; along a non-full functor it does not restrict back | universal |
| Is D "algebras over C" | Beck: U creates coequalizers of U-split pairs; crude version with reflexive coequalizers | Monadic∘monadic need not be monadic (Cat over Set) | universal |
| Operations and equations; free algebras | Lawvere theory ↔ finitary monad on Set; infinitary theory ↔ any monad on Set | Field has no theory (not monadic over Set) | universal |
| May I assume strict associativity / strict 3-cells | Mac Lane, bicategory → 2-category, tricategory → Gray-category | Not strict 3-categories; strict 3-groupoids miss the 3-type of S² (Simpson 1998) | universal |
| Homotopy-invariant (co)limits, mapping spaces, functoriality of cones | Quasicategories (HTT, Kerodon); combinatorial model category as presentation | A homotopy-commutative diagram need not lift to a coherent one; limits in hC are not homotopy limits | higher |
| Stalkwise or internal-logic argument in a sheaf topos | Kripke–Joyal; Deligne (coherent → enough points); Barr (Boolean cover) | Toposes without points exist; internal proofs must be constructive | higher |
| Topological algebra needing an abelian category | Condensed (Clausen–Scholze) / pyknotic (Barwick–Haine) objects | Size handled by cardinal cutoffs or universes; check which | higher |
| Check a categorical statement mechanically | mathlib `CategoryTheory`, `monoidal` tactic; finite enumeration; Catlab.jl | Word problem of finitely presented categories is undecidable | formal |

Siblings, optional: `math-homological-algebra` (abelian, triangulated, derived and stable categories, spectral sequences; its `category-theory-pitfalls.md` owns size, evil statements, Yoneda, descent, model-category basics), `math-logic` (topos-theoretic logic beyond a pointer), `lean4` (Lean workflow), `math-lean-formalization` (statement fidelity), `math-topology`, `math-algebraic-geometry` (sites in practice).

## Trust flags

- A diagram that commutes in a hand or LLM proof by "coherence" is proved only if every arrow is structural (associators, unitors) in a *free* setting. mathlib's `monoidal` tactic proves the pentagon and leaves `(β_ X X).hom = 𝟙 _` unsolved; `coherence` rejects it with "non-structural morphisms don't match" and warns to use `monoidal`/`bicategory` (lab run 2026-12-09).
- "G preserves limits, so G has a left adjoint" is unproved until a solution set, a cogenerator plus well-poweredness, or accessibility between locally presentable categories is shown. mathlib names the first two: `isRightAdjoint_of_preservesLimits_of_solutionSetCondition`, `isRightAdjoint_of_preservesLimits_of_isCoseparating`.
- Monadicity in Mac Lane (1971) uses strict creation and yields an isomorphism; state Beck's theorem up to equivalence. mathlib's `Monad.monadicOfHasPreservesReflectsGSplitCoequalizers` requires both categories to share the hom universe.
- `Type u` has limits of size u only: `Limits.Types.hasLimit_iff_small_sections` (a limit exists iff the sections are u-small). `CondensedSet` lives in `Type (u+2)`.
- String-diagram reasoning is sound and complete for monoidal categories up to planar isotopy (Joyal–Street), but the published proof covers progressive ("recumbent") isotopies only; Selinger (2009) marks the general case conjectural. Braided: 3D isotopy, same caveat; symmetric: isomorphism of diagrams (no such caveat).
- nLab locates a statement; cite the primary source or Kerodon/Stacks tag. Kerodon has no topos theory yet (chapters 1–10 on 2026-12-09): use HTT for ∞-toposes.

## Load on demand

- Load [universal-constructions-and-adjunctions.md](references/universal-constructions-and-adjunctions.md) when deciding existence of limits, colimits, adjoints or Kan extensions, proving monadicity, choosing Lawvere theory versus monad, or invoking coherence/strictification.
- Load [higher-categories-and-toposes.md](references/higher-categories-and-toposes.md) when moving an argument to (∞,1)-categories or model categories, citing HTT/Kerodon, working in a Grothendieck topos or classifying topos, or using condensed/pyknotic objects.
- Load [formal-and-computational.md](references/formal-and-computational.md) when checking a categorical claim in mathlib, by string diagrams, in Catlab.jl or homotopy.io, or by enumeration on finite categories.
