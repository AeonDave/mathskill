# Exactness and diagram arguments

Locators are Stacks Project tags (stable identifiers, checked 2026-12-09).

## Which functor is exact where

| Functor | Default | Exact when | Discriminating failure |
|---|---|---|---|
| Hom(A, −) | left exact | A projective | Hom(Z/2, −) on 0→Z→Z→Z/2→0 (×2) loses surjectivity |
| Hom(−, B) | left exact (contravariant) | B injective | Hom(−, Z) on the same sequence: Ext¹(Z/2, Z) = Z/2 |
| M ⊗ − | right exact | M flat; test with finitely generated ideals I: I⊗M → M injective ([00HD](https://stacks.math.columbia.edu/tag/00HD)) | Z/2 ⊗ (Z →×2 Z) is the zero map |
| lim over **N** (Ab, Mod) | left exact; R^p lim = 0 for p > 1 | the kernel tower is Mittag-Leffler ([07KV](https://stacks.math.columbia.edu/tag/07KV), [0598](https://stacks.math.columbia.edu/tag/0598) for countable index) | Z ←×p Z ←×p ⋯: lim = 0, R¹lim = Z_p/Z |
| Filtered colim | right exact in general | AB5 / Grothendieck categories: Mod_R, Ab(X), sheaves on a site | In Ab^op, filtered colimits are inverse limits of Ab: not exact |
| Products | left exact | Mod_R, Ab (AB4*) | Ab(**R**) (abelian sheaves on the real line): countable products not exact ([0AMH](https://stacks.math.columbia.edu/tag/0AMH)) |
| Direct sums | right exact | Mod_R, Ab(X) | The opposite of Ab(**R**): countable sums exist, not exact ([0AMH](https://stacks.math.columbia.edu/tag/0AMH)) |
| Γ(X, −), f_*, (−)^G, Γ_I | left exact | acyclic inputs (flasque, injective, induced) | exponential sequence on C^×: Γ not right exact |
| f^{-1}, sheafification, S^{-1}, stalks | exact | always | the inclusion Sh ⊂ PSh is only left exact: sheaf cokernels differ |
| f^* on O-modules | right exact | f flat | |
| I-adic completion | neither in general | finite modules over Noetherian R ([00MA](https://stacks.math.columbia.edu/tag/00MA)), where M^ = M ⊗ R^ | non-finitely generated modules |

Consequences for derived functors: a category without enough projectives (sheaves) has no left derived functors of ⊗ by projective resolutions; use flat resolutions. Failure of AB4* in sheaves is why R lim and R Hom on unbounded complexes need K-injectives (`derived-and-higher-categories.md`).

## Towers, Mittag-Leffler, lim¹

- A tower (A_n) is ML if the images of A_m → A_n stabilize. Surjective transition maps imply ML; ML implies R¹lim = 0 ([07KV](https://stacks.math.columbia.edu/tag/07KV)). R lim of a tower is the two-term complex ∏A_n → ∏A_n, (x_n) ↦ (x_n − f(x_{n+1})): compute R¹lim as its cokernel.
- Over a countable index, a short exact sequence of towers with ML kernel stays exact after lim ([0598](https://stacks.math.columbia.edu/tag/0598)). Over an uncountable directed index ML is not enough.
- Cohomology commutes with lim only under R¹lim hypotheses on the terms and on H^{-1}: [0918](https://stacks.math.columbia.edu/tag/0918) gives H⁰(lim A_n) = lim H⁰(A_n) when (A_n^{-2}), (A_n^{-1}), (H_n^{-1}) have vanishing R¹lim. For sheaves the analogous statement needs acyclicity on a basis ([0BKS](https://stacks.math.columbia.edu/tag/0BKS)). A typical silent error: computing the cohomology of a completion or of an infinite telescope as the limit of finite-stage cohomology; the phantom term is R¹lim H^{n−1}.
- For finitely generated modules over a Noetherian ring, the tower (M/I^nM) has surjective maps and the ML argument is automatic; for a tower of finite groups ML always holds (descending chain of images stabilizes).

## Snake, five lemma and their hypotheses

- Snake lemma: needs a commuting map of rows A→B→C→0 and 0→A'→B'→C'. The connecting map is natural only in maps of such diagrams.
- Five lemma: a commuting ladder with exact rows. For the middle map to be an iso it suffices that maps 2, 4 are isos, 1 is epi and 5 is mono (two four-lemmas). Without a map between the rows nothing follows: 0→Z/2→Z/4→Z/2→0 and 0→Z/2→Z/2⊕Z/2→Z/2→0 have isomorphic ends and non-isomorphic middles. "Same E∞ page, hence same group" is this error in disguise.
- 3×3 lemma: two of the rows (or columns) exact plus all columns exact gives the third; the two connecting maps of a double-complex snake anticommute, a sign that matters when composing them.

## Free, projective, flat

- Free ⇒ projective ⇒ flat. Finitely presented + flat ⇔ finite projective ⇔ finite locally free ([00NX](https://stacks.math.columbia.edu/tag/00NX)). Drop "finitely presented" and it fails: Q is flat, not projective, over Z; Z^N is flat over Z and not free (Baer–Specker), hence not projective over a PID.
- Projective not free: Z/2 as a Z/6-module (a summand of Z/6 = Z/2 × Z/3); a non-principal ideal of a Dedekind domain, e.g. (2, 1+√−5) in Z[√−5]. Stably free not free: the kernel of (x, y, z): R³ → R over R = **R**[x,y,z]/(x²+y²+z²−1), which is the tangent bundle of S² (hairy ball).
- Free conclusions need a theorem with its hypothesis: finitely generated projective over a local ring, or over k[x_1,…,x_n] (Quillen–Suslin), is free. Over k[x_1,…,x_n] the Quillen–Suslin conclusion is about finitely generated modules.
- Flatness is local and is detected by Tor₁(R/I, M) = 0 for finitely generated ideals I; the equational criterion ([00HK](https://stacks.math.columbia.edu/tag/00HK)) is the certificate for a single relation.

## When a diagram chase is legitimate

- Freyd–Mitchell: every small abelian category has a full, faithful, exact functor to Mod_R for some ring R (Freyd, *Abelian categories*, Thm 7.34, as cited at [nLab](https://ncatlab.org/nlab/show/Freyd-Mitchell+embedding+theorem)). A statement about a finite diagram whose hypotheses and conclusion are finite limits/colimits (exactness, mono, epi, commutativity, existence of a map) can be chased with elements: restrict to the small abelian subcategory generated by the diagram.
- It does not transfer: statements involving infinite products, sums or limits (the embedding is exact, not continuous); additive non-abelian settings (exact categories, filtered objects, topological groups) unless an embedding theorem for that setting is invoked; triangulated categories, which have no elements and no kernels. In a triangulated category argue with Hom(T, −) long exact sequences and octahedra.
- Element-free alternative: generalized elements T → A; exactness at B means every generalized element killed by g lifts after passing to an epimorphic cover T' → T, not on the nose.

## Signs

- Fix conventions before composing maps from different sources. Stacks: cone C(f)^n = L^n ⊕ K^{n+1} with differential [[d_L, f],[0, −d_K]] ([014E](https://stacks.math.columbia.edu/tag/014E)); other texts put K first, or sign f, and shift by d_{K[1]} = −d_K or +d_K. A connecting homomorphism, a boundary in a triangle and an edge map can each differ by a sign between references; isomorphism claims survive, commutativity claims and composites (cup products, Bocksteins, d₂ formulas) do not.
- Total complex of a double complex needs the Koszul sign (−1)^p on one differential; Hom complexes need d(f) = d∘f − (−1)^{|f|} f∘d. Without the sign the "total differential" does not square to zero:

```python
import numpy as np
# Tot of (Z --2--> Z) (x) (Z --3--> Z); basis deg2 [c1d1], deg1 [c1d0, c0d1], deg0 [c0d0]
def d_squared(koszul_sign):
    s = -1 if koszul_sign else 1               # (-1)^{|c|} on 1 (x) d_D, |c1| = 1
    d2 = np.array([[3 * s], [2]])              # c1d1 -> s*3 c1d0 + 2 c0d1
    d1 = np.array([[2, 3]])                    # c1d0 -> 2 c0d0, c0d1 -> 3 c0d0
    return d1 @ d2
assert (d_squared(True) == 0).all()
assert (d_squared(False) == 12).all()          # 2*3 + 3*2: not a complex
```

- With signs inserted, check d² = 0 numerically on a small instance before trusting a hand-derived formula; then check that a claimed chain map commutes with the signed differentials.
