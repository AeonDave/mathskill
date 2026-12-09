# Derived and higher categories as tools

Stacks tags checked 2026-12-09; Macaulay2 1.26.11 runs from the same date.

## Choosing the framework

| Need | Use | Why the weaker framework fails |
|---|---|---|
| Ext, Tor, long exact sequences, Hom_D(M, N[i]) = Ext^i ([Stacks 06XP](https://stacks.math.columbia.edu/tag/06XP)) | Triangulated derived category D(A) | Enough |
| Derived functor between bounded-below complexes | Injective resolutions, or a class of F-acyclics with the property of [Stacks 06XN](https://stacks.math.columbia.edu/tag/06XN) | Enough |
| Same on unbounded complexes | K-injective / K-flat / K-projective resolutions (Spaltenstein, [Compositio 65, 1988](http://www.numdam.org/item/CM_1988__65_2_121_0/)) | Termwise injective resolutions are not K-injective |
| Cones of maps of diagrams, gluing, limits of objects, functor categories, Fourier–Mukai kernels, Hochschild invariants | dg enhancement or stable ∞-category (Lurie, *Higher Algebra*; [HTT](https://arxiv.org/abs/math/0608040)) | Triangulated cones are unique only up to non-unique isomorphism |
| Functors D(X) → D(Y) as bimodules/kernels | Derived Morita theory of dg categories ([Toën 2004](https://arxiv.org/abs/math/0408337)): mapping spaces are nerves of bimodule categories | The triangulated category does not see the functor's kernel |

## The cone trap

- TR3 ([Stacks 05QK](https://stacks.math.columbia.edu/tag/05QK)) gives *a* morphism of triangles extending a commutative square, not a unique one. Consequences: there is no functor "cone" from the arrow category to D; a diagram of objects in D need not lift to a diagram of complexes; a homotopy colimit in a triangulated category (e.g. the Bökstedt–Neeman sequential one) is defined only up to non-canonical isomorphism; "the cone of a natural transformation is a functor" is false in D.
- Two morphisms with isomorphic cones need not be isomorphic as morphisms; a morphism inducing zero on all cohomology need not be zero in D (the class Z/2 → Z/2[1] in D(Z) of 0 → Z/2 → Z/4 → Z/2 → 0 is zero on every H^i and nonzero). Test a vanishing claim in D by computing in Hom(P, I) with resolutions, not on cohomology.
- Work at the chain level (Stacks cone [014E](https://stacks.math.columbia.edu/tag/014E)) or in an enhancement whenever an argument needs a cone of a map of diagrams, a filtered colimit of objects, or an equivariant structure on an object.

## Unbounded complexes

- Every complex over a Grothendieck abelian category has a functorial K-injective resolution with injective terms ([Stacks 079P](https://stacks.math.columbia.edu/tag/079P)); every complex of R-modules has a K-flat resolution by flat modules ([06Y4](https://stacks.math.columbia.edu/tag/06Y4)). Bounded above complexes of flats are K-flat ([064K](https://stacks.math.columbia.edu/tag/064K)); for unbounded ones this fails:

```python
# ... -> Z/4 --2--> Z/4 --2--> Z/4 -> ...: each term projective and injective over Z/4
R = range(4)
ker = {x for x in R if (2 * x) % 4 == 0}
im = {(2 * x) % 4 for x in R}
assert ker == im == {0, 2}                     # acyclic
ker2 = {x for x in range(2) if (2 * x) % 2 == 0}
im2 = {(2 * x) % 2 for x in range(2)}
assert len(ker2) // len(im2) == 2              # after (x) Z/2 every H is Z/2: not K-flat,
                                               # hence not K-projective; dually not K-injective
```

- Products not exact in Ab(X) ([Stacks 0AMH](https://stacks.math.columbia.edu/tag/0AMH)) is why R lim, R Hom and Rf_* on unbounded complexes of sheaves need K-injectives; Spaltenstein built them for sheaves on a ringed space.
- Finite cohomological dimension of F (RⁿF = 0 for some n) is the hypothesis under which unbounded derived functors reduce to bounded ones: then Hⁱ(RF(E)) ≅ Hⁱ(RF(τ≥ b−n+1 E)) for i ≥ b ([Stacks 07K7](https://stacks.math.columbia.edu/tag/07K7); [07K5](https://stacks.math.columbia.edu/tag/07K5) is the section); without it, a truncation argument needs separate justification.

## What a derived equivalence preserves

- Any exact equivalence preserves the Grothendieck group K₀ (defined from triangles), Hom and Ext between corresponding objects, compact objects. For equivalences with a dg kernel: Hochschild (co)homology.
- It does **not** preserve the heart: D^b(A) ≃ D^b(B) does not give A-mod ≃ B-mod (tilting). For varieties, X is recovered from D^b(X) when ω_X or ω_X^{-1} is ample (Bondal–Orlov, [alg-geom/9712029](https://arxiv.org/abs/alg-geom/9712029)); without that hypothesis non-isomorphic derived-equivalent varieties exist, so "D^b(X) ≃ D^b(Y) ⇒ X ≅ Y" is not an argument.
- A t-structure (Beilinson–Bernstein–Deligne, Astérisque 100, 1982, as cited at [nLab](https://ncatlab.org/nlab/show/t-structure)) chooses a heart; perverse sheaves and Bridgeland hearts live in the same D as the standard heart. Name the t-structure before taking cohomology objects.

## Tor and Ext in Macaulay2

```macaulay2
R = QQ[x,y,z]; k = coker vars R; M = R^1/ideal(x*y, x*z);
apply(0..3, i -> rank Tor_i(k, M))          -- (0,0,0,0)  generic rank: zero for torsion modules
apply(0..3, i -> degree Tor_i(k, M))        -- (1,2,1,0)  graded Betti numbers summed
apply(0..3, i -> numgens prune Ext^i(M, R)) -- (0,1,1,0)
betti res M                                 -- (0,{0},0)=>1, (1,{2},2)=>2, (2,{3},3)=>1
ann Ext^2(M, R)                             -- ideal(z,y)
S = ZZ[t]; prune Tor_1(S^1/ideal(2_S), S^1/ideal(2_S))   -- cokernel matrix {{2}}
I = ideal(x^2 - y, x*y - 1);                -- inhomogeneous, 3 points (complete intersection)
betti res I                                 -- 1, 3, 2: NOT minimal
```

- M = R/(x) ∩ (y, z): Ext¹ and Ext² are nonzero and ann Ext² = (y, z) picks out the codimension-2 component (the Eisenbud–Huneke–Vasconcelos approach to equidimensional decomposition: *Direct methods for primary decomposition*, Invent. Math. 110 (1992) 207–235). pdim M = 2 here.
- `Ext^i(M, N)` and `Tor_i` are computed from a free resolution of the first argument; read numbers only after `prune`, and use `degree`/`hilbertPolynomial` for finite-length modules. Results over QQ say nothing about ZZ/p or ZZ.

## Local cohomology and duality

- Local duality ([Stacks 0A84](https://stacks.math.columbia.edu/tag/0A84)): (A, m, κ) Noetherian local with normalized dualizing complex ω•, E the injective hull of κ: RHom(K, ω•)^∧ ≅ RHom(RΓ_m(K), E) for K ∈ D(A). Hypotheses: Noetherian, a dualizing complex exists (e.g. A a quotient of a regular or Gorenstein local ring), and completion on the left. Graded form for R = k[x_1,…,x_n]: H^i_m(M) is the graded k-dual of Ext^{n−i}_R(M, R(−n)) for finitely generated graded M. Check in M2: `(degree Ext^3(k, R^{-3}), degrees Ext^3(k, R^{-3}))` returns `(1, {{0}})`, degree 1 concentrated in degree 0, matching H⁰_m(k) = k.
- Local cohomology with respect to non-maximal I: Macaulay2 `Dmodules`, `localCohom(i, I, M)` over a Weyl algebra:

```macaulay2
needsPackage "Dmodules"; W = makeWA(QQ[a,b]);
localCohom(1, ideal(a), W^1/ideal(da,db))     -- HashTable {1 => cokernel matrix {{a^2, db, -a*da-2}}}
localCohom(2, ideal(a,b), W^1/ideal(da,db))   -- HashTable {2 => cokernel matrix {{-b^2, a^2, -b*db-2, -a*da-2}}}
```
  The output is a D-module presentation (here of H¹_{(a)}(Q[a,b]) and H²_{(a,b)}(Q[a,b])); characteristic 0 only. A package `LocalCohomology` was not available in this install.
- Grothendieck duality for schemes: the right adjoint of Rf_* and upper shriek functors with their hypotheses (proper, Noetherian, separated, finite type) are in [Stacks 0A9D](https://stacks.math.columbia.edu/tag/0A9D) and [0A9Y](https://stacks.math.columbia.edu/tag/0A9Y); Serre duality for proper schemes over fields in [0FVU](https://stacks.math.columbia.edu/tag/0FVU). Sheaf cohomology computations on varieties belong to `math-algebraic-geometry`.
