# Random structures: status of the main models (re-check every line dated here)

## Percolation

| Statement | Status | Source |
|---|---|---|
| Bond Z²: p_c = 1/2, θ(1/2) = 0 | Proved | Harris 1960 (θ(1/2) = 0), Kesten 1980 (Comm. Math. Phys. 74) |
| Site triangular: p_c = 1/2 | Proved | Kesten 1982 (book), via self-matching |
| Bond triangular 2 sin(π/18) ≈ 0.3473; bond hexagonal 1 − 2 sin(π/18) | Proved | Wierman 1981 (Adv. Appl. Probab. 13), star–triangle duality |
| Site Z², any Z^d with d ≥ 3 | No closed form; numerical values only (site Z² ≈ 0.59275) | Do not present a numerical p_c as exact |
| Mean-field exponents, Bernoulli bond | Use [Fitzner–van der Hofstad](https://arxiv.org/abs/1506.07977) for nearest-neighbour Z^d, d ≥ 11 (computer-assisted infrared bound), [Duminil-Copin–Panis](https://arxiv.org/abs/2410.03647) for sufficiently spread-out d > 6. | A critical triangle bound is extra input beyond extinction. |
| No infinite cluster at criticality | 2026 [Bernoulli bond target](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/CriticalPercolation.lean#L48-L58) covers every infinite connected locally finite quasi-transitive graph with p_c<1. The line fails the last hypothesis. | [Bond and site on Z³](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/CriticalZ3.lean#L50-L58) and [independent exposition, Thm 1 and discussion](https://arxiv.org/pdf/2612.12949#page=1) for the lattice comparison. Use [percolation-gluing.md](percolation-gluing.md) for a finite certificate. |
| Nonuniqueness phase | For positive isoperimetry on the same graph class see [tree-factors.md](tree-factors.md). | The same kernel also tests factor-of-iid claims for tree Ising spins. |
| Cardy and critical exponents | Separate 2026 claims extend beyond [triangular site](https://arxiv.org/abs/0909.4499). | Use [planar-interfaces.md](planar-interfaces.md) for square bond, Poisson–Voronoi and FK. |

## Random graphs and thresholds

- For random SAT with proper clauses, use [random-constraint-thresholds.md](random-constraint-thresholds.md). A sharp window at a moving centre, a limiting density for each fixed k ≥ 3 (2026), a computable centre and a finite-size error estimate require different arguments.
- For expectation thresholds, spread measures and the logarithmic loss in Park–Pham use `math-extremal-and-probabilistic-combinatorics`. [Friedgut–Kalai](https://www.ams.org/proc/1996-124-10/S0002-9939-96-03732-X/S0002-9939-96-03732-X.pdf#page=1) gives a window O(log(1/ε)/log n) in p for an increasing event transitive on n independent bits. The absolute scale can be useless near zero. For “at least one success” the quantile at level a is 1−(1−a)^{1/n}, so even transitivity allows constant **relative** width.

## SLE, self-avoiding walk, Ising

| Model | SLE_κ | Status |
|---|---|---|
| Loop-erased random walk / UST Peano curve | 2 / 8 | Proved (Lawler–Schramm–Werner 2004) |
| Spin / FK interfaces for critical Ising | 3 / 16⁄3 | [Chelkak et al.](https://arxiv.org/abs/1312.0533) |
| Percolation exploration | 6 | Check lattice, event and approximation in [planar-interfaces.md](planar-interfaces.md). |
| Self-avoiding walk | 8/3 | Conjecture; the parafermionic observable gives half the discrete Cauchy–Riemann relations ([Duminil-Copin–Smirnov, arXiv:1007.0575](https://arxiv.org/abs/1007.0575)) |

## Fixed-length walk, polygon or bridge?

On the honeycomb lattice use [Duminil-Copin–Smirnov](https://arxiv.org/abs/1007.0575) for μ=√(2+√2). The connective constant alone cannot give a diameter exponent. The [September 2026 fixed-length manuscript](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Mass-and-covering-exponents-for-fixed-length-honeycomb-walks-September-26-2026/build/sections/00_introduction.tex#L8-L62) concerns a uniform n-edge self-avoiding walk from a fixed vertex with free endpoint. Its diameter D is n^{3/4±δ} and mass in a ball of radius r ∈ [1,n] about **any visited vertex** is within factors n^{±δ} of min(n,r^{4/3}), simultaneously, except with probability O_{δ,K}(n⁻ᴷ) for every fixed δ,K>0. The [selected Lean results](https://github.com/openai/math/blob/0a7d702ba75d/lean/docs/237.md) concern bridge, free energy, strip and chord estimates. Do not label the full fixed-length assertion Lean-checked on that basis.

**Transfer to pair energies.** For fixed s>0 sum |x−y|⁻ˢ over ordered distinct visited vertices and divide by (n+1)². Under the manuscript estimates the result is n^{−min(3s/4,1)+o(1)}, also in expectation. Indeed the contributions up to radius n^{3/4} sum to at most

    O(n^{δ−1} Σ_{dyadic r ≤ n^{3/4}} r^{4/3−s}).

Larger separations cost O(n^{−3s/4}). The diameter gives a lower bound of order D⁻ˢ and the n adjacent pairs give order n⁻¹. Unit spacing bounds the bad-event contribution. The slack absorbs a logarithm at s=4/3 and cannot determine it. This argument weights *all* pairs. A polygon with one edge deleted can have huge diameter and endpoints one step apart. Neither a fixed end-to-end lower bound nor SLE_{8/3} follows.

## First-passage geometry on the planar square lattice

- For iid **atomless** nonnegative edge times X the [2026 no-bigeodesics manuscript](https://github.com/openai/math/blob/0a7d702ba75d/preprints/No-bigeodesics-in-planar-first-passage-percolation-September-24-2026/build/sections/01-introduction.tex#L18-L37) requires E[min(X₁,…,X₄)²]<∞. Test ∫₀^∞ t P(X>t)⁴ dt. A Pareto law with tail t^{−α} above 1 passes exactly for α>1/2, even allowing infinite mean. It excludes doubly infinite paths minimizing every finite segment. Passing from one long finite geodesic per box to such a path requires keeping them through a common finite set.
- For iid Gamma edge times (shape and rate positive), the [2026 differentiability targets](https://github.com/openai/math/blob/0a7d702ba75d/lean/docs/212.md) give a unique supporting line at each unit boundary point. To infer a unique contact point for a fixed line one needs strict convexity. The [manuscript](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Strict-convexity-and-differentiability-of-the-planar-exponential-first-passage-limit-shape-September-24-2026/build/sections/introduction.tex#L21-L49) claims that further conclusion for the exponential case. A segment thickened by a disk has a C¹ boundary with flat sides. Neither property specifies a fluctuation exponent.

## Random matrices

- For a real symmetric Wigner matrix W with independent upper triangle, fixed centered iid off-diagonal law X of variance one and a fixed centered iid diagonal law of finite variance, (λ_max(W)−2√n)n^{1/6} ⇒ TW₁ **iff** t⁴P(|X|>t)→0. See [Lee–Yin, Def. 1.1 and Thm 1.2](https://arxiv.org/pdf/1206.2251#page=3), also for their complex symmetry assumptions and TW₂. Test the tail directly. After symmetrizing and rescaling to unit variance, tails proportional to t⁻⁴ and t⁻⁴/log t both have infinite fourth moment but only the latter passes. With off-diagonal variance σ², divide W by σ before applying this centring and scaling.
- A [four-moment comparison](https://arxiv.org/abs/0906.0510) gives sufficient conditions for transferring statistics. It does not imply that different fourth moments force different bulk limits. Neither the edge test above nor ordinary Wigner comparisons automatically cover n-dependent sparse laws.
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
assert abs(mean + 1.7710868) < 1e-6
```

The quadrature converges exponentially in m but is floating-point evidence; it is not a certified enclosure. Random matrices used as tools (matrix concentration, sketching): `math-linear-algebra`; free probability: `math-functional-analysis`.

## KPZ universality and interacting particle systems

- KPZ equation well-posed via regularity structures and coincides with the Cole–Hopf solution ([Hairer, arXiv:1109.6811](https://arxiv.org/abs/1109.6811)).
- KPZ fixed point constructed from TASEP with arbitrary initial data ([Matetski–Quastel–Remenik, Acta Math. 227 (2021), arXiv:1701.00018](https://arxiv.org/abs/1701.00018)); directed landscape constructed from Brownian last passage percolation ([Dauvergne–Ortmann–Virág, Acta Math. 229 (2022), arXiv:1812.00309](https://arxiv.org/abs/1812.00309)); finite-range ASEP and the KPZ equation converge to the KPZ fixed point under 1:2:3 scaling ([Quastel–Sarkar, arXiv:2008.06584](https://arxiv.org/abs/2008.06584)).
- Status as of 2026-12: convergence is proved for integrable or near-integrable models; first-passage percolation, the Eden model and generic growth models are conjectured to be in the class with no proof of the 1/3 fluctuation exponent. "Exponent 1/3 observed numerically" is evidence, not a result.
- Contact process: λ_c on Z has no closed form (numerics ≈ 1.6489); the process dies out at criticality (Bezuidenhout–Grimmett 1990). Voter model: clustering in d ≤ 2, coexisting stationary measures in d ≥ 3 (duality with coalescing random walks). TASEP hydrodynamics: entropy solution of Burgers' equation; use duality or exact formulas before simulation.
