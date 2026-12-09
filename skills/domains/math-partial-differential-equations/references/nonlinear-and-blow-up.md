# Nonlinear evolution: criticality, global existence, blow-up, shocks, free boundaries

## Compute the critical regularity first

Find the scaling symmetry, then the Sobolev index s_c whose homogeneous norm is invariant. Compare s_c with the regularity of every conserved or monotone quantity.

| Regime | Local theory | Global theory |
|---|---|---|
| s > s_c (subcritical) | Contraction; existence time depends only on ‖u_0‖_{H^s} | A coercive conserved quantity at level ≥ s gives global existence by iteration |
| s = s_c (critical) | Contraction; existence time depends on the profile of u_0, not its norm; small data global and scattering | Large data: concentration compactness + rigidity (below) |
| s < s_c (supercritical) | Usually ill posed: norm inflation, no continuous dependence | Conservation laws are too weak; this is why 3D Navier–Stokes is open |

```python
import sympy as sp
d, p, lam = sp.symbols('d p lambda', positive=True)
s = sp.symbols('s', real=True)
# NLS/NLW: u_lam(t,x) = lam^(2/(p-1)) u(lam^2 t, lam x) solves i u_t + Lap u = +-|u|^(p-1) u.
# Homogeneous H^s norm of u_lam(0) scales like lam^(2/(p-1) + s - d/2); critical s makes it 0.
s_c = sp.solve(sp.Eq(2/(p - 1) + s - d/2, 0), s)[0]
assert sp.simplify(s_c - (d/2 - 2/(p - 1))) == 0
assert s_c.subs({d: 3, p: 5}) == 1                    # quintic 3D: energy-critical
assert sp.simplify(s_c.subs(p, 1 + 4/d)) == 0          # p = 1 + 4/d: mass-critical
assert s_c.subs({d: 3, p: 3}) == sp.Rational(1, 2)     # cubic 3D: energy-subcritical
# Navier-Stokes: u_lam(t,x) = lam u(lam^2 t, lam x); ||u_lam(0)||_{H^s dot} ~ lam^(1 + s - 3/2)
assert sp.solve(sp.Eq(1 + s - sp.Rational(3, 2), 0), s)[0] == sp.Rational(1, 2)
print(s_c)
```

Output: `(d*p - d - 4)/(2*(p - 1))`. For 3D Navier–Stokes the critical spaces are Ḣ^{1/2} ⊂ L³ ⊂ Ḃ^{-1+3/p}_{p,∞} ⊂ BMO^{-1} ⊂ Ḃ^{-1}_{∞,∞}; the energy controls only s = 0, below s_c = 1/2 (supercritical). Small data in BMO^{-1} give global solutions (Koch–Tataru 2001); the largest space Ḃ^{-1}_{∞,∞} is ill posed by norm inflation ([Bourgain–Pavlović 2008](https://arxiv.org/abs/0807.0882)). Do not try to extend a small-data critical result to that space.

## Local existence by contraction

Write Duhamel u = S(t)u_0 + ∫ S(t−s)N(u)ds and contract in X = C_t H^s ∩ (Strichartz norms) on [0,T]. The nonlinear estimate ‖N(u)‖_{dual Strichartz} ≲ T^θ ‖u‖_X^p has θ > 0 exactly in the subcritical case; at s = s_c take T small so that ‖S(t)u_0‖_{Strichartz} is small (possible by dominated convergence, not uniformly in the norm). For derivative nonlinearities (KdV, wave maps, Zakharov) Strichartz is not enough: use Bourgain X^{s,b} spaces, null-form estimates, or gauge transforms. Strichartz pairs and their exceptions are in `dispersive-and-geometric.md`.

## Global existence vs blow-up

- Defocusing, energy-subcritical (H¹-subcritical) NLS/NLW: mass and energy are coercive at level H¹, so H¹ solutions are global.
- Focusing NLS with finite variance and E(u_0) < 0: Glassey's virial identity d²/dt² ∫|x|²|u|² ≤ 16E forces blow-up when p ≥ 1 + 4/d. Without finite variance or radial symmetry the general case needs separate arguments.
- Semilinear heat u_t = Δu + u^p on R^d: every positive solution blows up for 1 < p ≤ 1 + 2/d (Fujita; the critical case p = 1 + 2/d also blows up); above it small data are global.
- Burgers u_t + uu_x = 0 with smooth u_0: gradient blow-up at t* = −1/min u_0' (if min u_0' < 0); afterwards only weak solutions, selected by entropy.
- Concentration compactness and rigidity (Kenig–Merle): assume the scattering threshold E_c is below the conjectured one; a profile decomposition produces a minimal non-scattering solution whose orbit is precompact modulo symmetries; a virial/Morawetz rigidity argument rules it out. [Kenig–Merle 2006](https://arxiv.org/abs/math/0610266): energy-critical focusing NLS, radial, d = 3, 4, 5: E(u_0) < E(W) and ‖∇u_0‖_2 < ‖∇W‖_2 give global existence and scattering; with ‖∇u_0‖_2 > ‖∇W‖_2 (and E < E(W), u_0 ∈ H¹) the solution blows up in finite time. W is the ground state. The dichotomy is sharp at E(W) only; above it the answer is case by case.
- Defocusing energy-critical NLS in R³: global well-posedness and scattering for all energy data ([Colliander–Keel–Staffilani–Takaoka–Tao 2004/2008](https://arxiv.org/abs/math/0402129), via interaction Morawetz).

## Navier–Stokes and Euler: status as of 2026-12-09 (re-check)

| Statement | Status | Source |
|---|---|---|
| 3D incompressible NS, smooth finite-energy data, global regularity | Open (Clay Millennium problem) | Clay problem description |
| Averaged NS with the same energy identity | Finite-time blow-up: a proof of NS regularity must use structure beyond the energy identity and harmonic-analysis estimates | [Tao 2014, JAMS 2016](https://arxiv.org/abs/1402.0290) |
| 3D Euler on R³, C^{1,α} velocity, finite energy | Finite-time singularity for small α | [Elgindi 2019, Ann. Math. 2021](https://arxiv.org/abs/1904.04795) |
| 2D Boussinesq and 3D axisymmetric Euler, smooth finite-energy data, domain with boundary | Finite-time nearly self-similar blow-up, proved by analysis plus computer-assisted (rigorous numerics) stability estimates | [Chen–Hou Part I](https://arxiv.org/abs/2210.07191) and [Part II](https://arxiv.org/abs/2305.05660); Part II in Multiscale Model. Simul. (2025), doi:10.1137/23M1580395. Check Part I's journal status |
| 3D NS, axisymmetric smooth data | Numerical evidence of potentially singular behaviour, not a proof | [Hou 2021](https://arxiv.org/abs/2107.06509) |
| Unstable self-similar profiles for IPM and 3D Euler with boundary | Found numerically (ML architectures + Gauss–Newton), near double precision for some; discovery, not proof | [Wang et al. 2025](https://arxiv.org/abs/2509.14185) |
| Euler on R³ (no boundary), smooth data | Open | — |

Regularity criteria are conditional statements, not results: Beale–Kato–Majda (blow-up at T iff ∫_0^T ‖ω‖_∞ = ∞), Ladyzhenskaya–Prodi–Serrin (u ∈ L^p_t L^q_x, 2/p + 3/q = 1, 3 < q ≤ ∞, or the endpoint L^∞_t L³_x by Escauriaza–Seregin–Šverák). A numerical blow-up candidate becomes a theorem only through a stability argument closed with rigorous bounds (route to `math-rigorous-numerics`).

## Conservation laws and entropy solutions

| Setting | Theorem | Fails or open |
|---|---|---|
| Scalar u_t + div f(u) = 0, any dimension, L^∞ data | Kruzhkov (1970): entropy solutions exist, are unique, and form an L¹ contraction | Weak solutions without the entropy condition are non-unique |
| 1D strictly hyperbolic n×n system, small BV data | Glimm (1965) random choice existence; [Bianchini–Bressan 2001/2005](https://arxiv.org/abs/math/0111321): vanishing viscosity limits exist, are unique, Lipschitz in L¹ | Large BV data; not strictly hyperbolic systems |
| Multi-d systems (compressible Euler) | No general well-posedness theory | Admissible weak solutions are non-unique for Riemann data ([Chiodaroli–De Lellis–Kreml 2013](https://arxiv.org/abs/1304.0123)): the entropy inequality does not select a solution in 2D |

Numerical schemes for these: conservative form is mandatory (Lax–Wendroff theorem: a convergent conservative scheme converges to a weak solution; a nonconservative one can converge to the wrong shock speed). Entropy consistency is a separate check (`numerics-and-verification.md`).

## Free boundaries: the obstacle problem

min(−Δu, u − φ) = 0. Solution u ∈ C^{1,1} (optimal). Caffarelli (1977, 1998): free boundary points are regular (blow-up limit a half-space solution; the free boundary is C^∞, analytic for analytic obstacles, near them) or singular (blow-up a quadratic polynomial; singular set contained in C¹ manifolds). The singular set can be (n−1)-dimensional for specific data; generically it is H^{n−4}-null and for n ≤ 4 the free boundary is generically C^∞ ([Figalli–Ros-Oton–Serra 2019, Publ. IHÉS 2020](https://arxiv.org/abs/1912.00714)). "Generic" means for almost every member of a monotone one-parameter family of data, not for every datum.
