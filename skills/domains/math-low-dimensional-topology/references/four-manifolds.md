# 4-manifolds: smooth versus topological, obstructions, exotic structures

## Decision map
| Question | Machinery | What it yields | Where it stops |
|---|---|---|---|
| Are two closed simply connected topological 4-manifolds homeomorphic | Freedman: intersection form plus Kirby–Siebenmann invariant | Complete answer; every unimodular form is realized, by two manifolds if odd, one if even | Says nothing about smooth structures |
| Same for smooth ones | KS = 0 for smooth manifolds, so homeomorphic ⇔ isomorphic forms | Homeomorphism type | Diffeomorphism needs gauge theory |
| Does a definite form occur smoothly | Donaldson's diagonalizability: only ±I | Complete for definite forms | |
| Does an even indefinite form 2pE₈ ⊕ qH occur on a smooth spin manifold | Furuta: q ≥ 2p + 1 (p ≥ 1); [Hopkins–Lin–Shi–Xu 2018](https://arxiv.org/abs/1812.04052), Thm 1.12: for p ≥ 2, q ≥ 2p+2, 2p+3 or 2p+4 according to p mod 8 | Corollary 1.13: b₂ ≥ (10/8)\|σ\| + 4 unless homeomorphic to S⁴, S²×S², K3 | The 11/8 conjecture (q ≥ 3p, i.e. b₂ ≥ (11/8)\|σ\|) is open (re-check); HLSX describe their bound as the limit of current Pin(2)-equivariant methods |
| Are two homeomorphic smooth manifolds diffeomorphic | Seiberg–Witten basic classes; Fintushel–Stern knot surgery relates SW to the Alexander polynomial ([1996](https://arxiv.org/abs/dg-ga/9612014)); Heegaard Floer mixed invariants | Distinct SW ⇒ not diffeomorphic | Equal SW proves nothing |
| Is a knot slice in some homotopy 4-ball / does a 3-manifold bound | d-invariants, τ, s, Pin(2) invariants; `knots-and-invariants.md` | Obstructions | |

The forms above are from [HLSX §1](https://arxiv.org/abs/1812.04052) (Thms 1.2, 1.6, 1.11, 1.12, Cor. 1.13), which states them with sources.

Discriminating example: K3 has b₂ = 22, σ = −16, even form: it meets 11/8 with equality and violates 10/8 + 4 (22 < 24), which is why it is excluded. Regina computes the form from a triangulation:

```python
import regina
q = regina.Example4.k3().intersectionForm()     # 54-pentachoron triangulation
b2, sigma = q.rank(), q.signature()
assert (b2, sigma, q.even()) == (22, -16, True)
assert 8 * b2 >= 11 * abs(sigma)                 # 11/8 holds with equality
assert not 8 * b2 >= 10 * abs(sigma) + 32         # K3 is an excluded case of 10/8 + 4
```

The intersection form certifies only the algebraic data of this triangulation.

## Torus fillings proposed as homotopy four-spheres

The December 2026 [smooth Poincaré declaration](https://github.com/openai/math/blob/0a7d702ba75d/lean/OAI/Geometry/SmoothPoincare.lean#L71-L79) negates [a universal diffeomorphism statement](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/SmoothPoincare.lean#L35-L42). Its [scope note](https://github.com/openai/math/blob/0a7d702ba75d/lean/docs/381.md#scope) distinguishes the argument from the accompanying papers. That target cannot identify a given Kirby diagram or certify a Yamabe invariant.

Extract the following tests from [the marked exterior and its fillings](https://github.com/openai/math/blob/0a7d702ba75d/preprints/The-exact-Yamabe-invariant-of-an-exotic-four-sphere-December-4-2026/build/E-topology.tex#L11-L36). For a connected compact oriented smooth 4-manifold V with boundary a union of three-tori, attach T²×D² to each. In a boundary marking, take the image m_j of the **disk boundary** under the map from the cap to V. It must be primitive. Inverting the gluing map without swapping the markings can kill the wrong slope.

1. Euler characteristic is unchanged since the cap and seam have χ=0. Van Kampen quotients π₁(V) by the normal closure of the meridians, because the boundary surjects on the cap group with that kernel.
2. First compute H₁ integrally. Append all meridian rows to the abelianized presentation and take Smith form. In the [four-boundary example](https://github.com/openai/math/blob/0a7d702ba75d/preprints/The-exact-Yamabe-invariant-of-an-exotic-four-sphere-December-4-2026/build/E-topology.tex#L338-L386) the fiber classes vanish and the base-circle rows are unimodular. Multiplying row j by the base degree d_j leaves a summand Z/d_j, free for d_j=0. Recompute the map for a different exterior. Primitive boundary classes need not have primitive images.
3. When H₁ vanishes, the filled group G is perfect. For an efficient triviality certificate find H≤G normally generating G and a solvable normal subgroup Z with `[H,H]≤Z`. Show conjugation by **each generator and inverse** sends the generators of H into HZ. Then HZ/Z is normal abelian and normally generates G/Z. Perfectness forces G/Z trivial, hence G is solvable and perfect, so trivial. Killing H and simplifying the remaining presentation to the trivial group proves only normal generation.
4. Simple connectivity and χ=2 suffice for the resulting closed 4-manifold to be a homotopy sphere. Duality and universal coefficients give zero middle homology including torsion. Collapsing the complement of an open coordinate ball gives a degree-one map to S⁴ and thus a homology equivalence of simply connected CW types. Smooth distinction still needs a separate obstruction.

**If only inclusions are known**, adapt the [commensuration step](https://github.com/openai/math/blob/0a7d702ba75d/preprints/The-exact-Yamabe-invariant-of-an-exotic-four-sphere-December-4-2026/build/E-topology.tex#L503-L518). Work modulo Z. Suppose the image H is finitely generated abelian, still normally generating, and each generator or its inverse conjugates H into itself. Each inclusion has finite index by equal rank. The conjugations on finite-index subgroups induce a well-defined action on H⊗Q, since compositions agree on a common finite-index subgroup. H acts trivially, hence so does G. Each inclusion now induces the identity on the free quotient and is bijective on finite torsion by injectivity. Thus every inclusion is onto. Without normal generation even a strict finite-index inclusion is possible, as in `t a t⁻¹=a²` acting by doubling and translation on Q.

**Trap for step 3.** In `⟨x,y | x²=y³=(xy)⁵=1⟩` the subgroup generated by x is abelian and normally generates since killing x forces y³=y⁵=1. The group is perfect by the gcd of the abelianized maximal minors, yet a permutation image disproves triviality.

```python
from math import gcd
from sympy.combinatorics import Permutation as P

assert gcd(2*3,2*5,3*5)==1
x,y = P(0,1)(2,3).resize(5), P(0,2,4)
assert x.order()==2 and y.order()==3 and (x*y).order()==5
assert y*x*(~y) not in [x**0,x]
```

## Other structures

- Exotic R⁴ exist (Freedman plus Donaldson); in dimension ≠ 4, Rⁿ has a unique smooth structure.
- Triangulation: the analogous high-dimensional question was settled by [Manolescu 2013](https://arxiv.org/abs/1303.2354) via Pin(2)-equivariant SW Floer homology (non-triangulable manifolds in every dimension ≥ 5, with Galewski–Stern and Matumoto).
- Problem lists: Kirby, *Problems in Low-Dimensional Topology* (1997, 380 pages, PostScript on [Kirby's page](https://math.berkeley.edu/~kirby/)); problem numbers there (e.g. 1.69(B), now answered by Brittenham–Hermiller 2025) are the standard citation keys.

## Computation: what can be verified
- For a diffeomorphism of 4-manifolds, record isotopies, handle slides and justified births or cancellations. Check attaching and belt spheres geometrically. A linking-matrix congruence alone loses knotting. In [Kirby 1978, operation one and Theorem 1](https://www.maths.ed.ac.uk/~v1ranick/papers/kirbycal.pdf#page=1), a split ±1-framed unknot preserves the **surgery boundary** but adds a ±1 summand to the 4-dimensional form. The empty link and a split +1 unknot both give S³, yet their 2-handle traces have b₂=0 and 1. A blow-up followed by a different blow-down needs an independent argument about the fillings.
- Boundary checks: the boundary of a Kirby diagram is a surgery diagram of a 3-manifold; build it in SnapPy (`Manifold` from the link, then `dehn_fill` with the framings) and identify it as in `three-manifolds.md`. Recompute framings from the diagram (writhe and linking numbers) rather than copying labels.
- Trisections ([Gay–Kirby 2012](https://arxiv.org/abs/1205.1565)): every smooth closed oriented connected 4-manifold has one, unique up to stabilization. A trisection diagram (three cut systems on a surface) is combinatorial input; check each pair is a Heegaard diagram of #ᵏ S¹×S² (for example by building the 3-manifold and calling Regina `summands()`).
- Regina `Triangulation4`: `homology()`, `intersectionForm()`, `eulerCharTri()` (CP² → 3) and isomorphism signatures are exact for the PL manifold.
- Seiberg–Witten and Heegaard Floer 4-manifold invariants have no general-purpose software; compute them by hand from structure (Kähler/symplectic, knot surgery formula, gluing formulas) and state which formula and hypotheses (b₂⁺ > 1, simple type) are used.
