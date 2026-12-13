---
name: math-combinatorial-designs
description: "Decide existence of, construct, verify or classify block designs, Steiner systems, Latin squares and orthogonal arrays, Hadamard matrices, difference sets and finite geometries (planes, arcs, ovals, generalized polygons), with the trust level of each tool answer and the current open cases."
license: MIT
metadata:
  author: AeonDave
---

# Combinatorial Designs

## Triage by problem shape

| Shape | Machinery and call | What the answer certifies, or the barrier | Load |
|---|---|---|---|
| Does a 2-(v,k,λ) or t-design exist | Divisibility, Fisher b ≥ v, BRC for symmetric designs; Wilson (t=2) and Keevash/GKLO (all t) for large v | Necessary conditions prove only nonexistence; the asymptotic theorems give no explicit design and no usable v₀ | existence |
| Build a design for given parameters | Difference families over GF(q) or Z_v, PBD closure, Sage `designs.balanced_incomplete_block_design(v,k,λ)` | A returned block list is a certificate after an independent pair-count check | existence, computation |
| Steiner system S(t,k,v), t ≥ 4 | Witt designs, Kramer–Mesner with a prescribed group | t=5: finitely many known; t ≥ 6: existence by Keevash, no explicit example located | existence |
| MOLS, N(n), orthogonal arrays OA(k,n) | Finite fields, MacNeish, Wilson-type recursion; Sage `designs.orthogonal_arrays.exists(k,n)` | N(10) ∈ [2,6] open; OA(k,n) = k−2 MOLS | latin |
| Transversals, completion, critical sets, quasigroups/loops | Montgomery 2023 (n−1, large n); Colbourn: completion NP-complete; GAP LOOPS | Ryser's full transversal for odd n is still open | latin |
| Hadamard matrix of order n | Sylvester, Paley I/II, Williamson/Goethals–Seidel arrays; Sage `hadamard_matrix(n)` | Check H Hᵀ = nI; smallest open order 2396 (Oct 2026 survey): re-check | existence, computation |
| (v,k,λ) difference set in a group | Singer, Paley, Gordon's tables (now on GitHub/Zenodo) | Develop the set and count differences | existence |
| Isomorphism, automorphisms, classification | Incidence graph → nauty/bliss canonical form; Sage `canonical_label`, GAP DESIGN | Canonical forms prove (non)isomorphism; a count needs an exhaustive, checkable search | computation |
| Nonexistence by computer | Exhaustive search with symmetry breaking, SAT with DRAT proofs | Projective plane of order 10: certificates since Bright et al. 2021 | computation |
| Planes, arcs, ovals, GQs, spreads | Segre, Feit–Higman, Ball's MDS results, Moorhouse's tables | Planes classified only for order ≤ 10; order 12 open | geometries |

Siblings, optional: `math-graph-theory` (strongly regular graphs, nauty/bliss mechanics), `math-coding-theory` (codes from designs, MDS codes, weight enumerators), `math-group-theory` (permutation groups in GAP, automorphism groups), `math-combinatorics` (enumeration), `math-research` (finite-search method, SAT/CP certificates), `math-computer-algebra-systems` (running Sage and GAP).

## Trust flags

- Sage `existence=True` and `designs.orthogonal_arrays.exists` return `True` (Sage can build it, proved by construction), `False` (does not exist) or `Unknown` (Sage has no construction). `Unknown` is not "open": Sage 10.10 returns `Unknown` for `orthogonal_arrays.exists(4,6)` (excluded by Tarry) and for `balanced_incomplete_block_design(111,11,existence=True)` (the plane of order 10, excluded by Lam), while `projective_plane(10,existence=True)` returns `False`. Upgrade: build the object and verify it, or cite the nonexistence proof.
- Sage `hadamard_matrix(668, existence=True)` returns `Unknown` although matrices of order 668 were announced in August 2026 and verified in [arXiv:2610.27175](https://arxiv.org/abs/2610.27175). Library tables lag the literature; check the survey and `math74.com/Hadamard` before calling an order open.
- A returned design, Hadamard matrix or MOLS set is proved only after an independent check (block sizes and counts, ±1 alphabet and exact Gram matrix, Latin and orthogonality checks). Sage builds with `check=True` by default for several constructors; rerun your own checker on exported data anyway.
- BRC, divisibility and Fisher give nonexistence only; passing them proves nothing (BRC allows planes of order 10 and 12).
- Keevash (2014) and Glock–Kühn–Lo–Osthus (2016) prove existence for v ≥ v₀(t,k,λ); they do not produce a design at any concrete v.
- Computer nonexistence and classification results without certificates are trust-the-code: Bright et al. found consistency issues in both earlier order-10 searches. Ask for a DRAT/LRAT proof, an independent second search, or orderly-generation counts that match.
- A MOLS lower bound (N(n) ≥ 6 for n > 90, Beth–Jungnickel–Lenz; Sage `largest_available_k(n) − 2`) is not a value; frontier cases (N(10) ∈ [2,6], N(12) ≥ 5) need the current table.

## Load on demand

- Load [existence-and-constructions.md](references/existence-and-constructions.md) when deciding whether a design, Steiner system, symmetric design, Hadamard matrix or difference set exists, choosing a direct or recursive construction, or citing an open case.
- Load [latin-squares-and-orthogonal-arrays.md](references/latin-squares-and-orthogonal-arrays.md) when working with MOLS, orthogonal arrays, divisibility obstructions to transversals, completion, critical sets, quasigroups or loops, or Latin square counts.
- Load [computation-and-certificates.md](references/computation-and-certificates.md) when verifying a design, using Sage or GAP DESIGN, computing isomorphism or automorphisms, or planning an exhaustive, Kramer–Mesner or SAT search and its certificate.
- Load [finite-geometries.md](references/finite-geometries.md) when the object is a projective or affine plane, an oval, arc or cap, a generalized polygon, a spread, or an MDS-conjecture statement.
