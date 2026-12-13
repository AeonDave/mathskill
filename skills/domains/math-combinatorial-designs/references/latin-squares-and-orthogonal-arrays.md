# Latin squares, MOLS and orthogonal arrays

Checked 2026-12-09. Sage calls run in SageMath 10.10; GAP LOOPS is not installed in the lab, so its calls are taken from the package manual (version 3.4.5, released 2026-07-29).

## MOLS: what is known about N(n)

| Fact | Scope | Source |
|---|---|---|
| N(n) ≤ n−1; equality iff an affine (equivalently projective) plane of order n exists | All n ≥ 2 | Bose 1938 |
| N(q) = q−1 | q a prime power (L_a(i,j) = a·i + j over GF(q)) | classical |
| N(mn) ≥ min(N(m), N(n)) | MacNeish product; with prime powers gives N(n) ≥ min(p^e) − 1 | classical |
| N(n) ≥ 2 for all n ∉ {2, 6}; N(6) = 1 (Tarry, Euler's 36 officers) | Bose–Shrikhande–Parker 1959–60 disproved Euler's conjecture for all n ≥ 7 | [MOLS article](https://en.wikipedia.org/wiki/Mutually_orthogonal_Latin_squares) |
| N(n) ≥ 6 for n > 90; N(n) → ∞, with N(n) ≥ n^(1/14.8) for large n | Beth–Jungnickel–Lenz, Design Theory | same article |
| 2 ≤ N(10) ≤ 6 | Lower: BSP; upper: n−3 MOLS extend to n−1 (Shrikhande 1961, n ≠ 4) plus no plane of order 10. Three MOLS(10) never found despite long searches (McKay–Meynert–Myrvold 2007, p. 102) | same article |
| N(12) ≥ 5 | Sage's database holds 5 MOLS of order 12 (`explain_construction(7,12)` → "the database contains 5 MOLS of order 12"); OEIS A001438 gives a(11) = 10, a(12) ≥ 5 | run, [A001438](https://oeis.org/A001438) |

For the full lower-bound table use the Handbook of Combinatorial Designs (2nd ed., 2007), section III.3, and check later papers for individual orders; Sage's database encodes most of it and is a convenient query (`designs.orthogonal_arrays.largest_available_k(n) − 2` is a lower bound for N(n), never an upper bound).

## Orthogonal arrays in Sage

OA(k,n) (strength 2, index 1, n² rows, k columns) is equivalent to k−2 MOLS of order n and to a transversal design TD(k,n).

```sage
OA = designs.orthogonal_arrays
OA.is_available(5,10), OA.exists(4,10), OA.exists(5,10)      # (False, True, Unknown)
OA.largest_available_k(10), OA.largest_available_k(12)      # (4, 7)
OA.exists(4,6), OA.exists(3,6), OA.exists(11,10), OA.exists(12,10)   # (Unknown, True, False, False)
L = designs.mutually_orthogonal_latin_squares(2,10)
from sage.combinat.designs.latin_squares import are_mutually_orthogonal_latin_squares
are_mutually_orthogonal_latin_squares(L)                     # True
```

- `exists(4,6)` is `Unknown` although two MOLS of order 6 do not exist: `Unknown` means no construction in Sage, not an open problem. `exists(11,10)` is `False` (nine MOLS of order 10 would be a plane).
- `designs.mutually_orthogonal_latin_squares(k, n, partitions=False, check=True)` has no `existence` keyword (TypeError in 10.10); ask `OA.exists(k+2, n)`.

## Transversals

A Latin transversal is a **matching** in the triples (row, column, symbol). Ryser asks for size n at odd order. The covering problem in `math-extremal-and-probabilistic-combinatorics` concerns a different inequality. [Montgomery, Theorems 1.2 and 1.6](https://arxiv.org/pdf/2310.19779#page=3) gives n−1 for Latin squares and a matching of size at least (n−4)/3 for Steiner triple systems, both for sufficiently large n.

### Which divisibility checks can work?

Give rows, columns and symbols weights aᵢ,bⱼ,cₛ modulo d with aᵢ+bⱼ+c_{Lᵢⱼ}=0 on every allowed cell. A full transversal forces the total weight T of the 3n labels to vanish. For a near transversal the omitted row, column and symbol must have total T. In the cyclic table take weights i,j,−s modulo n. At even order the omitted triple must satisfy i+j−s ≡ n/2, and a full transversal is impossible.

For a **complete Latin square** one can decide whether to pursue such an obstruction at all. The [Maillet–Parker step obstruction](https://users.monash.edu.au/~iwanless/papers/transurveyBCC.pdf#page=4) is exhaustive for these additive tests. Subtract the weights of row 0, column 0 and symbol L₀₀ from their respective classes. The three constants sum to zero. Write Aᵢ+Bⱼ=C_{Lᵢⱼ} for the normalized identity with symbol sign reversed.

- Row 0 and column 0 show that A,B,C have the same multiset. Every value in it translates the multiset onto itself, by reading the corresponding row. Thus its support is a finite cyclic subgroup of some order h and every value occurs n/h times.
- T equals the sum of this one multiset. Pair inverses. A nonzero sum requires h even and n/h odd, and those conditions suffice. Grouping by weights now gives a cyclic array of blocks of odd side n/h. Conversely such blocks supply the weights. One can reduce the cyclic quotient to order 2^{v₂(n)}, the largest power of two dividing even n, keeping odd fibres. Testing modulo 2 alone misses the cyclic square of order 4.
- **No modulus can obstruct the full odd-order problem this way.** Branch first. After fixing cells, delete every triple using a covered label. Additive certificates on this restricted support can become decisive.

### Certify rejected branches with signed incidence sums

For remaining incidence columns A and uncovered-label indicator b, a failed Smith divisibility row yields w with wA zero and wb nonzero modulo d (d=0 means exact equality). Check this directly on the original columns. Passing only shows Ax=b has a **signed integer** solution. Use `math-linear-algebra` for the lattice algorithms.

```python
from itertools import product, permutations
from sympy import ZZ, ones, zeros
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_decomp

def obstruction(L,fixed):
    n = len(L)
    V = set(range(n))
    assert n>0 and all(len(r)==n and set(r)==V for r in [*L,*zip(*L)])
    assert all(i in V and j in V for i,j in fixed)
    def ids(i,j):
        return {i,n+j,2*n+L[i][j]}
    used = {v for i,j in fixed for v in ids(i,j)}
    assert len(used)==3*len(fixed)
    cells = [ids(i,j) for i,j in product(V,repeat=2) if used.isdisjoint(ids(i,j))]
    A,b = zeros(3*n,len(cells)),ones(3*n,1)
    for k,c in enumerate(cells):
        for v in c: A[v,k] = 1
    for v in used: b[v] = 0
    H = hermite_normal_form(A)   # compress the column lattice
    D,U,W = smith_normal_decomp(H,domain=ZZ)
    assert U*H*W == D
    for i,t in enumerate(U*b):
        d = abs(int(D[i,i])) if i<D.cols else 0
        if (t%d if d else t):
            w = U[i,:]
            assert all((x%d if d else x)==0 for x in w*A)
            assert ((w*b)[0]%d if d else (w*b)[0]) != 0
            return d,tuple(w)
    return None

L=[tuple(map(int,t)) for t in ("012345","103254","240513","351402","425130","534021")]
assert obstruction(L,[]) is None
signed = [(0,1),(0,4),(1,3),(2,2),(3,0),(4,5),(5,0)]
for axis in range(3):
    assert sorted((i,j,L[i][j])[axis] for i,j in signed)==[0,0,1,2,3,4,5]
# Subtract cell (0,0), whose three labels are zero.
for j in range(6):
    i = 4 if j in (2,4) else 5
    for k in range(6):
        if k!=j and L[i][k]!=j:
            assert obstruction(L,[(0,j),(i,k)]) is not None
assert all(len({L[i][p[i]] for i in range(6)})<6 for p in permutations(range(6)))
O = [[(i+j)%15 for j in range(15)] for i in range(15)]
fixed = [(0,0),(1,4),(3,9),(5,8),(7,3),(9,10),(10,13),(12,14),(13,5)]
assert obstruction(O,[]) is None and obstruction(O,fixed) is not None
used = list(map(set,zip(*[(i,j,O[i][j]) for i,j in fixed])))
rest = [(i,j,O[i][j]) for i,j in product(range(15),repeat=2)
        if i not in used[0] and j not in used[1] and O[i][j] not in used[2]]
assert len(rest)==12 and all(t not in U for t,U in zip((14,2,6),used))
for axis in range(3):
    for a in set(range(15))-used[axis]:
        assert sum(t[axis]==a for t in rest)==2
assert all(((i==14)+(j==2)+(s==6))%2==0 for i,j,s in rest)
```

The order-six square L passes both the whole-lattice test (seven positive cells minus one negative) and the nonnegative LP (put 1/6 on every cell). To discover the branching rule, fix row 0 at column j. Test each other row i for a compatible column surviving the residual lattice test. For i=4 the surviving j are {0,1,3,5}. For i=5 they are {2,4}. Their intersection is empty. The 24 failures above therefore exclude every transversal, independently checked against all 720 permutations.

On the cyclic square O of order 15 even the residual LP has a **strictly positive** solution (1/2 everywhere). When every remaining label occurs twice, join the two cells bearing each label. A completion exists exactly when this graph is bipartite, since each edge requires opposite choices (two per connected component). Row 14, column 2 and symbol 6 form a triangle. Equivalently their weights sum to three while each cell sees an even sum.

### Prime-order MOLS control

```python
def mols_prime(p):                    # L_a(i,j) = a*i + j mod p, a = 1..p-1: a complete set of p-1 MOLS
    return [[[(a * i + j) % p for j in range(p)] for i in range(p)] for a in range(1, p)]
def orthogonal(A, B):
    n = len(A)
    return len({(A[i][j], B[i][j]) for i in range(n) for j in range(n)}) == n * n
S = mols_prime(7)
assert len(S) == 6 and all(orthogonal(S[a], S[b]) for a in range(6) for b in range(a + 1, 6))
```

At real sizes, find transversals with an exact-cover or SAT solver (rows, columns and symbols as the three constraint families), not by permutation enumeration.

## Completion and critical sets

- Completing a partial Latin square is NP-complete (Colbourn 1984, Discrete Appl. Math. 8). Encode as exact cover (DLX) or SAT; a SAT `UNSAT` is a nonexistence claim only with a checked DRAT proof (computation reference).
- A critical set is a partial square with a unique completion, minimal under deletion. Uniqueness of completion is a two-solver check: one completion, then a solver call that forbids it must be `UNSAT`.

## Orthogonal arrays and codes

- A linear [n,m,d] code C over F_q gives C^⊥ as a linear orthogonal array OA(q^(n−m), n, q, d−1): the dual distance of a code is one more than the strength of its codewords as an array (Delsarte 1973; [statement](https://en.wikipedia.org/wiki/Orthogonal_array)). Strength bounds and MDS limits then transfer from coding bounds; route weight-enumerator and LP-bound work to `math-coding-theory`.
- Index-one arrays of strength t are MDS codes: the column bound is the MDS-conjecture question (finite-geometries reference).

## Quasigroups and loops (GAP LOOPS, manual-verified only)

- Build: `QuasigroupByCayleyTable(T)`, `LoopByCayleyTable(T)` (T with entries from a single set, Latin). Compare: `IsomorphismLoops(Q,L)`, `IsomorphismQuasigroups(Q,L)`, `IsotopismLoops(K,L)`, `LoopsUpToIsomorphism(ls)`, `LoopsUpToIsotopism(ls)`, `AutomorphismGroup(Q)`.
- Libraries via `LibraryLoop(libname, n, m)` or shortcuts `MoufangLoop(n,m)`, `LeftBolLoop(n,m)`, `RightBolLoop(n,m)`, `AutomorphicLoop(n,m)`, `SmallLoop(n,m)`; `DisplayLibraryInfo(libname)`. Coverage per the manual: Moufang, all nonassociative Moufang loops of order ≤ 64 and of orders 81, 243; left Bol, all nonassociative left Bol loops of order < 17 (6, 1, 2, 2038 of orders 8, 12, 15, 16) plus orders pq; small, all nonassociative loops of orders 5 and 6 (5 and 107). Isotopy classes of a Latin square are the right equivalence for "how many Latin squares" questions; loop isomorphism is finer.

## Counts of Latin squares

- Labelled Latin squares, OEIS [A002860](https://oeis.org/A002860): known exactly for n ≤ 11; n = 11 is 776966836171770144107444346734230682311065600000 (McKay–Wanless, Ann. Combin. 9 (2005)). Reduced squares: A000315. Main classes, isotopy classes, quasigroups and loops up to n = 10 or 11: McKay–Meynert–Myrvold, J. Combin. Des. 15 (2007). No exact value for n = 12 is in OEIS as of 2026-12; treat a claimed count as new only after checking OEIS and recent arXiv.
- Uniform random Latin squares: Jacobson–Matthews Markov chain (J. Combin. Des. 4, 1996). A random-sampling estimate is a statistic, not a count.
