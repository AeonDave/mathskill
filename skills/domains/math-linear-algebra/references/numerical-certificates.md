# What a floating-point linear algebra result certifies

Run versions (2026-12-09, local): NumPy 2.5.1, SciPy 1.18.1, python-flint 0.9.0. LAPACK statements are from the Reference-LAPACK source headers (`dgecon.f`, `dlacn2.f`, `dgerfs.f`).

## Backward error first, then condition

- A backward stable solver returns the exact answer of a nearby problem. Normwise backward error of an approximate solution `x̂` of `Ax = b`: `η = ‖b − Ax̂‖ / (‖A‖‖x̂‖ + ‖b‖)` (Rigal–Gaches); componentwise: `ω = max_i |r_i| / (|A||x̂| + |b|)_i` (Oettli–Prager). Both are computable a posteriori from the residual; they are what a small residual proves.
- Forward error ≲ condition number × backward error, to first order. A residual at machine precision on an ill-conditioned matrix still allows a forward error of order one. Hilbert matrix of order 12: relative residual `9.8e−17`, relative error `0.32` (run below).
- LU with partial pivoting (`xGESV`) is backward stable up to the growth factor; growth is bounded by `2^{n−1}` and attained by explicit matrices, but is small in practice. Householder QR, Cholesky on SPD, symmetric eigensolvers and SVD are normwise backward stable without such a factor. Nonsymmetric `xGEEV` is backward stable for the Schur form; individual eigenvalue errors scale with the eigenvalue condition `1/|y*x|` (unit left and right eigenvectors), which can be huge (see the Jordan example in `matrix-analysis-and-perturbation.md`).
- Iterative refinement in working precision (`xGERFS`, called by the expert driver `xGESVX`) drives the componentwise backward error to about machine epsilon; `FERR` is "an estimated upper bound", "as reliable as the estimate for RCOND" (`dgerfs.f`): a heuristic bound, not a proof.

## Condition estimates

`xGECON` estimates `RCOND = 1/(‖A‖‖A⁻¹‖)` in the 1- or ∞-norm from the LU factors of `xGETRF`; `‖A⁻¹‖₁` comes from Higham's estimator `xLACN2`, whose output "is an estimate (a lower bound)" of the norm. So `RCOND` is an upper estimate of the true reciprocal condition: it can make a matrix look better conditioned than it is, rarely by much in practice, never by a proved factor. Pass the norm of the **original** matrix as `ANORM`.

```python
import numpy as np
from scipy.linalg import hilbert, lu_factor, lu_solve
from scipy.linalg.lapack import dgecon
H = hilbert(12); x_true = np.ones(12); b = H @ x_true
lu, piv = lu_factor(H); x = lu_solve((lu, piv), b)
rel_res = np.linalg.norm(b - H @ x) / (np.linalg.norm(H, 2) * np.linalg.norm(x))
rel_err = np.linalg.norm(x - x_true) / np.linalg.norm(x_true)
assert rel_res < 1e-15 and rel_err > 1e-4      # backward stable, forward error large
rcond, info = dgecon(lu, np.linalg.norm(H, 1))  # LU factors + ||A||_1 of the original matrix
ref = 1 / np.linalg.cond(H, 1)                  # explicit inverse, about 2.3e-17 here
assert info == 0 and ref / 10 < rcond < ref * 10
wrong, _ = dgecon(H, np.linalg.norm(H, 1))     # passing A itself: about 7e-3, and no error raised
assert not (ref / 10 < wrong < ref * 10)
```

## Proofs from floating point: route to verified enclosures

- To prove a solution, an inverse bound, nonsingularity, or an eigenvalue enclosure, use interval or ball arithmetic: Krawczyk/Rump-style verification with an approximate inverse `R`: if `‖I − RA‖ < 1` (computed rigorously) then `A` is nonsingular and `‖A⁻¹‖ ≤ ‖R‖/(1 − ‖I − RA‖)`. python-flint `arb_mat.solve` returns balls guaranteed to contain the solution and raises `ZeroDivisionError` when it cannot certify nonsingularity; `acb_mat.eig` gives eigenvalue enclosures. Workflow, precision management and failure modes belong to `math-rigorous-numerics`.
- Rational input: often cheaper to solve exactly (`exact-and-integer.md`, Dixon lifting) than to verify.
- Nonsingularity certificate without intervals: Gershgorin or diagonal dominance in exact arithmetic on a rounded-to-rational copy plus a rigorous bound on the rounding perturbation.

## Numerical rank with explicit gaps

- If the data is `Ã = A + E` with a known bound `‖E‖ ≤ δ`, Weyl for singular values gives `σ_i(A) ≥ σ_i(Ã) − δ`. So `σ_r(Ã) > δ` **proves** `rank A ≥ r`. No floating-point computation proves `rank A ≤ r`: every matrix is arbitrarily close to one of full rank. An upper bound on rank needs exactness (exact arithmetic on rational data, or an algebraic certificate such as an exact kernel vector).
- State a rank decision as: "numerical rank `r` at tolerance `τ`, with `σ_r = …`, `σ_{r+1} = …`, gap ratio `σ_r/σ_{r+1}`, noise level `δ`". A decision with no gap (`σ_r/σ_{r+1}` near 1) is arbitrary. Defaults: `numpy.linalg.matrix_rank` uses `tol = S.max()·max(M,N)·eps`; `scipy.linalg.null_space`/`orth` use `rcond = eps·max(M,N)` relative to `max(s)`. Both assume the only error is roundoff of the stored entries; measured or discretized data needs its own `δ`.
- Pivoted QR (`scipy.linalg.qr(..., pivoting=True)`) reveals rank in practice but not always (Kahan matrix); confirm a borderline decision with the SVD.

## Randomized range finding (Halko–Martinsson–Tropp)

[arXiv:0909.4061](https://arxiv.org/abs/0909.4061), SIAM Review 53 (2011). Draw an `n×(k+p)` standard Gaussian `Ω`, orthonormalize `Y = AΩ` into `Q`.

- Theorem 1.1 (exact arithmetic, `k ≥ 2`, `p ≥ 2`, `k + p ≤ min(m,n)`): `E‖A − QQ*A‖ ≤ [1 + 4√(k+p)/(p−1) · √min(m,n)] σ_{k+1}`.
- In that real Gaussian setup with `p ≥ 4`, [Corollary 10.9, second bound](https://arxiv.org/pdf/0909.4061#page=59) gives `‖A − QQ*A‖ ≤ (1 + 8√((k+p)p log p)) σ_{k+1} + 3√(k+p) ‖σ_{>k}‖₂` with probability ≥ `1 − 6p^{−p}`. Retain the tail norm for a rapidly decaying spectrum.
- A posteriori check (§4.3): with `r` fresh independent standard Gaussian vectors independent of Q, `ω_i`, `‖(I − QQ*)A‖ ≤ 10√(2/π) max_i ‖(I − QQ*)Aω_i‖` with probability at least `1 − 10^{−r}`. Report this probability: the error bound is probabilistic, not deterministic.
- For an SRFT and a fixed k-dimensional input subspace, Theorem 11.1 bounds the probability of losing the stated embedding by `O(1/k)` when `4(√k + √(8 log(kn)))² log k ≤ ℓ ≤ n`. A fixed oversampling of 5 eventually falls outside this range.

## Structured matrices

| Structure | Fast method (SciPy call) | Watch for |
|---|---|---|
| Circulant | Diagonalized by the DFT: `solve_circulant(c, b)` computes `ifft(fft(b)/fft(c))`, `O(n log n)` | Default `singular='raise'` raises `LinAlgError` when some eigenvalue `fft(c)` is at most `tol`; `'lstsq'` returns least squares |
| Toeplitz solve | Levinson–Durbin, `O(n²)`: `solve_toeplitz((c, r), b)` | SciPy: "can be less numerically stable" than generic solvers; check the backward error, and for SPD Toeplitz prefer a Cholesky-type (Schur) or a circulant-preconditioned CG |
| Toeplitz product | Embed in a `2n` circulant: `matmul_toeplitz((c, r), x)`, `O(n log n)` | Exactness only up to FFT roundoff |
| Cauchy `1/(x_i − y_j)` | Closed-form determinant `∏_{i<j}(x_j − x_i)(y_i − y_j)/∏_{i,j}(x_i − y_j)`; displacement rank 1, so `O(n²)` elimination on generators | Classical Cauchy and Vandermonde matrices with real nodes are exponentially ill-conditioned; avoid forming them in floating point |
| Low displacement rank (Toeplitz-like, Hankel-like, Vandermonde-like) | Generator-based `O(n²)` elimination on the displacement generators | Prefer the exact rational version for proofs: FLINT or a structured exact solver |

For exact Toeplitz or Hankel questions over a field (rank, kernel), Berlekamp–Massey and Padé/half-gcd methods are the structured exact tools; `math-computer-algebra-systems` owns their implementations.
