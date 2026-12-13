---
name: math-extremal-and-probabilistic-combinatorics
description: "Bound, construct or certify extremal objects in Turán-, Ramsey- and Erdős-type problems or intersecting hypergraphs: choose among the probabilistic method, regularity, flag algebras, containers, spread measures and algebraic constructions, check a claimed bound against the dated frontier, and judge what a computer-assisted or SDP bound proves."
license: MIT
metadata:
  author: AeonDave
---

# Extremal and Probabilistic Combinatorics

## Triage by problem shape

| Shape | Machinery and call | What the answer certifies, or the barrier | Load |
|---|---|---|---|
| Need an object avoiding many "bad" local events | first moment → alteration → local lemma (Moser–Tardos to construct) | Existence; LLL needs a dependency graph, not pairwise independence | prob |
| Threshold of a monotone property in G(n,p) or random sets | expectation threshold + Park–Pham; second moment; Janson | p_c ≤ K q log ℓ; the log ℓ is not always the truth | prob |
| Count H-free graphs, sparse random analogues of Turán/Szemerédi | hypergraph containers | Counts up to 2^{o(·)}; supersaturation must be supplied | prob |
| "Is R(k,k) ≤ c^k / R(3,k) ≥ c k²/log k / ex(n,H) = Θ(n^r) new?" | dated frontier table | Many records moved in 2025–2026: re-check before claiming | frontier |
| Exact or small Turán/Ramsey value | `geng -t` / `geng -f` (nauty) for n ≤ ~12; SAT with DRAT; flag-algebra SDP for densities | Exhaustive within the generated class; records belong to `math-graph-theory` | flag |
| Density inequality between subgraph counts, Turán density π(F) | flag algebras (FlagAlgebraToolbox, Flagmatic) | Proof only after exact rounding; float optimum is evidence | flag |
| Removal, property testing, counting in dense graphs | regularity / weak regularity / Fox removal | Tower-type bounds are forced for regularity, not for removal | flag |
| Ryser covers of intersecting words | Force one private agreement per coordinate | Equal part sizes do not imply regular degrees | covers |
| Sunflower-free families | Transversals, forced core, disjoint petals | A fixed base need not give a usable numerical bound | frontier |
| Cap sets and polynomial constraints | slice rank / Croot–Lev–Pach | Power savings only over bounded-exponent groups (F_q^n, Z_4^n); no analogue over Z_N (Behrend) | alg |
| Lower-bound construction for bipartite Turán | norm graphs, Bukh random algebraic, unitals/pseudorandom algebraic graphs | Tightness known only for K_{2,2}, K_{3,3}, K_{s,t} with t > (s−1)! (norm graphs) or t ≥ t_0(s) (random algebraic), C_4, C_6, C_10; K_{4,4} open | alg, frontier |
| Kneser-type chromatic numbers, necklace splitting | Borsuk–Ulam, Lovász–Kneser | Lower bounds on χ invisible to counting | alg |

Siblings, optional: `math-graph-theory` (generation with nauty, small Ramsey numbers and cages, structure), `math-combinatorics` (exact enumeration), `math-additive-combinatorics` (progressions, sum-product), `math-combinatorial-designs` (absorption targets, designs), `math-probability-theory` (concentration inequalities themselves), `math-optimization` (SDP and LP solvers, duality), `math-coding-theory` (Delsarte LP for codes), `math-research` (SAT certificates, search loops).

## Trust flags

- First moment / LLL computations: proved once the inequality is checked in exact arithmetic (bound e from above). A floating comparison near 1 is not a proof.
- `geng -t n e:e` / `geng -f n e:e` (lab, nauty bundled with Sage 10.10): "0 graphs generated" proves ex(n,K_3) < e or ex(n,C_4) < e for that n; real run: `geng -f -u 10 17:17` → `0 graphs`, `16:16` → `2 graphs`, so ex(10,C_4) = 16. Exhaustive, not asymptotic.
- SDP solvers (CVXPY with CLARABEL/SCS in the lab): floating-point, heuristic as a bound. Lovász theta of C_5 printed `2.236067979341983` versus √5 = `2.23606797749979`; the error is in the 9th digit and sits on the wrong side. Upgrade: round to an exact rational or algebraic PSD certificate and verify the identity exactly.
- Flag-algebra inequalities hold up to o(1): C_5 has zero monochromatic triangles although Goodman's limit bound is 1/4. Extract the exact finite-n statement separately (stability + exact step).
- FlagAlgebraToolbox claims to round to exact proofs ([arXiv:2601.06590](https://arxiv.org/abs/2601.06590)); not in the lab (Sage 10.10 has no flag-algebra module: `import sage.algebras.flag_algebras` fails). Doc-verified only.
- Separate the fixed-petal sunflower result from the quantitative dependence of its base on the petal count.

## Load on demand

- Load [probabilistic-method.md](references/probabilistic-method.md) for rounding one choice per cell, moments, LLL, Janson, concentration, nibble, absorption, dependent random choice, entropy, containers or spread measures.
- Load [turan-ramsey-frontier.md](references/turan-ramsey-frontier.md) when stating or improving a Ramsey, Turán, Zarankiewicz, sunflower, Erdős–Hajnal or union-closed bound, or claiming novelty.
- Load [regularity-and-flag-algebras.md](references/regularity-and-flag-algebras.md) when using regularity or removal lemmas with explicit bounds, graph limits, or producing and certifying a flag-algebra SDP proof.
- Load [intersecting-covers.md](references/intersecting-covers.md) to search balanced Ryser instances or transfer an exact cover number to monochromatic trees.
- Load [ordered-ramsey-flags.md](references/ordered-ramsey-flags.md) for fixed-clique Ramsey lower bounds, or to price an adaptively selected bad subsequence in an iid stream.
- Load [algebraic-and-geometric-methods.md](references/algebraic-and-geometric-methods.md) for modular intersection separators, a strict-majority coefficient filter, polynomial and slice-rank arguments, algebraic constructions, topology or spectral bounds.
