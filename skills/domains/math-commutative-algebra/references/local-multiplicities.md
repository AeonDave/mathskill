# Local intersections, flat changes and finite Cohen–Macaulay modules

## A component that disappears from the intersection number

For finite nonzero modules over a Noetherian regular local ring, first check that the tensor has finite length. Compare the sum of the **support dimensions** to the ambient dimension d. Below d the Tor Euler characteristic vanishes. At d the [2026 positivity manuscript, introduction](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Positivity-of-Serres-Intersection-Multiplicity-September-23-2026/build/sections/introduction.tex#L16-L48) claims strict positivity even in ramified mixed characteristic. No magnitude follows from the sign.

When one input is a hypersurface R/(f) with f regular on R, use its two-term resolution. Subtract the length of (0 : f) on M from the length of M/fM. For M = R/(x²,xy) over the plane at the origin and f = yᵇ, b ≥ 1, the list 1,y,…,yᵇ⁻¹,x survives modulo f, while x alone spans the kernel. Thus χ = b. Replacing M by the residue field gives zero. Macaulay2 can work before localization here because all the Tor modules are supported only at the origin.

```macaulay2
R = QQ[x,y];
M = coker gens ideal(x^2,x*y);
N = coker gens ideal(y);
K = coker gens ideal(x,y);
counts = (U,V) -> apply(3,i -> length Tor_i(U,V));
print (dim M, dim N, counts(M,N), counts(K,N))
print apply(1..5,b -> counts(M,coker gens ideal(y^b)))
-- (1, 1, {2, 1, 0}, {1, 1, 0})
-- ({2, 1, 0}, {3, 1, 0}, {4, 1, 0}, {5, 1, 0}, {6, 1, 0})
```

## Track two filtrations in a flat local map

For a flat local map (R,m) → (S,n) of nonzero Noetherian local rings the [2026 Lech manuscript, main theorem](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Lechs-multiplicity-conjecture-September-23-2026/build/main.tex#L80-L101) claims e(m,R) ≤ e(n,S). The [Lean target](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/DuttaDomain.lean#L34-L75) bounds e(D) by Dutta multiplicity over a complete Noetherian local domain D in characteristic p. It requires finite free terms in [−dim D,0], zero outside, finite-length homology and H⁰ ≠ 0.

Test a proposed proof on k[[u]] → k[[t]], u ↦ tʳ, r > 1, free with basis 1 through tʳ⁻¹. For a finite-length closed fiber, flatness transports a composition series, giving

    length_S(S/m^j S) = length_R(R/m^j) · length_S(S/mS).

Here the left side is rj while length(S/nʲ) = j. The inequality from mS ⊆ n goes the wrong way for the desired lower bound. If mS is a reduction of n, exhibit n^(a+1) = mS · n^a. Then n^(a+j) ⊆ m^j S ⊆ n^j sandwiches the leading coefficient and the formula proves the comparison directly.

Test flatness separately on the normalization k[[t²,t³]] ⊂ k[[t]]. Generic rank one and closed-fiber length two contradict finite freeness (same residue field). The source has colength 2j−1 at mʲ by counting exponents, the target j at nʲ, reversing the comparison.

## Screen completed surface cones by an optimized obstruction

Take the **full** section ring of an ample globally generated divisor H on a smooth integral complex projective surface X, completed at the vertex. Put d = H², k = K·H, σ = (K²−2c₂)/3 = K²−8χ(O_X). For a nonzero finite module of depth three, positive rank is forced by support dimension and H²_m vanishes. Two preprint tests apply to arbitrary finite modules, including those without a grading.

- [Completed cone obstruction, 2026](https://github.com/openai/math/blob/0a7d702ba75d/preprints/A-Complete-Local-Domain-Without-a-Small-Cohen-Macaulay-Module-September-23-2026/build/paper.tex#L102-L142) would exclude such a module whenever σ > 2d, with no slope test. The [Lean target](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/SurfaceConeCandidateSupport.lean#L6-L14) lists ring properties also met by ℂ[[x,y,z]], itself a finite module of depth three.
- [Anghel–Chindea (2026), Theorems 1.1–1.2](https://arxiv.org/pdf/2611.41725#page=3) give a lower bound for length H²_m per unit rank. For integer q ≥ 1 require k ≤ 5qd. The bound is q(σ−q²d)/8 with a **deduction of 2q at equality**. The graded bound without the slope condition cannot simply be used after completion.

For the best positive bound test the first admissible integer, its successor (to escape the endpoint penalty), and the neighbors of the cubic's stationary point √(σ/(3d)) if real. The cubic decreases beyond that point. A null result leaves existence undecided.

```python
from fractions import Fraction
from math import isqrt

def obstruction(d, sigma, k):
    assert d > 0
    q0 = max(1, -(-k // (5*d)))
    peak = isqrt(max(0, sigma) // (3*d))
    candidates = {q0, q0+1, max(q0, peak), max(q0, peak+1)}
    def numerator(q):
        return q*(sigma - q*q*d - 16*(k == 5*q*d))
    b, q = max((numerator(q), q) for q in candidates)
    return (q, Fraction(b, 8)) if b > 0 else None

def cover(p):
    d = 5*p**3
    return obstruction(d, p**3*(p*p-10)//3, (p-2)*d)

assert cover(5) is None
assert cover(7) == (1, 341)
assert cover(11) == (2, Fraction(17*11**3, 4))
assert obstruction(1080, 1872, 4*1080) == (1, 99)
assert obstruction(9*5*13**3, 53*13**3, 3*11*5*13**3) == (1, 2197)
```

For the [prime-exponent covers](https://github.com/openai/math/blob/0a7d702ba75d/preprints/A-Complete-Local-Domain-Without-a-Small-Cohen-Macaulay-Module-September-23-2026/build/surface.tex#L12-L18), [the canonical and pullback formulas](https://github.com/openai/math/blob/0a7d702ba75d/preprints/A-Complete-Local-Domain-Without-a-Small-Cohen-Macaulay-Module-September-23-2026/build/surface.tex#L229-L334) give K ≡ (p−2)H. At p = 7 the endpoint lowers 343 to 341. At p = 11 q = 1 is inadmissible. For [Chen's exponent-six surface, Main claim 1.1 and Consequence 1.2](https://arxiv.org/abs/2609.24142), K ≡ 4H and χ = 1926 give σ = 1872 ≤ 2d, yet the slope test still excludes a finite maximal CM module. The last assertion changes the polarization at p = 13 to 3H. Scale d by 9 and k by 3, keeping σ fixed. Here again the slope test detects an obstruction missed by σ > 2d. Infinite big CM modules evade the finite-rank argument.
