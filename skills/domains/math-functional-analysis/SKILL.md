---
name: math-functional-analysis
description: "Choose and check Banach- and Hilbert-space machinery for a research problem: function-space embeddings and geometry, bounded and unbounded operators and their spectra, operator algebras and K-theory, fixed-point and variational existence arguments, and the infinite-dimensional counterexamples that defeat finite-dimensional intuition."
license: MIT
metadata:
  author: AeonDave
---

# Functional Analysis

## Triage by problem shape

| Shape | Machinery, theorem or call | What it certifies, or the barrier | Load |
|---|---|---|---|
| Does u in space X lie in Y; is the embedding compact | Sobolev/Besov/Lorentz embedding table; Rellich–Kondrachov | Sharp exponents fail at endpoints (W^{1,n} not in L^∞, BMO instead); compactness needs bounded domain and subcritical exponent | spaces |
| Extract a convergent subsequence | Banach–Alaoglu (weak*), Eberlein–Šmulian (weak, reflexive) | Only weak convergence; in ℓ^1 weak and norm sequential convergence coincide (Schur) yet the topologies differ | spaces |
| Is a subspace complemented; does a basis or approximation exist | Lindenstrauss–Tzafriri, Phillips (c₀ in ℓ^∞), Enflo, Gowers–Maurey | Only Hilbert spaces have every closed subspace complemented; separable spaces need not have a basis | spaces |
| Invert or solve Au = f; is the range closed | Open mapping, closed graph, Fredholm alternative, index | Index is stable under compact and small perturbation; finite sections of A can have the wrong spectrum | operators |
| Is a differential operator self-adjoint; which extension | Deficiency indices, Friedrichs extension, Weyl limit point/limit circle | Symmetric is not self-adjoint; the spectrum depends on the extension | operators |
| Compute or enclose a spectrum | Finite sections + residual bounds; pseudospectra; SCI classification | General bounded operators need three limits (no error control); self-adjoint two | operators |
| Nontrivial invariant subspace | Lomonosov; Read, Enflo counterexamples on Banach spaces | Hilbert-space case: no refereed answer as of 2026-12, conflicting unrefereed claims; re-check | operators |
| K-groups, classification, traces of a C*-algebra | Pimsner–Voiculescu, graph-algebra formula, Elliott invariant | Classification needs simple, separable, unital, nuclear, Z-stable and UCT | algebras |
| Norm of a random matrix / noncommutative polynomial | Free probability, strong convergence, intrinsic freeness | Asymptotic or nonasymptotic with explicit constants; check which | algebras |
| Existence of a solution of a nonlinear equation | Banach, Schauder, Leray–Schauder, degree, Minty–Browder, mountain pass | Each needs compactness or monotonicity; Palais–Smale is the usual gap | fixed-points |
| Nonlinear problem with a numerical approximation | Newton–Kantorovich / radii polynomial in a weighted ℓ^1 space | A proof only with interval arithmetic for every bound; route to `math-rigorous-numerics` | fixed-points |
| Perturbation losing derivatives | Nash–Moser (tame estimates) | Plain IFT fails when the linearization loses derivatives | fixed-points |

Siblings, optional: `math-real-analysis`, `math-harmonic-analysis` (interpolation, singular integrals), `math-partial-differential-equations` (regularity), `math-probability-theory` (stochastic analysis), `math-linear-algebra` (finite dimensions), `math-rigorous-numerics` (computer-assisted proofs), `math-lean-formalization`.

## Trust flags

- `numpy.linalg.eig` / `scipy.linalg.eig` on a non-normal matrix: heuristic. Backward stable only, so an eigenvalue of a Jordan-like block moves by about ε^{1/n}; a perturbation of 1e-16 on a 16×16 Jordan block moves eigenvalues to radius about 0.1. Upgrade: compute pseudospectra (smallest singular value of A − z on a grid) or enclose with a residual bound and an interval-arithmetic eigensolver.
- Eigenvalues of finite sections P_nAP_n: heuristic for the operator spectrum. They can converge to the wrong set (shift: spectrum {0} for every section, closed unit disk for the operator) or produce spurious points in gaps (spectral pollution). Upgrade: residual ‖(A−λ)v‖ ≤ δ proves dist(λ, σ(A)) ≤ δ only for normal A; for general A use resolvent norm bounds.
- `python-flint` `arb_mat`/`acb_mat`: ball arithmetic, proved enclosures when the call succeeds; it raises or returns wide balls instead of lying.
- A contraction constant computed in floating point: heuristic. Recompute it in exact rationals or interval arithmetic, including the tail or truncation error, before calling the fixed point proved.
- Mathlib (`exists_extension_norm_eq`, `banach_steinhaus`, `ContractingWith.fixedPoint`, more in operators): proved; `#print axioms` shows `Classical.choice`.
- Statements from a preprint (invariant subspace claims, new classification results): unrefereed claims until the journal version; dated entries in the references carry the check date.

## Load on demand

- Load [spaces-and-geometry.md](references/spaces-and-geometry.md) when choosing a function space, checking an embedding or its sharpness, or when reflexivity, bases, approximation property, type/cotype, complementation or a dual space is at stake.
- Load [operators-and-spectra.md](references/operators-and-spectra.md) when applying a big theorem (and checking its hypotheses or use of choice), working with compact, Fredholm or unbounded operators, computing a spectrum numerically, or citing the invariant subspace problem.
- Load [operator-algebras.md](references/operator-algebras.md) when computing K-theory, citing classification, Connes embedding or Kadison–Singer, or using free probability for random matrices.
- Load [fixed-points-and-nonlinear.md](references/fixed-points-and-nonlinear.md) when proving existence for a nonlinear equation, choosing a fixed-point, degree or variational argument, handling loss of derivatives, or turning a numerical solution into a proof.
