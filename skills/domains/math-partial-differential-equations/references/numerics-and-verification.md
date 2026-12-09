# Discretization, solvers, convergence evidence, and the path to proof

## What each discretization guarantees

| Method | Guarantee and its hypotheses | Where it silently fails |
|---|---|---|
| Finite differences, linear IVP | Lax equivalence: for a well-posed linear problem and a consistent scheme, convergence ⟺ stability. Von Neumann analysis decides stability for constant coefficients on periodic grids | Nonlinear problems (Lax does not apply); boundaries need GKS (Gustafsson–Kreiss–Sundström) stability; variable coefficients make von Neumann necessary, not sufficient |
| Conforming Galerkin FEM, coercive form | Céa: ‖u − u_h‖_V ≤ (M/α) inf_{v_h} ‖u − v_h‖_V. L² gains one order (Aubin–Nitsche) only if the dual problem is H²-regular (convex or C^{1,1} domain) | Reentrant corners: on an L-shaped domain the H¹ rate is h^{2/3} for every polynomial degree on quasi-uniform meshes; graded or adaptive meshes restore the optimal rate |
| Mixed FEM (Stokes, Darcy, incompressible elasticity) | Babuška–Brezzi: discrete inf-sup with a constant independent of h. Stable: Taylor–Hood P2–P1 / Q_{k+1}^d × Q_k, MINI, Scott–Vogelius on suitable meshes | Equal-order P1–P1 and Q1–Q0 violate inf-sup: spurious (checkerboard) pressure modes, no error message |
| Low-order FEM, parameter-dependent | — | Locking: P1 displacement for nearly incompressible elasticity (Lamé λ → ∞) and shear locking in thin plates/shells; error constant blows up with the parameter. Use mixed, reduced-integration or higher-order elements |
| Spectral (Fourier, Chebyshev) | Exponential convergence for analytic solutions; algebraic for C^k | Discontinuities: Gibbs oscillation, O(1) overshoot. Nonlinear terms alias: dealias with the 3/2 rule for quadratic nonlinearity |
| Finite volume, conservation laws | Conservative + convergent ⟹ weak solution (Lax–Wendroff). Monotone schemes (Godunov, Lax–Friedrichs) converge to the Kruzhkov entropy solution for scalar laws (Crandall–Majda 1980). Explicit schemes need CFL: max|f'(u)| Δt/h ≤ 1 (necessary) | Godunov's theorem: linear monotone schemes are at most first order; high order needs nonlinear limiters (TVD, ENO/WENO), and TVD drops to first order at extrema. Nonconservative forms give wrong shock speeds. Roe's solver admits entropy-violating expansion shocks without an entropy fix |

Diffusion makes explicit time stepping cost Δt ≲ h²: use implicit or IMEX for the stiff linear part.

```python
import numpy as np
# (1) FTCS for u_t = u_xx on (0,1), Dirichlet 0: von Neumann predicts stability iff r = dt/h^2 <= 1/2
def ftcs_growth(r, N=50, steps=2000):
    h = 1.0/N; x = np.linspace(0, 1, N + 1)
    u = np.sin(np.pi*x) + 1e-10*(-1.0)**np.arange(N + 1)   # smooth mode + roundoff-size sawtooth
    u[0] = u[-1] = 0.0
    for _ in range(steps):
        u[1:-1] = u[1:-1] + r*(u[2:] - 2*u[1:-1] + u[:-2])
    return float(np.max(abs(u)))
print(ftcs_growth(0.49), ftcs_growth(0.51))
assert ftcs_growth(0.49) < 1.0          # decays like the true solution
assert ftcs_growth(0.51) > 1e3          # highest mode amplified by |1 - 4r| > 1
# (2) manufactured solution for -u'' + u^3 = f, u = sin(pi x) exp(x): observed order of 3-point FD
def solve(N):
    x = np.linspace(0, 1, N + 1); h = 1.0/N
    ue = np.sin(np.pi*x)*np.exp(x)
    upp = np.exp(x)*((1 - np.pi**2)*np.sin(np.pi*x) + 2*np.pi*np.cos(np.pi*x))
    f = -upp + ue**3
    u = np.zeros(N + 1)
    for _ in range(20):                 # Newton on the nonlinear system
        r = (-(u[2:] - 2*u[1:-1] + u[:-2])/h**2 + u[1:-1]**3 - f[1:-1])
        J = (np.diag(2/h**2 + 3*u[1:-1]**2) - np.diag(np.ones(N - 2)/h**2, 1)
             - np.diag(np.ones(N - 2)/h**2, -1))
        du = np.linalg.solve(J, -r); u[1:-1] += du
        if np.max(abs(du)) < 1e-13: break
    return np.max(abs(u - ue))
E = [solve(N) for N in (20, 40, 80, 160)]
orders = [np.log2(E[i]/E[i + 1]) for i in range(3)]
assert all(abs(p - 2) < 0.05 for p in orders), orders
print([f"{e:.2e}" for e in E], [round(float(p), 3) for p in orders])
```

Output: `0.020830089752797022 3.0818826666267057e+22` then `['1.66e-03', '4.17e-04', '1.04e-04', '2.61e-05'] [1.996, 1.999, 2.0]`. The instability at r = 0.51 starts from a 10^{-10} perturbation: in floating point roundoff alone seeds it, so a run that "looks fine" for a few steps proves nothing about stability.

## Solver tools (doc-verified 2026-12-09; none installed locally or in the lab)

| Tool | Calls from the official example | Trust note |
|---|---|---|
| FEniCSx (dolfinx), [Poisson demo](https://docs.fenicsproject.org/dolfinx/main/python/demos/demo_poisson.html) | `V = fem.functionspace(msh, ("Lagrange", 1))`; `fem.dirichletbc(value=ScalarType(0), dofs=fem.locate_dofs_topological(V=V, entity_dim=fdim, entities=facets), V=V)`; `LinearProblem(a, L, bcs=[bc], petsc_options_prefix="demo_poisson_", petsc_options={"ksp_type": "preonly", "pc_type": "lu", "ksp_error_if_not_converged": True}).solve()` (`from dolfinx.fem.petsc import LinearProblem`) | The demo sets `ksp_error_if_not_converged` so PETSc raises on a non-converged solve; with iterative solvers and without it the user is responsible for the check, e.g. `problem.solver.getConvergedReason() > 0` (the `LinearProblem.solve` docstring). API changes between dolfinx releases: match the docs version |
| deal.II, [step-22](https://www.dealii.org/current/doxygen/deal.II/step_22.html) | `FESystem` built as `FE_Q<dim>(degree + 1) ^ dim, FE_Q<dim>(degree)` | The tutorial names this the LBB-stable Taylor–Hood pair; equal degrees compile and run but are unstable |
| Dedalus v3, [KdV–Burgers example](https://github.com/DedalusProject/dedalus/blob/master/examples/ivp_1d_kdv_burgers/kdv_burgers.py) | `d3.RealFourier(xcoord, size=Nx, bounds=(0, Lx), dealias=3/2)`; `d3.IVP([u], namespace=locals())`; `problem.add_equation("dt(u) - a*dx(dx(u)) - b*dx(dx(dx(u))) = - u*dx(u)")`; `problem.build_solver(d3.SBDF2)`; `solver.step(timestep)` | Left side is treated implicitly and must be linear in the unknowns; the right side is explicit, so its CFL limit is yours to enforce |
| Chebfun (MATLAB), [Guide ch. 19](https://www.chebfun.org/docs/guide/guide19.html) | `spin('kdv')`, `spin2`, `spin3`, `spinsphere`: exponential integrators on periodic domains (IMEX on the sphere) | Spectral accuracy only for smooth periodic solutions |
| Firedrake | UFL-based like FEniCS; not checked in this session | Same inf-sup and solver-convergence caveats |

## Convergence studies that mean something

- Use at least three refinements with a fixed ratio; report the observed order p = log(E_h/E_{h/2})/log 2 and check it against the theoretical order of the scheme and the solution's regularity. A constant observed order across levels is the evidence of the asymptotic regime; varying orders mean you are not in it.
- With no exact solution, use Richardson extrapolation on three grids (Roache's grid convergence index) and say the error is estimated, not bounded.
- Refine space and time together at the rate matching the orders (Δt ∝ h² for a second-order spatial and first-order temporal error if you want to see the spatial rate), and make the algebraic solver tolerance much smaller than the discretization error.
- State the norm: max-norm, L², H¹ and energy-norm rates differ, and singular solutions reduce them differently.
- Manufactured solutions: pick u, compute f and boundary data symbolically (SymPy), and run the full code; choose u to exercise every term and boundary condition. MMS verifies the code solves the equations written, not that the model or the equations are right, and does not test robustness to singular data.

## A posteriori error estimation

Residual estimators η are reliable and efficient up to constants: c η ≤ ‖e‖ ≤ C η with C unknown in practice. Equilibrated-flux estimators (Prager–Synge) give a guaranteed upper bound with constant 1 for Poisson-type problems; use them when the bound itself is the claim. Goal-oriented (dual-weighted residual) estimators target a functional and are only as good as the dual solution. Adaptive refinement with Dörfler marking has proved optimal convergence rates for model elliptic problems.

## From numerics to a proof

Numerics, however converged, is heuristic. To make it a theorem: (1) compute an approximate solution ū; (2) bound the residual F(ū) in a function-space norm with interval arithmetic, including quadrature and truncation tails; (3) bound the inverse of DF(ū) (Galerkin projection plus a tail estimate, or eigenvalue enclosures); (4) close a Newton–Kantorovich or radii-polynomial inequality, giving a true solution within r of ū. Chen–Hou's Euler blow-up proof follows this pattern for a self-similar profile's stability. The workflow and tools belong to `math-rigorous-numerics`.
