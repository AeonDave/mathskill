---
name: math-concept-reconstruction
description: "Reconstruct why a research-level definition or construction is the way it is from its uses, repair one opaque step of an argument, or translate a claim between concrete and abstract descriptions."
license: MIT
metadata:
  author: AeonDave
---

# Reconstruct a mathematical idea

Start from the exact sentence the reader must be able to use, and the first expression or transition they cannot justify. Use their notation and the results they already trust as the entry point.

## Triage by request

| Request | Method | Done when |
|---|---|---|
| "Why is X defined this way?" | Reverse-engineer from uses (moves below); worked cases in the reference | The reader can name the design theorem, the axiom each witness needs, and one non-example per axiom |
| One step of a proof is opaque | Quote input and output; supply the identity, witness or named result; check its hypotheses on *this* object; reinsert the step | The repaired step is checkable line by line, or the extra assumption it needs is named and located |
| Move between levels (calculation, representation, formal statement) | Follow one object through all levels; at each change say how a claim translates back and what the representation forgets | A claim made at the abstract level has been checked on the concrete object |
| Motivation at research level | Use the resources below, at the convention you are working in | The source's convention matches the reader's (see trust flags) |
| Formal definition in Lean/mathlib | Read the mathlib docstring and the API lemmas around the definition; they encode the intended uses | Route to `math-lean-formalization` |

## Reverse-engineering a definition from its uses

1. **Find the design theorem**: the result the definition exists to make true or provable. List the three most-cited theorems that take the notion as a hypothesis; the common step they use is usually the defining property. (Normal subgroup: the quotient is a group. Compactness: local finiteness becomes global finiteness. Sheaf: compatible local data glue uniquely.)
2. **Find the minimal axioms**: delete each axiom in turn and produce the object that satisfies all the others, then show which use of the design theorem breaks. An axiom with no such witness is redundant or is a convention.
3. **Pin it down with boundary examples**: one example everyone knows, one surprising example the definition admits on purpose, and one non-example violating exactly one axiom. Non-examples that violate several axioms teach nothing.
4. **Match the equivalent forms to their scope**: textbooks give several characterizations; each equivalence has hypotheses (sequential compactness equals compactness for metrizable spaces, not in general; weak and strong Sobolev definitions agree by Meyers–Serrin). Use the form that the target proof consumes and check the equivalence hypothesis holds.
5. **Look for the universal property**: a definition by construction (completion, sheafification, Stone–Čech, localization, stabilization) usually satisfies a universal property, and proofs use the property, not the construction.
6. **Separate historical from logical route**: the original definition (Leray's sheaves on closed sets, for instance) may differ from the modern one; route etymology and history to `math-term-origins`.

Finish with a fresh instance that separates the reconstructed rule from its most plausible misreading, with its solution or a check.

## Trust flags for motivation sources

- **Conventions differ silently**: Bourbaki "compact" includes Hausdorff ("quasi-compact" does not); "ring" may lack 1; French "positif" means ≥ 0; "manifold" may omit second countability or paracompactness; Hᵏ means W^{k,2} in PDE but cohomology elsewhere; nLab often works ∞-categorically and its "sheaf" may mean ∞-sheaf. Translate before quoting.
- **Stacks Project**: cite by tag (four characters, permanent), not by section number, which changes. URL form `https://stacks.math.columbia.edu/tag/006S` (Section 6.7, Sheaves; Definition 6.7.1, checked 2026-12-09). Rings are commutative with 1 throughout. [Kerodon](https://kerodon.net) uses the same tag scheme for ∞-categories.
- **nLab**: definitions are reliable at the stated generality; "Idea" sections are heuristics; check the "References" for the theorem behind any claim before using it.
- **MathOverflow**: answers are expert opinion, not proof. The tag `motivation` had 62 questions on 2026-12-09 (Stack Exchange API `tags/motivation/info`); list them by votes with `https://api.stackexchange.com/2.3/search/advanced?site=mathoverflow&tagged=motivation&sort=votes&order=desc` and `--compressed`. Also search `title=motivation` (top hits then: algebraic K-theory, vertex algebras, Todd class).
- **Expository blogs and notes**: Tao's *What's new* course notes (e.g. 245C notes on Sobolev spaces, 2009) and topical posts; Baez's *This Week's Finds in Mathematical Physics* (1993–2010 archive on his UCR site; the index page `TWF.html` answered HTTP 200 on 2026-12-09) for mathematical physics and higher categories. Good for the design theorem; check statements against a reference before relying on them.

## Load on demand

- Load [worked-reconstructions.md](references/worked-reconstructions.md) when reconstructing a definition from its uses and you want a model run (sheaf, ultrafilter, Sobolev space, stable homotopy group), with runnable checks and the resource locators for each.

Siblings, optional: `math-theorem-dissection` (taking a theorem apart hypothesis by hypothesis), `math-generalization-ladder` (how the definition behaves when generalized), `math-term-origins` (history of the name), the domain skill of the field for machinery.
