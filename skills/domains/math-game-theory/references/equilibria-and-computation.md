# Equilibria: existence, computation, certification

## Existence: pick the theorem whose hypotheses you can check

| Setting | Theorem | Exact hypotheses | Yields | Fails without |
|---|---|---|---|---|
| Finite n-player | [Nash 1950, PNAS 36](https://doi.org/10.1073/pnas.36.1.48) | finitely many players and pure strategies | mixed NE | — (but n ≥ 3 equilibria can be irrational, so exact output is a FIXP problem, [Etessami–Yannakakis 2007](https://www.pure.ed.ac.uk/ws/files/17540438/Etessami_Yannakakis_2007_One_the_Complexity_of_Nash_Equilibria_and_Other_Fixed_Points_Extended_Abstract_.pdf)) |
| Infinite pure strategy sets | Glicksberg 1952, Proc. AMS 3, §2 | each pure strategy space compact Hausdorff, every payoff continuous on the product | mixed NE (regular Borel measures, weak* topology); also minimax for continuous zero-sum | continuity: a discontinuous payoff on a compact set can have no NE |
| Pure equilibria, continuum | Debreu 1952 (PNAS 38) / Fan / Glicksberg | strategy sets nonempty compact convex in ℝ^k; payoff continuous in the profile and quasi-concave in own strategy | pure NE | quasi-concavity (else only mixed via Glicksberg) |
| Discontinuous payoffs (auctions, Bertrand, location) | [Reny 1999, Econometrica 67](https://doi.org/10.1111/1468-0262.00069) | compact convex sets, own-quasi-concave, **better-reply secure** | pure NE; applied to the mixed extension, mixed NE | better-reply security must be checked on the closure of the payoff graph |

Witness for compactness: one player choosing x ∈ [0,1) with payoff x has no best reply, hence no NE. Witness for continuity: payoff x on [0,1) and 0 at x = 1, same failure on a compact set.

Existence by potential: a finite exact or ordinal potential game has a pure NE and best-response paths terminate; finding one is PLS-complete for congestion games (definitions in `math-computational-complexity`).

## Complexity of computing: what to expect before choosing an algorithm

| Problem | Status | Source |
|---|---|---|
| Two-player zero-sum value and optimal strategies | LP, polynomial; exact rational vertex | von Neumann minimax; any LP solver (`math-optimization`) |
| Bimatrix: one NE | PPAD-complete; no FPTAS unless PPAD ⊆ P; smoothed complexity of any algorithm not polynomial unless PPAD ⊆ RP | [Chen–Deng–Teng, arXiv 0704.1678](https://arxiv.org/abs/0704.1678) (JACM 2009) |
| 3 players: one NE | PPAD-complete | Daskalakis–Goldberg–Papadimitriou, [SICOMP 39 (2009)](https://doi.org/10.1137/070699652) (journal version proves it for three players) |
| ≥ 3 players, exact or approximate to given precision | FIXP-complete | Etessami–Yannakakis 2007 (above) |
| ε-NE, constant ε, n players (polymatrix, degree 3, two actions) | PPAD-complete | [Rubinstein, arXiv 1405.3322](https://arxiv.org/abs/1405.3322) |
| ε-NE in n×n bimatrix, constant ε | quasi-polynomial n^{O(log n/ε²)} by sampling small supports (Lipton–Markakis–Mehta 2003); n^{log^{1−o(1)} n} needed under ETH for PPAD | [Rubinstein, arXiv 1606.04550](https://arxiv.org/abs/1606.04550) |
| Lemke–Howson | exponentially many pivots for every dropped label on a square family; computing any LH-reachable NE is PSPACE-complete | [Savani–von Stengel, Econometrica 74 (2006) 397–429](http://www.maths.lse.ac.uk/personal/stengel/TEXTE/ecta2006.pdf); [Goldberg–Papadimitriou–Savani, arXiv 1006.5352](https://arxiv.org/abs/1006.5352) |
| NE with a property (unique, welfare ≥ k, strategy in support); counting NE | NP-hard; #P-hard, even 2 players, symmetric | [Conitzer–Sandholm, arXiv cs/0205074](https://arxiv.org/abs/cs/0205074) (GEB 2008) |
| CE / CCE of an explicit normal-form game | LP with Σ_i k_i(k_i−1) incentive rows; polynomial in the table size | linear feasibility |
| CE in succinct games (graphical, polymatrix, congestion, anonymous) | exact CE in polynomial time if expected utility under product distributions is computable | [Papadimitriou–Roughgarden JACM 2008](https://www.timroughgarden.org/papers/cor.pdf); exactness repaired by [Jiang–Leyton-Brown, arXiv 1011.0253](https://arxiv.org/abs/1011.0253) |
| Optimal CE; any CCE better than worst welfare, succinct | NP-hard | Papadimitriou–Roughgarden; [Barman–Ligett, arXiv 1504.06314](https://arxiv.org/abs/1504.06314) |

Do not promise a polynomial algorithm or an FPTAS for a bimatrix NE; "does a NE with property P exist" is NP-hard even where one NE is cheap.

## Certify an equilibrium exactly

A two-player NE has rational coordinates whenever the payoffs are rational: it solves the linear indifference system on its support. Certificate = the profile in rationals; checker = for every pure strategy of every player, deviation payoff ≤ equilibrium payoff. Report ε = max gain from a pure deviation for any floating output. Support enumeration over equal-size supports is exhaustive only for non-degenerate games (no mixed strategy with support size k has more than k pure best replies); then the number of equilibria is odd.

```python
from fractions import Fraction as F
from itertools import combinations
from sympy import Matrix

def indiff(M, I, J):
    """Mix q on J making every row of I indifferent under M: solve M[I,J] q = u 1, sum q = 1."""
    k = len(I)
    S = Matrix([[M[i][j] for j in J] + [-1] for i in I] + [[1] * k + [0]])
    if S.det() == 0: return None
    return [F(int(r.p), int(r.q)) for r in S.solve(Matrix([0] * k + [1]))[:k]]

def eps(A, B, X, Y):
    """Exact largest gain from a pure deviation; 0 iff (X, Y) is a Nash equilibrium."""
    row = [sum(a * y for a, y in zip(r, Y)) for r in A]
    col = [sum(B[i][j] * X[i] for i in range(len(X))) for j in range(len(Y))]
    return max(max(row) - sum(p * q for p, q in zip(X, row)),
               max(col) - sum(p * q for p, q in zip(Y, col)))

def support_enum(A, B):
    """Exhaustive ONLY for non-degenerate games (equal support sizes, unique solution per pair)."""
    m, n = len(A), len(A[0]); Bt = [list(c) for c in zip(*B)]; out = []
    for k in range(1, min(m, n) + 1):
        for I in combinations(range(m), k):
            for J in combinations(range(n), k):
                y, x = indiff(A, I, J), indiff(Bt, J, I)
                if y is None or x is None or min(x + y) < 0: continue
                X = [F(0)] * m; Y = [F(0)] * n
                for t in range(k): X[I[t]], Y[J[t]] = x[t], y[t]
                if eps(A, B, X, Y) == 0: out.append((X, Y))
    return out

A = [[3, 3], [2, 5], [0, 6]]; B = [[3, 2], [2, 6], [3, 1]]   # von Stengel's 3x2 example
eqs = support_enum(A, B)
assert len(eqs) == 3                                          # odd: the game is non-degenerate
assert ([F(0), F(1, 3), F(2, 3)], [F(1, 3), F(2, 3)]) in eqs
X, Y = [0, 0.333, 0.667], [0.333, 0.667]                      # what a float solver prints
e = eps(A, B, [F(str(p)) for p in X], [F(str(q)) for q in Y])
assert e == F(667, 500000)                                    # rounded output is only an eps-NE
```

Scaling: support enumeration costs up to C(m+n, m)-ish linear solves; use it for m, n ≲ 15. Beyond that, find one NE with LCP (`lcp_solve`, rational) and certify it with `eps`; enumerate all extreme NE with lrsnash (`enummixed_solve(..., lrsnash_path=...)`). A degenerate game needs vertex enumeration of the best-response polytopes plus the connected components (Gambit `components=True`).

A correlated equilibrium is an LP; solve in floats, rationalise, and re-check every incentive row exactly. In Chicken the welfare-optimal CE beats every NE:

```python
from fractions import Fraction as F
from itertools import product
import numpy as np
from scipy.optimize import linprog

A = [[6, 2], [7, 0]]; B = [[6, 7], [2, 0]]        # Chicken: strategies (Chicken, Dare)
cells = list(product(range(2), range(2)))
rows = []                                          # CE: no gain from switching s -> t, for each player
for s, t in product(range(2), repeat=2):
    if s != t:
        rows.append([(A[t][j] - A[i][j]) if i == s else 0 for i, j in cells])
        rows.append([(B[i][t] - B[i][j]) if j == s else 0 for i, j in cells])
welfare = [A[i][j] + B[i][j] for i, j in cells]
res = linprog(-np.array(welfare), A_ub=rows, b_ub=[0] * len(rows),
              A_eq=[[1] * 4], b_eq=[1], bounds=[(0, 1)] * 4, method="highs")
p = [F(v).limit_denominator(100) for v in res.x]   # rationalise, then re-check exactly
assert sum(p) == 1 and min(p) >= 0
assert all(sum(F(c) * q for c, q in zip(r, p)) <= 0 for r in rows)   # exact CE certificate
W = sum(w * q for w, q in zip(welfare, p))
assert W == F(21, 2) and W > F(28, 3)              # Nash welfares are 9, 9 and 28/3
```

## No-regret dynamics: what converges to what

| Dynamics | Guarantee | Converges to |
|---|---|---|
| Hedge / multiplicative weights, external regret | O(√(T log k)) regret per player | time-average joint play is an ε-CCE, ε = regret/T; in two-player zero-sum, average strategies → minimax |
| Regret matching / internal (swap) regret | [Hart–Mas-Colell, Econometrica 68 (2000)](https://doi.org/10.1111/1468-0262.00153): empirical distribution → CE set a.s. | the CE set, not a point, not Nash |
| Optimistic Hedge, all players | poly(log T) regret in general-sum games | CCE at rate Õ(1/T) ([Daskalakis–Fishelson–Golowich, arXiv 2108.06924](https://arxiv.org/abs/2108.06924)) |
| Fictitious play | converges in zero-sum and some classes; cycles in Shapley's game from his pure first round (random mixed starts converge in about 1/3 of runs, [Ganzfried, arXiv 2209.02154](https://arxiv.org/abs/2209.02154)) | do not use as a Nash solver for general games |

Last iterates need not converge: simultaneous Hedge in matching pennies (η = 0.1, start (0.6, 0.4)) drifts to the boundary; a local run had x = (0.0002, 0.9998) after 2000 steps. Report averages, and state which equilibrium concept the average approximates.

## Tools and their real behaviour

| Tool | Call | Verified | Trust |
|---|---|---|---|
| Gambit 17 (`pygambit`) | `pygambit.nash.lcp_solve(game, rational=True, stop_after=None, max_depth=None)`; `enummixed_solve(game, rational=True, lrsnash_path=None, components=False)`; also `lp_solve` (two-player constant-sum), `enumpoly_solve`, `simpdiv_solve`, `logit_solve`, `gnm_solve`, `ipa_solve`, `liap_solve` | doc-verified ([API, 17.0.0-beta.5](https://gambitproject.readthedocs.io/en/latest/pygambit.api.html)); not installed in the lab | rational modes exact (`rational` defaults to `True` in 17.0.0-beta.5; pass it explicitly); `max_depth`/`stop_after` truncate; since 17.0.0 the `gambit-*` CLIs are Python, installed by `pip install pygambit` |
| nashpy 0.0.43 | `nash.Game(A, B).support_enumeration()`, `.vertex_enumeration()`, `.lemke_howson(initial_dropped_label=0)`, `.regret_minimization`, `.replicator_dynamics`, `.fictitious_play` | run (wheel on `sys.path`, Python 3.14) | floats; `tol=10**-16`; degenerate game: warning only |
| Sage 10.10 `NormalFormGame` | `g.obtain_nash(algorithm='enumeration')`, `g.obtain_nash(algorithm='lp', solver='PPL')`, `g.is_degenerate()` | run in the lab | `enumeration`, `lp`+PPL exact rationals; default on zero-sum printed floats; `'lrs'`, `'LCP'` raise without lrsnash/Gambit |

nashpy on Prisoner's Dilemma `A=[[3,0],[5,1]]`, `B=A.T` printed `[(array([0., 1.]), array([0., 1.]))]` for support, vertex and Lemke–Howson. On the degenerate `A=[[1,1],[0,0]]`, `B=[[1,1],[1,1]]` it returned `[(array([1., 0.]), array([1., 0.])), (array([1., 0.]), array([0., 1.]))]` and warned "An even number of (2) equilibria was returned. This indicates that the game is degenerate"; the true set is row 1 against every column mix. Sage on the same game: `is_degenerate()` → `True`, `enumeration` → `[[(1, 0), (0, 1)], [(1, 0), (1, 0)]]`; on rock–paper–scissors both exact algorithms gave `[[(1/3, 1/3, 1/3), (1/3, 1/3, 1/3)]]`.
