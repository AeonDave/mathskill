# Fourier analysis on groups, Poisson summation, interpolation, numerical transforms, extremizers

## Finite and locally compact groups
| Setting | Transform and identity | Pitfall |
|---|---|---|
| Finite abelian G | f̂(χ) = Σ_g f(g)χ̄(g); Ĝ ≅ G non-canonically; Parseval Σ|f̂|² = |G| Σ|f|² | identifying Ĝ with G picks a pairing; state it (e.g. χ_a(x) = e^{2πi a·x/n}) |
| Finite nonabelian G | f̂(ρ) = Σ_g f(g)ρ(g) over unitary irreps; Σ|f(g)|² = (1/|G|) Σ_ρ d_ρ ‖f̂(ρ)‖²_HS; inversion f(g) = (1/|G|) Σ_ρ d_ρ tr(f̂(ρ)ρ(g)^*) | forgetting d_ρ, or using a non-unitary basis, breaks Plancherel (checked below). Character tables and irreps: `math-representation-theory` |
| Compact G | Peter–Weyl: L²(G) = ⊕ d_ρ copies of ρ | uniform convergence of Fourier series fails as on T |
| LCA G | Pontryagin: Ĝ^ ≅ G; Z^ = T, R and Q_p self-dual, A_Q self-dual with Q discrete and A_Q/Q compact dual to Q | Haar measures on G and Ĝ must be normalized jointly for Plancherel to hold with constant 1 |

Support uncertainty: on finite abelian G, |supp f|·|supp f̂| ≥ |G| (Donoho–Stark; equality on cosets of subgroups). On Z/p, p prime: |supp f| + |supp f̂| ≥ p + 1 ([Tao, arXiv math/0308286](https://arxiv.org/abs/math/0308286)), via Chebotarev's theorem that every minor of the DFT matrix is nonzero; it fails for composite n (indicator of a subgroup). Fourier methods for density and sumset problems in Z/N and F_p^n belong to `math-additive-combinatorics`.

```python
import itertools, numpy as np
G = list(itertools.permutations(range(3)))                       # S_3
def sign(p): return np.linalg.det(np.eye(3)[list(p)])
def std(p):                                                       # unitary 2-dim irrep
    P = np.eye(3)[:, list(p)]
    B = np.linalg.qr(np.array([[1., -1, 0], [0, 1, -1]]).T)[0]   # orthonormal basis of sum-zero plane
    return B.T @ P @ B
reps = [(1, lambda p: np.eye(1)), (1, lambda p: np.array([[sign(p)]])), (2, std)]
rng = np.random.default_rng(1)
f = dict(zip(G, rng.standard_normal(6) + 1j*rng.standard_normal(6)))
hat = [(d, sum(f[g]*r(g) for g in G)) for d, r in reps]
lhs = sum(abs(v)**2 for v in f.values())
assert np.isclose(lhs, sum(d*np.sum(abs(F)**2) for d, F in hat)/6)       # Plancherel with d_rho
assert not np.isclose(lhs, sum(np.sum(abs(F)**2) for d, F in hat)/6)     # abelian formula fails
```

## Poisson summation and packing bounds
- For a lattice Λ ⊂ R^d with dual Λ*: Σ_{x∈Λ} f(x+v) = covol(Λ)^{−1} Σ_{y∈Λ*} f̂(y)e^{2πi⟨y,v⟩}, valid for Schwartz f, or for continuous f with |f(x)|, |f̂(x)| ≲ (1+|x|)^{−d−δ}, δ > 0. Continuity fixes the representative. Changing f at one lattice point can otherwise change one side alone.
- **Cohn–Elkies LP bound** ([arXiv math/0110009](https://arxiv.org/abs/math/0110009), Ann. of Math. 2003): f admissible, f(x) ≤ 0 for |x| ≥ r, f̂ ≥ 0, f(0) = f̂(0) > 0 ⇒ packing density ≤ vol(B(r/2)). Sharp in d = 8 ([Viazovska, arXiv 1603.04246](https://arxiv.org/abs/1603.04246)) and d = 24 ([Cohn–Kumar–Miller–Radchenko–Viazovska, arXiv 1603.06518](https://arxiv.org/abs/1603.06518)); universal optimality of E_8 and Leech via radial Fourier interpolation ([arXiv 1902.05438](https://arxiv.org/abs/1902.05438)). In other dimensions the numerically optimised LP value is not believed sharp; a numerically found f gives a valid bound only after its sign conditions are verified rigorously (interval arithmetic, `math-rigorous-numerics`). Packing records and SDP improvements: `math-discrete-geometry`.

## Fourier interpolation
[Radchenko–Viazovska, arXiv 1701.00265](https://arxiv.org/abs/1701.00265) (Publ. Math. IHÉS 2019): every Schwartz f on R is determined by f and f̂ at {0, ±√1, ±√2, …}, with an explicit formula whose kernels come from weakly holomorphic modular forms for the theta group; read the paper for the treatment of odd f. Do not thin or perturb the node set on the strength of this formula alone: uniqueness for other node sets is a separate theorem to locate. Higher-dimensional radial analogue at E_8/Leech distances: CKMRV above.

## Numerical Fourier transforms: conventions
| Library | Forward | Normalization | Ordering |
|---|---|---|---|
| numpy `fft.fft`, `scipy.fft.fft` | e^{−2πijk/n} | `norm="backward"` (default): none forward, 1/n inverse; `"ortho"`: 1/√n both; `"forward"`: 1/n forward | k = 0..n/2−1, then negatives; `fftfreq`, `fftshift` |
| FFTW ([manual §4.8.1](https://www.fftw.org/fftw3_doc/The-1d-Discrete-Fourier-Transform-_0028DFT_0029.html), 3.3.11) | FFTW_FORWARD = sign −1 | unnormalized both ways: forward then backward multiplies by n | positive frequencies first, negatives backwards in the second half |
| FINUFFT `nufft1d1(x, c, n_modes, eps=1e-6, isign=1)` ([docs](https://finufft.readthedocs.io/en/latest/python.html)) | type 1 default sign **+1**; points x in [−π, π) | none | modes −N/2..N/2−1 (centered); `modeord=1` gives FFT order |
| Mathematica `Fourier` ([docs](https://reference.wolfram.com/language/ref/Fourier.html)) | default `FourierParameters -> {0,1}`: e^{+2πi(r−1)(s−1)/n}, sign opposite to numpy/FFTW | 1/√n by default | 1-based |

FINUFFT and Mathematica are doc-verified only here. FINUFFT `eps` is a requested relative tolerance, not a proved error bound.

```python
import numpy as np, scipy.fft
rng = np.random.default_rng(0); n = 64; j = np.arange(n)
x = rng.standard_normal(n) + 1j*rng.standard_normal(n)
X = np.fft.fft(x)
assert np.allclose(X[5], np.sum(x*np.exp(-2j*np.pi*j*5/n)))        # sign -, no 1/n
assert np.isclose(np.sum(abs(X)**2), n*np.sum(abs(x)**2))           # Parseval needs factor n
assert np.isclose(np.sum(abs(np.fft.fft(x, norm="ortho"))**2), np.sum(abs(x)**2))
assert np.allclose(np.fft.ifft(X), x) and np.allclose(scipy.fft.fft(x), X)
f = np.fft.fftfreq(n, d=1/n)
assert f[n//2] == -n//2 and f[n//2 - 1] == n//2 - 1                 # negatives in second half
assert np.allclose(np.exp(2j*np.pi*(3+n)*j/n), np.exp(2j*np.pi*3*j/n))   # aliasing k ~ k+n
```

- Continuous transform from samples at spacing h on a centered grid: f̂(m/(nh)) ≈ h·(phase from the grid origin)·DFT, with `ifftshift` before and `fftshift` after; error = aliasing of f̂ beyond the Nyquist frequency 1/(2h) plus truncation of f. Neither is controlled by refining one of h, nh alone.
- Gibbs: partial sums of a jump overshoot by (1/π)Si(π) − 1/2 ≈ 8.95% of the jump, independent of N; Fejér (Cesàro) means have a positive kernel and no overshoot. A spike near a discontinuity in a computed spectrum or reconstruction is not a feature of f.

```python
import numpy as np
from scipy.special import sici
x = np.linspace(1e-6, 0.2, 200001)
S = sum(4/np.pi*np.sin(k*x)/k for k in range(1, 2002, 2))     # square wave, jump 2 at 0
limit = 2/np.pi*sici(np.pi)[0]                                   # 1.178979...
assert abs(S.max() - limit) < 1e-3 and abs((limit - 1)/2 - 0.0895) < 1e-3
```

## Sharp constants and extremizers: status
| Inequality | Extremizers | Status (re-check) |
|---|---|---|
| Hausdorff–Young, 1 < p ≤ 2 | Gaussians; Babenko–Beckner constant | theorem |
| Tomas–Stein L²(S²) → L⁴(R³) | constants | theorem ([Foschi, arXiv 1310.2510](https://arxiv.org/abs/1310.2510)) |
| L^q(S^{d−1}) → L^{2k}(R^d): k = 2, q ≥ 2, 3 ≤ d ≤ 7; k = 2, q ≥ 4, d ≥ 8; k ≥ 3, q ≥ 2k | constants (complex extremizers characterised) | theorem ([Carneiro–Oliveira e Silva, arXiv 1404.1106](https://arxiv.org/abs/1404.1106)) |
| Tomas–Stein endpoint L²(S^{d−1}) → L^{2(d+1)/(d−1)}, d ≠ 3 (incl. circle, L⁶) | constants conjectured | open; the sharp L² → L⁴ families of [arXiv 2410.23106](https://arxiv.org/abs/2410.23106) (2024, all d ≥ 3) meet this endpoint only in d = 3 |
| Strichartz for Schrödinger, d = 1 (L⁶) and d = 2 (L⁴) | Gaussians | theorem ([Foschi, arXiv math/0404011](https://arxiv.org/abs/math/0404011)); other d: Gaussians conjectured |
| Agmon–Hörmander L² restriction on spheres | switches between constants and non-symmetric at Bessel zeros | [arXiv 2107.14273](https://arxiv.org/abs/2107.14273) |

Numerical extremizer search (spherical-harmonic or Hermite coefficients, gradient ascent on the ratio) produces lower bounds for the sharp constant and evidence of local maximality. It does not prove a global maximizer; the theorems above use exact convolution identities of the surface measure (even exponents), which is why odd and non-integer exponents stay open.

## Littlewood signs and a whole-circle certificate

For N ≥ 2 signs (integers ±1) distinguish the [2026 manuscript's two-sided uniform band](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Ultraflat-real-Littlewood-polynomials-October-5-2026/build/sections/introduction.tex#L15-L29) from the Lean targets [one-sided maximum](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/AsymptoticallyMinimalLittlewood.lean#L12-L19) and [all fixed finite moments of the modulus error](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/LittlewoodFiniteFlatness.lean#L18-L34). Neither target supplies a signing algorithm, a usable threshold or a uniform lower bound.

Prune candidates before sampling. Write cⱼ = Σᵢ aᵢ aᵢ₊ⱼ over *overlapping* indices, 1 ≤ j < N. Then S(cos t) = |P(eⁱᵗ)|² = N + 2Σ cⱼ Tⱼ(cos t) in Chebyshev polynomials. Orthogonality gives mean N and variance V = 2Σ cⱼ² under uniform angle. For a required squared band [L,U],

    2 floor(N/2) ≤ V ≤ (U−N)(N−L).

The left side counts correlations of odd length. The right follows by averaging (U−S)(S−L) ≥ 0. For the upper constraint alone use L = 0, so U ≥ N + V/N. The binary merit factor N²/V therefore gives an immediate rejection test, without controlling either extremum exactly.

The N-point DFT folds cⱼ into cⱼ + c_{N−j}. All folded values can vanish even when S leaves [1,7] at N = 4. Certify a **strict** rational band by one interior sign and [no boundary root](https://docs.sympy.org/latest/modules/polys/reference.html#sympy.polys.polytools.count_roots) on the closed interval. Reserve this exact check for finalists, since monomial coefficients grow rapidly.

```python
from operator import index
from numbers import Rational as Q
from sympy import Poly, Rational, Symbol, chebyshevt

def envelope(a, lo, hi):
    a = tuple(map(index, a))    # widen fixed-width integers before summation
    assert a and set(a) <= {-1, 1} and isinstance(lo,Q) and isinstance(hi,Q)
    lo, hi = Rational(lo), Rational(hi)
    assert lo < hi
    n, x = len(a), Symbol("x")
    c = [sum(u*v for u,v in zip(a, a[j:])) for j in range(1,n)]
    S = Poly(n + 2*sum(v*chebyshevt(j,x) for j,v in enumerate(c,1)), x)
    return all(g.eval(0) > 0 and g.count_roots(-1,1) == 0
               for g in (S-lo, hi-S))

a = [1,1,1,-1]
assert all(sum(a[i]*a[(i+j)%4] for i in range(4)) == 0 for j in (1,2,3))
assert not envelope(a, 1, 7)
assert envelope(a, Rational(9,10), Rational(71,10))
assert not envelope([1,1], 0, 5)       # touches zero at x = -1
```

Here S(x) = 4 + 8x(1−x²). Its excursions are ±16/(3√3). For a closed band, isolate the boundary roots and check signs on all complementary intervals so tangencies can pass.
