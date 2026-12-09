# Research questions that change a decision

A question earns its place when its possible answers lead to different actions: a new lemma, a dropped line, a computation, a paper to read. Write, next to each question, what each answer would change. Drop questions whose every answer leaves the plan unchanged.

## Choose the kind of question

| Goal | Move | Watch for |
|---|---|---|
| New research question from a theorem | Apply one operator from the [move table](#six-operators): change one hypothesis, dualize, quantify, make effective, go to the extremal case, pass to a limit | The variant is often a known theorem or known-false: run the novelty check below before investing |
| Two explanations fit the data | Ask for an object where the explanations predict different outcomes; compute it | Check that the test object really has the distinguishing feature before scoring |
| A pattern holds on every computed case | Ask where the cases are biased (small, smooth, abelian, low-dimensional) and test outside that family | Late failures are common: `math-research` (discovery-from-data reference) lists patterns that first failed at 2.7·10⁴, at 9·10⁸, and only past 10¹⁶ |
| Choose the next experiment | Multiply, for each candidate, the payoff gap between the actions its outcomes would trigger by the probability of the outcome that would overturn the current plan; run the largest first | A computation whose outcome you can already predict confidently is not an experiment |

## Make a generated question worth asking

1. **State it as a decidable claim with quantifiers**: object class, parameter regime, the conclusion and its strength (exists / for all sufficiently large / with explicit constant). "Does X generalize?" is not a question until X's variant is written.
2. **Locate the boundary**: find one instance where the answer is known yes and one where it is known no or open. A question with no known instances on either side is usually mis-posed.
3. **Kill it cheaply first**: try the smallest case by computation (`math-experimental`, `math-research` finite-search reference). A counterexample at n = 5 is a result too, but a short one.
4. **Check it is not already answered** before claiming it is open or new: follow `math-research-conduct` (source-check reference) for the arXiv/zbMATH/OEIS/LMFDB protocol. Question-specific extras:
   - MathOverflow through the Stack Exchange API (no key needed; the response reported a daily `quota_max: 300` on 2026-12-09): `https://api.stackexchange.com/2.3/search/advanced?site=mathoverflow&q=TERMS&sort=votes&order=desc&pagesize=20` (send `--compressed`; titles come HTML-escaped). Search by the *object* and by the *conclusion*, in both the original and dualized vocabulary.
   - Problem lists: [erdosproblems.com](https://www.erdosproblems.com) (status per problem; the page is client-rendered, so read `status.state`/`status.last_update` from `data/problems.yaml` in GitHub `teorth/erdosproblems`), [Open Problem Garden](http://www.openproblemgarden.org), and the open-problem references only some domain skills carry (`math-graph-theory`, `math-additive-combinatorics`, `math-extremal-and-probabilistic-combinatorics`, `math-group-theory`).
   - Search for the *strengthening* you would prove next: a paper answering a stronger question answers yours without mentioning it.
   - "No hit" is evidence about the searched corpus and terms only; record both.
5. **Price it**: name the barrier the obvious approach meets (`math-research`, barriers-and-triage reference). A question whose natural attack is a known barrier needs a reason to expect a new idea.

## Questions that separate explanations

Design the question so the rival explanations disagree on it. Templates, each with a known instance:

- **Isolate the feature**: is the behaviour due to property A or to property B that co-occurs with it in your examples? Find an object with B but not A. Example: "primes behave randomly" (Cramér model) versus "primes are equidistributed in residue classes"; the Cramér model's prediction for primes in intervals (x, x + (log x)^λ] fails for every fixed λ > 1: (π(x + (log x)^λ) − π(x))/(log x)^λ⁻¹ has limsup > 1 and liminf < 1 ([Maier 1985](https://doi.org/10.1307/mmj/1029003189); exposition: [Soundararajan, Lect. 3](https://arxiv.org/abs/math/0606408)), because the model ignores divisibility by small primes. A model that sieves out small primes first is the one to test against.
- **Change the scale**: an explanation that predicts the right order of magnitude can predict the wrong constant or the wrong second term; ask for the constant.
- **Perturb the hypothesis minimally**: if the proof "uses only" property P, find an impostor object with P where the conclusion is false (barrier test; see `math-research`).
- **Count obligations**: ask which earlier fact each step consumes; an unused hypothesis signals either a misread statement or a stronger theorem. Map it with `math-dependency-map`.

## Six operators

| Operator | Apply it as | Worked instance | What the variant usually yields | Failure mode |
|---|---|---|---|---|
| Change one hypothesis | Drop, weaken, or swap exactly one hypothesis; keep the conclusion fixed and ask for the class where it still holds. First check that the variant is not empty or fixed by its own constraints (counting triangles in a bipartite host is always 0; fixing the edge count while maximizing edges) | Fermat: aⁿ ≡ a (mod n) for primes n. Drop "prime": the composite solutions for all a are the Carmichael numbers, 561 = 3·11·17 the least. "Are there infinitely many?" was open until [Alford–Granville–Pomerance 1994](https://doi.org/10.2307/2118576) | A classification or a counting question about the exceptional class | Dropping a hypothesis that the proof never used yields a known corollary, not a question |
| Dualize | Reverse arrows or inclusions; swap chains/antichains, points/hyperplanes, primal/dual LP, sub/quotient | Dilworth (min chain cover = max antichain) dualizes to Mirsky (min antichain cover = longest chain), which has a one-paragraph proof; the pair plus König's theorem gives a polynomial algorithm for width (check below) | A second theorem, often easier, sometimes an algorithm via min-max | The dual can be false: in a category the dual of a true statement about Set need not hold in Set (products versus coproducts behave differently) |
| Quantify | Replace "exists" or "infinite" by a count, a threshold, a rate or an explicit constant | Schur: every k-colouring of the positive integers has a monochromatic a + b = c. Quantified: the Schur number S(k), the largest n with a good colouring of {1..n}. S(5) = 160, proved by a SAT solver with a 2-petabyte proof ([Heule 2017](https://arxiv.org/abs/1711.08076)) | A function to bound from both sides; small values become computational targets | Exact values are often out of reach after a few terms: ask for the growth rate instead |
| Make effective | Replace a finiteness or existence proof by an explicit bound or algorithm; ask which step was non-constructive (compactness, contradiction with a hypothetical exception, choice) | Thue (1909): F(x, y) = m has finitely many integer solutions for irreducible binary F of degree ≥ 3, by an ineffective argument; Baker's linear forms in logarithms made it effective (route to `math-number-theory` for the method and solvers) | A bound that turns a theorem into a finite search | The ineffectivity may be intrinsic to the method: Siegel-type exceptional zeros block effective constants (see `math-analytic-number-theory`) |
| Go to the extremal case | Ask which objects attain the bound, then ask for the best bound outside that family (stability) | Erdős–Ko–Rado: an intersecting family of k-subsets of [n], n ≥ 2k, has at most C(n−1, k−1) members; for n > 2k only stars attain it. Next question: the maximum among non-star families (Hilton–Milner), then stability: near-extremal families are near-stars | Uniqueness, stability, and second-order terms; equality cases also reveal which inequalities in the proof are tight | When the extremizers form a large unstructured family, stability fails; check uniqueness on small n by computation first |
| Pass to a limit | Replace a sequence of finite objects by a limit object where calculus, measure or compactness is available | Dense graph sequences converge to graphons ([Lovász–Szegedy 2006](https://doi.org/10.1016/j.jctb.2006.05.002)), turning extremal graph questions into variational problems; Furstenberg's correspondence turned Szemerédi's theorem into multiple recurrence ([Furstenberg 1977](https://doi.org/10.1007/BF02813304)) | A soft existence proof and new structure (symmetry, regularity) | Limit arguments are typically ineffective; quantitative bounds need a separate finitary proof |

Two further Pólya moves, made concrete:

- **Specialize to the first nontrivial case.** n = 2 or 3, the cyclic group, the circle, the quadratic field, the rank-one case. If the special case is already hard, the general question is premature; if it is easy, ask which feature made it easy and whether the general case has it.
- **Strengthen to induct.** When induction fails, ask for a stronger statement whose inductive hypothesis carries what the step needs (a uniform constant, an extra boundary condition, a polynomial identity instead of a value). The strengthened statement is itself a research question.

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
