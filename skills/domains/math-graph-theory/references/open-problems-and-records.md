# Open problems and records: current values to check a claim against

Status date: 2026-12-09. Every line moves; open the source (and anything citing it) before claiming an improvement. "Claimed (AI, unrefereed)" marks results from the [openai/math](https://github.com/openai/math) collection (manuscripts of 23 Sep 2026, public 6 Oct 2026; its README calls them raw research data at different stages of verification, about 42% of top-line results Lean-formalized). For a Lean-formalized claim, read the family's `lean/docs/<n>.md` scope page: the formal statement can be narrower than the paper.

## Benchmark table

| Problem | Value / status | Source |
|---|---|---|
| R(3,10) | 40 ≤ R ≤ 41 | [Radziszowski DS1, revision 18 (24 Apr 2026), Table Ia](https://doi.org/10.37236/21) |
| R(4,6) | 36 ≤ R ≤ 40 (upper bound by Angeltveit–McKay) | DS1.18, Tables Ia/Ib |
| R(5,5) | 43 ≤ R ≤ 46; conjectured 43 with exactly 656 critical graphs on 42 vertices | [Angeltveit–McKay, arXiv:2409.15709](https://arxiv.org/abs/2409.15709) (LP + computer, two independent implementations); DS1.18 note (e) |
| R(5,5) "= 50" | Wrong web claim, still cited | DS1.18 note (j) |
| Upper bounds R(k,l), 4 ≤ k ≤ 10, l ≤ 15 | Angeltveit–McKay 2019–2024 table, partly unpublished (2024) | DS1.18 Table Ib |
| Lower bounds from circulants | No Table Ia lower bound can be improved by a cyclic graph on < 102 vertices, except possibly R(3,k), k ≥ 13 | DS1.18 note (i) (Harborth–Krause) |
| Cage n(3,13) | 202 ≤ n ≤ 272 | [Exoo–Jajcay DS16 (rev. 26 Jul 2013)](https://doi.org/10.37236/37), table of bounds and open problem 5 |
| Degree–diameter | Largest known (Δ,D)-graphs, few optimal | [Combinatorics Wiki table](http://combinatoricswiki.org/wiki/The_Degree_Diameter_Problem_for_General_Graphs) (data "as of September 2009", edited 2022): check newer papers |
| Moore graph, degree 57 | Open | [arXiv:2210.09577](https://arxiv.org/abs/2210.09577) |
| srg(99,14,1,2) (Conway 99-graph) | Open (`?`) | [Brouwer table](https://aeb.win.tue.nl/graphs/srg/srgtab51-100.html), fetched 2026-12-09 |
| cr(K_n) (Hill) | Human-proved: n ≤ 12 (cr(K11) = 100); asymptotically cr(K_n) ≥ 0.9899·H(n). Full formula claimed (AI, unrefereed, Lean-formalized; crossings counted as points) | [Pan–Richter, JGT 56 (2007)](https://doi.org/10.1002/jgt.20249); [Balogh et al., arXiv:2610.25204](https://arxiv.org/abs/2610.25204) Thm 8; [openai/math 165](https://github.com/openai/math/blob/main/lean/docs/165.md) |
| cr(K_{m,n}) (Zarankiewicz) | Human-proved: min(m,n) ≤ 6 and a few small cases; cr(K_{n,n}) ≥ 0.96936·Z(n,n) + o(n⁴). Full formula claimed (AI, unrefereed, Lean-formalized); extended to the independent odd crossing number (hence the algebraic and pair crossing numbers) by Schaefer–Štefankovič | Kleitman 1970, Woodall 1993 (via Balogh et al. §1); [arXiv:2611.21516](https://arxiv.org/abs/2611.21516) |
| χ(ℝ²) | 5 ≤ χ ≤ 7 by refereed work ([de Grey 2018](https://arxiv.org/abs/1804.02385), 1581-vertex graph). χ ≥ 6 claimed (AI, unrefereed, Lean-formalized for arbitrary colourings) | [openai/math 158](https://github.com/openai/math/blob/main/lean/docs/158.md) |
| Smallest known 5-chromatic unit-distance graph | 449 vertices (preprint, Nov 2026); previously 509 (Parts 2020) | [arXiv:2611.28518](https://arxiv.org/abs/2611.28518); [arXiv:2010.12665](https://arxiv.org/abs/2010.12665) |
| Measurable χ(ℝ²) | ≥ 5, since a measurable unit-distance-avoiding planar set has density ≤ 0.2470 < 1/4 | [Ambrus et al., arXiv:2207.14179](https://arxiv.org/abs/2207.14179) |
| Hadwiger's conjecture | True for t ≤ 6; O(t log log t) (2021), O(t) (Oct 2026, preprint). Counterexample claimed (AI, unrefereed, Lean-formalized ordinary form) | see `structure-and-minors.md` |
| Snarks | Complete lists: all snarks to 36 vertices; girth ≥ 5 counts to 38 vertices (OEIS A130315); none of girth ≥ 7 up to 42 vertices | [arXiv:1206.6690](https://arxiv.org/abs/1206.6690); [arXiv:1512.05944](https://arxiv.org/abs/1512.05944) |
| Graceful tree conjecture | Verified for all trees with ≤ 35 vertices (largest verified range found) | [Fang, arXiv:1003.3045](https://arxiv.org/abs/1003.3045) |
| Reconstruction conjecture | Verified for ≤ 13 vertices | [McKay, arXiv:2102.01942](https://arxiv.org/abs/2102.01942) |
| Other 2026 AI claims in graph theory | Barnette's conjecture, Seymour's second-neighbourhood conjecture, R(C_m,K_n) = (m−1)(n−1)+1 for m ≥ n ≥ 3 (except R(C3,K3)), non-bipartite Ramanujan graphs | openai/math families 180, 173, 189, 178 (`CONTENTS.md`) |

Asymptotic Ramsey and Turán values belong to `math-extremal-and-probabilistic-combinatorics`.

## Checking a submitted record

1. Compare with the table and search for newer work. Apply the circulant exclusion in note (i) only in its stated range, with its possible exceptions. Check whether the candidate still has that symmetry **after** the edits.
2. **Verify the witness independently**, never with the submitter's code: parse the graph6/adjacency list, recompute the defining property with a second tool (networkx and Sage, or nauty `countg`), check exact arithmetic for geometric or spectral claims.
3. **Upper bounds and non-existence** need the full computational certificate: encoding, symmetry-breaking proof, case split and DRAT/LP certificates (see `generation-and-search.md`); a reported "no graph found" from a heuristic search is not a bound.
4. **Formal claims**: compare the Lean statement with the conjecture (for crossing numbers: drawing model and how repeated crossings are counted; for χ(ℝ²): no measurability assumption).

### Can a record witness grow by one vertex?

[Exoo's colouring, as reconstructed in §1, Definition 1.2](https://arxiv.org/pdf/2212.12630#page=4), starts with cyclic distances **modulo 43**, removes vertex 0 and changes 16 edges. Keeping modulus 43 matters. The unedited restriction still has red K₅s.

Use one Boolean per old vertex i for “new edge to i is red”. Forbid all-red extensions of red K₄s and all-blue extensions of blue K₄s. [NetworkX `find_cliques`](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.clique.find_cliques.html) lists maximal cliques. The size-4 filter is complete here **because** the same pass rejects every larger clique in either colour.

```python
from itertools import combinations
import networkx as nx
from pysat.formula import CNF
from pysat.solvers import Solver

red = {1,2,7,10,12,13,14,16,18,20,21}
G = nx.Graph()
G.add_nodes_from(range(1,43))
G.add_edges_from((i,j) for i,j in combinations(G,2) if min(j-i,43-j+i) in red)
assert sum(len(C) == 5 for C in nx.find_cliques(G)) == 38  # deletion alone fails
flips = [(i,i+1) for i in (4,5,6,7,13,14,15,16,23,24,30,33,39,40,41)] + [(11,32)]
for u,v in flips:
    G.remove_edge(u,v)

def extension(H):
    clauses = []
    for colour,sign in [(H,-1),(nx.complement(H),1)]:
        for C in nx.find_cliques(colour):
            assert len(C) < 5
            if len(C) == 4:
                clauses.append([sign*i for i in C])
    return CNF(from_clauses=clauses)

F = extension(G)
assert F.nv == 42 and len(F.clauses) == 2318
with Solver(bootstrap_with=F.clauses) as s:
    assert not s.solve()
F.to_file("extension.cnf")
# Positive control: put vertex 42 back into the 41-vertex restriction.
original = [i if G.has_edge(i,42) else -i for i in range(1,42)]
with Solver(bootstrap_with=extension(G.subgraph(range(1,42))).clauses) as s:
    assert s.solve(assumptions=original)
```

The two clique checks certify R(5,5) ≥ 43. The UNSAT answer concerns only extensions preserving these 861 old edge colours. For an independently checked exclusion, generate and verify a proof against `extension.cnf` as in [generation and search](generation-and-search.md). To derive a global upper bound this way would require coverage of **all** admissible 42-vertex colourings up to justified symmetries. To keep searching for a larger witness, free some old edges and rebuild the constraints on affected five-sets.

### Other witness checks

For R(4,4) check a Paley graph directly. For a chromatic lower bound check coordinates and colourability separately. Scale the Moser spindle test to larger unit-distance graphs by replacing brute-force colouring with SAT.

```python
import itertools, networkx as nx, sympy as sp
# 1) Ramsey witness: Paley graph P17 has no K4 and no independent 4-set, so R(4,4) >= 18.
n = 17
QR = {x * x % n for x in range(1, n)}
G = nx.Graph((a, b) for a, b in itertools.combinations(range(n), 2) if (a - b) % n in QR)
def has_k4(H):
    return any(all(H.has_edge(u, v) for u, v in itertools.combinations(S, 2))
               for S in itertools.combinations(H, 4))
assert not has_k4(G) and not has_k4(nx.complement(G))
# 2) Unit-distance witness: Moser spindle with exact coordinates is a unit-distance graph with chi = 4.
s3 = sp.sqrt(3)
def rot(p, c, s):                       # rotate a point about the origin by angle with cos c, sin s
    return (sp.simplify(p[0] * c - p[1] * s), sp.simplify(p[0] * s + p[1] * c))
A, B, C = (0, 0), (1, 0), (sp.Rational(1, 2), s3 / 2)
D = (sp.Rational(3, 2), s3 / 2)         # rhombus A-B-D-C with long diagonal |AD| = sqrt(3)
c, s = sp.Rational(5, 6), sp.sqrt(11) / 6   # rotation making the two far tips at distance 1
Bp, Cp, Dp = rot(B, c, s), rot(C, c, s), rot(D, c, s)
P = {"A": A, "B": B, "C": C, "D": D, "B'": Bp, "C'": Cp, "D'": Dp}
d2 = lambda p, q: sp.simplify((p[0] - q[0])**2 + (p[1] - q[1])**2)
E = [(u, v) for u, v in itertools.combinations(P, 2) if d2(P[u], P[v]) == 1]
M = nx.Graph(E)
assert M.number_of_nodes() == 7 and M.number_of_edges() == 11
def colourable(H, k):
    V = list(H)
    return any(all(col[V.index(u)] != col[V.index(v)] for u, v in H.edges())
               for col in itertools.product(range(k), repeat=len(V)))
assert not colourable(M, 3) and colourable(M, 4)
```
