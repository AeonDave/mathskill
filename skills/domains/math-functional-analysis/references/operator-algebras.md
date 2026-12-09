# Operator algebras

Use this to choose between C*- and von Neumann algebra methods, to compute K-groups, to cite the resolved conjectures with their exact scope, and to use free probability as a computational tool for random matrices.

## Which framework

| Question | Framework | Decisive fact |
|---|---|---|
| Topology, K-theory, index, classification up to isomorphism | C*-algebras (norm-closed) | Commutative unital C*-algebras are C(X), X compact Hausdorff (Gelfand); K-theory is a homotopy invariant |
| Measure theory, traces, ergodic actions, subfactors | von Neumann algebras (weak-operator closed, A = A″) | Every von Neumann algebra decomposes into factors of type I, II₁, II_∞, III; projections live in the algebra |
| Group: amenable or not | Reduced group C*-algebra C*_r(Γ) | C*_r(Γ) is nuclear iff Γ is amenable (Lance); L(Γ) is injective iff Γ is amenable (Connes) |
| Approximate a von Neumann algebra by matrices | Hyperfiniteness | Injective = hyperfinite (Connes 1976); there is a unique hyperfinite II₁ factor R |
| Approximate traces by matrix traces | Embeddability in R^ω | False in general (Connes embedding, below) |

Nuclear C*-algebras play the role of injective von Neumann algebras: nuclear ⇔ amenable for C*-algebras (Connes, Haagerup). A quasidiagonality, nuclearity or exactness hypothesis is usually what a published C*-result needs and what a naive generalisation drops.

## K-theory computations

| Algebra | K₀ | K₁ | Tool |
|---|---|---|---|
| C(X) | K⁰(X) | K¹(X) | Topological K-theory; Chern character rationally |
| Cuntz algebra O_n, n ≥ 2 | ℤ/(n−1), with [1] a generator | 0 | Graph formula below; O_n ≇ O_m for n ≠ m |
| Graph algebra C*(E), E row-finite without sinks | coker(I − A_Eᵗ) on ⊕_{E⁰} ℤ | ker(I − A_Eᵗ) | [Graph C*-algebra, K-theory section](https://en.wikipedia.org/wiki/Graph_C*-algebra#K-theory); Cuntz–Krieger algebras O_A are the case A = vertex matrix |
| Crossed product A ⋊_α ℤ | six-term sequence with 1 − α_* | | Pimsner–Voiculescu exact sequence |
| Irrational rotation algebra A_θ | ℤ² | ℤ² | Pimsner–Voiculescu; the trace maps K₀ onto ℤ + θℤ, which separates A_θ up to θ ↦ ±θ mod ℤ |
| Compact operators K, B(H) | ℤ, 0 | 0, 0 | B(H) has trivial K-theory; the Calkin algebra has K₁ = ℤ via the Fredholm index |

The class of the unit is part of the invariant: in coker(I − A_Eᵗ) it is the image of (1, …, 1). Two graph algebras with isomorphic K₀ but unit classes in different automorphism orbits are not isomorphic as unital algebras even when both are Kirchberg algebras.

```python
from sympy import Matrix, eye, ZZ
from sympy.matrices.normalforms import smith_normal_form

def graph_k_groups(A):
    """K0 = coker(I - A^T), K1 = ker(I - A^T) over Z, for a finite graph without sinks."""
    M = eye(A.shape[0]) - A.T
    D = smith_normal_form(M, domain=ZZ)
    d = [abs(D[i, i]) for i in range(min(D.shape))]
    torsion = sorted(x for x in d if x not in (0, 1))
    free_rank = sum(1 for x in d if x == 0)      # rank of K0 = rank of K1 (square matrix)
    return torsion, free_rank

assert graph_k_groups(Matrix([[3]])) == ([2], 0)               # O_3: K0 = Z/2, K1 = 0
assert graph_k_groups(Matrix([[1, 1], [1, 0]])) == ([], 0)      # golden-mean shift: K0 = K1 = 0
assert graph_k_groups(Matrix([[2, 1], [1, 2]])) == ([], 1)      # K0 = K1 = Z
```

## Classification of amenable C*-algebras (status, re-check)

- Statement to cite: unital, simple, separable, nuclear C*-algebras that absorb the Jiang–Su algebra Z tensorially (Z-stable) and satisfy the universal coefficient theorem (UCT) are classified up to isomorphism by the Elliott invariant (ordered K₀ with unit class, K₁, tracial simplex and the pairing). Sources: [Tikuisis–White–Winter, arXiv:1509.08318](https://arxiv.org/abs/1509.08318), Ann. of Math. 185 (2017), which completed the finite-nuclear-dimension case "by results of many hands" (Gong–Lin–Niu, Elliott–Gong–Lin–Niu; Kirchberg–Phillips for the purely infinite case); [Castillejos–Evington–Tikuisis–White–Winter, arXiv:1901.05853](https://arxiv.org/abs/1901.05853), Invent. Math. 224 (2021), which makes Z-stability sufficient (finite nuclear dimension ⇔ Z-stable for these algebras); a new self-contained proof of the stably finite case via classification of *-homomorphisms in [Carrión–Gabe–Schafhauser–Tikuisis–White, arXiv:2307.06480](https://arxiv.org/abs/2307.06480) (v4 2026-08, "Acta Math., to appear").
- Hypotheses that matter: simplicity and Z-stability (Villadsen and Toms built simple nuclear algebras outside the classification, so Z-stability cannot be dropped); the UCT is open for general separable nuclear algebras (the "UCT problem", open as of the last check: re-check before assuming it). Crossed products of free minimal actions of amenable groups on finite-dimensional spaces are the main sources of examples brought into scope by the 2021 result.
- Operational use: to prove two such algebras isomorphic, compute both Elliott invariants; to prove them non-isomorphic, one K-group, unit class or trace space suffices.

## Connes embedding and MIP* = RE (status, re-check)

- Ji–Natarajan–Vidick–Wright–Yuen prove MIP* = RE ([arXiv:2001.04383](https://arxiv.org/abs/2001.04383)). Version v4 (2026-10-16) is labelled "Final version, accepted to Annals of Mathematics" and links a Lean formalisation of the main result. Consequences stated in the abstract: an explicit nonlocal game separates C_qa (closure of tensor-product quantum correlations) from C_qc (commuting-operator correlations), refuting Tsirelson's problem; via Fritz and Junge et al. this refutes the Connes embedding conjecture.
- What it gives: there is a separable II₁ factor not embeddable in R^ω; equivalently Kirchberg's QWEP conjecture fails. The argument is via a halting-problem reduction; it does not exhibit a specific non-embeddable von Neumann algebra in closed form. Results proved "for all Connes-embeddable factors" remain valid on that class only.
- A computed value of a nonlocal game at finite dimension is a lower bound on its commuting-operator value; the NPA hierarchy gives upper bounds converging to the commuting value, not the tensor-product value.

## Kadison–Singer (resolved)

Marcus–Spielman–Srivastava proved Weaver's KS₂ and Anderson's paving conjecture, hence Kadison–Singer: every pure state on the diagonal masa ℓ^∞ ⊂ B(ℓ²) extends uniquely to B(ℓ²) ([arXiv:1306.3969](https://arxiv.org/abs/1306.3969), Ann. of Math. 182 (2015)). Usable form, Corollary 1.5: if u₁, …, u_m ∈ ℂ^d satisfy Σ u_i u_i* = I and ‖u_i‖² ≤ δ, then for every r there is a partition into S₁, …, S_r with ‖Σ_{i∈S_j} u_i u_i*‖ ≤ (1/√r + √δ)². The proof is existential (interlacing families); the paper's closing section lists an efficient algorithm to find the partition as open. Do not claim a polynomial-time construction from this theorem.

## Free probability as a tool for random matrices

- Independent GUE matrices are asymptotically free (Voiculescu); the limiting spectrum of a polynomial in them is that of the polynomial in free semicirculars, computed by free convolution (R-transform, subordination) or operator-valued linearization.
- Norms, not only distributions: Haagerup–Thorbjørnsen (Ann. of Math. 2005) prove strong convergence for GUE, so operator norms of polynomials converge to the free norms (no outliers); consequence Ext(C*_r(F₂)) is not a group. Weak convergence of empirical spectra alone never bounds the largest eigenvalue.
- Nonasymptotic version: Bandeira–Boedihardjo–van Handel bound the spectrum of X = Σ g_i A_i by that of the free model X_free with explicit error terms, sharper than noncommutative Khintchine when the A_i do not commute ([arXiv:2108.06312](https://arxiv.org/abs/2108.06312), Invent. Math. 234 (2023)). Use this for sparse or structured Gaussian matrices before attempting moment methods.
- A sampled spectrum is evidence, not proof. The seeded check below agrees with the free prediction ‖s₁ + s₂‖ = 2√2 for two free semicirculars of variance 1; the theorem, not the sample, carries the claim.

```python
import numpy as np
rng = np.random.default_rng(0)
n = 1000
def gue(n):
    X = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    return (X + X.conj().T) / (2 * np.sqrt(n))      # semicircle on [-2, 2]
A, B = gue(n), gue(n)
assert abs(np.linalg.eigvalsh(A).max() - 2) < 0.1
assert abs(np.linalg.eigvalsh(A + B).max() - 2 * np.sqrt(2)) < 0.15   # free sum: variance 2
```
