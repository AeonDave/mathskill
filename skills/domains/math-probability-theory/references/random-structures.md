# Random structures: status of the main models (re-check every line dated here)

## Percolation

| Statement | Status | Source |
|---|---|---|
| Bond Z²: p_c = 1/2, θ(1/2) = 0 | Proved | Harris 1960 (θ(1/2) = 0), Kesten 1980 (Comm. Math. Phys. 74) |
| Site triangular: p_c = 1/2 | Proved | Kesten 1982 (book), via self-matching |
| Bond triangular 2 sin(π/18) ≈ 0.3473; bond hexagonal 1 − 2 sin(π/18) | Proved | Wierman 1981 (Adv. Appl. Probab. 13), star–triangle duality |
| Site Z², any Z^d with d ≥ 3 | No closed form; numerical values only (site Z² ≈ 0.59275) | Do not present a numerical p_c as exact |
| Mean-field exponents (triangle condition), nearest-neighbour Z^d | Proved for d ≥ 11, computer-assisted | [Fitzner–van der Hofstad, arXiv:1506.07977](https://arxiv.org/abs/1506.07977) (Hara–Slade had d ≥ 19); spread-out models d > 6 ([Duminil-Copin–Panis, arXiv:2410.03647](https://arxiv.org/abs/2410.03647) for a new route). 7 ≤ d ≤ 10 nearest-neighbour mean-field: open as of 2026-12 |
| θ(p_c) = 0 (continuity) on Z^d, 3 ≤ d ≤ 10 | **Changed in 2026.** Kozma–Nitzan reduced it, for all d ≥ 2, to a correlation inequality ([arXiv:2401.12397](https://arxiv.org/abs/2401.12397), 2024). AI-generated proofs of the inequality appeared in 2026 (OpenAI; a manuscript prompted by A. Bou-Rabee), followed by human expositions ([Blanc-Renaudie, arXiv:2610.10502](https://arxiv.org/abs/2610.10502); [Gouéré, arXiv:2610.30063](https://arxiv.org/abs/2610.30063); [Jorritsma, arXiv:2612.12949](https://arxiv.org/abs/2612.12949)), a random-cluster extension for q ≥ 1 ([Jiang–Lang–Sun, arXiv:2610.26419](https://arxiv.org/abs/2610.26419)) and reported Lean 4 formalizations | As of 2026-12-09: preprints, not yet refereed. Cite as "proved in 2026 preprints with independent expositions", check journal status first. Long-range kernels with fast decay: [Pei, arXiv:2611.01490](https://arxiv.org/abs/2611.01490) |
| Conformal invariance, Cardy's formula, convergence of interfaces to SLE₆ | Proved for **site percolation on the triangular lattice only** | [Smirnov 2001, arXiv:0909.4499](https://arxiv.org/abs/0909.4499); bond Z² conformal invariance open: universality across lattices is not a theorem |

Consequences of the triangular-lattice results (arm exponents, θ(p) = (p − 1/2)^{5/36 + o(1)}) are proved there only; on Z² they are conjectures. For d ≥ 3, mean-field exponents below d = 11 are not available even granting continuity.

## Random graphs and thresholds

- Every monotone property has a threshold (Bollobás–Thomason); a monotone property invariant under a transitive group has threshold window of length O(log(1/ε)/log n) in p (Friedgut–Kalai 1996); without symmetry no such sharpness follows. Friedgut's 1999 criterion (J. Amer. Math. Soc. 12) says a coarse threshold forces approximability by a local property; it gives a sharp threshold with a possibly n-dependent location, which is why "the 3-SAT threshold exists" is still open while "k-SAT has a sharp threshold sequence" is proved.
- Expectation threshold: p_c(F) = O(q(F) log ℓ(F)) for every increasing F ([Park–Pham, arXiv:2203.17207](https://arxiv.org/abs/2203.17207), the Kahn–Kalai conjecture); the fractional version is [Frankston–Kahn–Narayanan–Park, arXiv:1910.13433](https://arxiv.org/abs/1910.13433). The log factor is sharp in general (perfect matchings), so the theorem locates thresholds only up to log ℓ; the constant is not explicit in a usable form.
- Random k-SAT: the threshold exists and equals the 1RSB prediction for k ≥ k₀ with k₀ an unspecified absolute constant ([Ding–Sly–Sun, arXiv:1411.0650](https://arxiv.org/abs/1411.0650)). Small k, including k = 3, is not covered.
- The combinatorial machinery (containers, spread lemmas, second moment, Janson) belongs to `math-extremal-and-probabilistic-combinatorics`.

## SLE, self-avoiding walk, Ising

| Model | SLE_κ | Status |
|---|---|---|
| Loop-erased random walk / UST Peano curve | 2 / 8 | Proved (Lawler–Schramm–Werner 2004) |
| Critical Ising interfaces on Z² | 3 | Proved (Smirnov; Chelkak–Smirnov) |
| Percolation exploration, triangular site | 6 | Proved (Smirnov 2001) |
| Self-avoiding walk | 8/3 | Conjecture; the parafermionic observable gives half the discrete Cauchy–Riemann relations ([Duminil-Copin–Smirnov, arXiv:1007.0575](https://arxiv.org/abs/1007.0575)) |

- Connective constant of the hexagonal lattice μ = √(2 + √2) ≈ 1.84776: proved (Duminil-Copin–Smirnov, Ann. Math. 2012). No closed form is known on Z² (numerics ≈ 2.63816). SAW on Z^d, d ≥ 5: mean-field scaling (Hara–Slade 1992); d = 3, 4 open (d = 4 has log corrections predicted; weakly self-avoiding results exist).

## Random matrices

- Edge: for Wigner matrices normalized with E|H_ij|² = 1 off the diagonal, (λ_max − 2√n) n^{1/6} ⇒ TW_β (β = 1 real symmetric, 2 Hermitian). Tracy–Widom: GUE in [Comm. Math. Phys. 159 (1994), arXiv:hep-th/9211141](https://arxiv.org/abs/hep-th/9211141). A different variance convention (e.g. density ∝ e^{−tr H²} gives off-diagonal variance 1/2) moves the centring to √(2n) and the scale by √2: state the normalization.
- Bulk universality of local statistics depends on the first four moments (four moment theorem, [Tao–Vu, arXiv:0906.0510](https://arxiv.org/abs/0906.0510)); the Erdős–Schlein–Yau dynamical approach removes moment matching. Universality for a new ensemble (sparse, heavy-tailed, structured) is a theorem only when one of these frameworks covers it: heavy tails with infinite fourth moment change the edge.
- Evaluate TW distributions by Bornemann's Fredholm determinant quadrature, not by simulating matrices; the mean of TW₂ is −1.7710868…:

```python
import numpy as np
from scipy.special import airy
from scipy.integrate import quad

def F2(s, m=60):
    # F2(s) = det(I - K_Airy) on L^2(s, oo); Gauss-Legendre Nystrom on (s, s + 16)
    x, w = np.polynomial.legendre.leggauss(m)
    x = s + 8 * (x + 1); w = 8 * w
    ai, aip, _, _ = airy(x)
    X, Y = np.meshgrid(x, x, indexing="ij")
    with np.errstate(invalid="ignore", divide="ignore"):
        K = (ai[:, None] * aip[None, :] - aip[:, None] * ai[None, :]) / (X - Y)
    K[np.diag_indices(m)] = aip**2 - x * ai**2
    sw = np.sqrt(w)
    return np.linalg.det(np.eye(m) - sw[:, None] * K * sw[None, :])

mean = quad(lambda s: 1 - F2(s), 0, 12, limit=200)[0] - quad(F2, -12, 0, limit=200)[0]
assert abs(mean + 1.7710868) < 1e-6         # run 2026-12-09: -1.7710868074
```

The quadrature converges exponentially in m but is floating-point evidence; it is not a certified enclosure. Random matrices used as tools (matrix concentration, sketching): `math-linear-algebra`; free probability: `math-functional-analysis`.

## KPZ universality and interacting particle systems

- KPZ equation well-posed via regularity structures and coincides with the Cole–Hopf solution ([Hairer, arXiv:1109.6811](https://arxiv.org/abs/1109.6811)).
- KPZ fixed point constructed from TASEP with arbitrary initial data ([Matetski–Quastel–Remenik, Acta Math. 227 (2021), arXiv:1701.00018](https://arxiv.org/abs/1701.00018)); directed landscape constructed from Brownian last passage percolation ([Dauvergne–Ortmann–Virág, Acta Math. 229 (2022), arXiv:1812.00309](https://arxiv.org/abs/1812.00309)); finite-range ASEP and the KPZ equation converge to the KPZ fixed point under 1:2:3 scaling ([Quastel–Sarkar, arXiv:2008.06584](https://arxiv.org/abs/2008.06584)).
- Status as of 2026-12: convergence is proved for integrable or near-integrable models; first-passage percolation, the Eden model and generic growth models are conjectured to be in the class with no proof of the 1/3 fluctuation exponent. "Exponent 1/3 observed numerically" is evidence, not a result.
- Contact process: λ_c on Z has no closed form (numerics ≈ 1.6489); the process dies out at criticality (Bezuidenhout–Grimmett 1990). Voter model: clustering in d ≤ 2, coexisting stationary measures in d ≥ 3 (duality with coalescing random walks). TASEP hydrodynamics: entropy solution of Burgers' equation; use duality or exact formulas before simulation.
