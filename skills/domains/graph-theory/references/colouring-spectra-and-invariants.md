# Colouring, spectra and invariants: bounds with certificates

## Certified bounds on χ, ω, α

Sandwich: ω(G) ≤ θ(Ḡ) ≤ χ_f(G) ≤ χ(G), and α(G) ≤ θ(G) ≤ χ_f(Ḡ) ([Lovász, IEEE Trans. IT 25 (1979)](https://doi.org/10.1109/TIT.1979.1055985)). Every bound needs its own certificate:

| Bound | Certificate | Checker | Caveat |
|---|---|---|---|
| χ ≤ k | a proper k-colouring | one pass over the edges | — |
| χ ≥ ω | a clique | pairwise adjacency | weak on triangle-free graphs (Mycielski: ω = 2, χ arbitrary) |
| χ ≥ n/α | an α upper bound | needs its own certificate | — |
| χ ≥ 1 − λ_max/λ_min (Hoffman) | exact spectrum or a factored characteristic polynomial | `sympy` `charpoly`, Sage `charpoly()` | floating eigenvalues near an integer threshold prove nothing |
| α ≤ n(−λ_min)/(k − λ_min), k-regular (ratio bound) | same | same | — |
| χ ≥ θ(Ḡ) | feasible point X of the θ(Ḡ) SDP in rational arithmetic (zeros on the non-edges of G) | exact PSD test (`sympy` LDL or Cholesky over Q) | an SCS/Mosek float is not a proof: θ(C5) came back as 2.23606797661 vs √5 = 2.23606797750 (CVXPY+SCS, lab) |
| χ_f, rational | optimal LP primal/dual over independent sets | exact rational LP: Sage `fractional_chromatic_number()` (Petersen 5/2, Clebsch 16/5, lab) | exponentially many columns; use column generation for larger graphs |
| χ ≥ k+1 | UNSAT of the k-colouring CNF + DRAT proof | `drat-trim` | add symmetry breaking (fix a clique's colours) and say so |

- For edge-transitive regular graphs θ(G) = −nλ_min/(λ_max − λ_min) (Lovász 1979), the ratio bound attained: Petersen gives 4 = α, C5 gives √5, so θ(G) needs no SDP there. That is the α-side quantity; the χ lower bound θ(Ḡ) is the other sandwich entry (Petersen: θ(Ḡ) ≤ χ_f = 5/2 ≤ χ = 3), not 4.
- Sage `G.lovasz_theta()` returns θ(G) and needs the optional `csdp` package: absent in the lab build (`FeatureNotPresentError: csdp is not available`). In CVXPY, θ(G) is `cp.Variable((n,n), symmetric=True)`, maximise `sum(X)` subject to `X >> 0`, `trace(X) == 1`, `X[i,j] == 0` on the **edges** of G; for θ(Ḡ) the zeros go on the **non-edges** (or run it on the complement). A feasible X is itself the certificate, so check its PSD status exactly.

## Exact χ, ω, α in practice

- Sage `chromatic_number(algorithm='DLX'|'MILP'|'CP')` and `clique_number()` are exact (Petersen χ = 3 by all three, lab). They do not scale to dense mid-size graphs: on a G(35, 1/2) sample neither DLX (100 s) nor CP (120 s) finished in the lab. Beyond a few dozen dense vertices, encode k-colourability in SAT (CaDiCaL/Kissat with DRAT output) or ILP with clique-based symmetry breaking, and bracket χ between a clique/θ lower bound and a DSATUR/tabu upper bound first.
- `nx.algorithms.clique.max_weight_clique` is exact; `nx.approximation.max_independent_set` and `nx.greedy_color` are heuristics.
- `countg -k#`/`-h#` compute ω and α while filtering geng output; fine up to the orders geng reaches.

## Graph polynomials

- Chromatic and Tutte polynomials: evaluating T(G; x, y) is #P-hard except on the hyperbola (x−1)(y−1) = 1 and a few special points ([Jaeger–Vertigan–Welsh, Math. Proc. Camb. Phil. Soc. 108 (1990)](https://doi.org/10.1017/S0305004100068936)); in particular P(G, k) for fixed k ≥ 3 is #P-hard. Expect deletion–contraction cost growing exponentially in the edge count; bounded treewidth gives polynomial algorithms.
- Sage `tutte_polynomial()` and `chromatic_polynomial()` are exact (Petersen: T(1,1) = 2000 = spanning trees, P(3) = 120, lab). Sanity checks: T(1,1) = number of spanning trees, T(2,2) = 2^{|E|}, P(G, k) = (−1)^{n−c} k^c T(1−k, 0) with c components.

## Spectral methods

- **Interlacing** (Cauchy; Haemers for quotient matrices) bounds any induced subgraph or equitable partition by the spectrum: the standard route to α, χ and diameter bounds.
- **Expander mixing**: for k-regular G with λ = max(|λ₂|, |λ_n|), |e(S,T) − k|S||T|/n| ≤ λ√(|S||T|). **Alon–Boppana**: λ₂ ≥ 2√(k−1) − o(1) as n → ∞ for fixed k ([Nilli, Discrete Math. 91 (1991)](https://doi.org/10.1016/0012-365X(91)90112-F)). Random k-regular graphs reach 2√(k−1) + ε with high probability ([Friedman, STOC 2003](https://doi.org/10.1145/780642.780646)).
- **Ramanujan graphs: constructed vs existence.**

| Result | Degrees, sizes | Kind |
|---|---|---|
| [Lubotzky–Phillips–Sarnak, Combinatorica 8 (1988)](https://doi.org/10.1007/BF02126799) | p+1 for primes p ≡ 1 (mod 4); explicit Cayley graphs of PSL₂/PGL₂(F_q) | explicit |
| [Marcus–Spielman–Srivastava, arXiv:1304.4132](https://arxiv.org/abs/1304.4132) | bipartite, every degree ≥ 3, infinitely many sizes (later all sizes) | existence via interlacing families |
| [Cohen, arXiv:1604.03544](https://arxiv.org/abs/1604.03544) | bipartite (multi)graphs, all degrees and sizes | deterministic polynomial time |
| openai/math family 178 (Sep 2026) | non-bipartite, every d ≥ 3, every large even n | claimed, deterministic poly time, no Lean formalization listed; unrefereed |

Before claiming a "new Ramanujan family", check bipartite vs non-bipartite, simple vs multigraph, and explicit vs polynomial-time vs existence.

## Strongly regular and distance-regular feasibility

- Necessary conditions for srg(v,k,λ,μ): k(k−λ−1) = (v−k−1)μ; integral eigenvalue multiplicities (or the conference case); Krein conditions; absolute bound; plus case-specific non-existence results. They are never sufficient: "feasible" in [Brouwer's table](https://aeb.win.tue.nl/graphs/srg/srgtab.html) means unresolved unless marked `+`/`!`. Sage `is_strongly_regular(parameters=True)` and `is_distance_regular(parameters=True)` check a given graph (Petersen: `(10, 3, 0, 1)`, intersection array `([3, 2, None], [None, 1, 1])`, lab).
- **Moore graphs of diameter 2** exist only for degree 2, 3, 7 and possibly 57 ([Hoffman–Singleton, IBM J. Res. Dev. 4 (1960) 497–504](https://doi.org/10.1147/rd.45.0497)). Degree 57 (srg(3250,57,0,1)) is open: a 2020 non-existence claim was shown flawed ([arXiv:2210.09577](https://arxiv.org/abs/2210.09577)).
- **Conway's 99-graph** srg(99,14,1,2): open, marked `?` in Brouwer's table (fetched 2026-12-09); one of Conway's $1,000 prize problems. Neighbouring entry srg(99,42,21,15) is marked non-existent with the comment "Kovaľ + AI".

## The sensitivity theorem as a method

[Huang 2019](https://arxiv.org/abs/1907.00847): every induced subgraph of Q_n on 2^{n−1}+1 vertices has maximum degree ≥ √n (tight), which proves the sensitivity conjecture. Template: find a signed or weighted adjacency matrix supported on the graph with a known spectrum (here A² = nI), then interlace onto the induced subgraph; the spectral radius of a signed matrix is at most the maximum degree.

```python
import networkx as nx, numpy as np, sympy as sp
# Exact spectral bounds for the Petersen graph from its characteristic polynomial.
A = sp.Matrix(nx.to_numpy_array(nx.petersen_graph(), dtype=int))
lam = sp.Symbol("x")
assert sp.factor(A.charpoly(lam).as_expr()) == (lam - 3) * (lam - 1)**5 * (lam + 2)**4
n, k, lmin = 10, 3, -2
assert 1 - sp.Rational(k, lmin) == sp.Rational(5, 2)          # Hoffman: chi >= 5/2, so chi >= 3
assert sp.Rational(n * -lmin, k - lmin) == 4                   # ratio bound alpha <= 4, attained
# Huang's signed cube: A_n^2 = n I, so the spectrum is +-sqrt(n), each with multiplicity 2^(n-1);
# Cauchy interlacing then forces max degree >= sqrt(n) on any 2^(n-1)+1 induced vertices.
def signed_cube(m):
    S = np.array([[0, 1], [1, 0]])
    for d in range(2, m + 1):
        I = np.eye(S.shape[0], dtype=int)
        S = np.block([[S, I], [I, -S]])
    return S
m = 4
S = signed_cube(m)
assert (S @ S == m * np.eye(2**m)).all()
assert nx.is_isomorphic(nx.from_numpy_array(np.abs(S)), nx.hypercube_graph(m))
ev = np.linalg.eigvalsh(S)
assert np.allclose(sorted(ev), [-2] * 8 + [2] * 8)
```
