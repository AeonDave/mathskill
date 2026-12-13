# Measure and integration: which integral, differentiation, change of variables, dimension, definability

## Choose the integral

| Need | Integral | Exact statement and its edge |
|---|---|---|
| Bounded f on [a,b], piecewise data | Riemann | Riemann integrable iff bounded and the discontinuity set is null (Lebesgue criterion). Witness: Volterra's function V is differentiable with V' bounded but discontinuous on a fat Cantor set of positive measure, so V' is not Riemann integrable ([Volterra's function](https://en.wikipedia.org/wiki/Volterra%27s_function)) |
| Limit theorems, L^p, products | Lebesgue | Equals the absolutely convergent part of the theories below. Improper Riemann integrals such as ∫_0^∞ sin x / x dx exist without Lebesgue integrability |
| ∫_a^b F' = F(b) − F(a) for every everywhere-differentiable F | Henstock–Kurzweil (gauge) | If F is differentiable everywhere, or continuous and differentiable off a countable set, F' is HK integrable with this FTC. f is Lebesgue integrable iff f and \|f\| are HK integrable; Hake's theorem makes improper HK integrals proper on finite intervals ([HK integral](https://en.wikipedia.org/wiki/Henstock%E2%80%93Kurzweil_integral), Bartle 2001 §12.8). The McShane variant equals Lebesgue |
| FTC inside Lebesgue theory | Lebesgue + hypothesis | F differentiable at every point of [a,b] with F' ∈ L¹ gives the FTC (Rudin, *Real and Complex Analysis*, Thm 7.21). F(x) = x² sin(x^{−2}), F(0) = 0, is differentiable everywhere with F' ∉ L¹(0,1): use HK or an improper limit |

The FTC for a.e.-differentiable F holds iff F is absolutely continuous; the Cantor function has F' = 0 a.e. and F(1) − F(0) = 1. F is AC iff it is continuous, of bounded variation and has the Lusin (N) property (maps null sets to null sets) ([Luzin N property](https://en.wikipedia.org/wiki/Luzin_N_property)). A BV function splits as AC part + jump part + singular continuous (Cantor) part; an argument that only uses "F' exists a.e. and is integrable" cannot see the singular part.

## Densities and Radon–Nikodym

- ν ≪ μ has a density dν/dμ when μ is σ-finite (and ν σ-finite for a finite-valued density). Without σ-finiteness of μ it fails: Lebesgue measure is absolutely continuous with respect to counting measure on [0,1] and has no density (a density would equal m(\{x\}) = 0).
- Lebesgue differentiation: for f ∈ L¹_loc(ℝⁿ), averages over balls shrinking to x converge to f(x) a.e.; the same holds for any regular family (bounded eccentricity, Vitali covering). For rectangles of unrestricted eccentricity or orientation, convergence needs more than L¹; that theory (strong maximal function, Kakeya-type sets) is owned by `math-harmonic-analysis`.
- mathlib: `VitaliFamily.ae_tendsto_rnDeriv` gives ρ(a)/μ(a) → `ρ.rnDeriv μ x` for μ-a.e. x along a Vitali family, with `[SecondCountableTopology α] [IsLocallyFiniteMeasure μ]`; Rademacher is `LipschitzWith.ae_differentiableAt` (finite-dimensional spaces, Haar measure); `BoundedVariationOn f s` is the BV predicate (all checked with `#check`, lab 2026-12-09).

## Change of variables with rough maps

- Area formula (Federer 1969, 3.2.3): for Lipschitz f: ℝⁿ → ℝᵐ, n ≤ m, measurable A, ∫_A J f dLⁿ = ∫ #(f^{−1}(y) ∩ A) dHⁿ(y), with J f = √det(Dfᵀ Df) defined a.e. by Rademacher ([area formula](https://en.wikipedia.org/wiki/Area_formula_(geometric_measure_theory))). No injectivity needed: the multiplicity carries it. The coarea formula (n ≥ m) is the dual for slicing.
- mathlib's `MeasureTheory.integral_image_eq_integral_abs_det_fderiv_smul` needs only a measurable set s, `HasFDerivWithinAt f (f' x) s x` at every x ∈ s and `Set.InjOn f s`: no Lipschitz bound and no continuity of f'. Differentiability at every point of s is what forces Lusin (N); a.e. differentiability is not enough (Cantor function).
- Sobolev maps: the formula needs Lusin (N). Continuous W^{1,p} maps with p > n have it; for p = n continuous maps can fail it, and this case is the subject of Martio, *Lebesgue measure and mappings of the Sobolev class W^{1,n}* (Banach Center Publ. 31, 1995, [doi](https://doi.org/10.4064/-31-1-255-262)). Check (N) or injectivity plus degree before applying the formula to a W^{1,n} map.

## Hausdorff dimension

| Bound | Tool | Hypothesis |
|---|---|---|
| Upper | Explicit δ-covers; box-counting dimension ≥ Hausdorff dimension | None; box dimension can be strictly larger (ℚ ∩ [0,1]: box 1, Hausdorff 0) |
| Lower | Mass distribution principle: μ(F) > 0 and μ(U) ≤ C\|U\|^s for all small U ⇒ H^s(F) ≥ μ(F)/C | A measure supported on F; construct it on the natural coding |
| Lower, existence | Frostman: for Borel (indeed analytic) A ⊂ ℝⁿ, H^s(A) > 0 iff a Borel μ with μ(A) > 0 and μ(B(x,r)) ≤ r^s exists; dim A = sup\{s: some μ on A has finite s-energy\} ([Frostman lemma](https://en.wikipedia.org/wiki/Frostman_lemma); closed sets Frostman 1935, Borel sets via Suslin theory) | Borel or analytic A |
| Similarities in ℝᵈ | [Hutchinson, §5.3(1)](https://maths-people.anu.edu.au/~john/Assets/Research%20Papers/fractals_self-similarity.pdf#page=19) gives dimension s and finite positive Hˢ for Σ rᵢˢ = 1. | Exhibit a nonempty open set containing all its images, pairwise disjoint. The closures may touch. |
| Self-similar on the line | Solve Σ \|rᵢ\|ˢ = 1. Without exact overlaps the dimension is min(1,s) for algebraic data. | [Test complete maps and bound entropy](self-similar-measures.md) before inferring the dimension of a measure. |
| Graph of Σₙ≥₀ λⁿ φ(bⁿx) | For b > 1, 1/b < λ < 1 and real analytic one-periodic φ, test for cancellation before using 2 + log_b λ. | [Ren–Shen, integer b](https://arxiv.org/pdf/2007.04312#page=1). [Liu’s 2026 preprint, Main Theorem](https://arxiv.org/pdf/2612.15169#page=2) claims the dichotomy on every nondegenerate interval for real b. |

### Enumerate all exceptional λ for a finite Fourier profile

The [Fourier test, Lemma 2.2](https://arxiv.org/pdf/2612.15169#page=4) groups positive frequencies by their orbits under multiplication by b. If no positive integer power of b is rational, each orbit contains at most one integer and a nonconstant trigonometric polynomial cannot cancel. Otherwise let s be the **least** positive integer with bˢ = u/v rational in reduced form. Then bʲ is rational for an integer j exactly when s divides j. For a supplied power that may not be minimal, remove common p-th powers of u,v whenever p divides the exponent. Replace each positive frequency k repeatedly by kv/u while u divides k. If i replacements give q, add its coefficient times z^(si) to the polynomial for q.

All orbit polynomials must vanish at the **same** z = 1/λ in (1,b). Take their gcd and isolate its real roots. Vanishing kills each infinite tail because its coefficient at qbʲ for large j is λʲ times the corresponding evaluation. Then the graph has dimension 1. For a real profile with sine terms include both real and imaginary parts in the gcd.

```python
from math import gcd
from sympy import Poly, Rational, symbols, QQ, factorint, integer_nthroot

z = symbols("z")
def exceptional(c,u,v,s):
    # Positive frequencies of a nonconstant rational cosine polynomial.
    assert all(type(k) is int for k in (u,v,s))
    assert u>v>0 and gcd(u,v)==1 and s>0
    assert any(c.values()) and all(type(k) is int and k>0 for k in c)
    for p in factorint(s):
        while s%p == 0:
            x,x_ok = integer_nthroot(u,p)
            y,y_ok = integer_nthroot(v,p)
            if not (x_ok and y_ok):
                break
            u,v,s = x,y,s//p
    blocks = {}
    for k,a in c.items():
        i = 0
        while k%u == 0:
            k = k//u*v
            i += s
        blocks[k] = blocks.get(k,0) + a*z**i
    g = Poly(0,z,domain=QQ)
    for f in blocks.values():
        g = g.gcd(Poly(f,z,domain=QQ))
    return g.monic()

c = {1:1, 2:Rational(-9,16)}
assert exceptional(c,2,1,2).real_roots() == [Rational(-4,3),Rational(4,3)]
assert exceptional({**c,3:1},2,1,2).degree()==0
assert exceptional({2:1,3:Rational(-3,4)},3,2,1).eval(Rational(4,3))==0
assert exceptional({1:1,2:Rational(-3,4)},4,1,2).eval(Rational(4,3))==0
```

At b = √2, λ = 3/4 the first example telescopes to cos(2πx) + λ cos(2π√2 x). The surviving frequency 3 after adding a third mode eliminates every exception. Using b² as the base without squaring λ would give a false cancellation test.

## Definability: what needs choice, what is Borel

- A non-Lebesgue-measurable set needs more than ZF + DC: Solovay (1970) built, from an inaccessible cardinal, a model of ZF + DC in which every set of reals is Lebesgue measurable, has the Baire property and the perfect set property; Shelah (1984) showed the inaccessible is necessary for measurability (if every Σ¹₃ set is measurable then ℵ₁ is inaccessible in L) ([Solovay model](https://en.wikipedia.org/wiki/Solovay_model)). Hahn–Banach alone already yields a non-measurable set (Foreman–Wehrung 1991, [Fund. Math. 138](https://doi.org/10.4064/fm-138-1-13-19)), so a "choice-free" argument that invokes Hahn–Banach on L^∞ is not choice-free.
- Projections of Borel sets are analytic and need not be Borel (Suslin, correcting Lebesgue). Analytic sets are universally measurable and have the Baire property; a set that is analytic and coanalytic is Borel (Suslin) ([Analytic set](https://en.wikipedia.org/wiki/Analytic_set)). Consequence for interchanges: x ↦ sup_y f(x,y) for Borel f on a product of Polish spaces has \{sup > c\} = projection of \{f > c\}, hence is universally measurable but need not be Borel measurable. Beyond analytic and coanalytic sets, measurability of projective sets is not settled by ZFC; under large cardinals every set in L(ℝ) is measurable (Shelah–Woodin 1990).
- Lebesgue measurable ≠ Borel, and Lebesgue measurability is not preserved by composition with homeomorphisms. Witness: h(x) = x + c(x) (c the Cantor function) is a homeomorphism [0,1] → [0,2] sending the Cantor set C onto a set of measure 1; take A ⊂ h(C) non-measurable; then B = h^{−1}(A) ⊂ C is null, hence Lebesgue measurable, not Borel (else A = h(B) would be Borel), and 1_B ∘ h^{−1} = 1_A is not measurable. So "f Lebesgue measurable, g continuous ⇒ f ∘ g measurable" is false; it holds for Borel f.
