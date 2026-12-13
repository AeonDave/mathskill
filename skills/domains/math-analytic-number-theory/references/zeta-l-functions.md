# Zeta and L-functions: zeros, effectivity, conditional toolkit

## Which zeros does the argument need?

For the December 2026 OpenAI work compare the [target definitions](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/ExtendedRiemannHypothesis.lean#L53-L111) with [Sutherland's independent checks](https://math.mit.edu/~drew/erh/). The latter report passes for both challenge files. Cite the particular input used below. A run for a theorem does not audit its downstream analytic estimates.

- Classical RH, primitive Dirichlet GRH and all number fields' Dedekind zeta functions are separate targets. Imprimitive Dirichlet characters only remove Euler factors. For `χ(p) ≠ 0` their extra zeros satisfy `|p^(−s)|=1` and lie on Re s=0. Track them for boundary contours.
- [Hecke and Artin statements](https://github.com/openai/math/blob/0a7d702ba75d/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Main.lean#L27-L47) allow deletion of finitely many Euler factors. In the open strip, finite-order Hecke L-functions are holomorphic with zeros on the line. For complex representations of finite Galois groups, **zeros and poles** of Artin L-functions are confined to the line. A contour shift requiring absence of poles there needs an extra argument. These claims supply neither zero simplicity, linear independence of ordinates nor GRH for arbitrary automorphic L-functions.
- If a proof needs only the earlier [7/8 half-plane or real-zero exclusion](https://github.com/openai/math/blob/0a7d702ba75d/lean/docs/003.md), keep that weaker dependency. A specific constant still needs a source, e.g. [Kimura](https://arxiv.org/abs/2610.21511) for the real-zero gap.

## Zero-free regions for ζ (explicit; recheck arXiv)

| Shape | Constant, range | Source |
|---|---|---|
| σ ≥ 1 − 1/(R log\|t\|) | R = 5.558691, \|t\| ≥ 2 | [Mossinghoff–Trudgian–Yang, arXiv 2212.06867](https://arxiv.org/abs/2212.06867) (earlier 5.573412, MT 2015) |
| same | R = 4.896, t ≥ 3 | [Bellotti–Trudgian–Yang, arXiv 2603.21490](https://arxiv.org/abs/2603.21490), 2026 preprint, Thm 1 |
| σ ≥ 1 − log log\|t\|/(21.233 log\|t\|) | \|t\| ≥ 3 | [Yang, arXiv 2301.03165](https://arxiv.org/abs/2301.03165) |
| Vinogradov–Korobov 1 − 1/(R (log\|t\|)^{2/3}(log log\|t\|)^{1/3}) | R = 55.241 (\|t\| ≥ 3, MTY); 54.004 (\|t\| ≥ 3); 48.0718 for large \|t\| | [Bellotti, arXiv 2306.10680](https://arxiv.org/abs/2306.10680) |

No region matters below height 3·10¹²: all zeros with 0 < γ ≤ 3·10¹² lie on σ = 1/2 ([Platt–Trudgian, arXiv 2004.09765](https://arxiv.org/abs/2004.09765), interval arithmetic). Explicit work combines the verified height, the classical region at moderate heights and VK above; which wins depends on t (MTY abstract gives the crossover ranges). The VK shape is still the best known, and VMVT does not change it ([Pierce, Bourbaki 1134, §2.2](https://www.bourbaki.fr/TEXTES/1134.pdf); `circle-method-exponential-sums.md`).

## Dirichlet L-functions, Siegel zeros, ineffectivity

- **Landau–Page.** L(s,χ) ≠ 0 for σ > 1 − c/log(q(|t|+2)), except possibly one simple real zero β of one real χ mod q. Among all primitive real characters of modulus ≤ Q, at most one has a zero with σ > 1 − c/log Q.
- **Siegel.** For every ε > 0, L(1,χ) > c(ε)q^{−ε} and β < 1 − c(ε)q^{−ε}, for nonprincipal primitive real χ, with no computable c(ε) supplied by this proof. Track this dependency in Siegel–Walfisz (uniform PNT for q ≤ (log x)^A), the implied constant in Bombieri–Vinogradov, h(−d) ≫_ε d^{1/2−ε}, and results proved through them (Zhao's X^{7/10} Goldbach exceptional set says "ineffective" in its abstract).
- **Spot it in a proof.** Siegel–Walfisz with an arbitrary A; "c(ε)" or "x ≥ x₀(A)" with no formula; a case split "if an exceptional zero exists … otherwise …" in which only one branch is quantified. Deuring–Heilbronn repulsion keeps both branches quantified and stays effective (Linnik's theorem is effective).
- **Make it effective.** Replace Siegel by an explicit Page-type bound plus a computation. Platt verified GRH for all primitive χ mod q ≤ 400 000 up to height max(10⁸/q, 7.5·10⁷/q + 200) for even q and max(10⁸/q, 3.75·10⁷/q + 200) for odd q ([arXiv 1305.3087](https://arxiv.org/abs/1305.3087)), which excludes exceptional zeros for those q. For class numbers use the effective Goldfeld–Gross–Zagier lower bound (Oesterlé made it explicit), as Watkins did for h ≤ 100 (owner: `math-algebraic-number-theory`).
- **Least prime in a progression.** p ≪ q^L with L = 5.2 ([Xylouris, Acta Arith. 2011, arXiv 0906.2749](https://arxiv.org/abs/0906.2749)); O(q⁵) is also claimed in [Zhao 2511.05631](https://arxiv.org/abs/2511.05631). Under GRH, p ≤ (φ(q) log q)² for q > 3 ([Lamzouri–Li–Soundararajan, Cor. 1.2](https://www.math.ksu.edu/about/personal/xiannan/papers/QuaResL1ver2Sound.pdf)).

## Zero density and primes in short intervals

Write N(σ,T) ≪ T^{A(σ)(1−σ)+o(1)}. If sup A ≤ A*, then ψ(x+y) − ψ(x) ~ y for y ≥ x^{1−1/A*+ε}.

| A(σ) | sup A | Short-interval asymptotic | Almost all intervals |
|---|---|---|---|
| Huxley | 12/5 | x^{7/12+ε} | x^{1/6+ε} |
| [Guth–Maynard, arXiv 2405.20552](https://arxiv.org/abs/2405.20552): N(σ,T) ≤ T^{15(1−σ)/(3+5σ)+o(1)}, with Ingham for σ ≤ 7/10 | 30/13 | x^{17/30+ε} (Cor. 1.3) | x^{2/15+ε} (Cor. 1.4) |
| Density hypothesis (conjecture) | 2 | x^{1/2+ε} | — |

- Existence of one prime needs less than the asymptotic: [x, x + x^{0.525}] contains primes for large x (Baker–Harman–Pintz, Proc. LMS 83, 2001, sieve plus zero-density input). The threshold x₀ there is effective but not computed.
- Guth–Maynard's input is a large-values estimate for Dirichlet polynomials (Thm 1.1). It improves anything whose bottleneck is values of size N^{3/4}; check whether your problem is.
- Further density exponents in some σ-ranges: [Tao–Trudgian–Yang, arXiv 2501.16779](https://arxiv.org/abs/2501.16779), Table 2, maintained in the [ANTEDB](https://teorth.github.io/expdb).

## Subconvexity (recheck)

| L-function | Convexity | Best | Source |
|---|---|---|---|
| ζ(1/2+it) | 1/4 | 13/84 | Bourgain, JAMS 2017 (listed in [Trudgian–Yang](https://arxiv.org/abs/2306.05599)); arXiv v1 of [1408.5794](https://arxiv.org/abs/1408.5794) has the weaker 53/342 |
| L(1/2,χ), q-aspect | 1/4 | 1/6 for every χ (Weyl) | [Petrow–Young, arXiv 1908.10346](https://arxiv.org/abs/1908.10346) (cube-free first: [1811.02452](https://arxiv.org/abs/1811.02452)); Burgess 3/16 is still the best character-sum input in some ranges |
| GL(1), GL(2) over a number field, all aspects | — | some δ > 0 | [Michel–Venkatesh, arXiv 0903.3591](https://arxiv.org/abs/0903.3591) |

Lindelöf (exponent ε) follows from RH; subconvexity results are unconditional and usually give an unspecified or tiny δ outside ζ and Dirichlet L.

## Moments

∫_T^{2T} |ζ(1/2+it)|^{2k} dt: asymptotics are proved for k = 1 (Hardy–Littlewood) and k = 2 (Ingham). Leading constants for all k are conjectured by Keating–Snaith from random matrices; the full main-term recipe is [CFKRS, arXiv math/0206018](https://arxiv.org/abs/math/0206018). Under RH, ≪_k T log^{k²} T is sharp in order ([Harper, arXiv 1305.4618](https://arxiv.org/abs/1305.4618)). A conjectured moment is a prediction; never use it as a bound.

## Explicit formula

ψ₀(x) = x − Σ_ρ x^ρ/ρ − log 2π − ½ log(1 − x⁻²), summed symmetrically over |Im ρ| < T, T → ∞. For explicit work use a truncated version with explicit error ([Cully-Hugill, arXiv 2107.14468](https://arxiv.org/abs/2107.14468), an explicit Goldston estimate) or a smoothed version (Büthe's method, `explicit-estimates.md`). The standard pipeline: RH-verified height H, zero-free region above H, zero-density estimate for the zeros near σ = 1. Johnston–Yang and Fiori–Jaskari tune exactly this ([Fiori–Jaskari, §1](https://arxiv.org/abs/2609.23222)).

## Isolate an oscillation without a rightmost zero

Transfer the [Gaussian selection argument](https://github.com/openai/math/blob/0a7d702ba75d/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L1904-L1975) to an explicit formula with modes `exp(zt)`, `z=β−1+iγ`, 0<β<1. Require finitely many modes at each bounded height. Combine equal exponents and remove zero coefficients. Put t=wT with T large. Average translates against the convolution of a length-b interval [0,b] with a centered Gaussian of variance cT. Its multiplier `((exp(bz)−1)/z) exp(cT z²/2)` preserves every such mode for b>0. The exponential rate is

`f(β,γ)=(β−1)w + c((β−1)²−γ²)/2`.

1. Choose c>0 small enough to keep some candidate above the **smoothed** remainder. For fixed w>0 avoid the countable set of crossings in c between distinct rates, treating conjugates as one. A height cutoff alone fails for spectra with finite accumulation points. At w=1 and 0<c<1, `β_n=1−1/n, γ_n=1` for n≥2 give rates rising to −c/2 with no maximum even for coefficients `2^(−n)`.
2. Certify the tail before pruning. For w>0, c≥c₀>0 and `|γ|≥H>1` the rate is ≤ `c₀(1−γ²)/2`. With polynomially bounded total absolute coefficients per unit height, summing over unit shells gives an exponentially smaller tail if the bound at H is below the winning rate by a uniform gap.
3. For bounded heights compare affine differences at the corners of a (w,c) rectangle. This proves a gap throughout it. Here the rightmost candidate loses. The synthetic rows represent conjugate pairs.

```python
from fractions import Fraction as Q
from itertools import product

def rate(beta, gamma, w, c):
    return (beta-1)*w + c*((beta-1)**2-gamma**2)/2

modes = [(Q(9,10),8), (Q(4,5),3), (Q(7,10),1)]
for w,c in product([Q(98,100), Q(102,100)], [Q(1,200), Q(1,100)]):
    a,b,d = [rate(*z,w,c) for z in modes]
    tail = Q(1,200)*(1-12**2)/2
    assert b > max(a,d,tail) + Q(3,100)
```

A conjugate pair with conjugate coefficients contributes a cosine times the envelope. Retain windows where the cosine is ≥1/2, checking their length and spacing against the available t-range. At discrete sample times prove the phase is actually hit. For a real mode check the coefficient sign. A signed lower bound never follows from the envelope alone.

## GRH as a labelled toolkit

| Input | Consequence | Estimate without this input |
|---|---|---|
| Dirichlet GRH | ψ(x;q,a) = x/φ(q) + O(x^{1/2} log² x), (a,q)=1, 1 ≤ q ≤ x | Siegel–Walfisz, q ≤ (log x)^A, ineffective |
| Dirichlet GRH | least prime ≡ a mod q ≤ (φ(q) log q)² for (a,q)=1, q>3 | ≪ q^{5.2} |
| Dirichlet GRH | least prime outside a proper subgroup H of (Z/q)* is ≤ 2(log q)² (Bach; LLS §1) | far weaker power bounds |
| Dedekind GRH | least prime in a Chebotarev class N𝔭 ≤ (4 log d_L + 2.5 n_L + 5)² (Bach–Sorenson, quoted in [Ahn–Kwon](https://arxiv.org/abs/1807.00508)) | d_L^{16} for large d_L ([Kadiri–Ng–Wong, arXiv 1902.08640](https://arxiv.org/abs/1902.08640)); d_L^{12577} for all L ≠ Q (Ahn–Kwon) |
| RH | π(x) = li(x) + O(√x log x), explicit (Schoenfeld 1976) | VK-type error (`explicit-estimates.md`) |
| GRH + LI | prime-race densities (Rubinstein–Sarnak) | none: races change leader infinitely often |

For the identity class (primes splitting completely), the least prime is ≥ (log d_L)^{2+o(1)} for infinitely many L ([Fiori, arXiv 1810.09566](https://arxiv.org/abs/1810.09566)), so the GRH exponent 2 is optimal.
