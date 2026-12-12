---
name: math-additive-combinatorics
description: "Bound, construct or certify additive structure in sets: progression-free densities (Roth, Szemeredi, cap sets, corners), sumsets and Freiman-type structure, sum-product, Gowers norms and higher-order Fourier analysis, and record sets such as Sidon sets and Golomb rulers, with the current frontier and the trust level of each computation."
license: MIT
metadata:
  author: AeonDave
---

# Additive Combinatorics

## Triage by problem shape

| Shape | Machinery and call | What the answer certifies, or the barrier | Load |
|---|---|---|---|
| Largest k-AP-free subset of [N], F_p^n, G×G; "best bound for r_k(N)" | Dated bounds table; Kelley–Meka for k=3, Green–Tao (k=4), Leng–Sah–Sawhney (k≥5) | Upper bounds with exact shape; lower bounds from Behrend-type constructions (Elsholtz et al. 2024 for k = 3); the gap is open | density |
| Pattern count controlled by Fourier coefficients? | Cauchy–Schwarz complexity, then true complexity (Gowers–Wolf) | Complexity 1 (3-AP, x+y=2z): linear Fourier suffices. 4-APs: provably not; need U^3 and nilsequences | fourier |
| Small doubling \|A+A\| ≤ K\|A\| → structure | Plünnecke–Ruzsa, Ruzsa covering, BSG, Freiman, Sanders' Bogolyubov–Ruzsa, PFR | Polynomial structure proved in bounded torsion (GGMT 2023–24); over Z only quasi-polynomial (Sanders) or weak PFR | sumsets |
| Sum-product, Kakeya, expanders | Best exponent tables over R and F_p | 4/3 + 2/951 over R (Bloom 2025); 5/4 over F_p for \|A\| ≪ p^{1/2} | sumsets |
| Patterns in primes or sparse pseudorandom sets | Transference (Green–Tao), linear equations in primes (GT + GTZ) | Needs a pseudorandom majorant and the inverse theorem; finite-complexity systems only | fourier |
| Exact r_3(N), cap-set size, Sidon/Golomb record, verify a claimed set | Checker on the witness; CP-SAT or CNF + CaDiCaL + drat-trim for optimality; OEIS A003002, A090245, A003022 | Witness = lower bound; a DRAT-verified UNSAT = upper bound | constructions |
| Formal statement exists? | mathlib `Mathlib/Combinatorics/Additive/`; Lean project `teorth/pfr` | Machine-checked; mathlib Roth/corners carry regularity-type (tower) bounds only | sumsets, density |

Siblings, optional: `math-analytic-number-theory` (circle method for primes, sieves), `math-extremal-and-probabilistic-combinatorics` (graph regularity, polynomial method in general, containers), `math-harmonic-analysis` (restriction, decoupling, Euclidean Kakeya beyond R^3), `math-dynamical-systems` (ergodic proofs of Szemerédi-type theorems), `math-research` (AI search loops for constructions), `math-lean-formalization`.

## Trust flags

- **Published bounds**: proved, but many current records (Raghavan 2026 for Roth, Lu 2026 for cap sets, Hou–Zhao 2026 for Sidon, Han–Zhong 2026 for sum-free, a 2025 claim of PFR over Z) are unrefereed arXiv preprints as of 2026-12-09. Cite as "preprint claims"; re-check status.
- **Python/Sage checker on a set**: proves the set has the property, hence a lower bound. It says nothing about optimality.
- **OR-Tools CP-SAT `OPTIMAL`**: a solver claim with no proof object. Upgrade: encode "size ≥ best+1" as CNF (PySAT `CardEnc`), run `cadical f.cnf p.drat`, check with `drat-trim f.cnf p.drat` (exit 0 and exact `s VERIFIED` line).
- **OEIS terms** (A003002 b-file to n = 211, A090245 to dimension 6, A003022 to 28 marks): contributed computations, not certificates; the primary source for a term is in the entry's references or links.
- **FFT pattern counts**: floating point; small Fourier bias does not imply the right 4-AP count (counterexample in fourier). Recount in integers for a claim.
- **Finite-field model**: the polynomial method gives a power saving for 3-APs in F_3^n (Ellenberg–Gijswijt) that is impossible in [N] (Behrend: r_3(N) = N^{1-o(1)}). Require a map preserving the forbidden triples in the needed direction. Carry-free arithmetic can cost the entire gain.
- **mathlib**: `Behrend.roth_lower_bound`, `roth_3ap_theorem_nat`, `corners_theorem`, `Finset.pluennecke_ruzsa_inequality_pow_div`, `ZMod.cauchy_davenport` are proved (standard axioms only). `cornersTheoremBound` goes through `SzemerediRegularity.bound` (tower type, per its docstring). A grep of the lab's Mathlib (2026-12-09) for cap set, Kelley, Meka, Ellenberg, Gijswijt found no match.

## Load on demand

- Load [density-theorems-and-bounds.md](references/density-theorems-and-bounds.md) when stating, comparing or improving a bound for progression-free sets, cap sets, corners, polynomial patterns, Sárközy or density Hales–Jewett, or deciding whether a problem is open.
- Load [sumsets-and-structure.md](references/sumsets-and-structure.md) when a set has small doubling or large additive energy, when PFR, Bogolyubov, BSG or entropy methods apply, or for sum-product and finite-field Kakeya.
- Load [fourier-and-higher-order.md](references/fourier-and-higher-order.md) when choosing between Fourier, Gowers-norm, regularity or transference arguments, or testing a statement in F_p^n before Z.
- Load [constructions-and-computation.md](references/constructions-and-computation.md) when verifying or searching for an extremal set, querying OEIS records, or certifying an exact small value with SAT/ILP.
