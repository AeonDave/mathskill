# Method selection and validation of a numerical result

Run versions (2026-12-09): NumPy 2.5.1, SciPy 1.18.1, SymPy 1.14, mpmath 1.3.0. Julia packages, Chebfun, FEniCS and SLEPc are named from their documentation and were not run.

## Problem class to method and library

| Problem | First choice | When it fails, switch to | Owner of the details |
|---|---|---|---|
| Evaluate a formula accurately | Rewrite for cancellation; `math.fsum`; mpmath at 2–3× digits as a check | Exact rationals (`fractions`, python-flint `fmpq`) or ball arithmetic | fp reference, `math-rigorous-numerics` |
| Smooth 1-D function: approximate, differentiate, find all roots, integrate | Chebyshev technology: Chebfun (MATLAB), ApproxFun.jl (Julia), numpy `Chebyshev.interpolate` + `.deriv()`, `.roots()`, `.integ()` | Piecewise (breakpoints at singularities) or AAA | approximation reference |
| Definite integral | `scipy.integrate.quad` with breakpoints; `mpmath.quad` (tanh-sinh) for endpoint singularities and high precision | `acb.integral` for an enclosure | approximation reference, `math-rigorous-numerics` |
| Multidimensional integral, d ≤ ~4 | Tensor Gauss or `scipy.integrate.cubature` (SciPy ≥ 1.15) | d large: quasi-Monte Carlo `scipy.stats.qmc` (randomised for error estimates) | `math-probability-theory` for MC error |
| Numerical derivative | Complex step `Im f(x+ih)/h` (analytic f, no cancellation), Chebyshev differentiation, automatic differentiation (JAX, ForwardDiff.jl) | Finite differences need h ≈ u^(1/(p+1)) and lose digits | here |
| Scalar root | `brentq`/`toms748` on a bracket | Chebyshev proxy for all roots; interval Newton for proof | nonlinear reference |
| Polynomial roots | Product/Chebyshev form; MPSolve for high degree or clustered roots | Exact isolation (python-flint, PARI `polrootsreal`) | nonlinear reference |
| Nonlinear system, branch | `scipy.optimize.root`, `newton_krylov`; continuation | Homotopy continuation, Gröbner bases | nonlinear reference, `math-algebraic-geometry` |
| Linear system, least squares, SVD | LAPACK via NumPy/SciPy; sparse direct `spsolve`, Krylov `gmres`/`cg` + preconditioner | Mixed-precision refinement; verified solve | `math-linear-algebra` |
| Few eigenvalues, large sparse | `eigsh`/`eigs` with shift-invert; `lobpcg` | SLEPc, FEAST; inertia counts for completeness | nonlinear reference, `math-linear-algebra` |
| ODE IVP | `scipy.integrate.solve_ivp` (`RK45` non-stiff, `Radau`/`BDF`/`LSODA` stiff); DifferentialEquations.jl | Taylor-model enclosure (CAPD) | `math-differential-equations` |
| PDE | FEniCS/Firedrake (FEM), Dedalus (spectral), Clawpack (hyperbolic) | | `math-partial-differential-equations` |
| Optimisation | `scipy.optimize.minimize`, CVXPY | Global or certified bounds | `math-optimization` |

## Convergence studies: what to report

1. Use at least three, preferably four or more, resolutions with a fixed ratio (h, h/2, h/4, …).
2. With a known exact solution, observed order p_i = log(e_i/e_{i+1})/log 2. Without one, use differences of successive solutions: p ≈ log₂(‖u_h − u_{h/2}‖/‖u_{h/2} − u_{h/4}‖).
3. Asymptotic regime check: the p_i must agree with the theoretical order and with each other to within a few percent. A drifting p means pre-asymptotic or singularity-limited behaviour: do not extrapolate with the theoretical order.
4. Report the table (h, error or difference, p_i), the norm, the theoretical order, and the floor where rounding takes over (for an order-p difference scheme of a derivative of order d, total error ≈ C h^p + u/h^d: refining past the optimum makes it worse).
5. Richardson-extrapolated values and error estimates are valid only inside the asymptotic regime, and are estimates, not bounds.

## Manufactured solutions

Choose u, compute the source f = L u symbolically, solve with f and the boundary data of u, and measure the error: this verifies the code and its order, not the model. Choose u that exercises every term of L, is not in the discrete space (no low-degree polynomial for a method that reproduces it exactly), and is smooth enough for the claimed order. A singular u shows the order drop that real data with corners will produce.

```python
import math
import numpy as np, sympy as sp
from scipy.sparse import diags
from scipy.sparse.linalg import spsolve
X = sp.symbols('x')
def observed_orders(uexpr):
    f = sp.lambdify(X, -sp.diff(uexpr, X, 2) + uexpr, 'numpy')     # manufactured source for -u'' + u = f
    u = sp.lambdify(X, uexpr, 'numpy')
    errs = []
    for m in (32, 64, 128, 256):
        h = 1/m; x = np.linspace(0, 1, m + 1)[1:-1]
        A = diags([-np.ones(m - 2), (2 + h*h)*np.ones(m - 1), -np.ones(m - 2)], [-1, 0, 1], format='csc')/h**2
        b = np.asarray(f(x), dtype=float); b[0] += u(0.0)/h**2; b[-1] += u(1.0)/h**2
        errs.append(np.max(abs(spsolve(A, b) - u(x))))
    return [math.log2(errs[i]/errs[i + 1]) for i in range(3)]
p = observed_orders(sp.sin(sp.pi*X)*sp.exp(X))
assert all(abs(q - 2) < 0.01 for q in p)                   # smooth: second order, stable ratios
p = observed_orders(X**sp.Rational(3, 2))
assert all(q < 1.5 for q in p) and p[2] - p[0] > 0.04      # u'' singular at 0: order 1.36, 1.40, 1.42, still drifting
```

## Verifying a library result independently

- Change the algorithm, not just the tolerance: `quad` versus `mpmath.quad` versus a Chebyshev or Gauss rule with n and 2n nodes; `brentq` versus Chebyshev proxy roots; ARPACK versus dense `eigh` on a reduced instance.
- Change the precision on exact input: rerun in mpmath at 2× digits. Agreement rules out rounding as the cause of an error, nothing more.
- Check a residual or a defining identity in higher precision: f(x̂) for a root, ‖Ax̂ − λx̂‖ for an eigenpair, the differential equation at off-grid points for a solution.
- Check invariants and limits: symmetry, conservation, known special values, asymptotics (`math-asymptotics-and-special-functions`).
- For a special function, compare with mpmath at a point in the problematic regime (large parameters, near branch cuts, transition regions); library special functions are accurate in their tested ranges, which the documentation rarely states.

## When to switch to interval or ball arithmetic

Switch, and hand off to `math-rigorous-numerics`, when any of these holds: the conclusion is a sign, an inequality, the existence or count of a solution, or a non-existence claim; κ·u is not small and the input is exact; the result will be cited as a theorem; or two independent methods disagree and the disagreement decides the claim. A floating-point computation with a heuristic error estimate supports a conjecture or a measurement with stated uncertainty, never a proof.

## Library traps by version (re-check against current release notes)

| Library, version | Change | Effect |
|---|---|---|
| CPython 3.12 | builtin `sum()` of floats compensated ([functions docs](https://docs.python.org/3/library/functions.html)) | Naive-summation demonstrations and error-propagation tests change behaviour |
| CPython 3.13 | `math.fma` added | Earlier interpreters need `numpy`-free workarounds (Dekker split) |
| NumPy 2.0 | `np.trapz` deprecated for `np.trapezoid` ([2.0.0 notes](https://numpy.org/doc/stable/release/2.0.0-notes.html)) | Absent in NumPy 2.5.1 (checked) |
| SciPy 1.14 | `scipy.integrate.{simps,trapz,cumtrapz}` removed; `tol` of `scipy.sparse.linalg` iterative solvers removed in favour of `rtol` ([1.14.0 notes](https://docs.scipy.org/doc/scipy/release/1.14.0-notes.html)) | Old scripts raise `AttributeError`/`TypeError` |
| SciPy 1.15 | `integrate.quadrature` and `romberg` removed "due to accuracy issues"; QUADPACK ported to C; `interpolate.AAA`, `integrate.tanhsinh`, `cubature`, `nsum` added ([1.15.0 notes](https://docs.scipy.org/doc/scipy/release/1.15.0-notes.html), deprecation in [1.12.0 notes](https://docs.scipy.org/doc/scipy/release/1.12.0-notes.html)) | Results of old Romberg-based code cannot be reproduced on current SciPy |
| NumPy `sum` along an axis | Pairwise summation only along the fast axis in memory ([numpy.sum](https://numpy.org/doc/stable/reference/generated/numpy.sum.html)) | `a.sum(axis=0)` and `a.sum(axis=1)` differ in accuracy |
