# Generation, isomorphism, databases and counterexample search

## Exhaustive generation with nauty

All runs below: nauty 2.9.3 in the verification lab, 2026-12-09; counts agree with the OEIS entry named.

| Call | Output | Check |
|---|---|---|
| `geng -u 9` | `274668 graphs generated in 0.07 sec` | A000088(9) |
| `geng -cu 10` | `11716571 graphs generated in 2.97 sec` | A001349(10) |
| `geng -tu 10` (triangle-free) | `12172` | A006785(10) |
| `geng -cu -d3 -D3 12` (connected cubic) | `85` | A002851, 12 vertices |
| `geng -ctf -d3 -D3 10 \| countg --a` | 1 graph, `groupsize=120` | Petersen, the unique cubic graph of girth ≥ 5 on 10 vertices |
| `geng -c 8 \| planarg -u` | `11117 graphs input / 5974 graphs planar` | A003094(8) |
| `geng 4 \| directg -u` | `218 digraphs` | A000273(4) |
| `geng 5 \| directg -o -u` (oriented) | `582 digraphs` | A001174(5) |
| `geng -u 11 0/16` | `57928165 graphs generated in 13.31 sec` | one part of 16 of A000088(11) = 1018997864 |

- **Flags** (`geng -help`, 2.9.3): `-c` connected, `-C` biconnected, `-t` triangle-free, `-f` C4-free, `-p` C5-free, `-k` K4-free, `-b` bipartite, `-T` chordal, `-S` split, `-P` perfect, `-F` claw-free, `-d#`/`-D#` min/max degree, `n mine:maxe` edge range, `res/mod` splitting (same `-x/-X` values in every part), `-u` count only, `-l` canonical labelling, `-v` counts by edge number. Pruning by these flags happens during generation; a property tested afterwards by `pickg`/`countg` costs the full class.
- `countg`/`pickg` filters: `-g#` girth, `-k#` clique number, `-h#` independence number, `-Z#` diameter, `-c#` connectivity, `-a#` group size, `-t` vertex-transitive, `-r` regular, `-T#` triangles; ranges like `-g5:`. `countg --g` tabulates by girth.
- `genbg n1 n2` generates bicoloured graphs with the two classes **fixed**: isomorphisms must preserve each class, so the count is not the number of bipartite graphs. `-Z#` bounds common neighbours in class 2 (e.g. `-Z1` for C4-free incidence structures), `-d#:#`/`-D#:#` per class.
- `directg` orients each input; it outputs non-isomorphic digraphs only if the inputs are non-isomorphic. `-o` oriented, `-a` acyclic, `-e#:#` arc count.
- `planarg` keeps planar inputs; `-v` keeps non-planar ones and `-k` appends a Kuratowski obstruction in sparse6.
- **Use a specialised generator for sparse classes.** `geng -cu -d3 -D3 16` took 0.9 s, but `n=20` did not finish in 120 s (A002851 gives 510489 graphs). For cubic graphs and snarks use `snarkhunter` ([Brinkmann–Goedgebeur–Hägglund–Markström 2013](https://arxiv.org/abs/1206.6690): all snarks up to 36 vertices; A130315 lists girth ≥ 5 snark counts to 38 vertices). For plane graphs use `plantri` ([guide](https://users.cecs.anu.edu.au/~bdm/plantri/plantri-guide.txt)): the default is 3-connected triangulations (`-c3 -m3`); `-p` general plane graphs, `-b` eulerian triangulations, `-d` duals. plantri isomorphism refers to the sphere embedding, so below 3-connectivity two outputs can be isomorphic as abstract graphs. The plantri and snarkhunter details are doc-verified; neither binary is installed in the lab.
- **Theory.** geng and plantri use canonical construction path ([McKay 1998, J. Algorithms 26](https://doi.org/10.1006/jagm.1997.0898)); output is complete and isomorph-free for the class exactly as the flags define it. Before trusting a filtered result, reproduce the class total from the table above or [McKay's data page](https://users.cecs.anu.edu.au/~bdm/data/graphs.html).

## Feasibility by order

Measured `geng -u` throughput is about 4×10⁶ graphs/s per core for unrestricted graphs. A000088: 1.02×10⁹ graphs on 11 vertices (minutes), 1.65×10¹¹ on 12 (about 10 core-hours to count, more to filter), 5.05×10¹³ on 13 (out of reach without strong pruning). Beyond 10–11 vertices an unrestricted claim "no graph on n vertices has P" requires pruning that is part of the proof: degree bounds, a forbidden subgraph inherited by induced subgraphs (generate vertex by vertex, as geng does for `-t`/`-f`), or a SAT/ILP model. Name the class searched in the claim: "all connected graphs with 12 vertices and minimum degree 3" rather than "all graphs".

## Canonical labelling and isomorphism

- nauty and Traces ([McKay–Piperno 2014, J. Symb. Comput. 60](https://doi.org/10.1016/j.jsc.2013.09.003)) and bliss use individualisation–refinement: exponential worst case on specially built inputs, near-linear on most graphs. Babai's quasipolynomial GI algorithm ([arXiv:1512.03547](https://arxiv.org/abs/1512.03547)) is not what these tools implement; do not cite it for a running-time claim about nauty.
- `labelg` writes canonical graph6, `shortg` removes isomorphs from a file, `dreadnaut` gives automorphism group generators and order, `countg --a` group sizes. pynauty and Sage `canonical_label(algorithm=...)` wrap the same ideas; their strings differ (Petersen: `"sage"` → `I@OZCMgs?`, `"bliss"` → `I[O[Q_c?w`, lab run). Deduplicate with one tool only.
- An invariant is not a certificate of isomorphism; it is a certificate of non-isomorphism when the values differ:

```python
import itertools, warnings, networkx as nx
warnings.filterwarnings("ignore")
# Orbit count of graphs on 5 vertices: bucket by an invariant, then exact isomorphism inside the bucket.
n = 5
pairs = list(itertools.combinations(range(n), 2))
reps = {}
for mask in range(1 << len(pairs)):
    G = nx.Graph(); G.add_nodes_from(range(n))
    G.add_edges_from(p for i, p in enumerate(pairs) if mask >> i & 1)
    bucket = reps.setdefault(nx.weisfeiler_lehman_graph_hash(G), [])
    if not any(nx.is_isomorphic(G, H) for H in bucket):
        bucket.append(G)
assert sum(map(len, reps.values())) == 34           # A000088(5); geng -u 5 agrees
# An invariant is not a canonical form: 1-WL cannot separate C6 from two triangles.
C6, K3K3 = nx.cycle_graph(6), nx.disjoint_union(nx.complete_graph(3), nx.complete_graph(3))
assert nx.weisfeiler_lehman_graph_hash(C6) == nx.weisfeiler_lehman_graph_hash(K3K3)
assert not nx.is_isomorphic(C6, K3K3)
```

## Databases

| Resource | Coverage and query | Pitfall |
|---|---|---|
| [House of Graphs](https://houseofgraphs.org/) ([2.0 paper, DAM 325, 2023](https://doi.org/10.1016/j.dam.2022.10.013)) | "Interesting" graphs with invariants, plus downloadable complete lists (cubic, snarks, fullerenes, ...). Web search by invariant ranges or by drawing/graph6. REST reads observed 2026-12-09: `GET https://houseofgraphs.org/api/graphs/660` returns JSON with `adjacencyList` and `entity.canonicalForm` (`IsP@OkWHG`, Petersen); `/api/graphs/<id>/invariants` returns values keyed by invariant id; `/api/invariants/<id>` names them | Undocumented API; the canonical form is HoG's labelling, so compare by isomorphism test, not string equality |
| [McKay's data](https://users.cecs.anu.edu.au/~bdm/data/graphs.html) | All graphs to 10 vertices (11 in incremental sparse6), by edges, eulerian, planar, regular, Ramsey graphs, SRGs, hypohamiltonian, ... | Some files need `listg`/`copyg` from nauty |
| [Brouwer's SRG table](https://aeb.win.tue.nl/graphs/srg/srgtab.html) | Feasible (v,k,λ,μ) up to 1300 with existence mark: `!` unique, `+` exists, `-` does not exist, `?` open; comments cite constructions or non-existence proofs | Entries change; srg(99,14,1,2) is `?` (fetched 2026-12-09). Check coverage per quadruple. [Spence](https://www.maths.gla.ac.uk/~es/srgraphs.php) classifies (64,18,2,6) with Haemers but warns that the (37,18,8,9) descendants are likely incomplete. [Ihringer, list 3](https://math.ihringer.org/srgs.php) gives switching examples for (64,21,8,6) |
| [Exoo–Jajcay cage survey, EJC DS16](https://doi.org/10.37236/37) | Known cages and record (k,g)-graphs | Last revision 26 July 2013; check newer papers |
| [Degree–diameter tables](http://combinatoricswiki.org/wiki/The_Degree_Diameter_Problem_for_General_Graphs) | Largest known (Δ,D)-graphs, Δ ≤ 20, D ≤ 10 | Page says "as of September 2009", last edited 2022 |
| [Radziszowski, EJC DS1](https://doi.org/10.37236/21), Exoo's [Ramsey graphs](http://cs.indstate.edu/ge/RAMSEY) | Ramsey bounds with references; witness graphs | See the records reference |

## SAT+CAS and SAT modulo symmetries

- SMS ([Kirchweger–Szeider, CP 2021](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.CP.2021.34); [code](https://github.com/markirch/sat-modulo-symmetries)) enumerates one graph per isomorphism class satisfying CNF constraints: a symmetry propagator inside CDCL rejects partial adjacency matrices that are not lexicographically minimal (Simon–Murty diameter-2-critical conjecture confirmed to 18 vertices in that paper). Smoke command in its README: `python -m pysms.graph_builder -v 4 -a --hide-graphs` prints `Number of graphs: 11` (doc-verified; SMS is not in the lab). Co-certificate learning extends it to co-NP properties ([arXiv:2306.10427](https://arxiv.org/abs/2306.10427), Kochen–Specker lower bound).
- [`drat-trim F.cnf P.drat -L P.lrat`](https://github.com/marijnheule/drat-trim) verifies DRAT and writes LRAT. Check the latter against the same input with [`lrat-check F.cnf P.lrat`](https://github.com/marijnheule/drat-trim/blob/master/lrat-check.c#L34-L41). A proof starting from F ∧ SB only covers that strengthened input. Justify the symmetry constraints SB by an orbit argument or a verified satisfiability-preserving prefix starting from F ([Heule, Re-encoding Proof, pp. 7–8](https://arxiv.org/pdf/1711.08076#page=7)). Logical implication of SB is unnecessary. The graph-to-CNF reduction and coverage of all verified cubes still need checking (`math-research`, finite search).

## Searching for counterexamples

Route the investigation workflow to `math-research`. Graph-specific points:

- Baseline first: exhaustive `geng` up to the feasible order with the conjecture as a `pickg`/Python filter, then House of Graphs (many conjectures already have recorded counterexamples there), then local search (simulated annealing, tabu) over graphs of a fixed order.
- [Wagner 2021](https://arxiv.org/abs/2104.14516) used the deep cross-entropy method, rewarding a graph score, to refute conjectures on adjacency and distance eigenvalues among others. Use it when the score is cheap and continuous near the conjectured bound; check a found graph exactly (rational or integer arithmetic for spectral quantities), and expect no information from failure.
