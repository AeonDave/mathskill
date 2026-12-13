---
name: math-geometric-group-theory
description: "Decide properties of infinite finitely generated groups through their actions on spaces: hyperbolicity and its relative and acylindrical versions, CAT(0) cubulation, splittings, quasi-isometry invariants, growth, amenability and property (T), with the tools that certify each answer."
license: MIT
metadata:
  author: AeonDave
---

# Geometric Group Theory

## Triage by problem shape

| Shape | Machinery | Tool call or theorem | What it certifies, or the barrier | Load |
|---|---|---|---|---|
| Is this presentation hyperbolic? | Small cancellation; RSym/pregroup test; automatic structure + geodesics | Exact C'(1/6) or C'(1/4)–T(4) check; walrus `IsHyperbolic(P, 1/6)`; standalone kbmag `gpgeowa` | A success is a proof (linear Dehn function); kbmag `AutomaticStructure` alone proves only automaticity. Failure means nothing: hyperbolicity is undecidable in general | hyperbolicity, computation |
| Word, conjugacy, isomorphism problem for a hyperbolic group | Dehn algorithm; Sela, Dahmani–Guirardel | Theorems; no general implementation of isomorphism | All solvable, torsion allowed (2011) | hyperbolicity |
| Splittings, ends, JSJ | Stallings, Bass–Serre, JSJ deformation space | Stallings' ends theorem; Guirardel–Levitt | More than one end iff a nontrivial splitting over a finite subgroup | hyperbolicity, qi |
| Linear? residually finite? subgroup separable? | Cubulation → Agol → Haglund–Wise | Sageev construction from codimension-1 subgroups | Cubulated hyperbolic ⇒ virtually special. Hyperbolicity alone permits a nontrivial finite residual | hyperbolicity, qi |
| "Random group" claim | Gromov density model | Ollivier, Thm 1 | d < 1/2 infinite hyperbolic, d > 1/2 trivial or ℤ/2, with probability → 1; says nothing about one group | hyperbolicity |
| Quasi-isometry classification, rigidity | QI invariants: ends, growth type, hyperbolicity, amenability, boundary | Theorems | A differing invariant proves non-QI; agreement proves nothing | qi |
| Polynomial / intermediate / exponential growth | Gromov, Milnor–Wolf, Grigorchuk group | BFS sphere counts; kbmag `GrowthFunction` | Counts on a ball are evidence; rational series only from a proved normal form | qi, computation |
| Amenable? | Følner, Kesten, elementary amenable closure | Return probabilities, Følner ratios | Numerics never prove amenability or its failure | qi |
| Property (T) | Ozawa: Δ² − λΔ is a sum of squares in ℝG | SDP + interval-arithmetic residual bound (PropertyT.jl) | Exact proof only after the residual check; Aut(F_n) has (T) for n ≥ 4 (KNO 2019, Nitsche preprint 2020, KKN 2021; no for n ≤ 3) | qi, computation |
| 3-manifold group, mapping class group | Geometrization, SnapPy/Regina | `snappy.Manifold(M).fundamental_group()` | Route to `math-low-dimensional-topology` | — |

Siblings, optional: `math-group-theory` (finite groups, GAP, coset enumeration, the decidability table, Burnside, Thompson's group F, Kourovka citations), `math-low-dimensional-topology` (3-manifold groups, mapping class group computations), `math-topology` (covering spaces, homology of groups as spaces), `math-dynamical-systems` (ergodic actions, rigidity of measure-preserving actions), `math-optimization` (SDP solvers and duality certificates).

## Trust flags

- **Hyperbolicity testers are one-sided.** walrus `IsHyperbolic` returns true only with a proof; its manual's own Jack-Button group is hyperbolic and the tester fails on it. kbmag `AutomaticStructure` returning `true` proves automaticity after its axiom check; returning `false` or running out of memory proves nothing. Automatic does not imply hyperbolic (ℤ² is automatic).
- **Small cancellation is strict and needs the symmetrized closure.** C'(λ) means every piece has length < λ|r| over all cyclic conjugates of relators and inverses. ℤ² = ⟨a,b | [a,b]⟩ has pieces of exactly |r|/4: it is C(4)–T(4) but not C'(1/4), and not hyperbolic. C(6) or C(4)–T(4) alone does not give hyperbolicity.
- **Knuth–Bendix output is a proof only when confluent.** kbmag `Size` and `GrowthFunction` are guaranteed only after `KnuthBendix` reaches a confluent system or `AutomaticStructure` succeeds; otherwise the count of irreducible words overestimates (kbmag manual §2.8).
- **Growth from a finite ball is a guess.** Exponential growth looks polynomial on small balls, and the Grigorchuk group's growth exponent ≈ 0.7674 (Erschler–Zheng) is invisible at feasible radii. Prove a growth type by a theorem (Milnor–Wolf for solvable, Tits alternative for linear, a free subsemigroup for exponential).
- **Property (T) from an SDP is a proof only after the exact residual bound.** A floating-point λ > 0 is a lead; the certificate is the interval-arithmetic bound λ − 2^{2m−1}‖r‖₁ > 0 of Kaluba–Nowak–Ozawa Lemma 4.
- **QI invariants separate; they do not identify.** Same growth, ends and hyperbolicity does not give a quasi-isometry.
- **Random-group theorems are asymptotic in a named model** (density, few-relator, triangular, square). Name the model and the parameter that goes to infinity.

## Load on demand

- Load [hyperbolicity-and-actions.md](references/hyperbolicity-and-actions.md) when proving or using hyperbolicity (relative, acylindrical), CAT(0) or cubical structure, a splitting or JSJ decomposition, a small cancellation condition, or a random-group statement.
- Load [quasi-isometry-growth-and-amenability.md](references/quasi-isometry-growth-and-amenability.md) when comparing groups up to quasi-isometry, deciding growth type, amenability or property (T), testing finite quotients by word actions and rectangle ranks, or invoking rigidity.
- Load [computation-in-ggt.md](references/computation-in-ggt.md) when running kbmag, walrus, Sage Coxeter/Artin groups, a growth-series computation, a small cancellation check or a property (T) certificate, and judging what the output proves.
