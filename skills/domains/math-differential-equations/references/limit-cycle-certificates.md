# Certify limit cycles at fixed coefficients

## Which upper bound matches the input?

Count distinct isolated images of nonconstant periodic solutions. At a centre, infinitely many nested periodic orbits can contribute zero.

- [Uniform-boundedness manuscript (2026), main theorem](https://github.com/openai/math/blob/0a7d702ba75d/preprints/uniform-bounds-for-planar-polynomial-limit-cycles-September-24-2026/build/sections/01-introduction.tex#L3-L21). For each degree d, one finite bound over **all** real planar polynomial fields of degree ≤ d, including unbounded coefficient families. This claim supplies no value for H(2).
- [Quintic Liénard target](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/QuinticLienard.lean#L9-L41). At most two for x′ = y−F(x), y′ = −x, deg F ≤ 5. The scalar form x″ + F′(x)x′ + x = 0 admits **quartic** damping. A quintic damping term or a nonlinear restoring force falls outside. If the restoring term is ω²x with ω > 0, rescale time by ω and divide the damping by ω first. A constant of integration in F only translates y.
- For a proposed general **lower** bound compare [Qin–Sun (2026), Theorem 1.1](https://arxiv.org/html/2610.12218#S1) at d = 4·3ʳ−5, r ≥ 2. Their count 4r²·3^(2r−2)−(3ʳ−1)² gives order at least d²(log d)² by monotonicity between consecutive degrees. A lower bound in a special class may still improve that class.

## A rational certificate for two cycles, including a non-odd primitive

The [one-turn energy computation](https://github.com/openai/math/blob/0a7d702ba75d/preprints/two-limit-cycles-for-quintic-lienard-systems-September-24-2026/build/sections/sharpness.tex#L11-L61) gives simple roots at zero perturbation after dividing out the parameter. To certify a **specified** nonzero ε use a radius error bound. This lower test works in any polynomial degree.

Write F = ε f, f(x) = Σ_{j≥1} aⱼ xʲ. Set x = r sin θ, y = r cos θ and return to θ = 0 mod 2π from radius s. Then

    ṙ = −ε sin θ f(x)                 θ̇ = 1 − ε cos θ f(x)/r.

For 0 < r ≤ R put B = Σ |aⱼ| R^(j−1), L = Σ j |aⱼ| R^(j−1), η = εB/2 with ε > 0. Then |f(x)| ≤ rB|sin θ|, |f′(x)| ≤ L and |θ̇−1| ≤ η. If η < 1 set

    C = εRB/(1−η),     U(θ) = ∫₀^θ sin² v dv,     H = (22/7) C.

Since |dr/dθ| ≤ C sin² θ, |r(θ)−s| ≤ C U(θ) ≤ πC. If s stays farther than H from both boundaries this rules out a first exit during the turn.

Divide the return displacement P(s)−s by πε. Replacing r by s in the numerator of dr/dθ and θ̇ by 1 in the denominator gives

    A(s) = −Σ_{j odd} aⱼ sʲ C(j+1,(j+1)/2) / 2ʲ,
    |(P(s)−s)/(πε) − A(s)| ≤ (LH/2 + η RB)/(1−η).

Indeed |f(r sin θ)−f(s sin θ)| ≤ LC U(θ)|sin θ|. Use the even sine moments and ∫₀^{2π} U sin² θ dθ = π²/2. Even powers disappear from A but can dominate the error. A zero output means unresolved. Reduce R while keeping the margin before decreasing ε.

**Stability at a fixed point.** By [Teschl, Corollary 12.5 and Liouville’s formula](https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf#page=329), P′(s) = exp(−ε ∫ f′(x(t)) dt) there. Bound the time integral divided by **2π** by comparing with the angular mean J(s) of f′(s sin θ). Set M = Σ_{j≥2} j(j−1)|aⱼ| R^(j−2). The absolute error is at most

    δ = (MC + ηL)/(1−η).

The numerator error before division is bounded by MC U(θ)|sin θ|. Its angular average is at most MC since U(θ)+U(2π−θ) = π. Enclose J over a whole sign bracket. If J > δ throughout, every fixed point crosses the diagonal downwards and is attracting. If J < −δ all cross upwards and repel. Either strict test gives uniqueness within a bracket of opposite endpoint signs.

Run with assertions enabled and integer or rational data.

```python
from fractions import Fraction as Q
from math import comb

def certify(a, samples, R, eps):
    # a[j-1] multiplies x^j, no constant. Use exact positive radii.
    R, eps = Q(R), Q(eps)
    terms = [(j, Q(c)) for j,c in enumerate(a,1)]
    S = list(map(Q,samples))
    assert S and eps > 0 and R > 0 and all(r<s for r,s in zip(S,S[1:]))
    B = sum(abs(c)*R**(j-1) for j,c in terms)
    L = sum(j*abs(c)*R**(j-1) for j,c in terms)
    eta = eps*B/2
    assert eta < 1
    C = eps*R*B/(1-eta)
    H = Q(22,7)*C  # π < 22/7
    assert H < min(S[0],R-S[-1])
    err = (L*H/2+eta*R*B)/(1-eta)
    def mean(s):
        return -sum(c*s**j*comb(j+1,(j+1)//2)/2**j for j,c in terms if j%2)
    M = sum(j*(j-1)*abs(c)*R**(j-2) for j,c in terms if j>1)
    delta = (M*C+eta*L)/(1-eta)
    return [int(mean(s)>err)-int(mean(s)<-err) for s in S], delta

a = (45,15,-80,0,24)
r = [Q(n,10) for n in (9,11,16,18)]
eps = Q(1,10**6)
assert certify(a,r,3,eps)[0] == [0]*4
signs, delta = certify(a,r,Q(19,10),eps)
assert signs == [-1,1,1,-1] and delta < 8
def J(s):
    return 45-120*s**2+45*s**4
assert 3*r[1]**2 < 4 < 3*r[2]**2 and J(r[0]) < -delta and J(r[2]) > delta
assert certify((0,),r,3,eps)[0] == [0]*4
b = (-36,2,Q(196,3),0,Q(-112,5),0,Q(64,35))
assert certify(b,[Q(i,2) for i in (1,3,5,7)],4,Q(1,10**10))[0] == [1,-1,1,-1]
```

For a, A(s) = −15s(s²−1)(s²−3) and J(s) = 45−120s²+45s⁴ decreases up to s² = 4/3 then increases. The tighter box R = 1.9 certifies a repeller in (0.9,1.1) and an attractor in (1.6,1.8) at ε = 10⁻⁶. No upper theorem is needed.

For b, A(s) = −s(s²−1)(s²−4)(s²−9) gives at least **three** cycles in degree seven. Even without the multiplier test, the margin holds between all samples. The scalar return is increasing by uniqueness, analytic by [Teschl, Theorem 4.2](https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf#page=124) along the compact turn. Opposite signs imply isolated zeros since the displacement cannot vanish identically. A thin band about a closed polar graph meets the section only near that root. Any periodic orbit contained in it returns since θ̇ ≥ 1−η, and an increasing return has no higher-period points.
