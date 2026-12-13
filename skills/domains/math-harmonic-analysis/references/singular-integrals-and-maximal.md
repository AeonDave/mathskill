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
| Kakeya maximal | Lᵈ(Rᵈ) → Lᵈ(S^{d−1}) with δ^{−ε} loss | Test the density exponent in [restriction-kakeya-decoupling.md](restriction-kakeya-decoupling.md) |
| Spherical maximal | L^p iff p > d/(d−1), d ≥ 3 (Stein 1976), d = 2 (Bourgain 1986) | fails at p = d/(d−1) |

## Littlewood–Paley and multipliers
- ‖f‖_p ≍ ‖(Σ_j |Δ_j f|²)^{1/2}‖_p for 1<p<∞ with smooth dyadic Δ_j; for sharp frequency cut-offs to arbitrary disjoint intervals only the one-sided bound for p ≥ 2 holds (Rubio de Francia 1985).
- Mikhlin–Hörmander: |∂^α m(ξ)| ≤ C|ξ|^{−|α|} for |α| ≤ ⌊d/2⌋+1 gives L^p, 1<p<∞. Product-type symbols need the Marcinkiewicz multiplier theorem (strong-maximal geometry). A multiplier with a curved discontinuity (ball) is unbounded on L^p, p ≠ 2, d ≥ 2 (Fefferman 1971): the problem is then restriction-type.

## Carleson's theorem and extensions
| Statement | Status |
|---|---|
| S_N f → f a.e. for f ∈ L^2(T) (Carleson 1966), L^p, p>1 (Hunt 1968) | theorem; proofs by Fefferman (1973), Lacey–Thiele (2000) via time-frequency tiles |
| a.e. divergence | Kolmogorov examples in L¹. For continuous functions, every null set is **contained** in a divergence set ([Kahane, item 4](https://www.numdam.org/item/SB_1964-1966__9__491_0.pdf#page=2)). Equality would force a Borel set by the Cauchy criterion |
| Between L¹ and Lᵖ | L log L for symmetric sums on the circle, see the layer test below |
| Polynomial phases sup_P |∫ f(x−t)e^{iP(t)}dt/t| | bounded (Lie; Zorin-Kranich in higher d) |
| Bilinear Hilbert transform | Strong L^r for 1 < p₁,p₂ < ∞, 1/r = 1/p₁ + 1/p₂ < 3/2 (Lacey–Thiele). At r = 2/3 and 1 < pᵢ < 2 the [Hu preprint (2026), Theorem 1.1](https://arxiv.org/pdf/2611.13598#page=2) gives weak type |
| d ≥ 2 partial sums | [Cubes converge a.e. for p > 1](https://doi.org/10.1007/BF02383638). With independent rectangular cutoffs even a continuous function on T² can diverge everywhere ([Fefferman 1971](https://doi.org/10.1090/S0002-9904-1971-12675-7), [comparison, p. 2](https://arxiv.org/pdf/2606.04119#page=2)). The ball multiplier obstruction concerns norm bounds alone |

For boxes |kᵢ| ≤ N aᵢ with fixed positive integer ratios, assign each frequency to a maximizing |kᵢ|/aᵢ, breaking ties by index. After splitting signs the sectors are intersections of rational half-spaces. Their projections are Lᵖ bounded for 1 < p < ∞ by one-dimensional Riesz projections after integer coordinate changes (reduce a primitive normal to a coordinate). On sector i only |kᵢ| ≤ N aᵢ remains. Apply one-dimensional Carleson–Hunt on slices. Independent side lengths lose the fixed sector decomposition.

### Transfer a good-set estimate to the whole Fourier series

The [2026 bounded-density estimate](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Almost-everywhere-Fourier-convergence-in-L-log-L-September-23-2026/build/sections/01-introduction.tex#L60-L80) puts the L¹ cost of the maximal partial sum at O(d) off an exceptional set of measure O((log d)⁻⁴), for mass-one nonnegative data of height ≤ exp(d), d large. The [Lean conclusion](https://github.com/openai/math/blob/0a7d702ba75d/lean/OAI/Analysis/FourierLLogL/PaperMain.lean#L8-L19) is a.e. convergence over *all* symmetric sums. To reuse the [layer argument](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Almost-everywhere-Fourier-convergence-in-L-log-L-September-23-2026/build/sections/11-fourier.tex#L277-L349), test both series after normalization.

Scale the nonnegative input to mass one. On exp(2ʲ) ≤ f < exp(2ʲ⁺¹), j ≥ 0, let aⱼ be the layer mass. Skip zeros. Normalizing costs dⱼ = 2ʲ⁺¹ + log(1/aⱼ). Then

- Σ (log dⱼ)⁻⁴ converges, so almost every x belongs to only finitely many bad sets. Heights exp(j) and aⱼ ≍ j⁻³ make this series diverge despite finite L log L cost.
- Σ aⱼ dⱼ converges from L log L since a log(1/a) ≤ ja + exp(−1−j). Tonelli now sums the maximal tails on the respective good sets.

Each layer and the bounded remainder converge a.e. by Carleson. At almost every x the summable tail is uniform in the truncation, allowing interchange with the layer sum (fixed truncations are continuous on L¹ into L^∞). Split complex input into four nonnegative parts. No independence of exceptional sets is needed.

The separate [Carleson project](https://github.com/fpvandoorn/carleson) reports (2026-12-13) that `classical_carleson` (a.e. convergence for continuous 2π-periodic f) and the metric-space Carleson theorem of Becker–van Doorn–Jamneshan–Srivastava–Thiele ([arXiv 2508.05563](https://arxiv.org/abs/2508.05563)) are proved with only the standard axioms; the L^p statement `carleson_hunt` still depends on `sorry`. Verify yourself with `#print axioms classical_carleson` after `lake build`. Check mathlib separately before citing it as a library theorem.

## Read the order of truncation and integration

- For the centered disk maximal function of a real W^{1,1}(R²) input the [2026 target](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/DiskMaximal.lean#L12-L56) gives local W^{1,1} and global control of the gradient in L¹. A nonnegative bump in the unit disk with mass one forces Mf(x) ≥ 1/(π(1+|x|)²) far away. The value need not be globally integrable.
- For ∫ F(x+t,y)G(x,y+t) dt/t the [triangular target](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/TriangularHilbert.lean#L20-L52) controls the supremum **inside** L^{3/2}(R²) over all symmetric annuli ε < |t| < R for L³ inputs. The truncation is chosen after (x,y). Bounding a fixed annulus uniformly would leave this choice unjustified.
- For ∫ f(x−tv(x)) dt/t along a planar K-Lipschitz unit field, K > 0, the [short-transform target](https://github.com/openai/math/blob/0a7d702ba75d/lean/OAI/Analysis/LipschitzHilbert/Main.lean#L23-L29) takes 0 < ε ≤ R ≤ 10⁻⁶/K for Schwartz inputs. Here the supremum is [outside the L² norm](https://github.com/openai/math/blob/0a7d702ba75d/preprints/A-uniform-Hilbert-transform-estimate-for-Lipschitz-directions-September-25-2026/build/sections/01-introduction.tex#L17-L41).

**Extend the last outer radius to 1/K.** Assume the uniform short bound. For 0 < |t| < 1/K, Φₜ(x) = x−tv(x) is injective by the reverse triangle inequality. Almost everywhere vᵀDv = 0, so rank Dv ≤ 1 and |tr Dv| ≤ K. Hence det DΦₜ = 1−t tr Dv ≥ 1−K|t|. By [Rademacher and the area formula, Theorems 2.17 and 2.19](https://arismercier.github.io/GMT_Notes/GMT_Notes.pdf#page=7),

    ‖f ∘ Φₜ‖₂ ≤ (1−K|t|)^(−1/2) ‖f‖₂.

Minkowski bounds the absolute tail from 10⁻⁶/K to 1/K by 2∫_{10⁻⁶}¹ du/(u√(1−u)), finite independently of K. The cruder two-singular-value bound loses this integrability. For v(x) = (cos(Kx₂),sin(Kx₂)) the determinant is 1−Kt cos(Kx₂), and at t = π/(2K) the two points (0,±t) both map to zero. The tail argument leaves the inner maximal truncation question untouched.
