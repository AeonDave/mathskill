# Operators and spectra

Use this to apply a structural theorem with the right hypotheses, to handle compact, Fredholm and unbounded operators, and to decide how far a numerically computed spectrum can be trusted.

## Big theorems: the hypothesis that gets dropped

| Theorem | Hypothesis most often missed | Failure without it | Mathlib name (checked, Lean 4.37.0-rc2 + mathlib, 2026-12) |
|---|---|---|---|
| Hahn–Banach (extension, separation) | Local convexity for separation; choice in some form | L^p, 0 < p < 1, has zero dual | `exists_extension_norm_eq` |
| Open mapping | Both spaces complete, map surjective | Identity C[0,1] sup → L¹-norm | `ContinuousLinearMap.isOpenMap` |
| Closed graph | Both spaces complete; the operator is everywhere defined | A closed unbounded operator on a dense domain is the norm in applications | `LinearMap.continuous_of_isClosed_graph` |
| Uniform boundedness | Domain complete (Baire) | On finitely supported sequences, f_n(x) = n x_n is pointwise bounded, not uniformly | `banach_steinhaus` |
| Banach–Alaoglu | Weak* topology, not weak; sequential version needs a separable predual | Ball of (ℓ^∞)* is weak* compact but not sequentially compact | `WeakDual.isCompact_polar` |
| Krein–Milman | Compact convex set in a locally convex Hausdorff space | Ball of c₀ or L¹ has no extreme points (so they are not duals) | — |
| Banach fixed point | Complete metric space, constant < 1 | — | `ContractingWith.fixedPoint` |
| Nonempty spectrum | Complex Banach algebra, unital | Real scalars: rotations have empty real spectrum | `spectrum.nonempty` |

Choice: the standard proof of Hahn–Banach uses Zorn; the ultrafilter lemma (equivalently the Boolean prime ideal theorem, BPI) suffices, BPI is equivalent in ZF to Banach–Alaoglu, BPI implies Hahn–Banach strictly, and Krein–Milman plus BPI implies the axiom of choice (Bell–Fremlin 1972, Fund. Math. 77). In ZF, Hahn–Banach yields a non-Lebesgue-measurable set (Foreman–Wehrung 1991). For separable Banach spaces Hahn–Banach already follows from WKL₀, a weak subsystem of second-order arithmetic (Brown–Simpson 1986, Ann. Pure Appl. Logic 31: 123–144), so dependent choice is more than enough. Summary source: [Wikipedia, Hahn–Banach theorem, "Relation to axiom of choice"](https://en.wikipedia.org/wiki/Hahn%E2%80%93Banach_theorem#Relation_to_axiom_of_choice_and_other_theorems), citing Luxemburg 1962, Pincus 1972/1974. `#print axioms` on any mathlib result above shows `Classical.choice`.

## Compact and Fredholm operators

- Compact operators: the nonzero spectrum consists of eigenvalues of finite multiplicity accumulating only at 0 (Riesz–Schauder). The spectrum of a compact operator can be {0} with no eigenvalue at all (Volterra operator). Finite-rank approximation of compacts needs the approximation property of the target (`spaces-and-geometry`).
- Fredholm: A has closed range with finite-dimensional kernel and cokernel; ind A = dim ker A − dim coker A is constant on connected components of the Fredholm operators, invariant under compact perturbation and under perturbation of norm below the reduced minimum modulus. Use index arguments to prove solvability: ind = 0 and injective implies surjective.
- Toeplitz operators T(a) on H²(𝕋) with continuous symbol a: Fredholm iff a has no zero on 𝕋, and ind T(a) = −winding(a, 0); σ(T(a)) = a(𝕋) together with the points of nonzero winding number (Gohberg). So the forward shift has spectrum the closed disk while each of its finite sections is nilpotent.
- Atiyah–Jänich: the Fredholm operators on a separable Hilbert space form a classifying space for K⁰; index theory of families lands in `operator-algebras`.

## Unbounded operators: domains decide everything

- Symmetric (⟨Au, v⟩ = ⟨u, Av⟩ on a dense domain) is not self-adjoint; only self-adjoint operators have a spectral theorem, real spectrum and a unitary group e^{itA}. Self-adjoint extensions exist iff the deficiency indices n_± = dim ker(A* ∓ i) are equal, and are then parametrised by the unitaries ker(A* − i) → ker(A* + i) (von Neumann). n_+ = n_− = 0 means essentially self-adjoint: the closure is the unique extension.
- −d²/dx² on C_c^∞(0, ∞) has indices (1,1): one-parameter family of boundary conditions u′(0) = αu(0) (plus Dirichlet), with different spectra (for α < 0 a negative eigenvalue appears). On C_c^∞(0,1) indices are (2,2). For −Δ + V on ℝ^n, decide by Kato–Rellich (V relatively bounded with bound < 1) or by Weyl's limit point/limit circle test on half-lines.
- A semibounded symmetric operator always has the Friedrichs extension (from the closed quadratic form); it is the extension that variational and finite-element methods converge to, not necessarily the physically intended one.
- i d/dx on C_c^∞(0, ∞) has indices (1,0) (or (0,1) by sign convention): no self-adjoint extension. Sums and products: A + B self-adjoint does not follow from A, B self-adjoint; check domains (Kato–Rellich, or form sums via KLMN).
- Spectral theorem variants: bounded normal → multiplication operator on L²(μ) / projection-valued measure; unbounded self-adjoint → the same with an unbounded multiplier; compact self-adjoint → orthonormal eigenbasis. Commuting unbounded self-adjoint operators means commuting spectral projections, not AB = BA on a common core (Nelson's counterexample).

## Computing spectra: what is possible

The Solvability Complexity Index (SCI) counts the limits an algorithm needs ([Ben-Artzi, Colbrook, Hansen, Nevanlinna, Seidel, arXiv:1508.03280](https://arxiv.org/abs/1508.03280), §2.2 and Thm 7.5), with inputs the matrix entries of A ∈ B(ℓ²(ℕ)):

| Class | Spectrum | Consequence |
|---|---|---|
| General bounded operators | SCI 3: computable with three nested limits, impossible with two | No algorithm, finite-section or otherwise, converges in one limit; no error control |
| Self-adjoint or normal, or known resolvent growth | SCI 2 | One-limit methods (classical finite sections, Arveson) cannot capture the general case |
| Known bound on off-diagonal decay (dispersion) | Spectrum SCI 2, pseudospectrum one limit | Normal operators with known dispersion: one limit with error control, i.e. usable in computer-assisted proofs |

[Colbrook–Hansen, arXiv:1908.09592](https://arxiv.org/abs/1908.09592) (accepted by JEMS) gives error-controlled algorithms for spectra of large classes of PDE and graph operators and the spectral gap problem; its negative results "preclude computer-assisted proofs for classes of operators as a whole". Before designing a rigorous enclosure, place the problem class in this hierarchy: a class with SCI ≥ 2 has no general enclosure algorithm, so the proof must use structure of the specific operator.

### Non-normal discretizations lie

For normal A, ‖(A−λ)v‖ ≤ δ with ‖v‖ = 1 gives dist(λ, σ(A)) ≤ δ. For non-normal A it gives only λ ∈ σ_δ(A), the δ-pseudospectrum, which can be far larger than σ(A). The run below shows a 100 × 100 non-normal Toeplitz section whose exact eigenvalues lie in [−0.02, 0.02], whose computed eigenvalues are off by imaginary parts of order 0.006, and for which z = 0.5, far from every eigenvalue, has σ_min(T − z) ≈ 6e-31. The infinite Toeplitz operator with this symbol has spectrum the filled ellipse a(𝕋) (Gohberg), which contains 0.5: pseudospectra, not eigenvalues of sections, track the operator.

```python
import numpy as np
n = 100
T = np.diag(np.ones(n - 1), 1) + 1e-4 * np.diag(np.ones(n - 1), -1)
exact = 2 * np.sqrt(1e-4) * np.cos(np.arange(1, n + 1) * np.pi / (n + 1))  # real, |.| <= 0.02
ev = np.linalg.eigvals(T)
assert np.abs(exact).max() <= 0.02
assert np.abs(ev.imag).max() > 1e-3          # LAPACK returns visibly complex "eigenvalues"
smin = np.linalg.svd(T - 0.5 * np.eye(n), compute_uv=False).min()
assert smin < 1e-20                            # 0.5 lies in a tiny pseudospectrum
# Jordan block: perturbation 1e-16 in the corner moves eigenvalues to radius (1e-16)**(1/16) = 0.1
J = np.diag(np.ones(15), 1); J[-1, 0] = 1e-16
assert abs(np.abs(np.linalg.eigvals(J)).max() - 0.1) < 1e-6
```

- Spectral pollution: for self-adjoint A, finite sections can have eigenvalues in a gap of σ(A) that persist as n → ∞ (only σ_ess gaps; the discrete spectrum below the essential spectrum is approximated correctly by min–max). Use second-order relative spectra, the residual of computed eigenpairs, or the error-controlled algorithms above.
- Tools: EigTool (MATLAB, Trefethen–Embree) and Python grid evaluation of σ_min(A − z) compute pseudospectra; neither is rigorous without interval arithmetic for σ_min. For proved enclosures of matrix eigenvalues use `python-flint` `acb_mat.eig()` (ball arithmetic; `algorithm="rump"` is slower and tighter), then bound the truncation error of the section separately (`math-rigorous-numerics`).

## Invariant subspace problem (status, re-check)

- Banach spaces: false in general. Enflo (announced 1975, published Acta Math. 1987) and Read (ℓ¹, 1985) built operators without nontrivial closed invariant subspaces. On the Argyros–Haydon space every operator is λI + K and has one.
- Positive results: Lomonosov (1973) — an operator commuting with a nonzero compact operator has a nontrivial hyperinvariant subspace; compact, normal and many subnormal operators on Hilbert space are covered.
- Hilbert space: no refereed answer as of 2026-12-09, and the unrefereed claims contradict each other. Enflo ([arXiv:2305.15442](https://arxiv.org/abs/2305.15442), v2 2024-04-06) and Neville ([arXiv:2307.08176](https://arxiv.org/abs/2307.08176), v2 2023-07-21) each claim a proof that every bounded operator on a separable Hilbert space has a nontrivial closed invariant subspace; neither has a journal reference on arXiv when checked 2026-12-09. An artifact posted 2026-12-02 ([anthropics/formal-math, `isp-hilbert-spaces`](https://github.com/anthropics/formal-math/tree/main/isp-hilbert-spaces)) claims the opposite, an explicit contraction on ℓ² whose only closed invariant subspaces are {0} and ℓ², with a Lean 4 development; its paper is AI-written and the claim had no independent expert verification when checked. Cite all three as claims, not theorems.
