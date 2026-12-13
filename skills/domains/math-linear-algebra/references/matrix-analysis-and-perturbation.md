# Matrix analysis and perturbation

Each entry: exact hypotheses, the conclusion, and the trap. Eigenvalues of Hermitian matrices are ordered `λ_1 ≥ … ≥ λ_n` unless said otherwise; `‖·‖` is the spectral norm.

## Hermitian (and normal) eigenvalue perturbation

| Result | Hypotheses | Conclusion | Trap |
|---|---|---|---|
| Weyl | `A`, `E` Hermitian | `λ_i(A) + λ_n(E) ≤ λ_i(A+E) ≤ λ_i(A) + λ_1(E)`; so `\|λ_i(A+E) − λ_i(A)\| ≤ ‖E‖`; more generally `λ_{i+j−1}(A+B) ≤ λ_i(A) + λ_j(B)` | False for non-Hermitian `A`: see the Jordan example below |
| Weyl for singular values | any `m×n` `A`, `E` | `\|σ_i(A+E) − σ_i(A)\| ≤ ‖E‖` | This is the safe version for non-normal matrices: perturb singular values, not eigenvalues |
| Cauchy interlacing | `B` a principal `(n−1)×(n−1)` submatrix of Hermitian `A` (or `B = Q*AQ`, `Q` with orthonormal columns, `k` columns) | `λ_i(A) ≥ λ_i(B) ≥ λ_{i+n−k}(A)` | Rank-`r` PSD update `A + E`: `λ_i(A) ≤ λ_i(A+E) ≤ λ_{i−r}(A)` |
| Courant–Fischer | Hermitian | `λ_k = max_{dim S = k} min_{x∈S, ‖x‖=1} x*Ax` | Exhibiting one `k`-dimensional subspace gives a proved lower bound on `λ_k`; an upper bound needs a codimension argument |
| Hoffman–Wielandt | `A`, `A+E` normal | some permutation `π`: `Σ \|λ_π(i)(A+E) − λ_i(A)\|² ≤ ‖E‖_F²`; for Hermitian, sorted order works | Needs both matrices normal |
| Mirsky / Eckart–Young | any matrix, any unitarily invariant norm | best rank-`k` approximation error is the tail of singular values | Is about singular values, not eigenvalues |
| Bauer–Fike | `A = VΛV⁻¹` diagonalizable, any `E` | every eigenvalue of `A+E` lies within `κ(V)‖E‖` of the spectrum of `A` | `κ(V)` is not computable from eigenvalues and is infinite for defective `A`; for normal `A`, `κ = 1` |
| Gershgorin | any complex square | spectrum ⊂ union of discs `\|z − a_ii\| ≤ Σ_{j≠i} \|a_ij\|`; a connected union of `k` discs disjoint from the rest contains exactly `k` eigenvalues | Apply to `D⁻¹AD` with diagonal `D` to sharpen; one disc contains an eigenvalue only when it is isolated |

## Subspaces: Davis–Kahan sin Θ

Yu, Wang and Samworth ([arXiv:1405.0680](https://arxiv.org/abs/1405.0680), Theorem 2): `Σ`, `Σ̂` real symmetric, eigenvalues of `Σ` ordered decreasingly, `1 ≤ r ≤ s ≤ p`, `d = s − r + 1`, population gap `δ = min(λ_{r−1} − λ_r, λ_s − λ_{s+1}) > 0` (`λ_0 = +∞`, `λ_{p+1} = −∞`). Then `‖sin Θ(V̂, V)‖_F ≤ 2 min(√d ‖Σ̂ − Σ‖, ‖Σ̂ − Σ‖_F) / δ`. The classical statement (their Theorem 1) needs a gap between population and **sample** eigenvalues, which is not known a priori; use Theorem 2 when only `Σ` is controlled. The theorem bounds a subspace, not individual eigenvectors: inside a cluster with no gap, eigenvectors are not determined. For non-symmetric or rectangular matrices use singular subspaces: Wedin (1972) mixes sample and population singular values; the same paper's Theorem 4 needs only a gap in the squared population singular values `σ_{r−1}² − σ_r²`, `σ_s² − σ_{s+1}²`, with numerator `2(2σ_1 + ‖Â − A‖) min(√d ‖Â − A‖, ‖Â − A‖_F)`.

## PSD tests, Schur complements, inertia

- Exact PSD test of a rational symmetric matrix: `LDLᵀ` with symmetric pivoting over `Q`, or all **principal** minors ≥ 0. Leading principal minors ≥ 0 does not imply PSD (`diag(0, −1)`); leading minors > 0 does imply PD (Sylvester).
- Schur complement: for `M = [[A, B], [B*, C]]` with `A ≻ 0`, `M ⪰ 0 ⇔ C − B*A⁻¹B ⪰ 0`. With `A` only PSD, use `A⁺` and add the range condition `(I − AA⁺)B = 0`.
- Sylvester's law of inertia: `S*AS` with `S` invertible has the inertia of `A`. So inertia (number of positive, negative, zero eigenvalues) of a rational symmetric matrix is computed exactly from the signs of the `D` in a rational `LDLᵀ`; counting eigenvalues below `t` = negative inertia of `A − tI`. This exact bisection gives proved eigenvalue intervals without root isolation.
- A numerically computed PSD matrix with smallest eigenvalue `−10⁻¹²` is not a certificate of either sign: round to rationals and test exactly, or bound via Weyl with a rigorous residual. SDP-produced Gram matrices: `math-optimization` owns the rounding/projection step.

## Non-normal matrices

The Jordan example defeats eigenvalue-based reasoning: perturbing the `n×n` nilpotent Jordan block by `ε` in the corner moves every eigenvalue to modulus `ε^{1/n}`.

```python
from sympy import Matrix, Rational, symbols, zeros
x = symbols('x'); n = 8; eps = Rational(1, 10**8)
J = zeros(n); E = zeros(n)
for i in range(n - 1):
    J[i, i + 1] = 1
E[n - 1, 0] = eps                                  # ||E||_2 = 1e-8
assert (J + E).charpoly(x).as_expr() == x**n - eps     # eigenvalues eps^(1/n) * (n-th roots of unity)
assert eps ** Rational(1, n) == Rational(1, 10)        # each eigenvalue moved by 1e-1 = 1e7 * ||E||_2
```

- ε-pseudospectrum `Λ_ε(A) = {z : σ_min(zI − A) ≤ ε}` = union of spectra of `A + E`, `‖E‖ ≤ ε`. Compute `σ_min(zI − A)` on a grid (after a Schur reduction, each grid point costs `O(n²)` by inverse Lanczos); EigTool (Wright, 2002) is the standard MATLAB tool. Transients: `sup_t ‖e^{tA}‖ ≥ α_ε(A)/ε` for every `ε > 0` (Kreiss-type lower bound via the pseudospectral abscissa `α_ε`), so a pseudospectrum reaching far into the right half-plane proves transient growth even when every eigenvalue is stable.
- For polynomial transients stack the outputs, then apply one [complete numerical-range bound](complete-spectral-bounds.md). Keep a pole inside W(A) out of the domain by an annulus certificate when both A and its inverse satisfy the disk tests.

## Matrix functions and their conditioning

- The absolute condition number of a matrix function `f` at `A` is the norm of its Fréchet derivative `L_f(A, ·)`; the relative condition number is `‖L_f(A)‖ ‖A‖ / ‖f(A)‖`. For normal `A` the maximum absolute divided difference gives the Frobenius-to-Frobenius derivative norm. For the spectral norm use the [Schur multiplier counterexample and PSD test](complete-spectral-bounds.md). When `f(A)=0` the relative normalization is undefined.
- SciPy computes the Fréchet derivative of `expm` with `scipy.linalg.expm_frechet(A, E)`; `expm_cond(A)` returns the relative condition number of `expm` in the Frobenius norm. `funm` (Schur–Parlett) is unreliable for nearly repeated eigenvalues; prefer the dedicated `expm`, `logm`, `sqrtm`.
- Exact matrix functions of a rational matrix: use the minimal polynomial and Hermite interpolation on its roots (Sylvester's formula), not a numerical Jordan form.

## Nonnegative and totally positive matrices

- Perron–Frobenius: for `A ≥ 0` entrywise, `ρ(A)` is an eigenvalue with a nonnegative eigenvector. Irreducible (strongly connected digraph) gives a simple eigenvalue `ρ > 0` with positive eigenvector; primitive (some `A^k > 0`, equivalently irreducible with gcd of cycle lengths 1) additionally makes `ρ` the only eigenvalue of maximal modulus. Irreducible but periodic (period `h`) matrices have `h` eigenvalues on the circle `|z| = ρ`. Collatz–Wielandt: `min_i (Ax)_i/x_i ≤ ρ ≤ max_i (Ax)_i/x_i` for any `x > 0`: a two-sided exact certificate from any positive test vector.
- Totally positive (all minors > 0): testing all minors is exponential; `n²` well-chosen minors suffice (the initial minors, contiguous rows and columns starting at the first row or column), Fomin–Zelevinsky survey [arXiv:math/9912128](https://arxiv.org/abs/math/9912128). TP matrices have distinct positive eigenvalues and eigenvectors with sign-change counts (Gantmacher–Krein); total nonnegativity (≥ 0) needs a different test, since initial minors can vanish.
