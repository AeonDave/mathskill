# Mechanism design, auctions, social choice, price of anarchy, fair division, matching

## Design triage

| Goal | Machinery | Exact scope | Where it breaks |
|---|---|---|---|
| Reduce to truthful direct mechanisms | Revelation principle | Any mechanism's equilibrium outcome (dominant-strategy or Bayes–Nash) is implemented truthfully by a direct mechanism | Says nothing about other equilibria of the direct mechanism, communication or computation; use it to characterise, not to build |
| Maximise welfare, quasi-linear utilities | VCG (Clarke pivot payments) | Dominant-strategy truthful, efficient, IR with Clarke pivot and nonnegative values | Needs the exact welfare optimum; low or zero revenue; collusion and shill bids; no budget balance |
| Maximise revenue, one item | [Myerson 1981, MOR 6:58–73](https://doi.org/10.1287/moor.6.1.58) | Independent private values, risk neutral, BIC + interim IR | Correlated values, risk aversion, budgets, multi-item |
| Bilateral trade | [Myerson–Satterthwaite 1983, JET 29, Cor. 1 p. 273](https://doi.org/10.1016/0022-0531(83)90048-0) | Independent values, each with positive density on an interval, and the two interval interiors overlap | No mechanism is BIC, interim IR, ex post efficient and budget balanced (no outside subsidy). Atomic types escape: their counterexample puts all mass at the endpoints and "sell at price 2 if both are willing" is IC, IR and ex post efficient |
| Truthful when optimum is NP-hard | Maximal-in-range, monotone allocation rules | [Nisan–Ronen 2001, GEB 35](https://doi.org/10.1006/game.1999.0790) | Plugging an approximation algorithm into VCG payments breaks truthfulness |

VCG revenue witness: items A, B; bidder 1 bids 2 for {A,B} only; bidders 2 and 3 bid 2 for A and for B. VCG gives A to 2 and B to 3 and charges each 2 − 2 = 0: revenue 0 against a standing bid of 2, and revenue is non-monotone in the set of bidders.

## Myerson and approximation

Revenue of any BIC mechanism equals expected virtual surplus, φ(v) = v − (1 − F(v))/f(v). Regular F (φ non-decreasing): give the item to the highest nonnegative φ; i.i.d. regular means second price with reserve φ⁻¹(0). Irregular: iron φ on the revenue curve first. Check before claiming optimality: independence, regularity (or ironing), single parameter.

```python
from sympy import symbols, integrate, Rational, solve, diff
v = symbols("v", nonnegative=True)
F = v; f = diff(F, v)                                   # U[0,1] values, independent private
phi = v - (1 - F) / f                                   # virtual value 2v - 1
reserve = solve(phi, v)[0]
def rev_myerson(n): return n * integrate(phi * F**(n - 1) * f, (v, reserve, 1))
def rev_second_price(n): return integrate(n * (n - 1) * v * F**(n - 2) * (1 - F) * f, (v, 0, 1))
assert reserve == Rational(1, 2)
assert rev_myerson(2) == Rational(5, 12) and rev_second_price(2) == Rational(1, 3)
assert rev_second_price(3) >= rev_myerson(2)            # one extra bidder beats the optimal auction here
```

The last line is one instance of Bulow–Klemperer (i.i.d. regular: second price with n+1 bidders earns at least the optimal auction with n). Approximation results to cite instead of re-deriving:

- VCG with bidder-specific monopoly reserves is a 2-approximation for independent regular values in matroid environments and for MHR values in downward-closed environments; no constant factor holds for regular values in downward-closed environments ([Hartline–Roughgarden, EC 2009](https://www.timroughgarden.org/papers/bk.pdf)).
- Anonymous pricing and anonymous reserves are within e of the optimal auction for independent non-identical regular values; the earlier bound was 4 ([Alaei et al., arXiv 1507.02615](https://arxiv.org/abs/1507.02615)).
- Multi-item revenue optimisation has no Myerson analogue: do not extend virtual values coordinate-wise.

## Social choice impossibilities: check every hypothesis

| Theorem | Hypotheses | Conclusion | Escape routes |
|---|---|---|---|
| [Arrow 1950, JPE 58](https://doi.org/10.1086/256963) | ≥ 3 alternatives, ≥ 2 voters, unrestricted domain of weak orders, weak Pareto, independence of irrelevant alternatives; output a social ordering | dictatorship | restricted domain (single-peaked: majority is transitive), cardinal information, drop IIA (Borda) |
| Gibbard–Satterthwaite ([Gibbard 1973](https://doi.org/10.2307/1914083), [Satterthwaite 1975](https://doi.org/10.1016/0022-0531(75)90050-2)) | deterministic, single-valued rule; every strict-order profile allowed; ≥ 3 outcomes in the range; strategy-proof | dictatorial (Gibbard: "every straightforward game form with at least three possible outcomes is dictatorial") | two outcomes (majority); single-peaked (median rule); quasi-linear domain with money (VCG); randomisation |
| [Gibbard 1977, Econometrica 45](https://doi.org/10.2307/1911681) | randomised rules, strategy-proof in expected utility | probability mixtures of unilateral and duple rules | — |

A range of exactly 2 outcomes (a rule that is not onto, so three alternatives in the domain is not enough), or ties allowed in the output (the rule is not single-valued), are the usual reasons a claimed counterexample to Gibbard–Satterthwaite is not one.

## Price of anarchy

Smoothness ([Roughgarden, JACM 62 (2015)](https://doi.org/10.1145/2806883); [author copy](https://timroughgarden.org/papers/robust.pdf)): a cost game is (λ, μ)-smooth if Σᵢ Cᵢ(s*ᵢ, s₋ᵢ) ≤ λ·C(s*) + μ·C(s) for all outcomes s, s*. With μ < 1 the bound λ/(1 − μ) holds for pure NE, mixed NE, CE, CCE and the time-average of no-regret play; the proof only uses that each player does not gain by deviating to s*ᵢ. Prove smoothness, not a pure-NE argument, whenever the claim must cover learning outcomes.

| Model | Tight PoA | Source |
|---|---|---|
| Nonatomic selfish routing, affine latencies | 4/3, independent of network topology | [Roughgarden–Tardos, JACM 49 (2002)](https://doi.org/10.1145/506147.506153) |
| Atomic (unweighted) congestion games, affine costs, total cost | 5/2; (5/3, 1/3)-smooth | [Christodoulou–Koutsoupias 2005](https://www.cs.ox.ac.uk/people/elias.koutsoupias/Personal/Papers/paper-ck05.pdf), Awerbuch–Azar–Epstein 2005 |
| Same, maximum social cost, asymmetric | Θ(√N) | Christodoulou–Koutsoupias 2005 |

## Fair division (status as of 2026-12; re-check arXiv)

| Problem | Best known | Source |
|---|---|---|
| Proportional cake cutting, Robertson–Webb queries | Θ(n log n) queries: Even–Paz upper, Edmonds–Pruhs (SODA 2006) lower | lower bound counts cut and evaluation queries together |
| Proportional cake cutting, cuts only | deterministic O(n) cuts (2026) | [arXiv 2606.07238](https://arxiv.org/abs/2606.07238): not a contradiction of Edmonds–Pruhs, which counts all queries |
| Envy-free cake cutting | bounded: at most n^{n^{n^{n^{n^n}}}} queries; lower bound Ω(n²) | [Aziz–Mackenzie, arXiv 1604.03655](https://arxiv.org/abs/1604.03655); [Procaccia 2009](https://procaccia.info/wp-content/uploads/2020/03/envy.pdf) |
| EFX, goods, 2 agents (general monotone valuations), 3 agents (additive) | exists | [Plaut–Roughgarden, arXiv 1707.04769](https://arxiv.org/abs/1707.04769); [Chaudhury–Garg–Mehlhorn, arXiv 2002.05119](https://arxiv.org/abs/2002.05119) |
| EFX, goods, 4 additive agents | open in general; exists for m ≤ 9 goods via machine-checked LP certificates (Aug 2026; earlier m ≤ n+3) | [arXiv 2608.08590](https://arxiv.org/abs/2608.08590) |
| EFX, chores | fails: 3 agents, 6 chores, superadditive costs; deciding existence NP-complete (2024); additive tri-valued costs, every n ≥ 4 (2026); binary-marginal XOS/supermodular, Lean-verified (2026) | [arXiv 2406.10752](https://arxiv.org/abs/2406.10752), [2606.08872](https://arxiv.org/abs/2606.08872), [2608.10572](https://arxiv.org/abs/2608.10572) |

Do not transfer a goods result to chores; the 2024–2026 counterexamples separate them.

## Matching

- Gale–Shapley ([AMM 69 (1962)](https://doi.org/10.2307/2312726)) returns the proposer-optimal, receiver-pessimal stable matching; the two runs below give the two extremes of the stable lattice.
- No stable mechanism makes truth-telling dominant for all agents ([Roth 1982, MOR 7, Theorem 3](https://doi.org/10.1287/moor.7.4.617)): a claim of a two-sided strategy-proof stable mechanism is wrong.
- Stable roommates (one-sided) can have no stable matching; [Irving 1985, J. Algorithms 6](https://doi.org/10.1016/0196-6774(85)90033-1) finds one or reports none in O(n²).

```python
from itertools import permutations
def gale_shapley(P, Q):
    """Proposers P[i] (receivers, best first) propose; returns receiver -> proposer."""
    free, nxt, match = list(P), {p: 0 for p in P}, {}
    rank = {w: {m: k for k, m in enumerate(Q[w])} for w in Q}
    while free:
        m = free.pop(); w = P[m][nxt[m]]; nxt[m] += 1
        if w not in match: match[w] = m
        elif rank[w][m] < rank[w][match[w]]: free.append(match[w]); match[w] = m
        else: free.append(m)
    return match
P = {"a": [1, 2, 3], "b": [2, 3, 1], "c": [3, 1, 2]}; Q = {1: ["b", "c", "a"], 2: ["c", "a", "b"], 3: ["a", "b", "c"]}
assert gale_shapley(P, Q) == {1: "a", 2: "b", 3: "c"}        # every proposer gets a first choice
assert gale_shapley(Q, P) == {"a": 3, "b": 1, "c": 2}        # every receiver gets a first choice
# roommates: a, b, c rank each other cyclically and d last -> whoever is paired with d blocks
R = {"a": ["b", "c", "d"], "b": ["c", "a", "d"], "c": ["a", "b", "d"], "d": ["a", "b", "c"]}
def stable(pairs):
    part = {x: y for p in pairs for x, y in (p, p[::-1])}
    return not any(R[x].index(y) < R[x].index(part[x]) and R[y].index(x) < R[y].index(part[y])
                   for x in R for y in R if x != y and part[x] != y)
ms = {frozenset(frozenset(p) for p in [(s[0], s[1]), (s[2], s[3])]) for s in permutations("abcd")}
assert len(ms) == 3 and not any(stable([tuple(p) for p in m]) for m in ms)
```
