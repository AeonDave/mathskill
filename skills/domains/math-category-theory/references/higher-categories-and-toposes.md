# Higher categories, toposes, condensed objects

Stable ∞-categories, dg enhancements, the cone trap and derived equivalences belong to `math-homological-algebra` (`derived-and-higher-categories.md`). Topos-theoretic logic beyond what is below belongs to `math-logic`.

## Choosing the (∞,1)-framework

| Need | Use | Source to cite |
|---|---|---|
| Limits, colimits, adjoints, Yoneda with mapping spaces | Quasicategories (Joyal; Lurie) | [HTT, arXiv math/0608040](https://arxiv.org/abs/math/0608040) by statement number (say which version); [Kerodon](https://kerodon.net/) by tag |
| Concrete computation (homotopy limits of spaces, chain complexes, spectra) | A combinatorial (simplicial) model category presenting the ∞-category | Presentable ∞-categories are exactly those presented by combinatorial simplicial model categories (HTT Thm 5.5.1.1 and Prop A.3.7.6, after Dugger and Simpson; Cisinski, *Higher categories and homotopical algebra*, Thm 7.11.16) via [nLab](https://ncatlab.org/nlab/show/locally+presentable+%28infinity%2C1%29-category) |
| Equivalence of two presentations | Zig-zag of Quillen equivalences | HTT Rem A.3.7.7; an equivalence of homotopy categories alone is weaker |
| Statement independent of model | ∞-cosmos approach (Riehl–Verity) | Lean blueprint [emilyriehl/infinity-cosmos](https://github.com/emilyriehl/infinity-cosmos), created 2024-08, active 2026-12 |

Kerodon chapter tags on 2026-12-09 (re-check: chapters are added): 1 language of ∞-categories `0001`, 4 homotopy theory of ∞-categories `01GP`, 5 fibrations `01J2`, 6 adjoint functors `02C9`, 7 limits and colimits `02H0`, 8 Yoneda `03JA`, 9 large ∞-categories `04KE`, 10 exactness and animation `04QH`. URL `https://kerodon.net/tag/XXXX`. No topos theory there yet: cite HTT ch. 6 for ∞-toposes.

## When a 1-categorical argument transfers

- Transfers: statements phrased by universal properties on mapping spaces (adjunctions, (co)limits, Kan extensions; an ∞-monadicity theorem is in Lurie, *Noncommutative algebra*, §3.4, and in Riehl–Verity, both cited on the [nLab monadicity page](https://ncatlab.org/nlab/show/monadicity+theorem)) once every "set of maps" is read as a space and every uniqueness as contractibility.
- Fails silently: (co)limits computed in the homotopy category hC. hC rarely has them beyond (co)products: Ho(Top) lacks most pushouts and coequalizers, and the homotopy pushout is only a weak pushout there (factorizations exist, not uniquely). Compute in C or in a model category with cofibrant/fibrant replacement (projective model structure for colimit-shaped diagrams).
- Fails silently: diagrams. A homotopy-commutative diagram (a functor to hC) need not lift to a functor to C; the obstructions are higher coherences, detected for instance by nonvanishing Toda brackets. Before taking a homotopy colimit, build the diagram at the point-set or ∞-level.
- Fails silently: "isomorphic" objects. Equivalences are identified with paths in a space; a choice of equivalence matters when the automorphism space is not contractible (descent and gluing use the choice).
- Model-category step that needs care: applying a left Quillen functor to a non-cofibrant object, or taking a strict colimit of a non-cofibrant diagram (the pushout pt ← S^{n−1} → pt example in the sibling pitfalls file).

## Grothendieck toposes and internal logic

- Internal reasoning: a statement in the Mitchell–Bénabou language holds in a topos iff its Kripke–Joyal forcing holds at every stage (Mac Lane–Moerdijk, *Sheaves in Geometry and Logic*, VI.6–7; [nLab, Kripke–Joyal semantics](https://ncatlab.org/nlab/show/Kripke-Joyal+semantics)). An argument valid intuitionistically (no excluded middle, no choice) can be run inside Sh(C) to get a theorem about sheaves, with "locally" supplied by the forcing clauses for ∃ and ∨. Excluded middle holds only in Boolean toposes; choice in fewer.
- Points: a morphism of sheaves is an isomorphism stalkwise if the topos has enough points. Presheaf toposes, Sh(X) for spaces, and coherent toposes (Deligne, SGA 4 VI; [nLab, Deligne completeness theorem](https://ncatlab.org/nlab/show/Deligne+completeness+theorem)) have enough points; toposes without points exist (sheaves on an atomless complete Boolean algebra) ([nLab, point of a topos](https://ncatlab.org/nlab/show/point+of+a+topos)). A stalkwise proof on a general site is incomplete until enough points is checked.
- Barr's theorem: every Grothendieck topos admits a surjection from a Boolean one, so a geometric sequent true in all models in Boolean toposes is provable in geometric logic ([nLab, Barr's theorem](https://ncatlab.org/nlab/show/Barr%27s+theorem)): classical reasoning is allowed for geometric conclusions.
- Classifying toposes: every geometric theory T has a classifying topos Set[T], models of T in E ≃ geometric morphisms E → Set[T]; Morita-equivalent theories (same classifying topos) transfer invariants (Caramello, *Theories, Sites, Toposes*, OUP 2018; [nLab, classifying topos](https://ncatlab.org/nlab/show/classifying+topos)). Use: prove a property for one site presentation, read it off for another. Points of the presheaf topos on (finitely presented rings)^op are all rings (same nLab page on points).

## Condensed and pyknotic mathematics: what it is used for

- Problem solved: topological abelian groups do not form an abelian category (R_discrete → R_usual is a mono-epi, not an iso). Condensed abelian groups form an abelian category satisfying AB3, AB4, AB5, AB6, AB3*, AB4*, generated by compact projectives (Scholze, [*Lectures on Condensed Mathematics*, 2019](https://www.math.uni-bonn.de/people/scholze/Condensed.pdf), Thm 1.10, Thm 2.2); sheaves on a general site fail AB4* and AB6 (Rem 1.11).
- Size handling differs, and results must say which: Clausen–Scholze take κ-condensed sets for uncountable strong limit cardinals κ and the colimit over κ (Def 2.11); pyknotic objects (Barwick–Haine, [arXiv 1904.09966](https://arxiv.org/abs/1904.09966), 2019) are (hyper)sheaves on compacta using universes. Light condensed sets (sequential limits of finite sets) were the base of the Clausen–Scholze course *Analytic Stacks*, winter 2023/24 ([MPIM course page](http://www.mpim-bonn.mpg.de/node/12493/abstracts/all)).
- Warning from the source: D(Cond(Ab)) need not equal Cond(D(Ab)) (Warning 2.8); work with the derived category of the abelian category.
- Formal status: the Liquid Tensor Experiment (main theorem on liquid vector spaces) was completed in Lean on 2022-07-14 ([Lean community blog](https://leanprover-community.github.io/blog/posts/lte-final)). mathlib now has `Mathlib/Condensed/` including `Light/` and `Solid.lean` (lab check 2026-12-09). Analytic stacks and the six-functor formalism are current research (as of 2026-12): check the latest Clausen–Scholze notes before citing a statement as established.
