# Asymptotic expansions: derivation and validation

Section locators are to the [DLMF chapter 2](https://dlmf.nist.gov/2) (version 1.2.8, 2026-09-15), which states each method with its hypotheses and points to Olver's *Asymptotics and Special Functions* for proofs and error bounds. Coefficient asymptotics of generating functions (singularity analysis, transfer theorems, saddle point for coefficients) belong to `math-combinatorics`; asymptotics of arithmetic sums belong to `math-analytic-number-theory`.

## Integrals with a large parameter

| Shape | Method | Hypotheses to check | Yields | Where it breaks |
|---|---|---|---|---|
| ∫₀^∞ e^{−xt} q(t) dt | Watson's lemma, [§2.3(ii)](https://dlmf.nist.gov/2.3.ii) | q(t) ~ Σ a_s t^{(s+λ−μ)/μ} as t → 0+, integral converges for large x | Σ Γ((s+λ)/μ) a_s x^{−(s+λ)/μ} as x → +∞ ([2.3.8](https://dlmf.nist.gov/2.3.E8)); complex x: [§2.4(i)](https://dlmf.nist.gov/2.4.i) | Only the behaviour of q at 0 matters; a singularity of q on (0, ∞) contributes nothing to the series but limits the sector and controls the remainder size |
| ∫ e^{−x p(t)} q(t) dt, real p | Laplace, [§2.3(iii)](https://dlmf.nist.gov/2.3.iii) | Unique minimum of p, at an endpoint or interior with p″ > 0; q continuous there | Leading term √(2π/(x p″(t₀))) q(t₀) e^{−x p(t₀)} at an interior minimum, half that at an endpoint minimum with p′ = 0 | Minimum approaching an endpoint as a parameter varies: use Bleistein's uniform method, [§2.3(v)](https://dlmf.nist.gov/2.3.v); degenerate minimum p″ = 0 changes the power of x |
| ∫ e^{i x p(t)} q(t) dt | Stationary phase, [§2.3(iv)](https://dlmf.nist.gov/2.3.iv) | Real p, finitely many stationary points, smooth q | Stationary points give x^{−1/2}; endpoints give x^{−1} | Endpoint terms are not negligible beyond leading order unless q vanishes to all orders there; error bounds need extra work (no sign-definite remainder) |
| Contour integral, analytic integrand | Steepest descent, [§2.4(iv)](https://dlmf.nist.gov/2.4.iv) | Deform the contour within the region of analyticity to steepest-descent paths; arcs at infinity must vanish; poles crossed contribute residues | Saddle contributions with full expansions via Watson's lemma on each path | Which saddles count is decided by the topology of the steepest-descent paths connecting the endpoints, not by the largest \|e^{x p}\|; coalescing saddles need the Airy-type uniform expansion, [§2.4(v)](https://dlmf.nist.gov/2.4.v) |
| Mellin convolution ∫ f(t) h(xt) dt | Mellin method, [§2.5](https://dlmf.nist.gov/2.5) | Fundamental strips of both transforms overlap; continuation and decay of the transforms | Terms from poles beyond the strip, including log terms from double poles | Without decay on vertical lines the residue sum is only formal |

Steepest-descent practice: plot Re p and Im p level sets numerically, trace the descent paths from each saddle, then check that the deformed path is homotopic to the original with fixed endpoints in the valleys. Crossing a Stokes line switches a subdominant saddle on or off: its contribution is exponentially small on one side and appears with a Stokes multiplier on the other.

## Sums

- **Euler–Maclaurin** with remainder ([DLMF 2.10.1](https://dlmf.nist.gov/2.10.E1)): for integers a < n, m > 0 and f^{(2m)} absolutely integrable on [a, n], the identity is exact with remainder ∫ (B_{2m} − B̃_{2m}(x)) f^{(2m)}(x)/(2m)! dx. Bound the remainder from this integral, not from "the first omitted term"; that shortcut holds when f^{(2m)} and f^{(2m+2)} keep one common sign on the range, since B̃_{2m} − B_{2m} has constant sign (−1)^m and so R_m, R_{m+1} have opposite signs (DLMF §2.10(i), after [2.10.5](https://dlmf.nist.gov/2.10.E5)). The infinite Euler–Maclaurin series usually diverges. For f analytic in a strip, the Abel–Plana form [2.10.2](https://dlmf.nist.gov/2.10.E2) gives an exact remainder with an explicit ϑ ∈ (0,1).
- **Harmonic sums** G(x) = Σ λ_k g(μ_k x): the Mellin transform factors as Λ(s) g*(s) with Λ(s) = Σ λ_k μ_k^{−s}; poles of the product give the expansion. Hypotheses and the direct/converse mapping theorems: Flajolet–Gourdon–Dumas, *Mellin transforms and asymptotics: harmonic sums*, TCS 144 (1995), Theorems 3–5 (direct, converse, harmonic sums) ([PDF](https://algo.inria.fr/flajolet/Publications/FlGoDu95.pdf)). Poles equally spaced on a vertical line (μ_k = 2^k in digital trees, tries, approximate counting) give a periodic fluctuation in log₂ x whose amplitude can be below 10⁻⁵: a numerical fit will report a constant. Compute the Fourier coefficients of the fluctuation from the residues before claiming the leading term is constant.
- **Sequences defined by recurrences with polynomial coefficients**: the formal solutions give the growth rates; the constant in front is a connection constant that needs a separate proof (`math-combinatorics`; `math-experimental` for numerical recognition).
- **Darboux's method** ([§2.10(iv)](https://dlmf.nist.gov/2.10.iv)) gives coefficient asymptotics from smoothness on the circle of convergence; singularity analysis gives sharper error terms (`math-combinatorics`).

## Differential equations

| Shape | Method | Rigorous form | Breaks at |
|---|---|---|---|
| Irregular singularity of rank 1 at ∞ | Formal solutions e^{λz} z^μ Σ a_s z^{−s}, [§2.7(ii)](https://dlmf.nist.gov/2.7.ii) | Asymptotic in sectors; Stokes multipliers connect sectors | Sector boundaries (Stokes lines) |
| w″ = (u² f(z) + g(z)) w, large u, f ≠ 0 | Liouville–Green (WKB), [§2.7(iii)](https://dlmf.nist.gov/2.7.iii), [§2.8(ii)](https://dlmf.nist.gov/2.8.ii) | Olver's error-control function gives explicit bounds | Zeros of f (turning points) |
| Simple turning point | Uniform Airy-function approximation, [§2.8(iii)](https://dlmf.nist.gov/2.8.iii) | Olver's bounds hold uniformly through the turning point | Coalescing turning points (parabolic cylinder functions) |
| Simple pole of f | Bessel-type approximation, [§2.8(iv)](https://dlmf.nist.gov/2.8.iv) | Same | |
| Small parameter multiplying the highest derivative | Matched asymptotic expansions, boundary layers | Formal: matching is not a proof; prove by a contraction argument on the remainder, or by a comparison principle for second-order problems | Interior layers, turning points of the reduced problem |

Connection formulas across a turning point obtained by "patching" WKB to Airy are standard and correct to leading order; the uniform approximation of §2.8(iii) is what gives a usable error bound.

## Divergent series, Stokes phenomenon, resurgence

- **Optimal truncation**: for a Stieltjes-type series the remainder is bounded by the first omitted term (checked below); truncating near the smallest term leaves an exponentially small error. This is the basis of the exponentially improved expansions of [§2.11(iii)](https://dlmf.nist.gov/2.11.iii).
- **Stokes smoothing**: across a Stokes line the subdominant exponential switches on smoothly via an erfc factor (Berry 1989), [§2.11(iv)](https://dlmf.nist.gov/2.11.iv). Treat a "jump" in a Stokes multiplier as a sign of an incomplete expansion.
- **Hyperasymptotics** (re-expanding remainders with terminant functions, Olde Daalhuis) reach errors far below optimal truncation, [§2.11(v)](https://dlmf.nist.gov/2.11.v).
- **Borel summation and resurgence as theorems**: formal power-series solutions of nonlinear meromorphic ODEs at an irregular singular point are multisummable (Écalle's theorem, proof by Braaksma, Ann. Inst. Fourier 42 (1992) 517–540, [numdam](http://www.numdam.org/item/AIF_1992__42_3_517_0/)); the Borel sum is then an actual solution, asymptotic to the series in sectors. Outside such classes (perturbation series in quantum field theory, most "trans-series" from physics), Borel–Padé numerics and resurgence relations are heuristic: Borel singularities are located numerically, and Borel summability (with uniqueness of the sum) is a hypothesis to prove.
- Borel–Padé evaluation: Padé of the Borel transform, then numerical Laplace integral along a ray avoiding singularities; the two lateral sums differ by an exponentially small, imaginary ambiguity which is the Stokes constant times the next sector's exponential. Treat agreement with the true function to 30 digits as evidence, not proof.

## Validating an expansion numerically without fooling yourself

1. Compute the reference at high precision (mpmath with `mp.dps` well above the cancellation; Arb balls via `math-rigorous-numerics` when the claim is decisive).
2. Truncate after the last claimed term and divide the error by the *next* term (or by n^{−(next order)} if its coefficient is unknown). The ratio must tend to 1 (or a constant) as the scale grows geometrically: 10, 100, 1000, 10⁴. A wrong coefficient makes the ratio grow like a power of n.
3. Single-scale absolute agreement is worthless: the wrong expansion below has error 1.7·10⁻⁴ at n = 10.
4. For divergent series, fix the scale and vary the truncation: the error must decrease to an optimum near the smallest term, then grow.
5. What numerics cannot see: periodic fluctuations of tiny amplitude (Mellin), log log factors, exponentially small terms beyond the optimal truncation error.

```python
import mpmath as mp
mp.mp.dps = 60
def trunc(n, c2):                                    # ln n + gamma + 1/(2n) + c2/n^2
    return mp.log(n) + mp.euler + mp.mpf(1)/(2*n) + c2/mp.mpf(n)**2
nxt = lambda n: mp.mpf(1)/(120*mp.mpf(n)**4)         # next term of the true expansion of H_n
scales = (10, 100, 1000, 10**4)
good = [(mp.harmonic(n) - trunc(n, mp.mpf(-1)/12))/nxt(n) for n in scales]
bad  = [(mp.harmonic(n) - trunc(n, mp.mpf(-1)/10))/nxt(n) for n in scales]
assert all(abs(r - 1) < 2/mp.mpf(n)**2 for r, n in zip(good, scales))   # 1 + O(n^-2)
assert abs(bad[-1]) > 100*abs(bad[0])                # wrong coefficient: ratio grows like n^2
assert abs(mp.harmonic(10) - trunc(10, mp.mpf(-1)/10)) < 2e-4   # yet small at a single scale
# Divergent: e^x E1(x) ~ sum (-1)^k k!/x^(k+1); |remainder after N terms| <= N!/x^(N+1) for x > 0
x = mp.mpf(10); f = mp.exp(x)*mp.e1(x)
errs = [abs(f - mp.fsum((-1)**k*mp.factorial(k)/x**(k+1) for k in range(N))) for N in range(1, 30)]
assert all(e <= mp.factorial(N)/x**(N+1) for N, e in zip(range(1, 30), errs))
best = 1 + min(range(len(errs)), key=lambda i: errs[i])
assert 8 <= best <= 11                               # optimum near N = x, error about 1.8e-5
```

Output on 2026-12-09 (mpmath 1.3.0): good ratios 0.99529, 0.99995, 0.9999995, 1.0; bad ratios 201, 2.0·10⁴, 2.0·10⁶, 2.0·10⁸; optimal N = 10 with error 1.77·10⁻⁵. The same protocol at real sizes: replace the reference by an Arb enclosure and the scales by the range the application uses; a ratio test over three decades is evidence for the next order, not a bound on the remainder.
