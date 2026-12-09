# Category-theoretic arguments that go wrong

Each entry: the step an argument tends to take, why it fails, and the hypothesis or framework that repairs it.

## Size

| Step | Failure | Repair |
|---|---|---|
| "Take the limit of all objects / all cones" | Large limit; a small category with all small limits is a preorder (Freyd), so "complete" must never be upgraded to "has all limits" | Restrict to a small diagram or a solution set |
| "Fun(C, D) is a category" | Locally small only if C is small (or the functors are accessible); [Set, Set] has hom-classes that are not sets in general | Restrict to small C or to accessible functors |
| "Presheaves on Sch, on all rings, on a big site" | Not locally small | Fix a universe or a cardinal bound (Stacks does the latter); Lurie's HTT uses universes ([arXiv math/0608040](https://arxiv.org/abs/math/0608040)) |
| "The class of all such objects up to isomorphism is a set" | Essentially small needs an argument (cardinality bound on generators) | Give the bound |
| Choosing an inverse equivalence | Uses choice (global choice for large categories) | Accept choice explicitly or work with anafunctors |

Foundations differ in what is permissible (ZFC + universes, NBG/MK classes, a single inaccessible); compare them in Shulman, *Set theory for category theory* ([arXiv 0810.1279](https://arxiv.org/abs/0810.1279)). A Grothendieck universe exists iff an inaccessible cardinal exists, which ZFC does not prove: say when a result depends on one.

## Adjoint functor theorems: the hypotheses

From [nLab, adjoint functor theorem](https://ncatlab.org/nlab/show/adjoint+functor+theorem) (statements checked there; primary sources Freyd and Adámek–Rosický, *Locally presentable and accessible categories*, 1994):

| Version | Hypotheses on G: D → C to have a left adjoint |
|---|---|
| General (Freyd) | D complete and locally small, G preserves small limits, **solution set condition** |
| Special | D complete, locally small, well-powered, with a small cogenerating set; C locally small; G preserves small limits |
| Presentable | D, C locally presentable: G has a left adjoint iff G preserves small limits **and is accessible** (Adámek–Rosický Thm 1.66); a functor has a right adjoint iff it preserves small colimits |
| ∞-categorical | Presentable ∞-categories, same shape (HTT §5.5.2) |

Preserving limits without the solution set is not enough. The standard failure: a limit-preserving functor between complete categories with no left adjoint because the needed initial object is a large limit. Check accessibility explicitly (it is the part a "preserves limits" argument forgets).

## Limits versus homotopy limits

- A strict (co)limit of a diagram of chain complexes, spaces or spectra is not invariant under objectwise weak equivalence: D^n ← S^{n−1} → D^n has pushout S^n; the objectwise equivalent pt ← S^{n−1} → pt has pushout pt. Use the homotopy (co)limit: replace by a cofibrant diagram (one leg a cofibration suffices for pushouts in a left proper model category), or work in an ∞-category.
- In D(A) (triangulated) there are no general (co)limits; the derived limit R lim of a tower is a two-term complex with an R¹lim term (`exactness-and-diagram-arguments.md`). Homotopy colimits computed in an enhancement are what the triangulated "hocolim" approximates.
- Totalization of a cosimplicial object and the Bousfield–Kan spectral sequence carry the convergence problems of `spectral-sequences.md` (fringed, conditional).

## Equivalence, isomorphism and evil statements

- A property is invariant only if it is stated up to isomorphism inside the category and up to equivalence between categories. "C has exactly one object", "F is injective on objects", strict pullbacks of categories, and strict fibres of a functor are not invariant: use essential uniqueness, isofibrations or pseudo-pullbacks (2-pullbacks) instead.
- Equivalence = fully faithful + essentially surjective (with choice). Isomorphism of categories is almost never the right claim.
- Skeleton arguments: a skeleton exists (choice) but strict constructions on it (e.g. strict monoidal structure) need not transfer.

## Yoneda as a proof tool

- To show X ≅ Y, give a natural isomorphism Hom(−, X) ≅ Hom(−, Y); naturality in the variable is the whole content, check it on morphisms, not on objects.
- To show a construction is functorial and unique up to unique isomorphism, define it by a representability property. This also proves compatibility statements (e.g. associativity of ⊗ up to canonical iso) without element computations.
- Representability is a hypothesis: Brown representability and adjoint functor theorems are the tools that supply it, with their own hypotheses.

## Monoidal coherence

- Mac Lane: every diagram built from associators and unitors in a *free* monoidal category commutes, and every monoidal category is monoidally equivalent to a strict one ([nLab](https://ncatlab.org/nlab/show/coherence+theorem+for+monoidal+categories)). It does not say that every diagram of canonical-looking maps commutes in a given category once objects coincide (e.g. A ⊗ A).
- Symmetric monoidal: σ_{A,A} ≠ id in general (super vector spaces: −1 on odd parts); a symmetric monoidal category need not be equivalent to one with strict symmetry. Braided: only diagrams with equal underlying braids commute.
- Signs in graded categories (Koszul rule) are the commonest coherence error in homological work.

## Descent

- Descent for quasi-coherent modules and for properties of morphisms along fpqc/fppf/étale covers: [Stacks chapter 0238](https://stacks.math.columbia.edu/tag/0238). Separate: (pre)stack condition (morphisms glue), effectivity (objects glue), and the topology in which the cover is a cover.
- For complexes, gluing in D(X) fails (cone trap); gluing needs an enhancement or a bounded-below/flat hypothesis and a stack of ∞-categories.

## Model categories

- A Quillen adjunction is a Quillen equivalence iff the derived adjunction is an equivalence of homotopy categories. An equivalence of homotopy categories not induced by a Quillen pair (or zig-zag) is weaker: it need not respect homotopy (co)limits or derived mapping spaces.
- Left and right derived functors exist on cofibrant/fibrant replacements; applying a functor to non-cofibrant objects is the usual silent error. Check which model structure (projective, injective, Reedy) a diagram category carries before taking homotopy limits.
- Quillen-equivalent model categories present equivalent ∞-categories; work there when the argument needs functoriality of mapping spaces.

## Sources and how to cite them

- **Stacks Project**: tags are permanent identifiers; cite `Stacks, Tag XXXX` with the URL `https://stacks.math.columbia.edu/tag/XXXX`. Section and lemma numbers change.
- **Kerodon** (Lurie; "an online textbook on categorical homotopy theory", modeled on Stacks, [about](https://kerodon.net/about)): tags "don't change even if the item moves" ([tags explained](https://kerodon.net/tags)); cite `Kerodon, Tag XXXX`, URL `https://kerodon.net/tag/XXXX`. It is a single-author textbook in progress: reliable at the level of a monograph, with coverage limited to its current chapters (check 2026-12 coverage before assuming a result is there).
- **nLab**: a wiki; pages carry a revision date and history. Use it to locate a statement and its primary source, then cite the primary source (as done above for adjoint functor theorems and Freyd–Mitchell). Stubs and gaps are common: on 2026-12-09 the Eilenberg–Moore spectral sequence page was a short stub and there was no page named "Lyndon-Hochschild-Serre spectral sequence".
- **HTT / Higher Algebra** (Lurie): cite by section and statement number; HTT is on arXiv as math/0608040 (2006 posting); state which version a number refers to.
