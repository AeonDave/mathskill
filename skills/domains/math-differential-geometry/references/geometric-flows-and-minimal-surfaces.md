# Geometric flows, minimal surfaces, harmonic maps, canonical metrics

## Ricci flow: what is proved and where
- Perelman's three preprints: the W-entropy and its consequences (no nontrivial breathers, κ-noncollapsing; [math/0211159](https://arxiv.org/abs/math/0211159)), Ricci flow with surgery in dimension 3 ([math/0303109](https://arxiv.org/abs/math/0303109)), finite extinction when the prime decomposition has no aspherical factor ([math/0307245](https://arxiv.org/abs/math/0307245)). Poincaré needs the first two plus extinction; geometrization also needs the collapsing theorem, which math/0303109 explicitly defers to a separate paper. Cite a complete written proof for that step: [Kleiner–Lott, math/0605667](https://arxiv.org/abs/math/0605667) cover both papers.
- Canonical flow through singularities in 3D: unique and continuous in the initial metric, a limit of surgery flows ([Bamler–Kleiner, arXiv:1709.04122](https://arxiv.org/abs/1709.04122), 2017). Use it instead of surgery parameters when a statement must not depend on choices.
- Sphere theorems by flow: pointwise 1/4-pinched ⇒ space form (Brendle–Schoen; hypotheses in `curvature-and-comparison.md`).
- Beyond dimension 3 there is no general surgery theory; available continuations need curvature conditions such as positive isotropic curvature. Do not transplant 3D canonical-neighbourhood arguments to n ≥ 4.
- 3-manifold consequences (geometrization, recognition) belong to `math-low-dimensional-topology`; analytic estimates (Shi, maximum principles) to `math-partial-differential-equations`.

## Mean curvature flow
- Classical: convex closed hypersurfaces in R^{n+1}, n ≥ 2, shrink to a round point (Huisken 1984); embedded closed plane curves become convex and round (Gage–Hamilton, Grayson). Embeddedness is needed for Grayson; immersed curves can form cusps.
- Generic singularities: shrinking spheres, cylinders and planes are the only entropy-stable self-shrinkers ([Colding–Minicozzi, arXiv:0908.3788](https://arxiv.org/abs/0908.3788), Annals 2012). This identifies the generic models; it does not by itself prove that generic flows avoid the others.
- Genericity in R³, chain of results: generic closed surfaces avoid asymptotically conical and non-spherical compact singularities ([CCMS, arXiv:2003.14344](https://arxiv.org/abs/2003.14344), 2020); generic flows avoid multiplicity-one tangent flows other than round spheres and cylinders ([CCS, arXiv:2302.08409](https://arxiv.org/abs/2302.08409), 2023); every blow-up limit of a surface flow in R³ has multiplicity one ([Bamler–Kleiner, arXiv:2312.02106](https://arxiv.org/abs/2312.02106), 2023). Together, per the Bamler–Kleiner abstract: a flow from a generic embedded closed surface in R³ meets only spherical and cylindrical singularities, and the level-set flow of an embedded 2-sphere does not fatten. Check publication status of the 2023 preprints before citing as refereed (as of 2026-12-09).
- Higher dimensions: genericity is known under entropy bounds, e.g. closed hypersurfaces in R⁴ with entropy ≤ λ(S¹ × R²) ([CCMS, arXiv:2102.11978](https://arxiv.org/abs/2102.11978), 2021). Without such a bound, multiplicity one and generic regularity in R^{n+1}, n ≥ 3, are not established: re-check.

## Minimal hypersurfaces
| Question | Result and hypotheses | Source |
|---|---|---|
| Existence in a closed manifold | Almgren–Pitts min-max: a closed embedded minimal hypersurface, smooth when 3 ≤ dim M ≤ 7 (Pitts; Schoen–Simon); singular set of codimension ≥ 7 otherwise | standard; regularity threshold is the Simons cone |
| Infinitely many (Yau 1982) | Every closed M with 3 ≤ dim M ≤ 7 | [Song, arXiv:1806.08816](https://arxiv.org/abs/1806.08816), 2018 |
| Density | For C^∞-generic metrics, 3 ≤ dim M ≤ 7, the union of closed embedded minimal hypersurfaces is dense | [Irie–Marques–Neves, arXiv:1710.10752](https://arxiv.org/abs/1710.10752), 2017 |
| Multiplicity of min-max | Bumpy metrics, 3 ≤ dim M ≤ 7: min-max hypersurfaces for the volume spectrum are two-sided with multiplicity one | [Zhou, arXiv:1901.01173](https://arxiv.org/abs/1901.01173), 2019 |
| Bumpiness needed | There are non-bumpy metrics on S^{n+1}, 2 ≤ n ≤ 6, for which the two-parameter min-max varifold must be a multiplicity-two minimal sphere (examples, not a universal statement) | [Wang–Zhou, arXiv:2201.06154](https://arxiv.org/abs/2201.06154), abstract, 2022 |
| Willmore | Every immersed torus in R³ has ∫H² ≥ 2π² (H the mean of principal curvatures) | [Marques–Neves, arXiv:1202.6036](https://arxiv.org/abs/1202.6036), 2012 |

- Dimension ≥ 8 versions of Song and Irie–Marques–Neves: do not quote the 3–7 results there; search for the current generic-metric results.
- Plateau: a Jordan curve in R³ bounds an area-minimizing disk (Douglas–Radó), immersed in the interior, embedded when the curve lies on the boundary of a convex body (Meeks–Yau). In higher codimension use integral currents (Federer–Fleming); interior singular sets of area-minimizing m-currents have dimension ≤ m − 2 (Almgren), and complex curves show this is sharp.

## Harmonic maps
- Target compact with sec ≤ 0: the heat flow exists for all time and converges, so every homotopy class has a harmonic representative (Eells–Sampson 1964); unique in the class when the target has sec < 0 and the image is not a point or closed geodesic (Hartman).
- Without the curvature sign, energy concentrates: in dimension 2 Sacks–Uhlenbeck bubbling produces harmonic spheres, and the flow can blow up in finite time. Check π₂ of the target before expecting a minimizer in a homotopy class.

## Yamabe problem
- Every closed (M^n, g), n ≥ 3, has a constant scalar curvature metric in its conformal class (Yamabe, Trudinger, Aubin, Schoen 1984; Schoen's case uses the positive mass theorem).
- Compactness of the solution set: fails for n ≥ 52 ([Brendle, arXiv:0905.3840](https://arxiv.org/abs/0905.3840)) and 25 ≤ n ≤ 51 ([Brendle–Marques, arXiv:0905.3841](https://arxiv.org/abs/0905.3841)); for n ≤ 24 the Khuri–Marques–Schoen Weyl-vanishing theorem (JDG 81, 2009) gives compactness once combined with the positive mass theorem ([Brendle–Marques, arXiv:0905.3841](https://arxiv.org/abs/0905.3841), §1); without spin that theorem in dimensions ≥ 8 rests on the Schoen–Yau preprint cited in `curvature-and-comparison.md`. The round sphere is always excluded (its solution set is noncompact by conformal invariance).

## Einstein, Kähler–Einstein, cscK
- c₁ < 0: a unique Kähler–Einstein metric (Aubin, Yau). c₁ = 0: a unique Ricci-flat metric in each Kähler class (Yau, Calabi conjecture).
- Fano: KE exists iff K-polystable ([Chen–Donaldson–Sun, arXiv:1211.4566](https://arxiv.org/abs/1211.4566), [III: arXiv:1302.0282](https://arxiv.org/abs/1302.0282); Tian independently). Cheap obstructions first: Matsushima (Aut must be reductive), Futaki invariant zero.
- Toric Fano: KE iff the barycenter of the anticanonical moment polytope is the origin (Wang–Zhu 2004). This is an exact rational computation:

```python
from fractions import Fraction as Fr
def barycenter(P):
    """Centroid of a convex polygon given by counterclockwise vertices (exact)."""
    A = cx = cy = Fr(0)
    for (x0, y0), (x1, y1) in zip(P, P[1:] + P[:1]):
        c = Fr(x0*y1 - x1*y0); A += c; cx += (x0 + x1)*c; cy += (y0 + y1)*c
    return (cx/(3*A), cy/(3*A))
CP2     = [(-1, -1), (2, -1), (-1, 2)]
CP2_bl1 = [(-1, -1), (1, -1), (1, 0), (-1, 2)]                    # one-point blow-up
CP2_bl3 = [(-1, 0), (0, -1), (1, -1), (1, 0), (0, 1), (-1, 1)]    # three-point blow-up
assert barycenter(CP2) == (0, 0) and barycenter(CP2_bl3) == (0, 0)
assert barycenter(CP2_bl1) == (Fr(-1, 6), Fr(1, 12))              # no KE metric
```

- cscK beyond Fano: with discrete automorphism group, cscK exists iff the Mabuchi K-energy is proper, confirming Donaldson's geodesic-ray conjecture ([Chen–Cheng, arXiv:1801.00656](https://arxiv.org/abs/1801.00656), 2018). The uniform Yau–Tian–Donaldson conjecture for cscK is reduced to the Boucksom–Jonsson regularization conjecture ([Li, arXiv:2001.01366](https://arxiv.org/abs/2001.01366), 2020). As of 2026-12-09 treat YTD for general polarizations as open unless a newer source settles it.
- Real Einstein metrics in dimension 4: Hitchin–Thorpe (`curvature-and-comparison.md`) is the first test.
