# Tools and data for enumeration

## Sage combinat: calls that return exact objects (Sage 10.10, lab run 2026-12-09)

| Call | Output | Trust |
|---|---|---|
| `Partitions(10).cardinality()` | `42` | Exact (formula or enumeration) |
| `StandardTableaux([3,2,1]).cardinality()`; `Partition([4,3,1]).hook_lengths()` | `16`; `[[6, 4, 3, 1], [4, 2, 1], [1]]` | Exact |
| `RSK(Permutation([3,1,4,2]))` | `[[[1, 2], [3, 4]], [[1, 3], [2, 4]]]` | Exact (P, Q) |
| `Permutations(6, avoiding=[1,3,2]).cardinality()` | `132` | Exact for this n |
| `PlanePartitions([2,2,2]).cardinality()`; `AlternatingSignMatrices(5).cardinality()` | `20`; `429` | Exact |
| `CyclicPermutationGroup(6).cycle_index()` | `1/6*p[1, 1, 1, 1, 1, 1] + 1/6*p[2, 2, 2] + 1/3*p[3, 3] + 1/3*p[6]` | Exact; sum of coefficients of `.expand(2)` gives 14 binary necklaces |
| `L.<z> = LazyPowerSeriesRing(QQ); C = L.undefined(valuation=0); C.define(1 + z*C**2); C[:8]` | `[1, 1, 2, 5, 14, 42, 132, 429]` | Exact coefficients of the implicitly defined series (`LazyPowerSeriesRing(QQ,'z')` does not bind `z`: NameError) |
| `posets.BooleanLattice(3).moebius_function(bottom, top)` | `-1` | Exact |
| `matroids.catalog.Fano().characteristic_polynomial()` | `l^3 - 7*l^2 + 14*l - 8` | Exact |
| `Matroid(matrix=A, field=GF(2))` for the 3×7 Fano matrix | `Binary matroid of rank 3 on 7 elements, type (3, 0)`; `is_isomorphic(Fano)` `True` | Representable by construction |

- Species: the classic `species.*` classes still run in 10.10 (`BinaryTreeSpecies().generating_series()[:5]` gives `[1, 1, 2, 5, 14]`) but emit a deprecation warning pointing to Sage issue 38544; `from sage.rings.lazy_species import LazyCombinatorialSpecies` imports. Write new code against the lazy version.
- A lazy series is computed on demand: `C[:n]` proves the first n coefficients of the defined fixed point, nothing about a closed form.

## OEIS for enumeration

- Sage `oeis('A001411')` queries the live OEIS (lab run): `A001411: Number of n-step self-avoiding walks on square lattice.`, `offsets()` → `(0, 2)`, `first_terms()[:6]` → `(1, 4, 12, 36, 100, 284)`. The second offset number is the 1-based index of the first term with absolute value > 1, not a second index origin.
- JSON endpoint: `https://oeis.org/search?q=id:A001411&fmt=json` (fields `offset`, `data`, `formula`, `link`). The `data` field holds only the first terms; the b-file `/A001411/b001411.txt` holds the long table (here n = 0..79).
- Pitfalls that change conclusions: (1) offset: a match shifted by one means a different object (rooted versus unrooted, n versus n+1 nodes); (2) definition: labelled versus unlabelled, "up to rotation" versus "up to rotation and reflection"; (3) formulas tagged "Conjecture" or asymptotics contributed without proof (e.g. `a(n) ~ ...` lines) are leads; (4) a match on 8 terms between unrelated sequences is common: compare 20+ terms and the definition. Mechanics of superseeker-type searches and transforms: `experimental-mathematics`.

## FindStat, Combinatorial Object Server, PermPAL

- [FindStat](https://www.findstat.org) identifies a statistic on a combinatorial collection (permutations, Dyck paths, posets, ...) from values. Sage: `from sage.databases.findstat import findstat; findstat(1)` → `St000001: The number of reduced words for a permutation.` (lab run, online). A FindStat match is a lead: it matches the values you supplied on small objects.
- [Combinatorial Object Server](http://combos.org/) (relaunched 2018 by Mütze, Sawada, Williams) generates objects (permutations, necklaces, trees, Gray codes) for brute-force checks, with interfaces to FXT, nauty and plantri. Use it to cross-check a count on an independent generator, not as a proof of a formula.
- [PermPAL](https://permpal.com) stores specifications found by Combinatorial Exploration; the home page reported 24,454 permutation classes on 2026-12-09, including 6 of the 7 principal classes avoiding one pattern of length 4 (the exception is 1324). The framework produces "rigorously verified combinatorial specifications" ([Albert–Bean–Claesson–Nadeau–Pantone–Ulfarsson 2022](https://arxiv.org/abs/2202.07715)): a specification is a system of combinatorial equations, from which the GF, a polynomial-time counting algorithm and uniform sampling follow. What it proves rests on the correctness of the decomposition strategies used; failure to find a specification proves nothing about the class. The implementation is the open-source `comb_spec_searcher` / `tilings` Python packages (not run here).

## Guessing versus proving

- PARI `seralgdep(s, p, r)` finds a polynomial relation of degree ≤ p in the series and ≤ r in the variable, valid to the series precision: on 20 Catalan terms it returns `t*x^2 - x + 1` (x stands for the series, t is the series variable). Name the series variable `t`, not `x`: with `t = 't + O('t^20); C = (1 - sqrt(1-4*t))/(2*t)` the call works, with a series in `x` PARI stops with `*** seralgdep: incorrect priority in seralgdep: variable x > x`. This is a guess.
- Upgrade paths: (1) derive the same equation from a decomposition and compare; (2) for a guessed recurrence of a D-finite sequence, prove it by creative telescoping (`asymptotics-and-special-functions`) or from a functional equation; (3) for an algebraic guess, check the guessed series equals the combinatorial one to an a priori order bound that the structure supplies. ore_algebra (`guess`) is not installed in the lab; workflow and trust in `experimental-mathematics`.

## Self-checking recipes

Lindström–Gessel–Viennot gives the signed sum over permutations; it is a count only when the sources and sinks are compatible. Brute force on N/E lattice paths, with the swapped-sink case that refutes using the determinant blindly:

```python
from itertools import product
from math import comb

def paths(a, b):                     # all N/E lattice paths a -> b, as vertex lists
    (x0, y0), (x1, y1) = a, b
    if x1 < x0 or y1 < y0:
        return []
    out = []
    for steps in set(product("NE", repeat=(x1 - x0) + (y1 - y0))):
        if steps.count("E") != x1 - x0:
            continue
        v, pts = (x0, y0), [(x0, y0)]
        for s in steps:
            v = (v[0] + (s == "E"), v[1] + (s == "N")); pts.append(v)
        out.append(pts)
    return out

e = lambda a, b: comb((b[0] - a[0]) + (b[1] - a[1]), b[0] - a[0]) if b[0] >= a[0] and b[1] >= a[1] else 0
disjoint = lambda P, Q: not set(P) & set(Q)
A1, A2 = (0, 1), (1, 0)
for B1, B2, sign in [((3, 4), (4, 3), 1), ((4, 3), (3, 4), -1)]:     # compatible order, then swapped sinks
    det = e(A1, B1) * e(A2, B2) - e(A1, B2) * e(A2, B1)
    same = sum(disjoint(P, Q) for P in paths(A1, B1) for Q in paths(A2, B2))
    swapped = sum(disjoint(P, Q) for P in paths(A1, B2) for Q in paths(A2, B1))
    assert det == same - swapped                                   # LGV: signed sum, always
    assert (same, swapped) == ((det, 0) if sign == 1 else (0, -det))  # a count only in compatible order
```

Transfer matrix for independent sets of the 3 × n grid, checked against brute force, with the recurrence read from det(I − xT). The state count is Fibonacci(m+2) ~ φ^m for width m: dense SymPy matrices stop near width 10, sparse integer transfer stops in the twenties; real lattice computations prune states and work modulo primes.

```python
from itertools import product
import sympy as sp

m = 3                                                    # strip width
rows = [s for s in range(1 << m) if s & (s >> 1) == 0]   # independent row states
T = sp.Matrix(len(rows), len(rows), lambda i, j: int(rows[i] & rows[j] == 0))
one = sp.ones(len(rows), 1)
tm = [(one.T * T**(n - 1) * one)[0] for n in range(1, 9)]  # independent sets of the m x n grid

def brute(n):
    cells = [(i, j) for i in range(m) for j in range(n)]
    cnt = 0
    for bits in product((0, 1), repeat=len(cells)):
        S = {c for c, b in zip(cells, bits) if b}
        cnt += all((i + 1, j) not in S and (i, j + 1) not in S for i, j in S)
    return cnt

assert tm[:5] == [brute(n) for n in range(1, 6)] == [5, 17, 63, 227, 827]
x = sp.symbols('x')
den = sp.expand((sp.eye(len(rows)) - x * T).det())      # x**5 + x**4 - 6*x**3 - 8*x**2 - x + 1
c = sp.Poly(den, x).all_coeffs()[::-1]
k = len(c) - 1
assert all(sum(c[i] * tm[n - i] for i in range(k + 1)) == 0 for n in range(k, 8))
```

For a determinant at real size (Kasteleyn on a 100 × 100 grid, matrix-tree on 10⁴ vertices) use exact integer arithmetic, e.g. python-flint `fmpz_mat(...).det()`, or determinants modulo several primes with CRT up to the Hadamard bound; a floating `numpy.linalg.det` is not a count.
