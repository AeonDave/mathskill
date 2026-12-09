---
name: math-partial-differential-equations
description: "Decide well-posedness, regularity, global existence or blow-up for a PDE with the right machinery and its exact hypotheses, check the dated status of a frontier problem, and set up a discretization whose numerical evidence can be trusted."
license: MIT
metadata:
  author: AeonDave
---

# Partial Differential Equations

Checked 2026-12-09. No PDE solver (FEniCSx, Firedrake, deal.II, Dedalus, Chebfun) is installed locally or in the lab: solver calls are doc-verified only; runnable checks use NumPy/SymPy.

## Triage by problem shape

| Shape | Machinery or theorem | Certifies, or the barrier | Load |
|---|---|---|---|
| Is the problem well posed at all | Type + boundary/initial data + compatibility | Cauchy data for elliptic problems: ill posed (Hadamard); heat on R^n unique only in a growth class | wp-reg |
| Weak solution: is it smooth | Schauder (C^α coeff.), Calderón–Zygmund (continuous/VMO), De Giorgi–Nash–Moser (measurable, scalar) | DGNM fails for systems (De Giorgi 1968); reentrant corners cap H² | wp-reg |
| A claimed estimate | Scaling test (SymPy snippet) | Scale-inconsistent on R^n means false; passing is not proof | wp-reg |
| Uniqueness of weak solutions | Energy/Gronwall, weak–strong uniqueness | Convex integration: non-unique weak Euler/NS solutions | wp-reg |
| Local existence, nonlinear evolution | Critical index s_c; contraction in Strichartz or X^{s,b} | Below s_c: norm inflation is typical | blow-up |
| Global existence vs blow-up | Conservation laws; virial; concentration compactness + rigidity (Kenig–Merle) | Sharp only at the ground-state threshold | blow-up |
| Navier–Stokes / Euler | Dated status table | 3D NS open; Euler with boundary: computer-assisted blow-up (Chen–Hou) | blow-up |
| Shocks, conservation laws, obstacle problem | Kruzhkov; Glimm/Bianchini–Bressan; Caffarelli | Multi-d systems: admissible solutions non-unique; singular free-boundary set | blow-up |
| Strichartz, NLS/NLW, solitons, inverse scattering | Admissible pairs; GSS stability; Lax pair asymptotics | 2D Schrödinger endpoint false; soliton resolution status | dispersive |
| Monge–Ampère, optimal transport, homogenization, MFG | Caffarelli; Ma–Trudinger–Wang; cell problem | MTW necessary; effective coefficient is not the average | dispersive |
| Discretize and trust the output | Lax equivalence, Céa + inf-sup, monotone/TVD + CFL; MMS; convergence study | Numerics is evidence; proof goes to `math-rigorous-numerics` | numerics |

Siblings, optional: `math-differential-equations` (ODEs, incl. self-similar and travelling-wave reductions), `math-functional-analysis` (semigroups, Sobolev spaces, compactness), `math-harmonic-analysis` (restriction, Littlewood–Paley behind Strichartz), `math-differential-geometry` (geometric flows), `math-dynamical-systems` (attractors), `math-rigorous-numerics` (computer-assisted PDE proofs), `math-numerical-methods` (linear algebra, quadrature, integrators).

## Trust flags

- Mesh-convergence tables, Richardson/GCI estimates and residual a posteriori estimators: heuristic or "up to an unknown constant". Upgrade: equilibrated-flux (guaranteed) bounds, or an interval-arithmetic enclosure via `math-rigorous-numerics`.
- Simulated blow-up (norm growth, fitted self-similar profile, ML-discovered profiles): heuristic. It becomes proved only when the profile's stability is closed with rigorous bounds, as in Chen–Hou.
- FEniCSx/deal.II/Firedrake run equal-order Stokes elements (P1–P1) without error and return spurious pressure; only an inf-sup stable pair is convergent. FEniCSx (PETSc) raises on a non-converged iterative solve only if `ksp_error_if_not_converged` is set (as in the official demo); otherwise check the converged reason.
- Dedalus/Chebfun spectral output: near machine precision only for smooth solutions; coefficient decay is the diagnostic, Gibbs oscillation the failure mode. Dedalus treats the right-hand side explicitly: its CFL limit is yours.
- Explicit schemes: stability is a property of stencil and time step together; one run that looks fine proves nothing (snippet in numerics).
- "Global regularity" in a title may mean small, radial or equivariant data, a modified equation, or a conditional criterion (Beale–Kato–Majda, Prodi–Serrin). Read the main theorem's hypotheses.
- Frontier statuses are dated 2026-12-09 from cited abstracts; re-check arXiv and the journal before stating them.

## Load on demand

- Load [well-posedness-and-regularity.md](references/well-posedness-and-regularity.md) when classifying a problem, choosing function spaces, invoking elliptic or parabolic regularity, a maximum principle or uniqueness, or checking that an estimate scales.
- Load [nonlinear-and-blow-up.md](references/nonlinear-and-blow-up.md) when deciding local versus global existence, critical regularity, blow-up, Navier–Stokes or Euler status, shocks and entropy solutions, or obstacle-problem regularity.
- Load [dispersive-and-geometric.md](references/dispersive-and-geometric.md) when using Strichartz estimates, NLS or wave critical theory, solitons, inverse scattering, Monge–Ampère or optimal transport, mean field games, or homogenization.
- Load [numerics-and-verification.md](references/numerics-and-verification.md) when discretizing a PDE, choosing a solver, running a convergence study or manufactured solution, estimating error a posteriori, or turning numerics into a proof.
