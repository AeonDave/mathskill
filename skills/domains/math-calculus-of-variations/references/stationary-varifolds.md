# Stationary varifolds at one or several centres

## Classify the first variation before reading a density

Write μ = ‖V‖, θ(a,r) = μ(Bᵣ(a))/(ωₘ rᵐ), with ωₘ the volume of the Euclidean unit m-ball. Work inside the open domain.

- For [Allard regularity in Simon, Chapter 5, (5.1) and Theorem 5.2](https://lwmath.github.io/files/Simon_GMT.pdf#page=151), take a rectifiable m-varifold of density ≥ 1 μ-a.e., a support point a and δV = −H μ **throughout the ball**. Require m < p < ∞, θ(a,r) ≤ 1+δ and r^(1−m/p) ‖H‖_{Lᵖ(μ,Bᵣ)} ≤ δ for sufficiently small δ depending on dimensions and p. The support in a smaller ball is a C^{1,1−m/p} graph.
- At p = ∞ use any finite p > m. The endpoint C^{1,1} conclusion fails. Near zero graph u(x,y) = (x²−y²) log r with r² = x²+y² and u(0)=0. Its gradient is O(r|log r|), its Hessian O(|log r|) and Δu = 4 cos(2θ) off zero. Thus div(∇u/√(1+|∇u|²)) is bounded and the boundary term on a shrinking circle vanishes. Density tends to one, yet ∂ₓu(x,0)/x = 2 log|x| + 1 diverges.
- To catch a missing singular part, give a flat half-plane multiplicity two. At its rim θ = 1 at every scale and the absolutely continuous curvature is zero. But the rim contributes twice the boundary conormal. More generally, half-planes of weights qᵢ with common rim are stationary exactly when Σ qᵢ νᵢ = 0 for their outward conormals, by integration by parts. Three unit weights at 120° pass and have rim density 3/2.
- A multiplicity-two plane is regular. Two distinct planes through a common (m−1)-plane are stationary with the same density two along that axis. They are singular there even at arbitrarily small angle. Dividing by two to invoke Allard violates the density floor away from the axis.

The [October 2026 manuscript, main theorem](https://github.com/openai/math/blob/0a7d702ba75d/preprints/A-Codimension-One-Bound-for-the-Singular-Set-of-a-Stationary-Integral-Varifold-October-5-2026/build/sections/01-introduction.tex#L12-L45) claims dim_H Sing V ≤ m−1 for stationary **integral** m-varifolds in open Euclidean sets, m ≥ 1, any positive codimension. Regular means locally one smooth embedded minimal manifold with constant positive integer multiplicity. The crossing planes saturate the bound. Dimension alone gives neither local finiteness of H^{m−1} nor rectifiability at that exponent.

**Transfer to a round sphere, conditional on that bound.** The [September paper, spherical corollary](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Almost-everywhere-regularity-of-stationary-integral-varifolds-September-23-2026/build/sections/spheres.tex#L3-L62) gives Hᵐ-nullity. For an integral V stationary intrinsically in the unit sphere, cone it on 1 < r < 2 with mass rᵐ dr dμ and tangent span(x,TₓV) at rx. For a test field f x + Y with Y tangential to the sphere the radial terms integrate as ∂ᵣ(rᵐ f) and the remaining term vanishes by spherical stationarity. Radial lines are tangent everywhere on any regular patch by continuity, so slicing transversely recovers the link with multiplicity. Thus the singular set on the annulus is the radial product of the singular link and (1,2). Applying the October claim in dimension m+1 gives dimension ≤ m there. [Slice](https://lwmath.github.io/files/Simon_GMT.pdf#page=55) at exponent m+ε for each ε > 0 (Chapter 2, Theorem 1.10). Almost every radius gives zero H^{m−1+ε} on its slice, hence so does the link by scaling. This yields **dimension ≤ m−1** on the sphere as well.

## Turn several density drops into a quantitative tilt bound

The [independent-centre argument](https://github.com/openai/math/blob/0a7d702ba75d/preprints/A-Codimension-One-Bound-for-the-Singular-Set-of-a-Stationary-Integral-Varifold-October-5-2026/build/sections/02-flat-scales.tex#L119-L153) uses translation invariance in a limit. For finite scales the following covariance calculation tests whether the centres are spread enough to force small tilt. It uses only stationarity.

At centres aᵢ use 0 < rᵢ < Rᵢ with closed outer balls inside the domain, choosing radii whose spheres have zero μ-mass. Take a measurable Ω in the **intersection** of the annuli. For rectifiable stationary V, [Simon, Chapter 4, (3.8)](https://lwmath.github.io/files/Simon_GMT.pdf#page=115) gives, with Nₓ projection normal to TₓV,

    ωₘ Δᵢ = ∫_{annulus i} |Nₓ(x−aᵢ)|² / |x−aᵢ|^(m+2) dμ,
    Δᵢ = θ(aᵢ,Rᵢ) − θ(aᵢ,rᵢ).

Choose probability weights wᵢ, barycentre b and centre covariance G = Σ wᵢ(aᵢ−b)(aᵢ−b)ᵀ. Let λ₁ ≥ … ≥ λ_d be its eigenvalues, L a leading m-plane, τ = Σ_{j>m} λⱼ and g = λₘ−λ_{m+1}. Then

    τ μ(Ω) + g ∫_Ω ‖Nₓ P_L‖²_F dμ ≤ D = ωₘ Σ wᵢ Rᵢ^(m+2) Δᵢ.

Indeed the weighted squared numerator equals |Nₓ(x−b)|² + tr(NₓG). In an eigenbasis put zⱼ = |Nₓ eⱼ|². The trace is Σ λⱼ zⱼ. Since Σ_{j≤m} zⱼ = Σ_{j>m}(1−zⱼ), the trace is at least τ + g Σ_{j≤m} zⱼ. Bound the denominators by Rᵢ^(m+2) and integrate.

- Reject incompatible data if D < τ μ(Ω). With g > 0 and positive mass divide the remainder by g μ(Ω) for the mean squared tilt. For numerical input use an upper bound on D and lower bounds on τ, g and mass. A gap interval containing zero cannot certify this plane.
- A rounded plane needs its own bound. If a symmetric Ĝ with certified eigendecomposition has ‖Ĝ−G‖op ≤ ε, use its leading plane and gap with tail **τ̂−(d−m)ε**. Indeed |tr(Nₓ(Ĝ−G))| ≤ (d−m)ε. Keep a negative corrected tail. For a stationary line with two centres on it all drops vanish. Slightly rotating their rank-one covariance preserves the eigenvalues while introducing nonzero tilt to the new plane.
- On the two crossing planes, every centre on their common axis has Δᵢ = 0 but λₘ = 0. Arbitrarily many such centres do not suffice. Conversely take two parallel 2-planes at z = ±1 and the eight centres (±1,±1,±1). At outer radius below 1 all drops vanish and G = I. No positive-mass common annulus exists. Substituting the union would contradict the valid inequality.

For two planes z = ±k y use four centres off their intersection, inner radius 4, outer radius 7 and Ω the unit ball. Each centre has squared distance 16t to each sheet, t = k²/(1+k²). The ball is inside all annuli by the triangle inequality. Here the exact mean squared tilt is t.

```python
from fractions import Fraction as Q
from itertools import product

# Each sheet z=±k y has squared sine t to the xy-plane.
def tilt(k):
    t = Q(k)**2/(1+Q(k)**2)
    centers = [(x,y,0) for x,y in product((-4,4),repeat=2)]
    G = [[sum(Q(p[i]*p[j],4) for p in centers) for j in range(3)] for i in range(3)]
    assert G == [[16,0,0],[0,16,0],[0,0,0]]
    r,R = 4,7
    assert (r+1)**2 < 32 < (R-1)**2 and 16*t < r*r
    # Density of two disks cut by a ball about any center.
    def density(s):
        return 2*(1-16*t/s**2)
    gap = G[1][1]
    return t, R**4*(density(R)-density(r))/(2*gap)  # mass in B_1 is 2π

assert tilt(0) == (0,0)
t,bound = tilt(Q(1,100))
assert t == Q(1,10001) and t<bound<Q(11,1000)
assert tilt(1)[1]>1
```

The last case is inconclusive. Even a small bound controls mean tilt only. In a height blow-up with amplitude h, dividing by h² can magnify curvature errors of the reference graph. Check [the compensated density comparison](https://github.com/openai/math/blob/0a7d702ba75d/preprints/A-Codimension-One-Bound-for-the-Singular-Set-of-a-Stationary-Integral-Varifold-October-5-2026/build/sections/06b-density-centers.tex#L1-L38) before claiming survival of centres at that normalization.
