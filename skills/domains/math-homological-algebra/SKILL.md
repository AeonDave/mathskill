---
name: math-homological-algebra
description: "Run and judge homological arguments: exactness and diagram chases, spectral sequences and what they leave undetermined, derived functors and derived or higher categories, Tor/Ext/local cohomology in Macaulay2, and category-theoretic steps (size, adjoints, limits, equivalence) that fail silently."
license: MIT
metadata:
  author: AeonDave
---

# Homological Algebra

## Triage by problem shape

| Shape | Machinery and call | What the answer certifies, or the barrier | Load |
|---|---|---|---|
| Is F(short exact sequence) exact; does a chase work | Exactness tables; Freyd–Mitchell for small abelian categories | Filtered colimits exact only in AB5 categories; products fail in sheaves on **R** ([Stacks 0AMH](https://stacks.math.columbia.edu/tag/0AMH)) | exactness |
| Limit of a tower of groups or complexes | Mittag-Leffler, R¹lim ([Stacks 07KV](https://stacks.math.columbia.edu/tag/07KV)) | ML gives R¹lim = 0 for countable towers; Milnor sequence otherwise | exactness |
| Flat / projective / free | [Stacks 00NX](https://stacks.math.columbia.edu/tag/00NX): finitely presented + flat = projective | **Q** flat not projective over **Z**; not finitely presented breaks it | exactness |
| Fibration, composite functor, group extension, filtered complex | Serre, Leray, Grothendieck, LHS, Eilenberg–Moore, Adams, Bockstein | Determines an associated graded, not the group: extension and multiplicative problems remain | spectral |
| Same E₂, different answers | Differentials from the extension class or a k-invariant | LHS for C₄ and C₂×C₂ have identical E₂ over F₂ | spectral |
| Tor, Ext, depth, codim of components, local cohomology | M2 `Tor_i`, `Ext^i`, `res`, `prune`, Dmodules `localCohom` | Exact over the coefficient ring you typed | derived |
| Derived functor on unbounded complexes | K-injective / K-flat resolutions ([Stacks 079P](https://stacks.math.columbia.edu/tag/079P), [06Y4](https://stacks.math.columbia.edu/tag/06Y4)) | Bounded-below injective resolutions do not suffice for unbounded complexes | derived |
| Two categories "the same" (derived equivalence, Morita) | Tilting / Fourier–Mukai kernels; dg or stable ∞-enhancement | Cones not functorial in a triangulated category; triangulated data alone does not glue | derived |
| Adjoint exists? limit exists? statement invariant? | AFT with solution set / presentability; homotopy limits; Yoneda | Size, evil statements, strict vs homotopy (co)limits | pitfalls |

Siblings, optional: `math-topology` (homology of spaces, CW and simplicial computation), `math-group-theory` (group cohomology tools: HAP, cohomolo, `p_group_cohomology`), `math-algebraic-geometry` (sheaf cohomology on varieties, Macaulay2 basics), `math-representation-theory` (module categories of algebras, characters).

## Trust flags

- Macaulay2 1.26.11 `Tor_i(M,N)`, `Ext^i(M,N)`, `res`, `pdim`: exact Gröbner computations over the ring as typed (QQ and ZZ/p can differ; ZZ works). They return presentations; apply `prune` before reading generators. `rank` is the generic rank and returns 0 for every torsion module: read `degree`, `hilbertPolynomial` or `numgens prune` instead.
- M2 `res` of an inhomogeneous ideal is not minimal: its `betti` numbers are not invariants (a complete intersection of 3 points came back as 1, 3, 2). Minimal resolutions need homogeneous input over a field or a local ring.
- Dmodules `localCohom(i, I, M)`: exact D-module presentation (HashTable keyed by i); cost grows fast with the number of variables. Graded local duality with `Ext^(n-i)(M, R^{-n})` is a cheaper check for the maximal ideal.
- Hand or LLM spectral sequence computations are heuristic until differentials are justified (degree, multiplicativity, comparison map, a known abutment). E₂ = E∞ fixes the associated graded only. Convergence type is a hypothesis to state: "conditionally convergent" does not mean the abutment is determined without R¹lim E_r = 0 ([Boardman 1999, Thm 7.3 via nLab](https://ncatlab.org/nlab/show/conditional+convergence+of+spectral+sequences)).
- Bar-resolution cohomology in plain Python is exact but costs |G|ⁿ cochains in degree n: a check for order ≤ 8 in degrees ≤ 3, not a tool. Use HAP or `p_group_cohomology` (`math-group-theory`).
- nLab pages are wiki pages: check the theorem in the cited primary source. Stacks and Kerodon tags are stable identifiers: cite the tag, not the number.

## Load on demand

- Load [exactness-and-diagram-arguments.md](references/exactness-and-diagram-arguments.md) when deciding whether a functor preserves exactness, using a limit of a tower, comparing flat/projective/free, or justifying a diagram chase or a sign.
- Load [spectral-sequences.md](references/spectral-sequences.md) when choosing, setting up or reading a spectral sequence, or claiming degeneration, convergence or a ring structure from one.
- Load [derived-and-higher-categories.md](references/derived-and-higher-categories.md) when working in a derived category, computing Tor/Ext/local cohomology, using duality, or comparing categories by a derived equivalence or an enhancement.
- Load [category-theory-pitfalls.md](references/category-theory-pitfalls.md) when an argument invokes size, adjoint functor theorems, limits versus homotopy limits, equivalence of categories, coherence, descent or model categories, or cites nLab or Kerodon.
