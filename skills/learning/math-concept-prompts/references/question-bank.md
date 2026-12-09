# Generating questions: operators, worked instances, and audit patterns

Pólya's heuristics (specialize, generalize, find an auxiliary problem, work backwards, look at the unknown) become operational when each is an operator applied to a written statement with quantifiers. Apply one operator at a time, write the variant in full, then do the four checks in the entry point (decidable form, known boundary instances, cheap kill attempt, novelty search).

## The six research operators

| Operator | Apply it as | Worked instance | What the variant usually yields | Failure mode |
|---|---|---|---|---|
| Change one hypothesis | Drop, weaken, or swap exactly one hypothesis; keep the conclusion fixed and ask for the class where it still holds | Fermat: aⁿ ≡ a (mod n) for primes n. Drop "prime": the composite solutions for all a are the Carmichael numbers, 561 = 3·11·17 the least. "Are there infinitely many?" was open until [Alford–Granville–Pomerance 1994](https://doi.org/10.2307/2118576) | A classification or a counting question about the exceptional class | Dropping a hypothesis that the proof never used yields a known corollary, not a question |
| Dualize | Reverse arrows or inclusions; swap chains/antichains, points/hyperplanes, primal/dual LP, sub/quotient | Dilworth (min chain cover = max antichain) dualizes to Mirsky (min antichain cover = longest chain), which has a one-paragraph proof; the pair plus König's theorem gives a polynomial algorithm for width (check below) | A second theorem, often easier, sometimes an algorithm via min-max | The dual can be false: in a category the dual of a true statement about Set need not hold in Set (products versus coproducts behave differently) |
| Quantify | Replace "exists" or "infinite" by a count, a threshold, a rate or an explicit constant | Schur: every k-colouring of the positive integers has a monochromatic a + b = c. Quantified: the Schur number S(k), the largest n with a good colouring of {1..n}. S(5) = 160, proved by a SAT solver with a 2-petabyte proof ([Heule 2017](https://arxiv.org/abs/1711.08076)) | A function to bound from both sides; small values become computational targets | Exact values are often out of reach after a few terms: ask for the growth rate instead |
| Make effective | Replace a finiteness or existence proof by an explicit bound or algorithm; ask which step was non-constructive (compactness, contradiction with a hypothetical exception, choice) | Thue (1909): F(x, y) = m has finitely many integer solutions for irreducible binary F of degree ≥ 3, by an ineffective argument; Baker's linear forms in logarithms made it effective (route to `math-number-theory` for the method and solvers) | A bound that turns a theorem into a finite search | The ineffectivity may be intrinsic to the method: Siegel-type exceptional zeros block effective constants (see `math-analytic-number-theory`) |
| Go to the extremal case | Ask which objects attain the bound, then ask for the best bound outside that family (stability) | Erdős–Ko–Rado: an intersecting family of k-subsets of [n], n ≥ 2k, has at most C(n−1, k−1) members; for n > 2k only stars attain it. Next question: the maximum among non-star families (Hilton–Milner), then stability: near-extremal families are near-stars | Uniqueness, stability, and second-order terms; equality cases also reveal which inequalities in the proof are tight | When the extremizers form a large unstructured family, stability fails; check uniqueness on small n by computation first |
| Pass to a limit | Replace a sequence of finite objects by a limit object where calculus, measure or compactness is available | Dense graph sequences converge to graphons ([Lovász–Szegedy 2006](https://doi.org/10.1016/j.jctb.2006.05.002)), turning extremal graph questions into variational problems; Furstenberg's correspondence turned Szemerédi's theorem into multiple recurrence ([Furstenberg 1977](https://doi.org/10.1007/BF02813304)) | A soft existence proof and new structure (symmetry, regularity) | Limit arguments are typically ineffective; quantitative bounds need a separate finitary proof |

Two further Pólya moves, made concrete:

- **Specialize to the first nontrivial case.** n = 2 or 3, the cyclic group, the circle, the quadratic field, the rank-one case. If the special case is already hard, the general question is premature; if it is easy, ask which feature made it easy and whether the general case has it.
- **Strengthen to induct.** When induction fails, ask for a stronger statement whose inductive hypothesis carries what the step needs (a uniform constant, an extra boundary condition, a polynomial identity instead of a value). The strengthened statement is itself a research question.

## Questions for audit and teaching, by obstruction

Replace the roles with the actual symbols. Use only a pattern whose answers lead to different conclusions.

| Obstruction | Ask | Inspect in the answer |
|---|---|---|
| A definition has two readings | Which smallest object satisfies one reading but not the other? | Every clause of both definitions on the same object |
| A constant seems arbitrary | At which step could the constant first depend on the input? | Quantifier order and allowed dependencies |
| A change of representation seems to solve the problem | Which operation on the image returns an admissible object? | The return map, including its domain boundary |
| Examples come from one family | What do the rival explanations predict outside it? | That the new input really has the distinguishing feature |
| An upper bound misses every construction | Can the equality cases of the successive inequalities hold together? | A common equality case or incompatible constraints |
| A computation always gives the same verdict | Can a tiny input with an independently known opposite verdict reach the same code path? | Agreement with the original definition |
| A hypothesis feels excessive | Can the step that consumes it run on a weaker local statement? | The repaired step or an instance where it fails |
| A rule is recalled but misapplied | Which of two nearby instances permits the move, and which assumption decides? | The missing condition and an alternative for the other instance |

## Check: the dual pair gives an algorithm

```python
# Divisibility poset on {1..16}: brute-force width equals the min chain cover computed by
# Konig's theorem (Dilworth), and the longest chain equals the number of height levels (Mirsky).
from itertools import combinations
import networkx as nx

P = range(1, 17)
less = lambda a, b: a != b and b % a == 0
def is_antichain(S):
    return all(not less(a, b) and not less(b, a) for a, b in combinations(S, 2))

width = max(r for r in range(1, 17) if any(is_antichain(S) for S in combinations(P, r)))

G = nx.Graph()
G.add_nodes_from([("L", a) for a in P] + [("R", b) for b in P])
G.add_edges_from((("L", a), ("R", b)) for a in P for b in P if less(a, b))
M = nx.bipartite.hopcroft_karp_matching(G, top_nodes=[("L", a) for a in P])
chain_cover = 16 - len(M) // 2
assert width == chain_cover == 8          # e.g. the antichain {9, ..., 16}

height = {}
for b in P:
    height[b] = 1 + max([height[a] for a in P if less(a, b)], default=0)
assert max(height.values()) == 5          # 1 | 2 | 4 | 8 | 16
assert all(is_antichain([x for x in P if height[x] == h]) for h in range(1, 6))
```

The brute force is exponential; the matching computation is polynomial (Hopcroft–Karp, O(E√V)) and scales to posets with thousands of elements.
