# Existence, continuation, stability, boundary and delay problems

Theorem numbers refer to G. Teschl, *Ordinary Differential Equations and Dynamical Systems* (AMS GSM 140; author's [preliminary version](https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf)), opened 2026-12-09. Long-time behaviour, bifurcation and chaos belong to `math-dynamical-systems`.

## Existence and uniqueness: pick the theorem by the regularity you actually have

| Hypothesis on f(t,x) near (t0,x0) | Theorem | Yields | Stops at |
|---|---|---|---|
| Continuous, locally Lipschitz in x uniformly in t | Picard–Lindelöf (Thm 2.2; Thm 2.5 for the improved interval) | Local existence, uniqueness, Picard iterates converge | Gives an interval of length about min(T, δ/M), not the maximal one |
| Continuous only | Peano (Thm 2.19) | Existence on the same kind of interval | Uniqueness: x' = √\|x\|, x(0)=0 has x ≡ 0 and x = t²/4 for t ≥ 0 (glue at any t* ≥ 0: a continuum of solutions) |
| \|f(t,x)−f(t,y)\| ≤ ω(\|x−y\|), ∫₀ dr/ω(r) = ∞ | Osgood (Problem 2.25) | Uniqueness without Lipschitz; ω(r) = r(1+\|log r\|) qualifies | Hölder ω(r) = r^α, α < 1, fails the test, and x' = √\|x\| shows uniqueness can fail |
| Measurable in t, continuous in x, \|f\| ≤ m(t) with m ∈ L¹ | Carathéodory (mentioned in Teschl §2.2; standard statement in Coddington–Levinson ch. 2) | Absolutely continuous solution satisfying the ODE a.e. | Uniqueness needs an L¹-in-t Lipschitz bound |
| C^k in (t, x, parameter) | Thm 2.10–2.12 | Flow is C^k in initial data and parameters | Under Peano hypotheses alone the flow need not be single-valued |

- One-sided Lipschitz (f(t,x)−f(t,y))·(x−y) ≤ L\|x−y\|² gives forward uniqueness and forward-in-time error bounds even when the two-sided Lipschitz constant is huge; this is the right constant for stiff systems.
- Non-uniqueness is a property of the IVP at the point, not of the equation: x' = √\|x\| is unique through any x0 ≠ 0 until the solution reaches 0.

## Maximal interval and blow-up

- Under local uniqueness, solutions extend to a maximal open interval (T−, T+). If T+ < ∞ then the graph leaves every compact subset of the domain U as t → T+ (Cor 2.16); for U = R×Rⁿ this means \|x(t)\| → ∞. A bounded solution of an autonomous ODE on Rⁿ is therefore global.
- Global existence test: \|f(t,x)\| ≤ M(T) + L(T)\|x\| on [−T,T]×Rⁿ for every T gives solutions on all of R (Thm 2.17). Superlinear growth does not by itself mean blow-up (x' = −x³ is global forward); sign matters, so compare.
- Blow-up proof: compare with a scalar Riccati/Bernoulli majorant or minorant. x' = x², x(0)=1 blows up at T+ = 1. A numerical solver that "reaches" t = 2 on this problem has skipped the singularity or stopped with `status = -1`; check `sol.status` and the last step size.

## Comparison and Gronwall variants

- Integral Gronwall (Lemma 2.7): ψ(t) ≤ α(t) + ∫₀ᵗ β(s)ψ(s) ds with β ≥ 0 gives ψ(t) ≤ α(t) + ∫₀ᵗ α(s)β(s) exp(∫ₛᵗ β) ds. If α is nondecreasing this simplifies to ψ ≤ α(t) exp(∫₀ᵗ β). The sign condition β ≥ 0 is essential; α may be any real function.
- Bihari–LaSalle (nonlinear Gronwall): ψ ≤ c + ∫ β w(ψ) with w nondecreasing positive gives ψ(t) ≤ G⁻¹(G(c) + ∫₀ᵗ β), G' = 1/w, valid only while the argument stays in the range of G; the bound itself can blow up, which is the information.
- Comparison lemma: for scalar u' ≤ g(t,u), v' = g(t,v), u(t0) ≤ v(t0) gives u ≤ v forward, provided the comparison equation has unique solutions (or use the maximal solution). For systems the componentwise version needs a quasi-monotone (Kamke) g: off-diagonal partials ≥ 0.
- Error between two flows: \|x(t) − y(t)\| ≤ \|x0 − y0\|e^{L\|t−t0\|} + (δ/L)(e^{L\|t−t0\|} − 1) for a perturbation of size δ. With L from a two-sided Lipschitz bound this is useless for long times; use the logarithmic norm μ(∂f/∂x) instead of L.

## Stability of equilibria

| Situation | Tool | Conclusion and hypothesis |
|---|---|---|
| Hyperbolic equilibrium, f ∈ C¹ | Linearization (Thm 6.10); Hartman–Grobman (Thm 9.9) | All Re λ < 0: exponential stability. Some Re λ > 0: instability. Conjugacy is a homeomorphism only: it preserves orbits, not rates, angles or smoothness |
| Eigenvalue on the imaginary axis | Lyapunov function, centre manifold, normal form | Linearization decides nothing: x' = ±x³ share the linear part 0 |
| V > 0, V̇ ≤ 0 near x0 | Lyapunov (Thm 6.13) | Stability; asymptotic stability needs V̇ < 0 or LaSalle |
| V̇ ≤ 0 only | Krasovskii–LaSalle (Thm 6.14) | Asymptotic stability if V is not constant on any full orbit in U∖{x0}; orbits converge to the largest invariant set in {V̇ = 0}, needs a compact positively invariant set |
| Global asymptotic stability | Barbashin–Krasovskii | V must be radially unbounded; V = x₁²/(1+x₁²) + x₂² has bounded level sets only below level 1, so V̇ < 0 away from 0 does not give global attraction |
| Instability | Chetaev | A function positive in a sector touching x0 with positive derivative there |
| Time-varying linear x' = A(t)x | Floquet (periodic) or a uniform Lyapunov function | Frozen eigenvalues with negative real part are not enough (Markus–Yamabe, see `special-classes.md`) |

- A Lyapunov candidate can be searched by sum-of-squares programming when f is polynomial: V and −V̇ SOS certify the inequalities; the certificate is checked by an exact Gram-matrix identity. Route the SDP to `math-optimization`; a floating SDP solution is a proof only after rounding to an exact PSD Gram matrix.
- Smooth (C¹) linearization needs non-resonance of the eigenvalues (Sternberg type theorems); in dimension 2 a C¹ conjugacy holds for any hyperbolic C² field. Do not claim a smooth change of coordinates from Hartman–Grobman.

## Sturm–Liouville and oscillation

- Regular problem −(pu')' + qu = λru on [a,b], p, r > 0, separated self-adjoint boundary conditions: eigenvalues are real, simple, E0 < E1 < … → ∞, and the eigenfunction of En has exactly n zeros in (a,b) (Thm 5.11, 5.17). Periodic boundary conditions break simplicity.
- Sturm comparison (Thm 5.20): with p1 ≤ p0 and λ0r0 − q0 ≤ λ1r1 − q1, between two zeros of u0 lies a zero of u1. Use it to bound eigenvalue counts in a window without solving.
- Kneser (Thm 5.26), for −u'' + qu = 0 on (0,∞): liminf x²q > −1/4 gives nonoscillation, limsup x²q < −1/4 gives oscillation. Discriminating case: the Euler equation u'' + (c/x²)u = 0 is oscillatory iff c > 1/4; c = 1/4 is not (u = √x, √x log x).
- Singular endpoints: classify limit point / limit circle (Weyl) before imposing a boundary condition; at a limit-point end no condition may be imposed, and the spectrum can have a continuous part. Weyl asymptotics En ~ (πn/∫√(r/p))² hold for regular problems (Thm 5.25 needs p r ∈ C¹).

## Boundary value problems

- Linear: Lu = f with homogeneous conditions Bu = 0 is solvable iff f is orthogonal to every solution of the adjoint homogeneous problem (Fredholm alternative); uniqueness iff the homogeneous problem has only the zero solution. Check the homogeneous problem first: u'' + u = f on [0,π] with u(0) = u(π) = 0 needs ∫₀^π f sin = 0.
- Nonlinear: existence by upper/lower solutions, degree theory or a priori bounds plus Leray–Schauder; uniqueness separately. A converged `solve_bvp` or shooting run exhibits one solution; different initial meshes or guesses can converge to others (the Bratu problem u'' + λeᵘ = 0, u(0)=u(1)=0 has two solutions for 0 < λ < λ* ≈ 3.5138, the maximum of θ²/(2cosh²(θ/4))).
- Shooting: single shooting is ill-conditioned when the IVP grows like e^{L(b−a)}; use multiple shooting or collocation (`solve_bvp`, which also checks the BVP residual; inspect `sol.status` and `sol.rms_residuals`). To prove existence near a numerical solution, use a Newton–Kantorovich argument with interval bounds (`math-rigorous-numerics`).

## Delay differential equations

- x'(t) = f(t, x(t), x(t−τ)) needs a history function on [t0−τ, t0]; the state is a function in C([−τ,0], Rⁿ), so the linear problem has infinitely many eigenvalues. Method of steps: on [t0 + kτ, t0 + (k+1)τ] the equation is an ODE with known forcing, which proves existence and uniqueness for constant delay with Lipschitz f.
- Derivative jumps at t0 propagate to t0 + kτ and smooth by one order per step for retarded equations; neutral equations (x'(t−τ) on the right) do not smooth. Solvers must track these breakpoints: Julia `MethodOfSteps(Tsit5())` in DelayDiffEq.jl (doc-verified, [DDE solvers](https://docs.sciml.ai/DiffEqDocs/stable/solvers/dde_solve/); since DifferentialEquations.jl v8 it needs `using DelayDiffEq`). SciPy has no DDE solver.
- Linear autonomous x' = A0x(t) + A1x(t−τ): characteristic equation det(λI − A0 − A1e^{−λτ}) = 0; only finitely many roots lie in any right half-plane and asymptotic stability holds iff all roots have Re λ < 0. Scalar x' = −bx(t−1): roots λ = W_k(−b) (Lambert W), asymptotically stable iff 0 < b < π/2. A delay destabilizes an equation that is stable at τ = 0.

```python
from scipy.special import lambertw
re_max = lambda b: max(lambertw(-b, k).real for k in range(-20, 21))
assert re_max(1.5) < 0 < re_max(1.6)                          # threshold pi/2 = 1.5708
assert abs(re_max(1.6) - lambertw(-1.6, 0).real) < 1e-14      # rightmost root on branch 0
```

The Lambert W formula applies to scalar equations and to commuting A0, A1; for general matrices compute the rightmost roots with a spectral discretization of the infinitesimal generator and confirm by argument principle along a contour.
