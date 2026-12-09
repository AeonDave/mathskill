# Nonlinear equations, polynomial roots and large eigenproblems

Run versions (2026-12-09): NumPy 2.5.1, SciPy 1.18.1, mpmath 1.3.0. MPSolve, HomotopyContinuation.jl, Bertini, BifurcationKit.jl and SLEPc were not run: doc-verified only.

## Scalar roots

| Situation | Method | Guarantee and where it stops |
|---|---|---|
| Continuous f, sign change on [a, b] | `brentq`, `toms748`, `bisect` (`root_scalar(bracket=...)`) | A root lies in the final bracket if the computed signs of f(a), f(b) are correct. Near the root the computed sign is noise once \|f\| ≲ cond·u·scale: the bracket then converges to some point of the noise band. `xtol=2e-12`, `rtol=4·eps` (brentq defaults) bound the bracket width, not \|f\| |
| Even-multiplicity root, tangency | No sign change: bracketing cannot see it | Minimise \|f\| or solve f′ = 0 together with f = 0; multiplicity m limits attainable accuracy to about u^(1/m) |
| Smooth f, good start | Newton, secant, Halley (`newton`) | Local quadratic convergence only; cycles and basins with fractal boundaries; `newton` raises `RuntimeError` after `maxiter` and with `full_output` returns `converged` flags |
| Must not miss any root on an interval | Chebyshev proxy: interpolate, take roots of the Chebyshev series (colleague matrix), refine | Chebfun `roots`; numpy `Chebyshev.interpolate(f, n, domain=[a, b]).roots()` returns all complex roots of the proxy: keep the real ones inside [a, b]. Complete only if the interpolant resolves f; a proof of completeness needs interval methods (`math-rigorous-numerics`) |

Newton's method on x³ − 2x + 2 from x₀ = 0 cycles 0 → 1 → 0; the real root −1.769… is reached only from other starts. A bracketing method is the default whenever a bracket is available.

## Polynomial roots: algorithm versus conditioning

- `numpy.roots` computes the eigenvalues of the companion matrix ([numpy.roots](https://numpy.org/doc/stable/reference/generated/numpy.roots.html)). This is backward stable in a normwise sense, but a small componentwise relative backward error in the coefficients is not guaranteed and can fail in practice ([Edelman–Murakami, Math. Comp. 64 (1995) 763–776](https://math.mit.edu/~edelman/publications/polynomial_roots.pdf)). Degree in the thousands costs O(n³) and loses accuracy for coefficients spanning many magnitudes.
- MPSolve (Aberth–Ehrlich iteration with adaptive multiprecision) returns approximations with guaranteed inclusion radii, exploits sparsity and integer/rational coefficients ([MPSolve](https://numpi.dm.unipi.it/software/mpsolve)); `mpmath.polyroots(coeffs, maxsteps, extraprec)` (Durand–Kerner) raises `NoConvergence` but proves nothing; python-flint `fmpz_poly.complex_roots()` isolates roots of integer polynomials rigorously (`math-rigorous-numerics`).
- Conditioning dominates algorithm choice. The roots of Wilkinson's W(x) = (x−1)(x−2)⋯(x−20) have relative condition Σ\|a_i\|r^i/\|r W′(r)\| up to about 5·10^13 near r = 15. The coefficients are integers up to 1.4·10^19 > 2^53, so the mere rounding of W to binary64 moves roots by about 0.09; changing the x^19 coefficient −210 by 2^−23 makes ten roots complex (16.73 ± 2.81i), which a 60-digit computation confirms. Never pass a polynomial through its monomial coefficients if its roots are what you know or want: keep product form, a Chebyshev or Lagrange basis, or exact integer coefficients with a certified solver.

```python
import math
import numpy as np, mpmath
c = [1]
for k in range(1, 21):                                       # exact integer coefficients of W
    c = [a - k*b for a, b in zip(c + [0], [0] + c)]
assert max(abs(v) for v in c) > 2**53
r = np.roots([float(v) for v in c])                          # float coefficients: W already perturbed
err = max(np.min(abs(r[:, None] - np.arange(1, 21)), axis=0))
assert 1e-3 < err < 1                                        # observed 0.093
cond = lambda k: sum(abs(c[i])*k**(20 - i) for i in range(21)) / abs(math.prod(k - j for j in range(1, 21) if j != k))
assert cond(15) > 1e14 and cond(1) < 1e3                      # absolute shift per unit relative coefficient change; divided by r = 15 it is the relative condition 5.0e13 of the text
mpmath.mp.dps = 60
cp = [mpmath.mpf(v) for v in c]; cp[1] -= mpmath.mpf(2)**-23  # Wilkinson's perturbation of the x^19 coefficient
R = mpmath.polyroots(cp, maxsteps=200, extraprec=400)
assert max(abs(mpmath.im(z)) for z in R) > 2.8                # roots 16.73 +- 2.81i
```

## Nonlinear systems

- Newton with a line search or trust region: `scipy.optimize.root(fun, x0, method='hybr'|'lm'|...)`; check `sol.success` and the residual. `fsolve` only issues a `RuntimeWarning` on failure and returns the last iterate; take `full_output=True` and require `ier == 1`.
- Large systems with a sparse or unavailable Jacobian: Jacobian-free Newton–Krylov, `scipy.optimize.newton_krylov(F, x0, method='lgmres', inner_M=...)` or `root(method='krylov')`. Convergence depends on preconditioning the inner Krylov solve; without it the inner iteration stalls on discretised PDEs. Finite-difference Jacobian-vector products lose about half the digits: scale the perturbation with ‖x‖.
- Solution branches in a parameter: natural-parameter continuation fails at folds; use pseudo-arclength continuation with a tangent predictor and detect bifurcations by sign changes of the Jacobian determinant or test functions (AUTO, BifurcationKit.jl, pde2path; doc-verified only). `math-dynamical-systems` owns bifurcation theory.
- All isolated solutions of a polynomial system: homotopy continuation (HomotopyContinuation.jl, Bertini, PHCpack) from a start system with a root-count bound (Bézout, BKK). Path tracking is heuristic by default (path jumping can lose or duplicate solutions); HomotopyContinuation.jl `certify` produces interval-arithmetic certificates of distinct solutions ([Breiding–Rose–Timme, arXiv:2011.05000](https://arxiv.org/abs/2011.05000)), which proves the listed solutions exist but not that none is missing. Route symbolic completeness questions to `math-algebraic-geometry` (Gröbner bases, msolve).

## Eigenvalue problems at scale

- Dense matrices up to ~10^4: `numpy.linalg.eigh`/`scipy.linalg.eig` (LAPACK); `math-linear-algebra` owns perturbation theory and certificates.
- A few eigenpairs of a large sparse matrix: ARPACK implicitly restarted Lanczos/Arnoldi via `scipy.sparse.linalg.eigsh(A, k=6, M=None, sigma=None, which='LM', ncv=None, maxiter=None, tol=0)` and `eigs`; `tol=0` means machine precision ([eigsh](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.linalg.eigsh.html)).
- ARPACK converges fast to extremal, well-separated eigenvalues. `which='SM'` "may lead to slow execution time and/or anomalous results"; use shift-invert `sigma=σ` (it factorises A − σM by sparse LU, so σ exactly at an eigenvalue makes the factorisation singular and a far σ gives no acceleration) ([ARPACK tutorial](https://docs.scipy.org/doc/scipy/tutorial/arpack.html)). For interior eigenvalues of a matrix too large to factor, use LOBPCG with a preconditioner (`scipy.sparse.linalg.lobpcg`), polynomial filtering, or SLEPc/FEAST.
- Failure surfaces as `ArpackNoConvergence` (partial results in `e.eigenvalues`), but a converged run can still miss eigenvalues: Krylov methods find one vector per eigenspace from a single start, so multiplicities and clusters are undercounted, and `k` gives no completeness. Count eigenvalues in an interval independently with Sylvester inertia (LDLᵀ of A − σI) when completeness matters.
- Trust: compute residuals ‖Ax − λx‖ for the returned pairs. For symmetric A, a residual r with ‖x‖ = 1 gives an eigenvalue within ‖r‖ of λ (Weyl/Kato), but which eigenvalue it is needs the inertia count. Non-normal matrices: small residual does not imply accurate eigenvalues; look at pseudospectra.

```python
import time
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import eigsh, ArpackNoConvergence
n = 2000
L = sparse.diags([-np.ones(n - 1), 2*np.ones(n), -np.ones(n - 1)], [-1, 0, 1], format='csc')
exact = 2 - 2*np.cos(np.pi*np.arange(1, 4)/(n + 1))          # three smallest eigenvalues of the 1-D Laplacian
w = eigsh(L, k=3, sigma=0, which='LM', return_eigenvectors=False)
assert np.max(abs(np.sort(w) - exact)) < 1e-12               # shift-invert: about 0.01 s
try:
    eigsh(L, k=3, which='SM', maxiter=300, return_eigenvectors=False)
    raise AssertionError("expected no convergence")
except ArpackNoConvergence as e:
    assert len(e.eigenvalues) < 3                             # smallest-magnitude mode fails
```
