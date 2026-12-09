---
name: math-representation-theory
description: "Compute and certify representations: character tables and modular data of finite groups, highest-weight modules, branching and Kazhdan–Lusztig data of Lie groups, and Schur, Littlewood–Richardson, Kronecker and plethysm coefficients, with GAP, Sage, LiE or Magma and the trust level of each answer."
license: MIT
metadata:
  author: AeonDave
---

# Representation Theory

## Triage by problem shape

| Shape | Machinery and call | What the answer certifies, or the barrier | Load |
|---|---|---|---|
| Character table of a named simple or almost simple group | GAP ctbllib `CharacterTable("M11")` | Stored literature data (ATLAS provenance in `InfoText`), not recomputed | finite |
| Character table of a group you hold | `Irr(CharacterTable(G))` (Dixon–Schneider) | Exact computation from G; cost grows with class number | finite |
| Real, complex or quaternionic; Schur index | `Indicator(t,2)`; wedderga `SchurIndex` | Indicator −1 forces real Schur index 2; rational Schur index needs more than the table | finite |
| Number of solutions of a word equation in G | Frobenius formula, `ClassMultiplicationCoefficient` | Exact count from the table, no enumeration | finite |
| Brauer characters, decomposition numbers, blocks | `t mod p`, `DecompositionMatrix`, `BlocksInfo` | `fail` means not stored, not unknown to science; check the Modular Atlas | finite |
| Submodules, composition factors over F_q | MeatAxe `MTX.CompositionFactors`, `MTX.IsIrreducible` | Exact over the given field; absolute irreducibility is a separate test | finite |
| McKay, Alperin weight, height zero, Broué | Local-global status table | Statuses moved 2022–2024: re-check | finite |
| Dimension, tensor product, branching of a highest-weight module | Sage `WeylCharacterRing`, `branch`; LiE | Exact, in the tool's labeling of nodes and weights | lie |
| Kazhdan–Lusztig polynomials, canonical bases, crystals | Sage `KazhdanLusztigPolynomial`, `crystals.Tableaux` | Exact for given Coxeter elements | lie |
| Simple modules of a reductive group in characteristic p | Lusztig's formula vs p-canonical basis | Lusztig's formula fails for p far above h (Williamson) | lie |
| Expand in Schur basis; LR, Kronecker, plethysm coefficients | Sage `SymmetricFunctions`, `lrcalc` | Exact; Kronecker positivity is NP-hard | symfun |
| Macdonald positivity, q,t-Kostka, Schubert products | Sage `macdonald()`, `SchubertPolynomialRing` | Positivity proved (Haiman 2001); formulas still open | symfun |
| Unitary dual of a real reductive group | atlas software | Finite algorithm (Adams–van Leeuwen–Trapa–Vogan) | infinite |
| Representations of a quiver or finite-dimensional algebra | Gabriel, Kac, QPA | Finite type iff ADE; wild type has no classification | infinite |

Siblings, optional: `math-group-theory` (the groups themselves, cohomology, Schur multipliers), `math-combinatorics` (tableaux as counting tools), `math-homological-algebra` (derived categories, Ext), `math-algebraic-geometry` (flag varieties, Schubert geometry), `math-harmonic-analysis` (Fourier analysis on groups, Plancherel), `math-computer-algebra-systems` (running GAP, Sage, Magma).

## Trust flags

- GAP `CharacterTable("name")`: data typed from the ATLAS and later papers, proved only as far as those sources; the printed ATLAS and ATLAS of Brauer Characters have known-error lists. `Irr(G)` for a group G: exact, deterministic. Upgrade a library table by `CharacterTable(G)` from a concrete group when it is small enough and compare with `TransformingPermutationsCharacterTables`.
- `t mod p` returns `fail` when the Brauer table is not in ctbllib (the Monster for p = 2 in ctbllib 1.3.11). Absence of a table is not a theorem.
- MeatAxe `MTX.IsIrreducible(M)`: irreducible over the field of M only; use `MTX.IsAbsolutelyIrreducible` before counting dimensions over the closure.
- Sage `WeylCharacterRing`: default `style="lattice"` takes ambient coordinates (`A2(1,0,0)`); `style="coroots"` takes fundamental-weight coordinates. A weight read in the wrong style is a different module, silently. Node numbering is Bourbaki (E8 node 8 is the 248).
- Sage `maximal_subgroups()`: believed complete up to outer automorphisms for rank ≤ 8 (Sage documentation), not proved; two embeddings of the same type can be non-conjugate and branch differently.
- Coefficients from Sage `SymmetricFunctions`, `lrcalc` or `KazhdanLusztigPolynomial` are exact. A complexity statement (LR positivity in P) is about input size in binary, not about Sage's running time.
- Lusztig's character formula, the James conjecture, and "p > h suffices" are refuted in general; cite p-Kazhdan–Lusztig results with their bound on p.
- Status of McKay (proved 2024), Brauer height zero (proved 2022), Alperin weight and Broué (open) carries a date: re-check before citing.

## Load on demand

- Load [finite-group-representations.md](references/finite-group-representations.md) when a character table, indicator, Schur index, induced or restricted character, Brauer table, block, MeatAxe module or word-equation count of a finite group is at stake, or a local-global conjecture must be cited.
- Load [lie-theory.md](references/lie-theory.md) when computing with root systems, Weyl groups, highest-weight modules, tensor products, branching, Kazhdan–Lusztig polynomials, crystals, real forms, nilpotent orbits or modular representations of reductive groups.
- Load [symmetric-functions.md](references/symmetric-functions.md) when changing bases of symmetric functions, deciding Schur positivity, or computing or bounding Littlewood–Richardson, Kronecker, plethysm, Macdonald or Schubert coefficients.
- Load [infinite-dimensional-and-geometric.md](references/infinite-dimensional-and-geometric.md) when the question involves unitary duals, Langlands classification, category O, quivers, representation type, or geometric methods.
