---
name: math-graph-theory
description: "Generate, search, decide and certify statements about specific graphs or graph classes: exhaustive generation and isomorphism with nauty, graph databases, minors and width parameters, colouring and spectral bounds, crossing numbers and unit-distance graphs, and checking a claimed record or counterexample against the current literature."
license: MIT
metadata:
  author: AeonDave
---

# Graph Theory

## Triage by problem shape

| Shape | Machinery and call | What the answer certifies / barrier | Ref |
|---|---|---|---|
| "Is there a graph on n vertices with P?" | `geng` (+ `-c -t -f -b -d# -D#`, `res/mod`), filter with `countg`/`pickg` or Python | Complete only if the generator class contains every candidate; about n ≤ 11 unrestricted, larger with degree/girth pruning | [gen](references/generation-and-search.md) |
| Same, P a SAT-expressible constraint | SAT modulo symmetries (SMS), SAT+CAS with DRAT proofs | UNSAT certificate covers the encoding, not the mathematics: audit the encoding | [gen](references/generation-and-search.md) |
| Isomorphism, automorphisms, dedup | nauty/Traces (`labelg`, `shortg`, `dreadnaut`), bliss, Sage `canonical_label` | Canonical forms are tool-specific; an invariant hash is not a canonical form | [gen](references/generation-and-search.md) |
| Named or extremal graph wanted | House of Graphs, McKay data, Brouwer SRG table, cage and Ramsey collections | Tables are curated, dated, incomplete | [gen](references/generation-and-search.md) |
| Minor-closed class, excluded minors | Robertson–Seymour, Kuratowski/Wagner, Korhonen–Pilipczuk–Stamoulis minor test | Membership test exists; the obstruction set is usually unknown, so the algorithm is non-constructive | [minors](references/structure-and-minors.md) |
| Hard problem on structured inputs | treewidth (Sage `treewidth`, PACE solvers), Courcelle | Linear time for fixed width with non-elementary constants | [minors](references/structure-and-minors.md) |
| Planarity, embedding, crossing | `nx.check_planarity(G, counterexample=True)`, `planarg -k` | Embedding or Kuratowski subgraph is a certificate either way | [minors](references/structure-and-minors.md) |
| χ, ω, α exact or bounded | colouring + clique; Hoffman, θ (SDP), χ_f (LP), Sage `chromatic_number` | Lower bounds need a dual or exact rational certificate | [colour](references/colouring-spectra-and-invariants.md) |
| Spectra, expanders, SRG/DRG feasibility | interlacing, Hoffman, Krein and absolute bounds, Brouwer's table | Feasibility conditions are necessary, never sufficient | [colour](references/colouring-spectra-and-invariants.md) |
| "I improved R(5,5) / a cage / cr(K_n) / χ(ℝ²)" | dated record table + independent witness check | Several values and statuses moved in 2024–2026; wrong values still circulate (R(5,5) = 50) | [records](references/open-problems-and-records.md) |

Siblings, optional: `math-combinatorics` (enumeration, generating functions), `math-extremal-and-probabilistic-combinatorics` (Turán and Ramsey asymptotics, regularity, flag algebras), `math-combinatorial-designs`, `math-computational-complexity` (hardness of graph problems), `math-optimization` (LP/SDP duality and solvers), `math-research` (finite-search methodology, SAT certificates, AI search loops).

## Trust flags

- `geng`, `genbg`, `directg`, `planarg`, `plantri`: proved complete and isomorph-free for the class exactly as the flags define it. Upgrade: reproduce the class total against OEIS before trusting a filter result. `genbg` fixes the two colour classes; `plantri` isomorphism respects the embedding.
- `nx.weisfeiler_lehman_graph_hash`, degree sequences, spectra: invariants. Equal values prove nothing (C6 vs 2K3 share a 1-WL hash; cospectral mates exist). Upgrade: `nx.is_isomorphic` or nauty canonical form.
- Sage `canonical_label`: proved, but `algorithm="sage"` and `"bliss"` give different strings for one graph. Compare canonical forms only within one tool and version.
- `nx.algorithms.approximation.treewidth_min_degree` / `_min_fill_in`: heuristic upper bounds with a decomposition (the decomposition certifies the upper bound only). Upgrade: Sage `G.treewidth()` (exact, exponential) or a PACE exact solver; a lower bound needs a bramble, a minor of known width or exhaustive search.
- Sage `chromatic_number`, `clique_number`: exact; `fractional_chromatic_number`: exact rational. `lovasz_theta` needs optional `csdp`. Any SDP value (CVXPY/SCS) is floating point: θ(C5) came back 2.23606797661 vs √5. Upgrade: rational dual point checked exactly.
- SAT `UNSAT`: trust only with a DRAT proof checked by `drat-trim`, plus an audited encoding and a soundness argument for the symmetry breaking.
- RL / local search (Wagner 2021 style) outputs: a witness to verify, never a non-existence result.
- A clique minor needs disjoint connected branches touching pairwise. Repeated crossings of one pair cost multiple points.

## Load on demand

- Load [generation-and-search.md](references/generation-and-search.md) when generating all graphs of a class, testing isomorphism, querying a graph database, estimating feasibility by order, or searching for a counterexample.
- Load [structure-and-minors.md](references/structure-and-minors.md) when bounding clique minors by branch size, or using treewidth, Courcelle, perfect graphs, planarity, flows, cycle covers or reconstruction.
- Load [colouring-spectra-and-invariants.md](references/colouring-spectra-and-invariants.md) when bounding or computing χ, ω, α, χ_f, θ, graph polynomials, eigenvalues, Ramanujan or strongly regular graphs.
- [Crossings](references/crossing-certificates.md) for rotation obstructions and exact costs.
- [Unit distances](references/unit-distance-colourings.md) for measurable conflicts and finite obstructions.
- Load [open-problems-and-records.md](references/open-problems-and-records.md) when a claimed improvement, record, new value or conjecture status must be checked, or a witness verified.
