# Hyperbolicity, cube complexes, splittings, small cancellation, random groups

## Hyperbolic groups: which definition to use for which proof

For a finitely presented group these are equivalent; pick the one the evidence gives you.

| You can show | Gives hyperbolicity because | Use it when |
|---|---|---|
| Linear Dehn function (every null-homotopic word w bounds a van Kampen diagram with ≤ C\|w\| cells) | Finite presentation + linear isoperimetric inequality ⇔ hyperbolic | A curvature or small cancellation argument on diagrams |
| A Dehn algorithm (a finite list u→v, \|v\| < \|u\|, reducing every nontrivial word representing 1) | For finite presentations, Dehn algorithm ⇔ hyperbolic ([Holt et al. 2020, §1](https://arxiv.org/abs/1905.09770)) | A presentation satisfying C'(1/6) or C'(1/4)–T(4) |
| Proper cocompact action on a δ-hyperbolic geodesic space | Švarc–Milnor: the group is QI to the space | Fundamental group of a closed negatively curved manifold, a locally CAT(−1) complex |
| Slim triangles in the Cayley graph | Definition | Rarely directly; use the above |

What hyperbolicity buys, as a decision tool:
- Word problem by Dehn's algorithm in linear time; conjugacy problem solvable.
- Isomorphism problem solvable for all hyperbolic groups, torsion allowed, with a relative version for groups with peripheral structures and a uniform solution of Whitehead's orbit problem under Aut(G) ([Dahmani–Guirardel, GAFA 21 (2011), arXiv:1002.2590](https://arxiv.org/abs/1002.2590), abstract). The torsion-free case is Sela's. These are existence theorems: no implementation decides isomorphism of two hyperbolic presentations in practice.
- Hyperbolicity is not decidable from a presentation ([Holt et al.](https://arxiv.org/abs/1905.09770), first line of the abstract). Every practical test is one-sided: see `computation-in-ggt.md`.

Not hyperbolic, by an obstruction you can check: a subgroup ℤ² (hyperbolic groups contain no ℤ², so any group with a ℤ² subgroup fails), a Baumslag–Solitar subgroup, an infinite torsion subgroup, an element of infinite order whose centralizer is not virtually cyclic.

## Relative and acylindrical hyperbolicity

| Class | Defining action | Use | Source |
|---|---|---|---|
| Relatively hyperbolic (G, {P_i}) | G acts on a hyperbolic space with the P_i as parabolic (cusp) stabilizers; equivalently the cusped space is hyperbolic | Fundamental groups of finite-volume hyperbolic manifolds (P_i = cusp groups), free products, limit groups. Isomorphism problem: relative version in Dahmani–Guirardel | [Dahmani–Guirardel](https://arxiv.org/abs/1002.2590) |
| Acylindrically hyperbolic | Non-elementary acylindrical action on some hyperbolic space | Equivalent to Hamenstädt's C_geom, to Bestvina–Fujiwara's weakly properly discontinuous actions, and to having a proper infinite hyperbolically embedded subgroup | [Osin, arXiv:1304.1246](https://arxiv.org/abs/1304.1246), abstract |

- Osin Thm 1.1 (trichotomy): a group acting acylindrically on a hyperbolic space has bounded orbits, or is virtually cyclic with a loxodromic, or has infinitely many independent loxodromics. No parabolic actions, and every element is elliptic or loxodromic.
- Examples listed by Osin (§1): non-elementary hyperbolic and relatively hyperbolic groups, all but finitely many mapping class groups of punctured closed surfaces, Out(F_n) for n ≥ 2, directly indecomposable RAAGs, one-relator groups with at least 3 generators, most 3-manifold groups. Use this list before building an action yourself.
- Acylindrical hyperbolicity is far weaker than hyperbolicity: it gives no solution to the word problem and no finite presentability.

## CAT(0) groups and cube complexes

- **Sageev construction.** A codimension-1 subgroup H < G (relative ends e(G,H) > 1), or a system of walls, yields an action of G on a CAT(0) cube complex without a global fixed point ([Sageev, Proc. LMS 71 (1995) 585–617](https://cris.technion.ac.il/en/publications/ends-of-group-pairs-and-non-positively-curved-cube-complexes)). Properness and cocompactness need extra hypotheses (enough quasiconvex codimension-1 subgroups); check them, the construction alone gives neither.
- **Agol's theorem as a tool.** A hyperbolic group acting properly and cocompactly on a CAT(0) cube complex is virtually special; by Haglund–Wise it is then linear (over ℤ) and its quasiconvex subgroups are separable ([Agol, arXiv:1204.2810](https://arxiv.org/abs/1204.2810), abstract; Doc. Math. 2013). Consequence: closed hyperbolic 3-manifolds are virtually Haken and virtually fibred. The chain to run: prove cubulation → conclude residual finiteness, QCERF, ℤ-linearity.
- **Special cube complexes (Haglund–Wise).** Special means the hyperplanes avoid four combinatorial pathologies; the fundamental group then embeds in a right-angled Artin group. Virtually special is what Agol gives; "special" itself is rarely needed.
- CAT(0) alone (no hyperbolicity) gives solvable word and conjugacy problems and at most quadratic Dehn function (Bridson–Haefliger III.Γ), but not residual finiteness: [Burger–Mozes, C. R. Acad. Sci. Paris Sér. I 324 (1997) 747–752](https://people.math.ethz.ch/~burger/pub/1997_Finitely_presented_simple_groups.pdf) construct finitely presented simple groups as lattices in a product of two trees.

## Bass–Serre theory and JSJ

- Ends: a finitely generated group has 0, 1, 2 or infinitely many ends; Stallings: more than one end iff G splits over a finite subgroup (amalgam or HNN). Two ends iff virtually ℤ. Ends are a QI invariant, so a QI to a free product with infinitely many ends forces a finite-subgroup splitting.
- Accessibility: finitely presented groups are accessible (Dunwoody), so iterated splittings over finite groups terminate in one-ended or finite vertex groups. Finitely generated groups need not be.
- **JSJ.** Guirardel–Levitt: JSJ decompositions exist for every finitely presented group with no hypothesis on edge groups; there is no preferred one, the invariant object is the JSJ deformation space; with slender edge groups flexible vertices are quadratically hanging (2-orbifold) ([Astérisque 395 (2017), arXiv:1602.05139](https://arxiv.org/abs/1602.05139), abstract). For a one-ended hyperbolic group the cyclic JSJ is canonical (Bowditch, [Acta Math. 180 (1998) 145–186](https://doi.org/10.1007/BF02392898), from local cut points of the boundary); this is the input to Sela's and Dahmani–Guirardel's isomorphism algorithms.
- Quote a JSJ with its edge-group class (cyclic, abelian, slender, over a given family): the decomposition depends on it.

## Small cancellation: exact statements

Notation: R* is the symmetrized closure (all cyclic conjugates of the relators and their inverses, cyclically reduced). A piece is a common prefix of two distinct elements of R*.

| Condition | Meaning | Conclusion for a finite presentation |
|---|---|---|
| C'(λ) | every piece p starting r ∈ R* has \|p\| < λ\|r\| (strict) | λ ≤ 1/6: Dehn algorithm, so hyperbolic |
| C(p) | no element of R* is a product of fewer than p pieces | Non-metric conditions alone are not enough: ℤ² is C(4)–T(4) |
| T(q) | no cycle of length 3 ≤ ℓ < q in the "link" of relators | combined with C(p) below |
| C'(1/4)–T(4) | both | Dehn algorithm, so hyperbolic |

Source for the two Dehn-algorithm rows: Lyndon–Schupp, Ch. V, Thm 4.4, as quoted in [Holt et al. §1](https://arxiv.org/abs/1905.09770) ("C'(λ) for λ ≤ 1/6, or T(4) together with C'(λ) for λ ≤ 1/4, have Dehn algorithms"; finite presentation then implies hyperbolic).

Discriminating example: ℤ² = ⟨a,b | aba⁻¹b⁻¹⟩ has every piece of length exactly 1 = \|r\|/4. It satisfies C(4)–T(4) and C'(1/3), fails C'(1/4) by strictness, and is not hyperbolic. A genus-g ≥ 2 surface relator [a₁,b₁]…[a_g,b_g] has pieces of length 1 out of 4g, so it is C'(λ) for every λ > 1/(4g), in particular C'(1/6), and hyperbolic. Run the checker in `computation-in-ggt.md` rather than eyeballing pieces: missing the inverse relators or a cyclic conjugate is the usual error. Short relators x^n defeat metric small cancellation; use the pregroup method there instead.

## Random groups

- **Gromov density model** (as stated in [Ollivier, Sharp phase transition theorems…, Thm 1, arXiv:math/0301187](https://arxiv.org/abs/math/0301187); GAFA 2004): m ≥ 2 generators, (2m−1)^{dℓ} uniformly random cyclically reduced relators of length ℓ. If d < 1/2, the group is infinite hyperbolic with probability → 1 as ℓ → ∞; if d > 1/2, it is {e} or ℤ/2 with probability → 1. Gromov's original proof had a gap (repeated relators in a diagram); Ollivier gives a complete proof (§2).
- Ollivier, same introduction: for d < 1/12 the relators are C'(1/6) w.h.p.; for d > 1/12 the relators are far from small cancellation, so hyperbolicity in 1/12 < d < 1/2 needs the isoperimetric-inequality argument, not C'(1/6). Żuk: density > 1/3 gives property (T) (GAFA 13 (2003), cited there).
- The critical density depends on the model (random quotients of a hyperbolic group, plain vs reduced words, square or triangular model); Ollivier's paper computes it via cogrowth. Do not transfer 1/2 to another model.
- A density statement is about the limit of proportions; it certifies nothing about the group you hold. For a specific presentation, check C'(1/6) or run the hyperbolicity tester.
