# Homotopy theory as a tool

Run versions: SageMath 10.10 (lab, 2026-12-09) for the CDGA calls. Kenzo was not installed: doc-verified only. Status lines are dated; re-check them before citing.

## Homotopy groups of spheres: use the tables, know their range

| Need | Source | Status and caveat |
|---|---|---|
| Unstable π_{n+k}(S^n), k < 19 | Toda, *Composition methods in homotopy groups of spheres* (1962); the [Wikipedia table](https://en.wikipedia.org/wiki/Homotopy_groups_of_spheres#Table_of_homotopy_groups_of_spheres) is built on it (its stated range: k < 19) | Read the convention: entry `∞⋅2³` means Z × (Z/2)³ |
| Stable stems 0–90 at p = 2 | [Isaksen–Wang–Xu, arXiv 2001.04511](https://arxiv.org/abs/2001.04511) (Publ. IHÉS 2023) | "except for some carefully enumerated uncertainties": check the stem you need against their list |
| Survey, streamlined 0–61 | [Isaksen–Wang–Xu, arXiv 2001.04247](https://arxiv.org/abs/2001.04247) | Machine-assisted Adams computations; method less error-prone than hand charts |
| Later corrections and new stems | [Burklund–Isaksen–Xu, arXiv 2408.00987](https://arxiv.org/abs/2408.00987) (2024), F₂-synthetic Adams SS | Search arXiv for later stem work before claiming a value past 90 |
| π_n of a simply connected finite simplicial set | Kenzo `homotopy_group(n)` via Sage | Constructive; wrong answers possible if not simply connected (Sage docs) |

- Stable range: π_{n+k}(S^n) is independent of n for n ≥ k + 2 (Freudenthal). Below that, use unstable tables; do not quote a stable stem for π_{n+k}(S^n) with n ≤ k + 1.
- Odd primary parts are simpler and better known than the 2-primary ones; the 2-primary Adams chart is where the uncertainties sit. The Adams and Adams–Novikov spectral sequences themselves belong to `math-homological-algebra`.

## Kervaire invariant one: resolved (as of 2026-12)

- [Hill–Hopkins–Ravenel, arXiv 0908.3724](https://arxiv.org/abs/0908.3724) (Annals 2016): Kervaire invariant one elements exist only in dimensions ≤ 126; framed manifolds of Kervaire invariant one exist only in 2, 6, 14, 30, 62 and possibly 126.
- [Lin–Wang–Xu, arXiv 2412.10879](https://arxiv.org/abs/2412.10879) (2024): h₆² is a permanent cycle in the Adams spectral sequence, so they exist in dimension 126. Combined statement: exactly in dimensions 2, 6, 14, 30, 62, 126. Check the publication status before citing it as refereed.
- Consequence: treat "is θ₆ ∈ π₁₂₆ˢ realized" as answered (yes, Lin–Wang–Xu); do not route a problem through the open case.

## Equivalence and detection theorems with their hypotheses

| Theorem (Hatcher, [Algebraic Topology](https://pi.math.cornell.edu/~hatcher/AT/ATpage.html), Ch. 4) | Hypotheses that matter | Witness when dropped |
|---|---|---|
| Whitehead: weak equivalence ⇒ homotopy equivalence | Both spaces CW (or homotopy-equivalent to CW) | Warsaw circle: simply connected, not contractible ([π-Base S000205](https://topology.pi-base.org/spaces/S000205)); every π_n vanishes ([Wikipedia, Shape theory § Warsaw circle](https://en.wikipedia.org/wiki/Shape_theory_(mathematics)#Warsaw_circle)) because a sphere's image cannot run around the limit arc, so the map to a point is a weak equivalence |
| Homology Whitehead: H_*-iso ⇒ homotopy equivalence | Both simply connected CW, map induces the iso | An acyclic non-simply-connected complex (Poincaré homology sphere minus a point) is not contractible |
| Hurewicz: π_n ≅ H_n for the first nonvanishing degree | (n−1)-connected, n ≥ 2; for n = 1, H₁ = π₁^{ab} only | |
| Cellular approximation, CW pairs | Maps between CW complexes | Point-set spaces: use `point-set-and-continuum` |

- A map that is an isomorphism on all homotopy groups of simply connected spaces but where only homology was checked: run Hurewicz inductively; H_* iso alone suffices only under the homology-Whitehead hypotheses.
- A fibration long exact sequence needs a Serre (or Hurewicz) fibration; a quotient map with homeomorphic fibers need not be one. Check local triviality or the homotopy lifting property, not fibers.

## Obstruction theory, characteristic classes, K-theory as invariants

- Extending a map X^{(n)} → Y over the (n+1)-skeleton, Y (n−1)-connected and simple: obstruction cocycle in H^{n+1}(X; π_n Y). Vanishing of the primary class is necessary; secondary obstructions live in a quotient of H^{n+2}(X; π_{n+1}Y) by indeterminacy, and the first nonzero obstruction can be ambiguous. Report which obstruction stage an argument controls.
- Stiefel–Whitney classes from F₂ cohomology: Wu class v from Sq on H^*(M; F₂), then w = Sq(v); `homology-computation` has the Sage call and the CP² example (not spin).
- Pontryagin numbers and signature (Hirzebruch) obstruct cobordism and smooth structures on given homotopy types; Chern classes of a complex structure need an actual structure, not a cohomology class of the right degree.
- Topological K-theory: Adams operations ψ^k detect Hopf invariant one only in dimensions 1, 2, 4, 8 (Adams 1960; Adams–Atiyah K-theory proof, in Hatcher's [VBKT](https://pi.math.cornell.edu/~hatcher/VBKT/VBpage.html)). Use K-theory when cohomology operations are too weak (vector fields on spheres, immersions of projective spaces).

## Rational homotopy: Sullivan models in Sage

Rationally a simply connected space of finite type is determined by its minimal Sullivan model; π_n ⊗ Q is dual to the degree-n indecomposables. Survey: [Hess, arXiv math/0604626](https://arxiv.org/abs/math/0604626).

```sage
sage: A.<x,y> = GradedCommutativeAlgebra(QQ, degrees=(2,3)); B = A.cdg_algebra({y: x^2})   # model of S^2
sage: [B.cohomology(i).dimension() for i in range(6)]
[1, 0, 1, 0, 0, 0]
sage: B.minimal_model(5)      # morphism from <x2_0, y3_0 | d y3_0 = x2_0^2> to B
sage: B.is_formal(3)
True
sage: C.<a,b,c> = GradedCommutativeAlgebra(QQ, degrees=(1,1,1)); H = C.cdg_algebra({c: a*b})  # Heisenberg nilmanifold
sage: [H.cohomology(i).dimension() for i in range(4)], H.is_formal(2)
([1, 2, 2, 1], False)
```

- `is_formal(i)` decides i-formality using numerical criteria (Sage cites [Man2019]); "it could happen that the used criteria can not determine the formality. In that case, an error is raised" (Sage 10.10 docstring). An error is no answer, not "non-formal".
- `minimal_model(i)` is an i-quasi-isomorphism; raise `max_iterations` (default 3) or pass `partial_result=True` when it stops. A truncated model proves statements only through degree i.
- Non-simply-connected spaces: Sullivan models capture the nilpotent completion; a model of a space with nonnilpotent π₁ action says nothing about π₁ beyond its Malcev completion.
- Formality obstructions: nonvanishing Massey products (the Heisenberg nilmanifold has one); compact Kähler manifolds are formal (Deligne–Griffiths–Morgan–Sullivan), so a nonvanishing Massey product rules out a Kähler structure.
