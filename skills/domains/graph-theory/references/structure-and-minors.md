# Structure theorems as tools: minors, width, perfection, planarity, flows

## Graph minor theorem and what it does not give

- **Theorem** ([Robertson–Seymour, Graph Minors XX, JCTB 92 (2004)](https://doi.org/10.1016/j.jctb.2004.08.001)): finite graphs are well-quasi-ordered by the minor relation. Hence every minor-closed class is characterised by a **finite** set of excluded minors.
- **Membership.** For fixed H, "H ≤ G?" is decidable in O(n³) ([Graph Minors XIII, JCTB 63 (1995)](https://doi.org/10.1006/jctb.1995.1006)), O(n²) ([Kawarabayashi–Kobayashi–Reed, JCTB 102 (2012)](https://doi.org/10.1016/j.jctb.2011.07.004)) and O_H(n^{1+o(1)}) with computable H-dependent factors ([Korhonen–Pilipczuk–Stamoulis 2024](https://arxiv.org/abs/2404.03958)). So every minor-closed class has an almost-linear membership test.
- **Non-constructive gap.** The test needs the obstruction set. Proving that a class is minor-closed yields existence of a polynomial algorithm, not the algorithm, its constants, or the list of excluded minors; obstruction sets are known for few classes (planar: K5, K3,3). Do not claim "polynomial algorithm for P" from minor-closure without the obstructions, and do not claim practicality: the hidden constants are astronomical.
- Minor-closure does not hold for most natural properties (subgraph-closed is weaker); check closure under edge contraction explicitly before invoking the theorem.
- **Excluded-minor structure.** Graphs with no K_t minor have a tree decomposition into pieces that almost embed in a surface of bounded genus, after removing boundedly many apices and adding bounded-width vortices ([Graph Minors XVI, Robertson–Seymour, JCTB 89 (2003) 43–76](https://doi.org/10.1016/S0095-8956(03)00042-X)). Use it qualitatively; its parameters are not explicit enough for small-case work.

## Grid minors and width parameters

- **Excluded grid theorem.** Let f(g) be the least treewidth forcing a g×g grid minor. f(g) = Ω(g² log g) (Robertson–Seymour) and f(g) = O(g⁹ polylog g) ([Chuzhoy–Tan, arXiv:1901.07944](https://arxiv.org/abs/1901.07944); earlier 98, 36, 19 exponents). A November 2026 preprint claims g⁶·polylog with a randomized polynomial-time construction and a companion Lean development ([Hajiaghayi, arXiv:2611.16755](https://arxiv.org/abs/2611.16755)); treat as unrefereed and re-check.
- **Treewidth algorithms.** For fixed k, linear-time recognition and a decomposition ([Bodlaender, SIAM J. Comput. 25 (1996)](https://doi.org/10.1137/S0097539793251219)); width ≤ 2k+1 or "tw > k" in 2^{O(k)}n ([Korhonen 2021](https://arxiv.org/abs/2104.07463)). Computing treewidth is NP-hard in general.
- **Tools.** Sage `G.treewidth()` is exact (Petersen: 4, lab run) and returns a decomposition with `certificate=True`; it is exponential, fine to a few dozen vertices on sparse inputs. networkx `treewidth_min_degree`/`treewidth_min_fill_in` return (width, decomposition): an upper bound only. For larger inputs use PACE 2016/2017 exact or heuristic treewidth solvers. A lower bound needs its own certificate: a minor of known treewidth (K_{k+1}, a k×k grid), a bramble, or an exhaustive search.
- **Courcelle** ([Inf. Comput. 85 (1990)](https://doi.org/10.1016/0890-5401(90)90043-H)): every MSO₂-definable property is decidable in linear time on graphs of bounded treewidth, given a decomposition. The dependence on formula and width is non-elementary and cannot be made elementary even on trees unless P = NP ([Frick–Grohe, APAL 130 (2004)](https://doi.org/10.1016/j.apal.2004.01.007)). Use Courcelle to prove fixed-parameter tractability, never as an implementation plan; write a direct dynamic program over the decomposition.

## Perfect graphs

- **SPGT** ([Chudnovsky–Robertson–Seymour–Thomas, Annals 164 (2006)](https://doi.org/10.4007/annals.2006.164.51)): G is perfect iff neither G nor its complement contains an induced odd cycle of length ≥ 5. Berge graphs are recognisable in polynomial time ([Chudnovsky–Cornuéjols–Liu–Seymour–Vušković, Combinatorica 25 (2005)](https://doi.org/10.1007/s00493-005-0012-8)).
- On perfect graphs χ = ω = θ(Ḡ) and α = θ(G), so all are polynomial through the Lovász theta function (ellipsoid/SDP). `geng -P` generates perfect graphs directly.
- Certificate of imperfection: an odd hole or odd antihole (check induced, not merely a subgraph).

## Colouring conjectures driven by minors

- **Hadwiger** (K_t-minor-free ⇒ (t−1)-colourable): proved for t ≤ 6, t = 6 by reduction to the four colour theorem ([Robertson–Seymour–Thomas, Combinatorica 13 (1993)](https://doi.org/10.1007/BF01202354)). General bounds: O(t log log t) ([Delcourt–Postle, arXiv:2108.01633](https://arxiv.org/abs/2108.01633)); O(t), i.e. linear Hadwiger ([Norin–Steiner, arXiv:2610.05291](https://arxiv.org/abs/2610.05291), Oct 2026, proof found by GPT-6 Astra; unrefereed).
- **Status warning (2026).** The [openai/math](https://github.com/openai/math) collection (manuscripts dated 23 Sep 2026, family 157) claims a **counterexample to Hadwiger's conjecture**: arbitrarily large graphs with α ≤ 2 and h(G) < 26m/75 + 2/3 < m/2 ≤ χ(G) on m vertices, with a Lean formalization of the ordinary chromatic form (the fractional strengthening is outside the formalized statement), plus χ_list ≤ C·h(G). Unrefereed as of 2026-12-09; check the [Lean scope page](https://github.com/openai/math/blob/main/lean/docs/157.md) and later literature before citing either "open" or "false". Small cases t ≤ 6 are unaffected.
- **Hajós** (no K_t subdivision ⇒ (t−1)-colourable) is false for t ≥ 7 ([Catlin, JCTB 26 (1979)](https://doi.org/10.1016/0095-8956(79)90062-5)); true for t ≤ 4, open for t = 5, 6.
- Four colour theorem: [Robertson–Sanders–Seymour–Thomas, JCTB 70 (1997)](https://doi.org/10.1006/jctb.1997.1750) (computer-assisted; Gonthier's Coq formalization).

## Planarity and embeddings

- Linear-time planarity with certificates in both directions:

```python
import networkx as nx
from networkx.algorithms.approximation import treewidth_min_degree, treewidth_min_fill_in
P = nx.petersen_graph()
planar, K = nx.check_planarity(P, counterexample=True)
assert not planar
# K is a Kuratowski subgraph: suppress degree-2 vertices and compare with K5 / K3,3.
H = nx.Graph(K)
for v in [v for v in H if H.degree(v) == 2]:
    a, b = H.neighbors(v); H.remove_node(v); H.add_edge(a, b)
assert nx.is_isomorphic(H, nx.complete_bipartite_graph(3, 3)) or nx.is_isomorphic(H, nx.complete_graph(5))
ok, emb = nx.check_planarity(nx.icosahedral_graph())
assert ok and emb.check_structure() is None          # the embedding is the planarity certificate
# Heuristic treewidth is an upper bound only; Sage G.treewidth() gives the exact value 4 for Petersen.
w1, dec = treewidth_min_degree(P); w2, _ = treewidth_min_fill_in(P)
assert min(w1, w2) >= 4
```

- For many graphs use `planarg` (`-k` writes an obstruction). Higher genus: Sage `G.genus()` is exact and exponential (Petersen: 1, lab run). Crossing numbers: see the records reference.

## Flows, cycle covers, snarks

| Statement | Status (re-check) | Source |
|---|---|---|
| Every bridgeless graph has a nowhere-zero 6-flow | Theorem | [Seymour, JCTB 30 (1981)](https://doi.org/10.1016/0095-8956(81)90058-7) |
| Tutte 5-flow conjecture | Open | — |
| Tutte 3-flow conjecture (4-edge-connected ⇒ 3-flow) | Open; 6-edge-connected suffices | [Lovász–Thomassen–Wu–Zhang, JCTB 103 (2013)](https://doi.org/10.1016/j.jctb.2013.06.003) |
| Tutte 4-flow conjecture (bridgeless, no Petersen minor) | Open | — |
| Cycle double cover conjecture | Open; strongest versions hold for all snarks up to 36 vertices | [Brinkmann et al., arXiv:1206.6690](https://arxiv.org/abs/1206.6690) |
| Snarks of large girth | Exist for every girth (refuting Jaeger–Swart); none of girth ≥ 7 up to 42 vertices | [Kochol, JCTB 67 (1996)](https://doi.org/10.1006/jctb.1996.0032); [Brinkmann–Goedgebeur, arXiv:1512.05944](https://arxiv.org/abs/1512.05944) |

Reduction lemma used everywhere: a minimal counterexample to 5-flow, CDC, Fulkerson or Petersen colouring is a snark (cubic, cyclically 4-edge-connected, girth ≥ 5, not 3-edge-colourable), so test conjectures on snark lists from House of Graphs first. None of these flow/cover problems appears among the openai/math families checked on 2026-12-09.

## Reconstruction

Ulam–Kelly reconstruction conjecture: verified for all graphs on at most 13 vertices, with set-reconstruction from the isomorph-reduced deck ([McKay, arXiv:2102.01942](https://arxiv.org/abs/2102.01942)); open in general. Digraphs and infinite graphs have non-reconstructible examples, so a proof must use finiteness and undirectedness.
