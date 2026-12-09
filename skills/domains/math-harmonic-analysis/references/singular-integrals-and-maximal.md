# Singular integrals, weights, maximal and square functions, Carleson

## Calderón–Zygmund: what to verify, in order
1. **Kernel off the diagonal.** Size |K(x,y)| ≤ C|x−y|^{−d}. Smoothness: standard (Hölder) |K(x,y)−K(x',y)| + |K(y,x)−K(y,x')| ≤ C|x−x'|^δ |x−y|^{−d−δ} for |x−x'| ≤ |x−y|/2; Dini: δ-power replaced by a modulus ω with ∫₀¹ ω(t)dt/t < ∞; Hörmander: ∫_{|x−y|>2|y−y'|} |K(x,y)−K(x,y')| dx ≤ C (and the transpose). Hörmander suffices for weak (1,1) and L^p, 1<p<∞, once L^2 is known; Dini suffices for pointwise sparse domination ([Lerner 2015, arXiv 1512.07247](https://arxiv.org/abs/1512.07247), after Lacey and Hytönen–Roncal–Tapiola). Nearly minimal hypotheses for sparse bounds: [Lerner–Ombrosi 2019, arXiv 1901.00195](https://arxiv.org/abs/1901.00195).
2. **L^2 bound — never automatic.** Convolution: m = K̂ ∈ L^∞. Non-convolution: T(1) theorem (David–Journé 1984): T(1), T*(1) ∈ BMO plus the weak boundedness property. Without step 2 the kernel estimates prove nothing (K(x,y)=|x−y|^{−d} itself satisfies them and is not a bounded operator's kernel).
3. **Output.** Weak (1,1), strong (p,p) for 1<p<∞, H^1 → L^1, L^∞ → BMO (bounded functions with compact support).
4. **Rough kernels** Ω(x/|x|)|x|^{−d}, mean zero: L^p for Ω ∈ L log L(S^{d−1}) by rotations (even part needs more care), weak (1,1) for Ω ∈ L log L (Seeger 1996). Sparse forms for T_Ω: Conde-Alonso–Culiuc–Di Plinio–Ou; elementary route [Lerner 2017, arXiv 1705.07397](https://arxiv.org/abs/1705.07397). Pointwise sparse domination is not available for T_Ω with Ω ∈ L^∞ only; use sparse *forms*.

Sharp constants worth citing: Hilbert transform ‖H‖_{L^p→L^p} = tan(π/2p) for 1<p≤2 and cot(π/2p) for p≥2 (Pichorides 1972); Riesz transforms have L^p bounds independent of d (Stein 1983). A numerically computed operator norm on a grid is a lower bound for the discretised operator, not for T.

## Endpoints: what fails at p = 1 and p = ∞
- H f for f = 1_[0,1] equals (1/π) log|x/(x−1)|: unbounded at 0 and 1 and ~1/(πx) at infinity, so not in L^1 and not in L^∞. Use H^1 (atomic or via Riesz transforms) and BMO; (H^1)* = BMO (Fefferman 1971). Interpolate between H^1 and L^2 or between L^2 and BMO (Fefferman–Stein), not with L^1 or L^∞.
- f ∈ L^1 does not give Mf ∈ L^1_loc: for f supported in a ball B, Mf ∈ L^1(B) iff f ∈ L log L(B) (Stein 1969).

```python
import math
from scipy.integrate import quad
H = lambda x: math.log(abs(x/(x-1)))/math.pi          # Hilbert transform of 1_[0,1]
assert abs(quad(lambda y: 1/(3-y), 0, 1)[0]/math.pi - H(3)) < 1e-12
I = lambda R: quad(lambda x: abs(H(x)), 2, R, limit=200)[0]
assert abs((I(1e6) - I(1e3)) - math.log(1e3)/math.pi) < 1e-2   # log growth: not L^1
assert H(1 + 1e-12) > 8                                        # log blow-up: not L^infinity
```

## Weights
- [w]_{A_p} = sup_Q ⟨w⟩_Q ⟨w^{1−p'}⟩_Q^{p−1}. M is bounded on L^p(w) iff w ∈ A_p, 1<p<∞ (Muckenhoupt 1972), with sharp dependence [w]_{A_p}^{1/(p−1)} (Buckley 1993).
- **A_2 theorem** ([Hytönen, arXiv 1007.4330](https://arxiv.org/abs/1007.4330); Ann. of Math. 2012): ‖Tf‖_{L^2(w)} ≤ C(T)[w]_{A_2}‖f‖_{L^2(w)} for every CZ operator T; linear dependence is optimal. Sharp extrapolation (Dragičević–Grafakos–Pereyra–Petermichl 2005) turns it into [w]_{A_p}^{max(1, 1/(p−1))}.
- **Proof tool today: sparse domination.** For Dini CZ operators, |Tf(x)| ≤ C_{d,T} Σ_{j=1}^{3^d} A_{S_j}|f|(x) pointwise, A_S f = Σ_{Q∈S} ⟨f⟩_Q 1_Q with S sparse (each Q owns a disjoint portion of measure ≥ η|Q|). Every weighted corollary (A_2, mixed A_p–A_∞, two-weight bump conditions) then reduces to estimates for A_S. For an operator outside CZ (Bochner–Riesz, spherical maximal, rough T_Ω, oscillatory) prove a sparse *form* bound |⟨Tf,g⟩| ≲ Σ_S ⟨f⟩_{Q,r}⟨g⟩_{Q,s}|Q|; the (r,s) region determines the weighted range.
- Representation of T as an average of dyadic shifts (Hytönen's original method, the same abstract) is still the tool for vector-valued, multiparameter and two-weight questions where sparse bounds are unavailable.

## Maximal functions
| Operator | Bound | Endpoint/failure |
|---|---|---|
| Hardy–Littlewood M (balls or cubes) | L^p, p>1; weak (1,1); L^p constant for balls independent of d (Stein 1982) | not L^1 → L^1 |
| Strong maximal (axis-parallel rectangles) | L^p, p>1 (Jessen–Marcinkiewicz–Zygmund) | not weak (1,1); local L log^{d−1} L endpoint (Córdoba–Fefferman) |
| Rectangles in all directions (R^2) | unbounded on L^p, p<∞ | Besicovitch set; lacunary direction sets are bounded (Nagel–Stein–Wainger) |
| Kakeya maximal f*_δ(e) = sup over δ-tubes in direction e | conjecture ‖f*_δ‖_{L^d(S^{d−1})} ≲_ε δ^{−ε}‖f‖_{L^d}; proved d = 2 (Córdoba 1977) | maximal conjecture ⇒ Kakeya set conjecture; see `restriction-kakeya-decoupling.md` |
| Spherical maximal | L^p iff p > d/(d−1), d ≥ 3 (Stein 1976), d = 2 (Bourgain 1986) | fails at p = d/(d−1) |

## Littlewood–Paley and multipliers
- ‖f‖_p ≍ ‖(Σ_j |Δ_j f|²)^{1/2}‖_p for 1<p<∞ with smooth dyadic Δ_j; for sharp frequency cut-offs to arbitrary disjoint intervals only the one-sided bound for p ≥ 2 holds (Rubio de Francia 1985).
- Mikhlin–Hörmander: |∂^α m(ξ)| ≤ C|ξ|^{−|α|} for |α| ≤ ⌊d/2⌋+1 gives L^p, 1<p<∞. Product-type symbols need the Marcinkiewicz multiplier theorem (strong-maximal geometry). A multiplier with a curved discontinuity (ball) is unbounded on L^p, p ≠ 2, d ≥ 2 (Fefferman 1971): the problem is then restriction-type.

## Carleson's theorem and extensions
| Statement | Status |
|---|---|
| S_N f → f a.e. for f ∈ L^2(T) (Carleson 1966), L^p, p>1 (Hunt 1968) | theorem; proofs by Fefferman (1973), Lacey–Thiele (2000) via time-frequency tiles |
| a.e. divergence | Kolmogorov: some f ∈ L^1 has a.e. (then everywhere) divergent Fourier series; Kahane–Katznelson: every null set is the divergence set of some continuous f |
| Between L^1 and L^p | a.e. convergence for L log L log log log L (Antonov 1996); the sharp Orlicz space is open |
| Polynomial phases sup_P |∫ f(x−t)e^{iP(t)}dt/t| | bounded (Lie; Zorin-Kranich in higher d) |
| Bilinear Hilbert transform | L^{p1}×L^{p2} → L^r for r > 2/3 (Lacey–Thiele 1997–99); 1/2 < r ≤ 2/3 open |
| d ≥ 2 partial sums | square/rectangular partial sums: a.e. for L^p, p>1 (Fefferman, Sjölin); spherical partial sums fail on L^p, p ≠ 2 |

Lean status, read 2026-12-09 from the [project README](https://github.com/fpvandoorn/carleson): `classical_carleson` (a.e. convergence for continuous 2π-periodic f) and the metric-space Carleson theorem of Becker–van Doorn–Jamneshan–Srivastava–Thiele ([arXiv 2508.05563](https://arxiv.org/abs/2508.05563)) are proved with only the standard axioms; the L^p statement `carleson_hunt` still depends on `sorry`. Blueprint [arXiv 2405.06423](https://arxiv.org/abs/2405.06423); formalisation paper [arXiv 2609.31334](https://arxiv.org/abs/2609.31334). Verify yourself with `#print axioms classical_carleson` after `lake build`. Check mathlib separately before citing it as a library theorem.
