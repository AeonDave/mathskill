# Well-posedness, weak solutions, regularity, uniqueness

## Decide whether the problem is well posed before estimating anything

| Data and type | Well posed? | What breaks it |
|---|---|---|
| Elliptic + Dirichlet/Neumann/Robin on a bounded Lipschitz domain | Yes in H^1 via Lax–Milgram (coercive form) or Fredholm alternative (Gårding inequality) | Neumann needs the compatibility condition ∫_Ω f + ∫_∂Ω g = 0 and gives uniqueness only modulo constants; Fredholm leaves a finite-dimensional kernel to check |
| Elliptic + Cauchy data on a hypersurface | No (Hadamard). Δu = 0, u(x,0) = 0, u_y(x,0) = sin(kx)/k gives u = sin(kx) sinh(ky)/k²: data → 0, solution → ∞ for every y > 0 | Unique continuation (Holmgren, analytic coefficients) still gives uniqueness, so the problem is ill posed, not underdetermined; treat as an inverse problem with conditional stability |
| Parabolic forward in time | Yes on bounded domains; on R^n only in a growth class | Tychonoff: the heat equation on R has nonzero smooth solutions with zero initial data; each defeats every bound |u| ≤ C e^{a|x|²} whose C, a are independent of t. Uniqueness (Tychonoff 1935) holds under such a uniform bound; a bound whose constant is allowed to grow as t → 0 does not suffice. Backward heat is ill posed |
| Hyperbolic, data on a spacelike surface | Yes with finite speed of propagation; energy estimates | Data on a characteristic or timelike surface; corner compatibility conditions of order k are needed for H^{k+1} solutions on domains with boundary |
| Analytic Cauchy data, any type | Cauchy–Kovalevskaya gives a local analytic solution | Existence is not well-posedness (Hadamard's example is analytic). Lewy (1957): a smooth linear first-order equation in R³ with no solution for most smooth f |

Compatibility conditions for initial-boundary problems: the data must satisfy at t = 0 on ∂Ω the relations obtained by differentiating the equation in time. Missing them caps regularity at the corner {t = 0} × ∂Ω no matter how smooth the data are.

Domain geometry caps elliptic regularity: on an L-shaped (nonconvex polygonal) domain the Dirichlet Laplacian has solutions behaving like r^{2/3} sin(2θ/3) near the re-entrant corner, which are not in H². H² regularity for the Dirichlet problem needs ∂Ω ∈ C^{1,1} or Ω convex. This also caps the finite element convergence rate (see `numerics-and-verification.md`).

## Elliptic regularity: pick the theorem by the coefficients

| Coefficients of L | Theorem | Conclusion | Fails when |
|---|---|---|---|
| C^α (any form), f ∈ C^α | Schauder | u ∈ C^{2,α}_loc, up to the boundary for C^{2,α} boundary and data | α = 0: f continuous does not give u ∈ C² (borderline; use Dini continuity) |
| Nondivergence, continuous (or VMO) a_ij, f ∈ L^p | Calderón–Zygmund | W^{2,p} estimates, 1 < p < ∞ | p = 1 and p = ∞; merely bounded measurable a_ij: W^{2,p} fails |
| Divergence form div(A∇u), A measurable, λ|ξ|² ≤ Aξ·ξ, |A| ≤ Λ, scalar u | De Giorgi–Nash–Moser | u ∈ C^α_loc with α = α(n, Λ/λ) > 0; Moser's Harnack inequality for u ≥ 0. Symmetry of A is not needed. Lower-order terms are allowed in L^q with q > n (drift) or q > n/2 (potential) | Systems (below); unbounded coefficients outside these integrability classes |
| Nondivergence, measurable a_ij, uniformly elliptic, scalar | Krylov–Safonov; Aleksandrov–Bakelman–Pucci | C^α and Harnack; ABP maximum principle with ‖f‖_{L^n} | Systems; no W^{2,p} without continuity |
| Divergence form system, measurable A, n = 2 | Meyers higher integrability: ∇u ∈ L^p for some p > 2 | Hölder continuity by Morrey embedding | n ≥ 3 |

De Giorgi's counterexample (1968): for n ≥ 3 there is a linear elliptic system with bounded measurable coefficients and the unbounded weak solution u(x) = x|x|^{-γ}, γ = (n/2)(1 − ((2n−2)² + 1)^{-1/2}). So never transfer DGNM to systems, including the Euler–Lagrange systems of vector-valued variational problems; there only partial regularity holds (smooth off a closed set of measure zero), and smooth uniformly convex integrands with singular minimizers exist already in n = 3 with 5 components and in n = 4 with 3 components (Šverák–Yan 2000, 2002; Nečas for large n), per the introduction of [Mooney–Savin 2015](https://arxiv.org/abs/1503.00671): low dimension is no protection once the target has several components. Harmonic maps and minimal surfaces have their own singular-set theory (dimension bounds of the singular set), not full regularity.

Bootstrap: once u ∈ C^α, freeze coefficients, then apply Schauder repeatedly; nonlinear equations F(D²u) = 0 need concavity (Evans–Krylov) for C^{2,α}; without concavity, viscosity solutions are C^{1,α} only (Caffarelli 1989) and Nadirashvili–Vlăduţ built nonclassical solutions in dimension ≥ 5.

## Parabolic analogues

Use parabolic scaling (x, t) → (λx, λ²t) and parabolic Hölder spaces C^{α,α/2}. Nash (1958) and Moser (parabolic Harnack, 1964) give C^α for div(A(x,t)∇u) − u_t = 0 with measurable A; the parabolic Harnack inequality is a time-lagged comparison (sup over an earlier cylinder ≤ C inf over a later one), never same-time. Krylov–Safonov covers nondivergence; maximal L^p regularity covers ∂_t u − Lu = f in L^p_t L^q_x. For divergence-form operators with measurable time-dependent coefficients maximal L^p-regularity can fail away from p = 2 ([Bechtel–Mooney–Veraar 2024](https://arxiv.org/abs/2401.05550)).

## Energy methods and maximum principles

- Energy identity for u_t − Δu = 0 or the wave equation: multiply by u or u_t, integrate, use boundary conditions; Gronwall closes uniqueness for Lipschitz nonlinearities. For quasilinear hyperbolic systems, energy estimates in H^s with s > n/2 + 1 give local existence (Kato).
- Maximum and comparison principles are scalar second-order tools. They fail for systems (use invariant regions, Chueh–Conley–Smoller, which need the region's structure), for higher order (the clamped-plate Green function of Δ² changes sign on some domains, e.g. thin ellipses: positivity preservation is not automatic), and for nonlocal operators only hold with exterior data on all of R^n \ Ω.
- Weak–strong uniqueness: a Leray–Hopf solution of Navier–Stokes equals the strong solution with the same data while the strong solution exists (Prodi–Serrin class u ∈ L^p_t L^q_x, 2/p + 3/q = 1, q > 3).

## Uniqueness counterexamples for weak solutions

Convex integration produces infinitely many weak solutions; check which class a uniqueness claim lives in.

| Equation and class | Result | Source |
|---|---|---|
| 3D Euler, C_t C^α_x, α < 1/3 | Weak solutions with compact support in time (energy not conserved); α > 1/3 conserves energy, so 1/3 is Onsager's threshold | [Isett 2016/2018](https://arxiv.org/abs/1608.08301) |
| 3D Euler, admissible (energy non-increasing), C^β, β < 1/3 | Any smooth energy profile is attained; h-principle | [Buckmaster–De Lellis–Székelyhidi–Vicol 2017](https://arxiv.org/abs/1701.08678) |
| 3D Navier–Stokes, finite-energy weak solutions (not Leray–Hopf) | Non-unique | [Buckmaster–Vicol 2017, Ann. Math. 2019](https://arxiv.org/abs/1709.10033) |
| Navier–Stokes, d ≥ 2, L^p_t L^∞_x with p < 2 | Non-unique; sharp against Ladyzhenskaya–Prodi–Serrin | [Cheskidov–Luo 2020](https://arxiv.org/abs/2009.06596) |
| 3D Navier–Stokes, Leray–Hopf, with a body force | Two distinct Leray solutions, zero initial data, same force | [Albritton–Brué–Colombo 2021](https://arxiv.org/abs/2112.03116) |
| 2D Euler, vorticity in L^p, with force | Non-unique (Vishik) | [Vishik 2018](https://arxiv.org/abs/1805.09426) |
| 2D compressible isentropic Euler, admissible | Infinitely many admissible solutions for some Riemann data, even from Lipschitz data | [Chiodaroli–De Lellis–Kreml 2013](https://arxiv.org/abs/1304.0123) |

As of 2026-12-09 nonuniqueness of Leray–Hopf solutions of unforced 3D Navier–Stokes is open per these abstracts; search arXiv before asserting either way. A uniqueness proof that does not use the energy inequality or a regularity class must be wrong for these equations.

## Scaling test for a claimed estimate

On R^n (or any dilation-invariant setting), an inequality between homogeneous norms holds for all u only if both sides scale with the same power of λ under u_λ(x) = u(λx) (parabolic and dispersive problems: also scale t). Run this before trusting a lemma from memory, a referee's claim or your own derivation. Mismatch on R^n kills the estimate; on bounded domains a mismatch only signals that lower-order terms or domain-size constants are hidden.

```python
import sympy as sp
lam, n, p, q, s = sp.symbols('lambda n p q s', positive=True)
# u_lam(x) = u(lam x) on R^n: ||u_lam||_{L^q} = lam^(-n/q) ||u||_q,
# ||D^k u_lam||_{L^p} = lam^(k - n/p) ||D^k u||_p
def exp_Lp(k, r):          # exponent of lam in ||D^k u_lam||_{L^r}
    return k - n / r
# Sobolev ||u||_q <= C ||grad u||_p must have equal exponents for all lam
q_star = sp.solve(sp.Eq(exp_Lp(0, q), exp_Lp(1, p)), q)[0]
assert sp.simplify(q_star - n*p/(n - p)) == 0
# a claimed ||u||_{L^4(R^3)} <= C ||grad u||_{L^2(R^3)} is not scale invariant: false
assert exp_Lp(0, 4).subs(n, 3) != exp_Lp(1, 2).subs(n, 3)
# Gagliardo-Nirenberg ||u||_4 <= C ||grad u||_2^a ||u||_2^(1-a) in R^n: scaling forces a = n/4
a = sp.symbols('a')
a_star = sp.solve(sp.Eq(exp_Lp(0, 4), a*exp_Lp(1, 2) + (1 - a)*exp_Lp(0, 2)), a)[0]
assert sp.simplify(a_star - n/4) == 0
print(q_star, a_star)
```

Output: `n*p/(n - p) n/4`. Scaling is necessary, not sufficient: endpoint cases (p = n in Sobolev, the 2D endpoint Strichartz estimate) pass the scaling test and are false. Use the same test to compute critical exponents (`nonlinear-and-blow-up.md`).
