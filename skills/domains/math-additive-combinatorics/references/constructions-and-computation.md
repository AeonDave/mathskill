# Record constructions and exact small values

Records as of 2026-12-09; re-check the OEIS entry and arXiv before claiming a new value. A witness set proves a lower bound; an upper bound needs an exhaustive search or a checked UNSAT proof.

## Record tables and conventions

| Object | Where to look | Convention pitfalls | Status |
|---|---|---|---|
| r_3(N), largest 3-AP-free A ⊂ [1..N] | [OEIS A003002](https://oeis.org/A003002), b-file n = 0..211 | offset 0 (a(0) = 0, a(1) = 1); [A065825](https://oeis.org/A065825) is the inverse (least N admitting n elements, offset 1); a(n) = k iff A065825(k) ≤ n < A065825(k+1) | asymptotics: density reference |
| Cap sets in F_3^n (= AG(n,3)) | [OEIS A090245](https://oeis.org/A090245): 1, 2, 4, 9, 20, 45, 112 for n = 0..6 | n = 6 value 112: Potechin 2008 (DCC 46); also called "SET without a set" | n = 7: no 289-cap ([Thackeray 2022 preprint](https://arxiv.org/abs/2206.09804)), so ≤ 288; lower bounds in Edel's cap tables linked from A090245. n = 8: a 512-cap found by FunSearch ([Nature 2023](https://www.nature.com/articles/s41586-023-06924-6)) |
| Asymptotic cap-set constant | density reference | constructions are products/admissible-set lifts; a claimed constant needs its finite certificate | > 2.22920646813 (Lu 2026 preprint) |
| Optimal Golomb rulers = Sidon sets with least diameter | [OEIS A003022](https://oeis.org/A003022), lengths for n = 2..28 marks (a(28) = 585) | offset 2; ruler length = max − min, so an n-mark ruler of length L is a Sidon set in {0..L}; Sidon subsets of [1..n] versus {0..N−1} shift n by one | 29 marks and beyond: optimality unknown; large cases come from distributed.net [Project OGR](https://www.distributed.net/OGR), linked from A003022 |
| Sidon sets, max size F(N) in {0..N−1} | asymptotic bounds | F(N) ≤ N^{1/2} + γ N^{1/4} + O(1) | γ = 0.998 ([Balogh–Füredi–Roy 2021](https://arxiv.org/abs/2103.15850)); 0.98183 published later (as cited by the next); 0.94349 ([Hou–Zhao 2026 preprint](https://arxiv.org/abs/2607.01169), certified by exact rational arithmetic) |
| Largest sum-free subset of an arbitrary n-set of integers | arXiv | not [1..N] (where ⌈N/2⌉ is trivial) | ≥ n/3 + c log log n (Bedert, as cited by the next); ≥ n/3 + c √(log n) ([Han–Zhong 2026 preprint](https://arxiv.org/abs/2611.38923)); some n-sets have none larger than n/3 + O(n/log n) ([Zhang 2026 preprint](https://arxiv.org/abs/2611.31828)) |
| B_h sets (all h-fold sums distinct) | OEIS by searching "B_h sequence" | B_2 = Sidon; "distinct sums" with or without repetition and order differ by entry | no records verified here |

## Verification recipes

Checkers below certify the stated property of a given set. Run the checker on the exact set from the source; a value from a table or a paper's text is a lead.

r_3(N) for N ≤ 30 by branch and bound against A003002 (about 2 s; the search is exponential, so beyond N ≈ 60 use SAT/CP):

```python
A003002 = [0,1,2,2,3,4,4,4,4,5,5,6,6,7,8,8,8,8,8,8,9,9,9,9,10,10,11,11,11,11,12]   # offset 0
def r3(N):
    best = 0
    def extend(S, nxt):
        nonlocal best
        best = max(best, len(S))
        for x in range(nxt, N + 1):
            if len(S) + (N - x + 1) <= best:        # cannot beat current best
                return
            if all(2 * s - x not in S for s in S):  # x is the largest element: only y = 2s - x can complete a 3-AP
                S.add(x); extend(S, x + 1); S.remove(x)
    extend(set(), 1)
    return best
vals = [r3(N) for N in range(len(A003002))]
assert vals == A003002, vals
print(vals[-5:])   # [11, 11, 11, 11, 12]
```

A 20-cap in F_3^4. Collinearity of distinct points in F_3^n is x + y + z = 0, so one pass over pairs suffices. The product of two optimal 2-dimensional caps gives only 4 · 4 = 16, so product constructions are not optimal in small dimension.

```python
import itertools
cap = [(0,0,0,2),(0,0,1,2),(0,1,0,0),(0,1,1,1),(0,2,0,0),(0,2,1,1),(1,0,0,2),(1,0,2,2),(1,1,0,1),(1,1,2,0),
       (1,2,0,1),(1,2,2,0),(2,0,0,0),(2,0,0,1),(2,0,1,1),(2,0,2,0),(2,1,1,2),(2,1,2,2),(2,2,1,2),(2,2,2,2)]
S = set(cap)
assert len(S) == 20 and all(len(v) == 4 and set(v) <= {0, 1, 2} for v in S)
bad = [(a, b) for a, b in itertools.combinations(cap, 2)
       if tuple((-u - v) % 3 for u, v in zip(a, b)) in S]
assert not bad
print("20-cap verified: proves r_3(F_3^4) >= 20; maximality is the OEIS A090245 value, not this check")
```

Optimal Golomb rulers up to 7 marks against A003022 (about 1 s):

```python
import itertools
A003022 = {2: 1, 3: 3, 4: 6, 5: 11, 6: 17, 7: 25}   # offset 2
def is_golomb(marks):
    d = [b - a for a, b in itertools.combinations(sorted(marks), 2)]
    return len(d) == len(set(d))
def shortest(n):
    L = n - 1
    while True:
        for inner in itertools.combinations(range(1, L), n - 2):   # marks 0 and L are forced
            if is_golomb((0, *inner, L)):
                return L, (0, *inner, L)
        L += 1
for n, length in A003022.items():
    assert shortest(n)[0] == length, n
print(shortest(7))   # (25, (0, 1, 4, 10, 18, 23, 25))
```

## Exact values by CP-SAT, and a checkable upper bound by DRAT

OR-Tools CP-SAT model for r_3(N): one Boolean per element, one clause per 3-AP. Run in the lab (OR-Tools 9.15, 4 workers), 2026-12-09:

```python
from ortools.sat.python import cp_model
def r3(N):
    m = cp_model.CpModel(); x = [m.NewBoolVar(f"x{i}") for i in range(1, N + 1)]
    for a in range(1, N + 1):
        for d in range(1, (N - a) // 2 + 1):
            m.AddBoolOr([x[a-1].Not(), x[a+d-1].Not(), x[a+2*d-1].Not()])
    m.Maximize(sum(x)); s = cp_model.CpSolver()
    s.parameters.num_workers = 4; s.parameters.max_time_in_seconds = 50
    st = s.Solve(m); return s.StatusName(st), int(s.ObjectiveValue())
assert r3(30) == ("OPTIMAL", 12)
print(r3(58))   # lab output: ('OPTIMAL', 19) after 12.8 s; matches A003002(58) = 19
```

`OPTIMAL` is the solver's word. For a certificate, encode "at least best+1 elements" as CNF and verify the UNSAT proof (PySAT 1.9, CaDiCaL 3.1.0, drat-trim, lab run 2026-12-09):

```python
from pysat.formula import CNF
from pysat.card import CardEnc, EncType
from itertools import combinations
from pysat.solvers import Solver
N, k = 20, 10
witness = {1,2,6,7,9,14,15,18,20}
assert len(witness) == k-1 and witness <= set(range(1,N+1))
assert all(a+c != 2*b for a,b,c in combinations(sorted(witness),3))
cnf = CNF()
for a in range(1, N + 1):
    for d in range(1, (N - a) // 2 + 1):
        cnf.append([-a, -(a + d), -(a + 2 * d)])
cnf.extend(CardEnc.atleast(lits=list(range(1, N + 1)), bound=k, top_id=N, encoding=EncType.seqcounter).clauses)
# Check both sides of the cutoff against the original triples, without the CNF encoder.
assert all(any(a+c == 2*b for a,b,c in combinations(S,3))
           for S in combinations(range(1,N+1), k))
with Solver(bootstrap_with=cnf.clauses) as solver:
    assert not solver.solve()
cnf.to_file("r3_20_10.cnf")
```

```sh
rc=0
cadical -q r3_20_10.cnf r3.drat || rc=$?
test "$rc" = 20 || exit 1
drat-trim r3_20_10.cnf r3.drat > r3.check || exit 1
tr -d '\r' < r3.check | grep -Fx 's VERIFIED' || exit 1
```

Keep the CNF, proof and reduction. The example verifies the lower witness and independently excludes all 184756 ten-subsets. This enumeration is a check on a small instance, exponential near k = N/2. For larger N audit the progression and [cardinality encoding](https://pysathq.github.io/docs/html/api/card.html#pysat.card.CardEnc.atleast) and replay the proof against the exported CNF. A substring test can approve a failed proof. On this CNF an empty proof gave [`drat-trim`](https://github.com/marijnheule/drat-trim) status 1 and `s NOT VERIFIED`, which also matches `grep VERIFIED`.

- Scaling: add symmetry breaking (x ↦ N + 1 − x for [N]; affine group AGL(n,3) for caps, via orbit representatives or lex-leader clauses) before attempting N in the hundreds or caps in dimension ≥ 7. Every symmetry-breaking clause must be justified, or the UNSAT proof no longer covers the original problem.
- Search for large constructions (LLM-guided program search, local search): `math-research`. Report the found set itself and a checker run, and compare with the tables above before calling it a record.
