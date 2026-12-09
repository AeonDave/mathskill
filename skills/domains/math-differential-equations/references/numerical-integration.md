# Numerical integration of ODEs: choice, tolerances, verification

Run 2026-12-09: SciPy 1.18.1 (`solve_ivp`, `solve_bvp`), Python 3.14. Julia DifferentialEquations.jl, CAPD and TaylorModels.jl were not run: doc-verified from the linked pages. Discretization theory (order conditions, A-stability proofs) belongs to `math-numerical-methods`; enclosures that prove theorems belong to `math-rigorous-numerics`.

## Choose the method by the problem, not by habit

| Problem | SciPy `solve_ivp(method=...)` | Julia (DifferentialEquations.jl) | Why |
|---|---|---|---|
| Non-stiff, moderate accuracy | `'RK45'` (default; Dormand–Prince 5(4), quartic dense output) | `Tsit5()` | Cheap steps; fails silently by taking tiny steps when stiff |
| Non-stiff, rtol ≤ 1e-8 | `'DOP853'` (order 8, 7th-order dense output) | `Vern7()`, `Vern9()` (order 9 with order 9 interpolant); `Feagin12/14` without high-order interpolant | High order pays only at tight tolerance |
| Stiff | `'Radau'` (Radau IIA order 5), `'BDF'` (orders 1–5, NDF) with `jac=` or `jac_sparsity=` | `Rodas5P()`, `KenCarp4()`, `FBDF()`, `QNDF()` | Explicit methods are limited by stability, not accuracy |
| Unknown stiffness | `'LSODA'` (ODEPACK Adams/BDF switching) | `AutoTsit5(Rosenbrock23())`, `AutoVern9(Rodas5P())` | Switching on stiffness detection |
| Hamiltonian, long time | none built in: write Störmer–Verlet or a Gauss collocation step | `SecondOrderODEProblem`/`DynamicalODEProblem` with `VelocityVerlet()`, `KahanLi8()`, `Yoshida6()` ([dynamical solvers](https://docs.sciml.ai/DiffEqDocs/stable/solvers/dynamical_solve/)) | Bounded energy error instead of drift. Julia's symplectic integrators are fixed-step only |
| DAE M y' = f(y), index 1 | none (SciPy has no DAE solver); use a SUNDIALS IDA wrapper or Julia | Mass matrix: `Rodas4()`, `Rodas5P()`, `RadauIIA5()`; implicit form F(y', y, t) = 0: Sundials `IDA()`, `DFBDF()` ([DAE solvers](https://docs.sciml.ai/DiffEqDocs/stable/solvers/dae_solve/)) | Initial values must be consistent: `initializealg=BrownFullBasicInit()` or `CheckInit()` |
| DAE of index ≥ 2 (constrained mechanics) | reduce first | `mtkcompile(dae_index_lowering(modelingtoolkitize(prob)))` then `Rodas5P()` (Pantelides; [MTK index reduction example](https://docs.sciml.ai/ModelingToolkit/stable/examples/modelingtoolkitize_index_reduction/)) | Index-1 solvers drift off the constraint or fail on index-3 Lagrange multiplier form |
| Delay | none | `MethodOfSteps(Tsit5())` (DelayDiffEq.jl) | See `existence-and-qualitative.md` |

Stiffness diagnosis: `sol.nfev` far above what the smoothness of the solution warrants. On y' = −10⁴(y − cos t), t ∈ [0,10], defaults: RK45 used 211262 evaluations, Radau with exact `jac` 113, LSODA 204, and the endpoints agree to 4.6e−5.

## Tolerances and what they control

- `solve_ivp` keeps the local error estimate per component below `atol + rtol*|y|`; defaults `rtol=1e-3`, `atol=1e-6`; `max_step=np.inf`; `first_step=None` (docstring, SciPy 1.18.1). Julia's defaults are the same numbers, `abstol=1e-6`, `reltol=1e-3`, "the tolerance on local error estimates, not necessarily the global error" ([common solver options](https://docs.sciml.ai/DiffEqDocs/stable/basics/common_solver_opts/)).
- Global error accumulates: x'' = −x on [0,100] with SciPy defaults ends 1.4e−2 away from cos 100 after 108 steps; DOP853 with `rtol=1e-10, atol=1e-12` ends 4.5e−10 away. For chaotic systems the global error grows like e^{λt} whatever the tolerance: report shadowing or statistics, not individual long trajectories (`math-dynamical-systems`).
- `atol` must sit below `rtol*|y|` for components where relative accuracy is wanted; a component that passes through zero or a species at 1e−20 concentration needs its own `atol` entry (array `atol`).
- Dense output (`dense_output=True`, `t_eval`) is an interpolant whose error is not controlled by the step-size controller: RK45 uses a quartic, Radau a cubic collocation polynomial. Julia notes that "strict error bounds" need defect-controlled methods; `OwrenZen` methods target interpolation error.
- Step-size control assumes smoothness: across a discontinuity of f in t (switching, impulses, `abs`, `max`) integrate piecewise and restart, or use an event to stop at the switch.

## Events

- `solve_ivp` events are functions `event(t, y)` with attributes `terminal` (bool or count) and `direction`. The solver "looks for a sign change over each step, so if multiple zero crossings occur within one step, events may be missed" (docstring). On y' = 1 with event sin(5y) − 0.9 over [0,100], defaults took 8 steps and found 0 of the 160 crossings; `max_step=0.05` found all 160.
- Remedies: bound `max_step` by the shortest time between crossings, or monitor a quantity whose zeros are separated (derivative of the event). Julia `ContinuousCallback(condition, affect!; interp_points = 10, ...)` also checks 10 interpolated points inside each step ([callbacks](https://docs.sciml.ai/DiffEqDocs/stable/features/callback_functions/)); crossings closer than that spacing are still missed.
- A Poincaré section computed with events inherits the dense-output error at the crossing; for return-map fixed points refine by Newton on the flow map, not by bisection on the interpolant.

## Verify a numerical trajectory

1. **Convergence:** rerun with tolerances divided by 10 and 100 (or step halving for fixed-step methods); the difference should drop by the expected factor. Agreement of two runs of the same method at the same tolerance proves nothing.
2. **Invariants:** energy, momenta, Casimirs, volume, positivity. A non-symplectic method shows secular drift; a symplectic one shows bounded oscillation of size O(h^p) over exponentially long times for analytic H (backward error analysis).
3. **Independent method:** compare explicit and implicit solvers, or a different language implementation.
4. **Exact special solutions or a reversed integration** back to the initial value (reversibility error).

```python
import numpy as np
from scipy.integrate import solve_ivp
H = lambda q, p: 0.5*p**2 - np.cos(q)                 # pendulum
q0, p0, T = 1.0, 0.0, 2000.0
s = solve_ivp(lambda t, u: [u[1], -np.sin(u[0])], (0, T), [q0, p0],
              method='RK45', rtol=1e-6, atol=1e-9)
dH = np.abs(H(*s.y) - H(q0, p0)); k = len(dH)//10
assert dH[-k:].max() > 5*dH[:k].max()                  # RK45: energy error drifts
h = 0.05; q, p = q0, p0; dv = []
for _ in range(int(T/h)):                              # Stormer-Verlet, symplectic
    p -= 0.5*h*np.sin(q); q += h*p; p -= 0.5*h*np.sin(q)
    dv.append(abs(H(q, p) - H(q0, p0)))
dv = np.array(dv); k = len(dv)//10
assert dv.max() < 1e-3 and dv[-k:].max() < 1.5*dv[:k].max()   # bounded, no drift
```

RK45 here took 8598 steps and 67976 evaluations (`sol.nfev`; rejected steps add cost) and its energy error grew from 3.0e−5 in the first tenth to 3.0e−4 in the last; Verlet with 40000 evaluations stayed below 2.7e−4 throughout. With fewer evaluations Verlet already wins on energy; at short horizons the high-order method wins. Adaptive step size destroys the symplectic property unless the step is chosen by a reversible rule.

## From numbers to a theorem

- A floating-point trajectory is heuristic evidence. Proofs need an enclosure: Taylor series with interval remainder plus an a priori bound (a Picard–Lindelöf box), with Lohner's QR or Taylor models against wrapping. CAPD's `dynsys` module provides "nonrigorous and rigorous solvers to ODEs" with derivatives in initial conditions to arbitrary order, and `poincare` gives rigorous Poincaré maps ([CAPD](http://capd.ii.uj.edu.pl/), C++). TaylorModels.jl combines IntervalArithmetic.jl and TaylorSeries.jl ([README](https://github.com/JuliaIntervals/TaylorModels.jl)). Linear ODEs with polynomial coefficients: ore_algebra ball enclosures. Workflow, wrapping effect and audit live in `math-rigorous-numerics`.
- `solve_bvp` (`tol=1e-3` on the RMS of (y' − f)/(1 + \|f\|) per mesh interval, `max_nodes=1000`, `bc_tol` defaulting to `tol`): check `status == 0`, inspect `rms_residuals`, refine; existence of a true solution nearby needs a Newton–Kantorovich argument.
