---
name: math-linear-algebra
description: "Certify ranks, determinants, normal forms and kernels of integer or rational matrices, bound eigenvalues and subspaces under perturbation, judge what a floating-point solve or rank decision proves, and apply random-matrix results."
license: MIT
metadata:
  author: AeonDave
  topic-source: "https://skilldb.dev/skills/mathematics-skills/linear-algebra"
---

# Linear Algebra

## Triage by problem shape

| Shape | Machinery and call | What the answer certifies, or the barrier | Load |
|---|---|---|---|
| Abelian group, homology, cokernel of an integer matrix | Smith form with multipliers: PARI `matsnf(A,1)`, Sage `A.smith_form()`, SymPy `smith_normal_decomp` | `U*A*V == D`, `det U, det V = ±1` and the divisibility chain prove the invariants | exact |
| Lattice of integer vectors, membership | HNF: FLINT `fmpz_mat_hnf_transform`, PARI `mathnf(A,1)` (column convention), Sage `hermite_form(transformation=True)` | HNF is unique, so equality of HNFs decides equality of lattices | exact |
| Integer kernel, integer solutions | Sage `right_kernel_matrix()`, PARI `matkerint`, `matsolvemod` | A Q-basis scaled to integers is not a Z-basis | exact |
| det, rank, charpoly of a large integer matrix | FLINT multimodular (python-flint `fmpz_mat`), Sage over `ZZ` | Proved by default in FLINT; Sage `proof=False` and LinBox paths are probabilistic | exact |
| Similarity classes, exact eigenstructure | Sage `rational_form`, `jordan_form(transformation=True)`; PARI `matfrobenius` | Frobenius form is rational; Jordan form needs the splitting field | exact |
| Eigenvalue or subspace moved by a perturbation | Weyl, interlacing, Davis–Kahan, Bauer–Fike | Hermitian bounds fail for non-normal matrices by orders of magnitude | perturbation |
| Non-normal transient, resolvent, matrix function | Pseudospectra, Crouzeix-type spectral sets, Fréchet derivative condition | Eigenvalues alone predict nothing about `‖A^k‖` or `‖e^{tA}‖` | perturbation |
| "The solve/eigensolve is accurate" | Backward error plus condition estimate (`xGECON`), verified enclosure | Small scaled residual can hide large forward error | numerical |
| Numerical rank, low-rank approximation | SVD gap test; randomized range finder (HMT) | Rank is decided only relative to a stated gap and noise level | numerical |
| Toeplitz, circulant, Cauchy systems | FFT, Levinson, displacement rank | Levinson (`solve_toeplitz`) is not guaranteed stable: check the backward error | numerical |
| Spectrum or invertibility of a random model, sum of random matrices | MP, semicircle, Tracy–Widom, matrix Bernstein | Limit laws are asymptotic; matrix Bernstein is non-asymptotic with a dimension factor | random |

Siblings, optional: `math-numerical-methods` (iterative solvers), `math-rigorous-numerics` (interval and ball enclosures), `math-computer-algebra-systems` (very large exact runs, Freivalds checks), `math-lattice-cryptanalysis` (LLL/BKZ mechanics), `math-representation-theory`, `math-optimization` (SDP and PSD certificates at scale).

## Trust flags

- python-flint `fmpz_mat.det()`, `.rank()`, `.charpoly()`, `.minpoly()`, `.snf()`, `.hnf()`: proved (FLINT multimodular code certifies every answer; only the C-level `fmpz_mat_det_modular(...,proved=0)` is probabilistic). `fmpz_mat_hnf_modular(H,A,D)` silently returns garbage when `D` is not a multiple of the lattice determinant: the condition is not checked.
- python-flint `fmpz_mat.nullspace()`: a Q-basis only; columns need not be primitive. Upgrade: Sage `right_kernel_matrix()` or PARI `matkerint` (Z-basis), then check nullity and gcd 1 of maximal minors.
- Sage `det()` over `ZZ`: proved by default (`algorithm='flint'`); `proof=False` stops when the CRT value stabilizes. `rank()` default `'modp'`: full rank modulo a random prime is a proof; otherwise it calls LinBox.
- Rank mod p ≤ rank over Q, strictly less exactly when p divides the last nonzero elementary divisor: a rank drop at one prime proves nothing.
- PARI `matsnf` lists invariants in decreasing order; Sage, SymPy and FLINT increasing. PARI `mathnf` works on columns (`A*U = H`), Sage and FLINT on rows (`U*A = H`).
- For LU, check scaled residual and pivot growth. Forward accuracy needs conditioning or a verified enclosure. NumPy `matrix_rank` uses a noise model.
- LAPACK `xGECON` returns an estimate from a lower bound on `‖A⁻¹‖₁`; it can underestimate the condition number. SciPy's `lapack.dgecon` takes the LU factors from `lu_factor`, not `A`, and raises nothing when given `A`.
- Gaussian sketch tails require oversampling. The SRFT guarantee has a different sample size and failure bound.
- Keep the distinction between scalar and complete Crouzeix bounds. Recheck the order of a Hadamard construction before inferring existence at other orders.

## Load on demand

- Load [exact-and-integer.md](references/exact-and-integer.md) when a normal form, integer kernel, exact determinant, rank over Z/Q/F_p, rational reconstruction or exact similarity is needed, or rank must survive both norm and divisibility errors.
- Load [matrix-analysis-and-perturbation.md](references/matrix-analysis-and-perturbation.md) when an eigenvalue, singular value or invariant subspace must be bounded, a PSD or inertia claim checked, or a non-normal or matrix-function problem analysed.
- Load [complete-spectral-bounds.md](references/complete-spectral-bounds.md) for matrix-valued polynomial or rational filters, boundary certificates or spectral-norm derivatives.
- Load [numerical-certificates.md](references/numerical-certificates.md) when deciding what a floating-point solve, condition estimate, numerical rank or randomized/structured algorithm actually establishes.
- Load [random-matrices-and-open-problems.md](references/random-matrices-and-open-problems.md) when using a random-matrix limit law, singularity or smallest-singular-value bound, matrix concentration, or when a claim touches Hadamard, ω or Kadison–Singer.
