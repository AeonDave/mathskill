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

(Lab, Regina 7.4, under a second. `regina.Example4.cp2().intersectionForm()` prints `Odd, rank = 1, sig = 1: [[ 1 ]]`.) This certifies the form of the triangulated manifold, not a smooth structure: a triangulated 4-manifold is PL, hence smoothable, and the computation never distinguishes smooth structures.

## Status, as of 2026-12 (re-check each before citing)
- Smooth 4-dimensional Poincaré conjecture (every homotopy 4-sphere is diffeomorphic to S⁴): open. [Manolescu–Piccirillo 2021](https://arxiv.org/abs/2102.04391) found 5 topologically slice knots such that if any were slice there would be an exotic S⁴ (via knots sharing a 0-surgery); [Dunfield–Lipshitz–Schuetz 2023](https://arxiv.org/abs/2312.09114) test them with refined s-invariants. Check each candidate's current status.
- Smallest known exotic closed simply connected manifolds: CP²#2(−CP²) ([Akhmedov–Park 2007](https://arxiv.org/abs/math/0701829), irreducible symplectic and infinitely many non-symplectic structures), CP²#3(−CP²) ([Akhmedov–Park 2007](https://arxiv.org/abs/math/0701664)), S²×S² ([Akhmedov–Park 2010](https://arxiv.org/abs/1005.3346)). No exotic structure is known on S⁴, CP² or CP²#(−CP²) (as of these sources; re-check, the area moves: Akhmedov posted further exotic constructions in 2026).
- Exotic R⁴ exist (Freedman plus Donaldson); in dimension ≠ 4, Rⁿ has a unique smooth structure.
- Triangulation: the analogous high-dimensional question was settled by [Manolescu 2013](https://arxiv.org/abs/1303.2354) via Pin(2)-equivariant SW Floer homology (non-triangulable manifolds in every dimension ≥ 5, with Galewski–Stern and Matumoto).
- Problem lists: Kirby, *Problems in Low-Dimensional Topology* (1997, 380 pages, PostScript on [Kirby's page](https://math.berkeley.edu/~kirby/)); problem numbers there (e.g. 1.69(B), now answered by Brittenham–Hermiller 2025) are the standard citation keys.

## Computation: what can be verified
- Kirby calculus: a sequence of handle slides, cancellations and blow-ups is a certificate of diffeomorphism; there is no algorithm to find one, and homeomorphism of closed 4-manifolds is undecidable in general because any finitely presented group is a 4-manifold π₁ (Markov). Check a claimed move sequence by recomputing the linking matrix (intersection form) and π₁ presentation after each move; equality of these at the end certifies only homeomorphism-level data in the simply connected case.
- Boundary checks: the boundary of a Kirby diagram is a surgery diagram of a 3-manifold; build it in SnapPy (`Manifold` from the link, then `dehn_fill` with the framings) and identify it as in `three-manifolds.md`. Recompute framings from the diagram (writhe and linking numbers) rather than copying labels.
- Trisections ([Gay–Kirby 2012](https://arxiv.org/abs/1205.1565)): every smooth closed oriented connected 4-manifold has one, unique up to stabilization. A trisection diagram (three cut systems on a surface) is combinatorial input; check each pair is a Heegaard diagram of #ᵏ S¹×S² (for example by building the 3-manifold and calling Regina `summands()`).
- Regina `Triangulation4`: `homology()`, `intersectionForm()`, `eulerCharTri()` (CP² → 3) and isomorphism signatures are exact for the PL manifold.
- Seiberg–Witten and Heegaard Floer 4-manifold invariants have no general-purpose software; compute them by hand from structure (Kähler/symplectic, knot surgery formula, gluing formulas) and state which formula and hypotheses (b₂⁺ > 1, simple type) are used.
