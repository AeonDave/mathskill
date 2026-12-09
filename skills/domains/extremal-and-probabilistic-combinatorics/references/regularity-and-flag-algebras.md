# Regularity, removal, graph limits and flag-algebra proofs

## Regularity and removal: pick the weakest version that works

Bounds below are from the [Conlon–Fox survey *Graph removal lemmas* (2012)](https://arxiv.org/abs/1211.3487); re-check for later improvements.

| Need | Version | Bound on parts / dependence | Locator |
|---|---|---|---|
| Count copies of H between pairs of parts | Szemerédi regularity | upper: tower of height O(ε^{−5}); lower: tower of height Ω(ε^{−1}) (Gowers 1997; Conlon–Fox), so tower type is forced | survey Lemma 2.1 and §2.1 |
| Global counts, cut-norm approximation, dense MAX-CUT-type algorithms | Frieze–Kannan weak regularity | 2^{O(ε^{−2})} parts | survey §2.2 |
| Removal lemma for fixed H | Fox's proof via iterated weak regularity | δ^{−1} = tower of height 8h⁴ log ε^{−1}, versus height poly(ε^{−1}) from regularity | survey Thm 2.1; [Fox 2011](https://arxiv.org/abs/1006.1300) |
| Lower bound for triangle removal | Ruzsa–Szemerédi + Behrend | δ^{−1} ≥ ε^{−c log(1/ε)}: no polynomial bound | survey §1 |
| Induced removal | strong regularity (Alon–Fischer–Krivelevich–Szegedy) gives wowzer-type δ (and strong regularity itself needs wowzer: Conlon–Fox, Kalyanasundaram–Shapira); Conlon–Fox avoid it and get tower type, t_j(h) with j = cε^{−4} | survey §3.1, Thm 3.1 |
| Hereditary property testing | infinite removal (Alon–Shapira) | testable with query count depending on ε only | survey Thm 3.2 |
| 3-APs, corners, Szemerédi via hypergraphs | hypergraph regularity/removal (Gowers; Nagle–Rödl–Schacht–Skokan) | Ackermann-type | survey §1 |

- "Easily testable" (poly(1/ε) queries) for H-freeness holds iff H is bipartite (Alon); for induced H-freeness it fails for every H except paths on at most 4 vertices, C_4 and their complements, with P_4 easy (Alon–Fox) and C_4 open as of the survey. Do not promise polynomial removal bounds outside these cases.
- If a regularity proof is used only to count H globally, switch to weak regularity or Fox's argument: you lose nothing and drop a tower.
- **Graph limits** (Lovász–Szegedy graphons): compactness turns "for all large n, density ≥ c − o(1)" into an extremal problem over graphons, the limit object for flag algebras and Sidorenko-type questions. Existence of an optimum graphon gives no finite-n statement and no stability by itself.
- Sparse analogues (Conlon–Gowers; Schacht): sparse random Erdős–Stone and Szemerédi via transference or containers (`probabilistic-method.md`).

## Flag algebras: producing and certifying a proof

**What the SDP proves.** Choose a type σ and flags F_1..F_m on N vertices. For every PSD matrix Q, the averaged square [[F^T Q F]]_σ expands, over all N-vertex graphs H, into Σ_H c_H(Q)·p(H) ≥ 0 in the limit. A bound "density of G ≤ λ" follows if λ − p(G; H) − Σ_σ c_H(Q_σ) ≥ 0 for every H, up to o(1). The SDP searches for Q_σ.

**Certification workflow.**
1. Solve the SDP numerically (CSDP/SDPA/MOSEK through the tool). The float optimum λ* is evidence only: SDP solvers stop at a duality gap around 10^{−7}–10^{−9} and can sit on either side.
2. Guess the exact value (rational, or algebraic from a conjectured extremal construction), set the slack of tight H to zero, and identify the zero eigenvectors of each Q_σ that the extremal construction forces.
3. Round Q_σ to rational (or algebraic) matrices in that restricted space, re-solve the linear equations exactly, and verify **exactly**: every Q_σ PSD (exact LDLᵀ or Cholesky over Q), and every slack ≥ 0. A positive-definite numerical Q tolerates naive rounding; a singular one forced by the construction does not, which is why step 2 is needed.
4. For an exact (finite n) or stability result, extract from the tight H and the zero slacks the structure of near-extremal graphs, then prove stability and the exact statement by hand or with a cleaning argument.

The Goodman bound below is the smallest complete certificate: one type, two flags, a 2×2 rational PSD matrix.

```python
from fractions import Fraction as F
from itertools import combinations
import sympy as sp
# 3-vertex graphs by edge count: 0 empty, 1 one edge, 2 cherry, 3 triangle
def graph(m): return set(list(combinations(range(3), 2))[:m])
# Flags of type 1 (one root): a = root-adjacent vertex, b = root-nonadjacent vertex.
# Coefficient of H in [[ x^T Q x ]] for x = (F_a, F_b): average over roots and
# ordered pairs (v, w) of the remaining vertices of Q[type(v)][type(w)].
def coeff(m, Q):
    E, tot = graph(m), F(0)
    for r in range(3):
        v, w = [u for u in range(3) if u != r]
        for (s, t) in [(v, w), (w, v)]:
            ts = [0 if tuple(sorted((r, u))) in E else 1 for u in (s, t)]
            tot += Q[ts[0]][ts[1]]
    return tot / 6
Q = [[1, -1], [-1, 1]]                      # Gram matrix of (F_a - F_b)^2
assert sp.Matrix(Q).is_positive_semidefinite
c = [coeff(m, Q) for m in range(4)]
assert c == [1, F(-1, 3), F(-1, 3), 1]
# 0 <= p0 - (p1+p2)/3 + p3 and p0+p1+p2+p3 = 1  =>  p0 + p3 >= 1/4 (Goodman), in the limit only.
# The inequality has an O(1/n) error for finite graphs: C5 has no triangle and no independent triple.
C5 = {(i, (i + 1) % 5) for i in range(5)} | {((i + 1) % 5, i) for i in range(5)}
mono = sum(1 for t in combinations(range(5), 3)
           if len({(a, b) in C5 for a, b in combinations(t, 2)}) == 1)
assert mono == 0
print(c, "C5 monochromatic triples:", mono)
```

## Tools (status checked 2026-12-09)

| Tool | State | Trust |
|---|---|---|
| FlagAlgebraToolbox (L. Bodnár), a SageMath extension; code in the `bodnalev/sage` fork, last push 2026-08-27 | numerically optimises and rounds to exact proofs for many combinatorial theories ([arXiv:2601.06590](https://arxiv.org/abs/2601.06590)) | doc-verified; not in the lab |
| Flagmatic (E. Vaughan), Sage package | `emil79/flagmatic` last push 2020-03; fork `jsliacan/flagmatic` last push 2022-09; produces certificates with exact rounding for 3-graphs and graphs | doc-verified; expect breakage on current Sage |
| Lidický–Pfender flag-algebra code for small Ramsey numbers | used for exact values such as R(K_4^−,K_4^−,K_4^−) = 28 and R(Q_3,Q_3) = 13 ([arXiv:1704.03592](https://arxiv.org/abs/1704.03592)) | code location not checked here |
| Sage 10.10 core | no flag-algebra module: `import sage.algebras.flag_algebras` raises `ModuleNotFoundError` (lab run) | — |
| CVXPY 1.9.4 (lab; CLARABEL, SCS, CVXOPT) | general SDP; Lovász theta of C_5 returned `2.236067979341983` vs √5 = `2.23606797749979` | heuristic until rounded and verified |

- A published flag-algebra bound with a downloadable certificate is checkable: re-verify the exact PSD matrices and slacks yourself rather than re-running the float SDP. Razborov's tetrahedron bound 0.561666 was independently re-verified ([Keevash survey](https://people.maths.ox.ac.uk/keevash/papers/turan-survey.pdf)); its 2026 successor (< 0.557789) ships an exact seven-vertex certificate and a Lean 4 proof ([arXiv:2609.27495](https://arxiv.org/abs/2609.27495), *preprint*), the format to imitate.
- The method is local: flags on N vertices cannot see constructions whose extremality depends on structure at scale > N, and an iterated (fractal) extremal construction often leaves a gap at every N. When the numbers plateau above the conjectured value as N grows, suspect this rather than solver tolerance.
- SDP size grows quickly with N (graphs on 8 vertices: 12346 types of H); 3-graphs beyond 7 vertices are near the practical limit of public tools.
