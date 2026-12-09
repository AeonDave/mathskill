# Approximation, quadrature and extrapolation

Run versions (2026-12-09): NumPy 2.5.1, SciPy 1.18.1, mpmath 1.3.0. Chebfun (MATLAB) not run: its calls are doc-verified from the [Chebfun guide, ch. 4](https://www.chebfun.org/docs/guide/guide04.html).

## Polynomial approximation on an interval

- Interpolate in Chebyshev points and evaluate with the barycentric formula; never solve the monomial Vandermonde system. `scipy.interpolate.BarycentricInterpolator(x, y)` for given nodes. `numpy.polynomial.Chebyshev.interpolate(f, deg)` (first-kind points, fixed degree, no adaptivity) is a least-squares coefficient fit (`chebinterpolate`), not a barycentric form: with NumPy 2.5.1 its error for 1/(x − 1.1) stalled near 2·10^−13 at degrees 80–320 where the barycentric interpolant on the same nodes reached 10^−15 (run 2026-12-09); use it for coefficients, not for a near-machine-precision evaluation.
- Convergence rate is set by analyticity: if f is analytic and \|f\| ≤ M in the Bernstein ellipse with semi-axis sum r > 1, the degree-n Chebyshev truncation error is at most 4M r^(−n)/(r−1) ([Chebfun guide §4](https://www.chebfun.org/docs/guide/guide04.html)); for f with ν−1 derivatives and a ν-th of bounded variation, O(n^(−ν)). The degree needed is n ≈ (digits)/log10 ρ, where ρ is the ellipse parameter through the nearest singularity, and it depends on its direction, not on the distance δ alone: the barycentric interpolant of 1/(x − 1 − δ) reaches 10^−13 at n = 70, 220, 690 for δ = 10^−1, 10^−2, 10^−3 (growth like digits/√δ, with ρ ≈ 1 + √(2δ)), but a pole at iδ (ρ = √(1+δ²) + δ ≈ 1 + δ) needs n ≈ 3200 for δ = 10^−2 and is still at error 0.3 for n = 1600 when δ = 10^−3 (run 2026-12-09). Past a few thousand points use breakpoints or rational approximation.
- Lebesgue constant Λ_n bounds interpolation error by (1+Λ_n)·(best error). Chebyshev points: Λ_n ≤ (2/π)log(n+1)+1 (checked below for n ≤ 40); equispaced: grows like 2^n/(e n log n), so equispaced interpolation of high degree is unusable even for entire functions once rounding enters. Runge's 1/(1+25x²) diverges on equispaced nodes in exact arithmetic.
- Adaptive degree selection (Chebfun's chopping of the coefficient tail) is a heuristic: a function with a feature narrower than the initial sampling grid can be resolved as a low-degree polynomial that misses it. Seed with known feature locations (`splitting on`, breakpoints).
- Best (minimax) approximation: Chebfun `minimax(f, n)` (Remez/barycentric, Filip–Nakatsukasa–Trefethen–Beckermann, SIAM J. Sci. Comput. 40 (2018) A2427–A2455); the error equioscillates at n+2 points, and de la Vallée Poussin's theorem turns the computed alternation levels into a lower bound on the best error. The guide notes it is rarely worth computing over a Chebyshev interpolant, whose error is within a factor 1+Λ_n. `mpmath.chebyfit(f, [a, b], N, error=True)` returns a Chebyshev-based near-minimax fit and an estimated error, not a proved minimax.

```python
import numpy as np
from numpy.polynomial import Chebyshev
from scipy.interpolate import BarycentricInterpolator
f = lambda x: 1/(1 + 25*x**2)
xx = np.linspace(-1, 1, 2001); n = 40
xe = np.linspace(-1, 1, n + 1)
err_equi = np.max(abs(BarycentricInterpolator(xe, f(xe))(xx) - f(xx)))
err_cheb = np.max(abs(Chebyshev.interpolate(f, n)(xx) - f(xx)))
assert err_equi > 1e4 and err_cheb < 1e-3          # Runge: 1.0e5 versus 2.9e-4
def lebesgue(nodes):
    P = BarycentricInterpolator(nodes, np.zeros_like(nodes)); L = 0*xx
    for j in range(len(nodes)):
        y = np.zeros_like(nodes); y[j] = 1; P.set_yi(y); L += abs(P(xx))
    return L.max()
for m in (10, 20, 40):
    xc = np.cos(np.pi*(2*np.arange(m + 1) + 1)/(2*m + 2))
    assert lebesgue(xc) <= 2/np.pi*np.log(m + 1) + 1
assert lebesgue(np.linspace(-1, 1, 21)) > 1e4        # equispaced, n = 20: about 1.1e4
```

## Rational approximation: AAA

- AAA ([Nakatsukasa–Sète–Trefethen, SIAM J. Sci. Comput. 2018, arXiv:1612.00337](https://arxiv.org/abs/1612.00337)): barycentric rational form plus greedy choice of support points, on any discrete set in C. Use for poles and branch points near the domain, analytic continuation from samples, and locating poles/zeros. In SciPy since 1.15: `scipy.interpolate.AAA(x, y, rtol=eps**0.75, max_terms=100, clean_up=True, clean_up_tol=1e-13)` with `.poles()`, `.residues()`, `.roots()`, `.errors` ([docs](https://docs.scipy.org/doc/scipy/reference/generated/scipy.interpolate.AAA.html)).
- Failure modes: Froissart doublets (pole–zero pairs with tiny residue, an artefact of noise or a too tight `rtol`; `clean_up` removes some); the error is controlled only on the sample set, so poles far from it are not meaningful; a `RuntimeWarning` is raised if `rtol` is not reached in `max_terms`; noisy data needs `rtol` above the noise level. Treat poles near the sample set with residues well above `clean_up_tol` as data; confirm by refitting on a different sample set.

```python
import numpy as np
from scipy.interpolate import AAA
z = np.linspace(-1, 1, 500)
r = AAA(z, np.exp(z)/(z - 1.5))
k = np.argmin(abs(r.poles() - 1.5))
assert abs(r.poles()[k] - 1.5) < 1e-6 and abs(r.residues()[k] - np.exp(1.5)) < 1e-5   # pole and residue recovered off the data set
s = AAA(z, np.abs(z))
assert np.max(abs(s(z) - abs(z))) < 1e-10          # |x| to 1e-12 on the grid; polynomials converge only like 1/n
```

## Quadrature: choose the rule

| Integrand | Rule | Call |
|---|---|---|
| Smooth (analytic) on [a, b] | Gauss–Legendre or Clenshaw–Curtis: equally accurate in practice for non-entire f; the factor-2 advantage of Gauss is rarely realised ([Trefethen, SIAM Rev. 50 (2008) 67–87](https://doi.org/10.1137/060659831)) | `numpy.polynomial.legendre.leggauss(n)`, `quad` |
| Periodic analytic over a full period | Trapezoid rule, geometric convergence | `numpy.mean(f(theta))*2*pi`; adaptive rules waste work |
| Endpoint algebraic/log singularity | `quad(..., weight='alg', wvar=(α, β))` (QAWS), or tanh-sinh | `mpmath.quad` (tanh-sinh default), `scipy.integrate.tanhsinh` (SciPy ≥ 1.15) |
| Interior singularity, kink, jump | Split there | `quad(..., points=[...])` (finite interval only; cannot be combined with `weight`) |
| Oscillatory sin/cos factor | `weight='cos'|'sin', wvar=ω` (QAWO, QAWF on [a, ∞)) | Fourier integrals: Filon/Levin, `mpmath.quadosc` |
| Cauchy principal value | `weight='cauchy', wvar=c` (QAWC) | |
| Vector-valued, many parameters | `quad_vec` | |

## What `quad`'s error estimate means

`scipy.integrate.quad` wraps QUADPACK (ported to C in SciPy 1.15): QAGS uses 21-point Gauss–Kronrod per subinterval with Wynn-ε extrapolation; defaults `epsabs=epsrel=1.49e-8`, `limit=50` subintervals ([docs](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.quad.html)). `abserr` is "an estimate of the absolute error": the difference of the Kronrod and Gauss values, scaled heuristically. It is not a bound. `IntegrationWarning` (subdivision limit, roundoff, divergence) means the tolerance was not reached; its absence certifies nothing. Use `full_output=1` to see `neval` and `last`.

A narrow feature missed by every node gives a confident wrong answer, and a breakpoint does not help if the tails are cut off:

```python
import math, warnings
import numpy as np
from scipy.integrate import quad
f = lambda x: np.exp(-((x - 7.3)/1e-3)**2)
exact = math.sqrt(math.pi)*1e-3
with warnings.catch_warnings():
    warnings.simplefilter("error")                      # no IntegrationWarning is raised
    val, err = quad(f, 0, 10)
assert val == 0.0 and err == 0.0                        # 21 evaluations, all on the zero tail
val, err = quad(f, 0, 10, points=[7.299, 7.3, 7.301])
assert err < 1e-15 and abs(val/exact - math.erf(1)) < 1e-9   # 16% of the mass lost; estimate says 1.7e-17
val, err = quad(f, 0, 10, points=[7.29, 7.31])          # bracket the whole feature
assert abs(val - exact) < 1e-12
```

`mpmath.quad` on the same integrand over [0, 10] returns about 10^−74419; with `[0, 7.3, 10]` it is correct. `mpmath.quad(..., error=True)` compares two successive levels: heuristic, and both its rules assume smoothness ("neither algorithm copes well with mid-interval singularities", [mpmath docs](https://mpmath.org/doc/current/calculus/integration.html)). For a proved enclosure use `acb.integral` (`rigorous-numerics`). `scipy.integrate.quadrature` and `romberg` were removed in SciPy 1.15.

## Extrapolation and acceleration

| Error model | Method | Call |
|---|---|---|
| e(h) = c h^p + … with known p | Richardson: (2^p T(h/2) − T(h))/(2^p − 1) | repeated: Romberg; Bulirsch–Stoer for ODEs |
| a_n ~ P(n)/Q(n) (algebraic tails, Σ1/k²) | Richardson in n | `mpmath.richardson(seq)` returns (v, c), c the largest weight = digits lost to cancellation: compute seq at much higher precision than the target ([docs](https://mpmath.org/doc/current/calculus/sums_limits.html)) |
| geometric or alternating, a_n − L ~ c λ^n | Aitken Δ², Shanks = Wynn ε | `mpmath.shanks(seq)` (Wynn ε table) |
| logarithmic convergence, alternating series with irregular terms | Levin u/t/v | `mpmath.levin`, `mpmath.nsum(f, [1, inf], method=...)` |

An accelerated value comes without a bound: report the observed order and the stability of the last few table entries. Applying Richardson with the wrong p (e.g. p = 2 to a function with a √x endpoint singularity, where trapezoid error is O(h^1.5)) makes the result worse, so measure p first:

```python
import math
import numpy as np
from scipy.integrate import trapezoid
exact = math.e - 1
T = lambda m: trapezoid(np.exp(np.linspace(0, 1, m + 1)), np.linspace(0, 1, m + 1))
e = [abs(T(m) - exact) for m in (16, 32, 64, 128)]
p = [math.log2(e[i]/e[i + 1]) for i in range(3)]
assert all(abs(q - 2) < 1e-3 for q in p)                # observed order 2
R = [(4*T(2*m) - T(m))/3 for m in (16, 32, 64)]
er = [abs(r - exact) for r in R]
assert all(abs(math.log2(er[i]/er[i + 1]) - 4) < 1e-2 for i in range(2))   # Richardson lifts it to 4
```

Asymptotic expansions of a slowly convergent integral or sum to 50+ digits for constant recognition belong to `experimental-mathematics`.
