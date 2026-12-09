# Zeta and L-functions: zeros, effectivity, conditional toolkit

## Status of the zero-free half-plane (read first, as of 2026-12-09)

OpenAI's [openai/math](https://github.com/openai/math) repository (family 003; [Lean scope note](https://github.com/openai/math/blob/main/lean/docs/003.md)) claims:

- ζ(s), every Dirichlet L-function and every finite-order Hecke L-function over Q(√−3) have no zero with Re s > 7/8 (preprint dated 2026-09-30); a companion gives 11/12 by a shorter route;
- uniform exclusion of Landau–Siegel zeros: (1 − β) log q ≥ c for every real zero of every primitive real χ mod q ≥ 3. The scope note gives no value of c; [Kimura, arXiv 2610.21511](https://arxiv.org/abs/2610.21511) extracts c = 5.8·10⁻⁴ and proves it in Lean.

The scope note says the Lean development formalizes these statements but not the papers' applications. The manuscripts are not refereed, and the repository README calls them "raw research data". Follow-ups assume the inputs and push the boundary: 0.8748867 ([Xu–Sang, arXiv 2610.15291](https://arxiv.org/abs/2610.15291)); 0.874886647… and abelian number fields ([Liu, arXiv 2610.26835](https://arxiv.org/abs/2610.26835)); 599/600 via Q(i) ([Ji, arXiv 2611.16665](https://arxiv.org/abs/2611.16665)).

How to use it: state every consequence as "assuming the 7/8 half-plane (OpenAI preprint, 2026)", keep the classical unconditional route next to it, and recheck refereeing status. Examples already in the literature: Fiori–Jaskari, |ψ(x) − x| < 0.04934 x^{3/4} log² x + 0.02636425 x^{7/8} for x ≥ 21 ([arXiv 2609.23222](https://arxiv.org/abs/2609.23222)); Kimura, all imaginary quadratic fields with h ≤ 2000; Li–Liu, the Goldbach exceptional set (see `circle-method-exponential-sums.md`).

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
- **Siegel.** For every ε > 0, L(1,χ) > c(ε)q^{−ε} and β < 1 − c(ε)q^{−ε}, with c(ε) not computable. Everything downstream inherits that: Siegel–Walfisz (uniform PNT for q ≤ (log x)^A), the implied constant in Bombieri–Vinogradov, h(−d) ≫_ε d^{1/2−ε}, and results proved through them (Zhao's X^{7/10} Goldbach exceptional set says "ineffective" in its abstract).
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

## GRH as a labelled toolkit

| Under | Consequence | Unconditional counterpart |
|---|---|---|
| GRH | ψ(x;q,a) = x/φ(q) + O(x^{1/2} log² x), every q | Siegel–Walfisz, q ≤ (log x)^A, ineffective |
| GRH | least prime ≡ a mod q ≤ (φ(q) log q)² | q^{5.2} |
| GRH | least prime outside a proper subgroup H of (Z/q)* is ≤ 2(log q)² (Bach; LLS §1) | far weaker power bounds |
| GRH | least prime in a Chebotarev class N𝔭 ≤ (4 log d_L + 2.5 n_L + 5)² (Bach–Sorenson, quoted in [Ahn–Kwon](https://arxiv.org/abs/1807.00508)) | d_L^{16} for large d_L ([Kadiri–Ng–Wong, arXiv 1902.08640](https://arxiv.org/abs/1902.08640)); d_L^{12577} for all L ≠ Q (Ahn–Kwon) |
| RH | π(x) = li(x) + O(√x log x), explicit (Schoenfeld 1976) | VK-type error (`explicit-estimates.md`) |
| GRH + LI | prime-race densities (Rubinstein–Sarnak) | none: races change leader infinitely often |

For the identity class (primes splitting completely), the least prime is ≥ (log d_L)^{2+o(1)} for infinitely many L ([Fiori, arXiv 1810.09566](https://arxiv.org/abs/1810.09566)), so the GRH exponent 2 is optimal.
