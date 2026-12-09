# Dispersive estimates, solitons, integrability, Monge–Ampère, homogenization

## Strichartz estimates: admissible exponents and where they fail

| Equation on R^d | Admissible (q, r) | Endpoint |
|---|---|---|
| Schrödinger e^{itΔ} | 2/q + d/r = d/2, 2 ≤ q, r ≤ ∞ | (2, 2d/(d−2)) holds for d ≥ 3 (Keel–Tao 1998); (2, ∞) fails in d = 2 (Montgomery-Smith; see [Tao 1998](https://arxiv.org/abs/math/9811168): it holds for radial data) |
| Wave, Ḣ^γ data | 1/q + (d−1)/(2r) ≤ (d−1)/4, scaling 1/q + d/r = d/2 − γ | (2, 2(d−1)/(d−3)) for d ≥ 4; (2, ∞) fails in d = 3 |
| Inhomogeneous | Any admissible pair on the left, any dual admissible pair on the right | Same exceptions |

Off R^d the estimates lose: on compact manifolds Strichartz holds with a loss of derivatives; on tori T^d the periodic estimates come from ℓ² decoupling with an ε-loss. Check the geometry before importing an R^d estimate into a periodic or bounded-domain problem.

```python
from fractions import Fraction as F
def schrodinger_admissible(q, r, d):
    """2/q + d/r = d/2, 2 <= q, r <= oo, (q, r, d) != (2, oo, 2); None means infinity."""
    inv_q = F(0) if q is None else 1 / F(q)
    inv_r = F(0) if r is None else 1 / F(r)
    if not (0 <= inv_q <= F(1, 2) and 0 <= inv_r <= F(1, 2)):
        return False
    if d == 2 and inv_q == F(1, 2) and inv_r == 0:
        return False                      # endpoint fails in d = 2
    return 2 * inv_q + d * inv_r == F(d, 2)
assert schrodinger_admissible(2, 6, 3)                # Keel-Tao endpoint, d = 3
assert not schrodinger_admissible(2, None, 2)         # (2, oo) in d = 2: false
assert schrodinger_admissible(4, None, 1)             # d = 1: (4, oo)
# quintic NLS in R^3: L^10_{t,x} from the pair (10, 30/13) plus W^{1,30/13} in L^10
assert schrodinger_admissible(10, F(30, 13), 3)
assert F(1, 10) == F(13, 30) - F(1, 3)
# Vakhitov-Kolokolov for i u_t + Lap u + |u|^(p-1) u = 0: ||Q_w||_2^2 ~ w^(2/(p-1) - d/2),
# ground states orbitally stable iff the exponent is > 0 iff p < 1 + 4/d
vk = lambda p, d: F(2) / (p - 1) - F(d, 2)
assert vk(3, 1) > 0 and vk(3, 2) == 0 and vk(3, 3) < 0  # cubic: stable, critical, unstable
print("ok")
```

## Critical NLS and wave problems: what is proved

| Problem | Result | Source |
|---|---|---|
| Defocusing energy-critical NLS, R³ | Global well-posedness and scattering in Ḣ¹, all data | [CKSTT 2004](https://arxiv.org/abs/math/0402129) |
| Focusing energy-critical NLS, radial, d = 3, 4, 5 | Below the ground state W: scattering if ‖∇u_0‖ < ‖∇W‖, blow-up if larger | [Kenig–Merle 2006](https://arxiv.org/abs/math/0610266) |
| Defocusing mass-critical NLS | Global and scattering in L², d ≥ 3 and d = 1 (d = 2 separately) | [Dodson d ≥ 3](https://arxiv.org/abs/0912.2467), [d = 1](https://arxiv.org/abs/1010.0040) |
| KdV on R | Globally well posed in H^{-1}, sharp among H^s | [Killip–Visan 2018](https://arxiv.org/abs/1802.04851) |

Ground-state stability: Grillakis–Shatah–Strauss reduces orbital stability of Q_ω to the sign of d/dω ‖Q_ω‖² (the snippet). Mass-critical ground states are unstable by blow-up (pseudo-conformal), not by dispersion. Orbital stability is stability modulo symmetries; asymptotic stability needs dispersive estimates for the linearized operator and spectral assumptions (no embedded eigenvalues or resonances), which are hypotheses to verify, often numerically.

## Soliton resolution: status as of 2026-12-09 (re-check)

Soliton resolution says a bounded solution decouples into modulated solitons plus radiation.

| Setting | Proved | Source |
|---|---|---|
| Focusing energy-critical wave, radial, d = 3 | Yes | [Duyckaerts–Kenig–Merle 2012](https://arxiv.org/abs/1204.0031) |
| Same, radial, all odd d ≥ 3 | Yes | [DKM 2019](https://arxiv.org/abs/1912.07664) |
| Same, radial, d ≥ 4 (continuous in time) | Yes | [Jendrej–Lawrie 2022](https://arxiv.org/abs/2203.09614) |
| Same, nonradial, d = 3, 4, 5 | Along a sequence of times only | [Duyckaerts–Jia–Kenig–Merle 2016](https://arxiv.org/abs/1601.01871) |
| Equivariant wave maps R^{1+2} → S², every class k | Yes, continuous in time | [Jendrej–Lawrie 2021](https://arxiv.org/abs/2106.10738) |
| Focusing cubic NLS in 1D (integrable) | Multi-soliton in each space-time cone, error O(t^{-3/4}); needs one L² moment and derivative and no spectral singularities | [Borghese–Jenkins–McLaughlin 2016](https://arxiv.org/abs/1604.07436) |
| 3D energy-critical wave, nonradial, forward-global, bounded | Preprint, unverified: a single sign-changing core with two subsequential limits in distinct similarity orbits of one conformal class, claimed to disprove the fixed-profile statement; the authors propose a reformulation with the profile free to move in a conformal class | [Chen–Holmer–Shen 2026-11, 2611.17291](https://arxiv.org/abs/2611.17291), [2612.11685](https://arxiv.org/abs/2612.11685) |

As of 2026-12-09 no nonradial continuous-in-time proof is among these abstracts, and a November 2026 preprint (last row) claims the fixed-profile statement is false in 3D; treat it as unverified until it is refereed, and search arXiv before citing the nonradial case as proved or open.

## Integrable systems and inverse scattering

Use inverse scattering when the equation has a Lax pair (KdV, mKdV, cubic NLS in 1D, sine-Gordon, Benjamin–Ono, KP). It gives: conserved quantities at every regularity level (the source of low-regularity well-posedness such as Killip–Visan), explicit multi-solitons, and long-time asymptotics via the Deift–Zhou nonlinear steepest descent or its ∂̄ extension. Hypotheses to check: decay of the data (weighted spaces), absence of spectral singularities or embedded eigenvalues for non-self-adjoint Lax operators (focusing NLS), and genericity. Nonintegrable perturbations destroy exact soliton collisions; integrable results transfer only as approximations on finite time scales.

## Monge–Ampère and optimal transport regularity

| Setting | Regularity | Barrier |
|---|---|---|
| det D²u = f, 0 < λ ≤ f ≤ Λ, convex u, strictly convex | Caffarelli (1990): C^{1,α}; f ∈ C^α gives C^{2,α}; f continuous gives W^{2,p} for all p < ∞ | Strict convexity is essential: Pogorelov's examples (n ≥ 3) contain a line segment and are not C^{1,1} |
| det D²u ≤ 1 in 2D | W^{2,1} can fail | [Mooney 2015](https://arxiv.org/abs/1509.05661) |
| Optimal transport, quadratic cost (Brenier map ∇u) | Caffarelli: smooth densities on a convex target give a smooth map | Nonconvex target: the map can be discontinuous |
| General cost c(x,y) | Ma–Trudinger–Wang (2005) condition (A3) gives a priori estimates | MTW is necessary for continuity for all smooth positive data ([Loeper 2005/2009](https://arxiv.org/abs/math/0504137)); squared distance on a Riemannian manifold needs nonnegative sectional curvature for MTW (per Loeper) |

Numerical OT (Sinkhorn, semi-discrete Newton) gives entropic or discrete approximations; regularity statements need the continuous theorem above, and entropic maps converge only as the regularization ε → 0.

## Mean field games (pointer)

The MFG system couples a backward Hamilton–Jacobi–Bellman equation with a forward Fokker–Planck equation. Lasry–Lions monotonicity of the coupling gives uniqueness; without it, multiple equilibria occur. Convergence of N-player Nash equilibria to the MFG limit goes through the master equation on the space of measures ([Cardaliaguet–Delarue–Lasry–Lions 2015/2019](https://arxiv.org/abs/1509.02505)). Probabilistic formulations belong to `math-probability-theory`, optimization formulations to `math-optimization`.

## Homogenization essentials

The homogenized coefficient is not the average of a(x/ε). In 1D it is the harmonic mean; in higher dimensions it comes from the cell problem div(a(y)(e_i + ∇χ_i)) = 0 on the torus, ā e_i = ∫ a(e_i + ∇χ_i), and lies between the harmonic and arithmetic means (Voigt–Reuss bounds), equal to neither in general.

```python
import numpy as np
# -(a(x/eps) u')' = 1 on (0,1), u(0)=u(1)=0, a(y) = 2 + sin(2 pi y)
a = lambda y: 2.0 + np.sin(2*np.pi*y)
eps, N = 1/32, 32*50                        # 50 grid cells per period
x = np.linspace(0, 1, N + 1); h = 1/N
am = a((x[:-1] + h/2)/eps)                  # coefficient at cell midpoints
main = (am[:-1] + am[1:])/h**2; off = -am[1:-1]/h**2
A = np.diag(main) + np.diag(off, 1) + np.diag(off, -1)
u = np.linalg.solve(A, np.ones(N - 1))
y = (np.arange(20000) + 0.5)/20000
a_harm = 1/np.mean(1/a(y))                  # = sqrt(3) for this a
a_arith = np.mean(a(y))                     # = 2
assert abs(a_harm - np.sqrt(3)) < 1e-6
u_hom = lambda c: x[1:-1]*(1 - x[1:-1])/(2*c)
err_h = np.max(abs(u - u_hom(a_harm))); err_a = np.max(abs(u - u_hom(a_arith)))
assert err_h < 5e-3 < err_a                 # harmonic mean is the effective coefficient
print(round(err_h, 5), round(err_a, 5))
```

Output: `0.00149 0.00972`. Rates: periodic, smooth data: ‖u_ε − u_0‖_{L²} = O(ε); in H¹ the first-order corrector is needed and boundary layers cap the error at O(ε^{1/2}). Uniform Lipschitz and W^{1,p} estimates in ε are the Avellaneda–Lin and Kenig–Lin–Shen theory ([Kenig–Lin–Shen 2010](https://arxiv.org/abs/1010.6114)); random stationary coefficients need quantitative ergodicity ([Armstrong–Kuusi–Mourrat](https://arxiv.org/abs/1705.05300)). Numerically, resolving ε needs mesh h ≪ ε; use multiscale methods (HMM, MsFEM, LOD) otherwise.
