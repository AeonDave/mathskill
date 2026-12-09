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

- Ryser (1967): every Latin square of odd order has a full transversal. Open as of 2026-12; check.
- Brualdi–Stein: every Latin square of order n has a partial transversal of size n−1. Montgomery proves it for all sufficiently large n ([arXiv:2310.19779](https://arxiv.org/abs/2310.19779), 2023; titled "for large even n" because for odd n Ryser asks for more). The same paper: every STS of large order n has a matching of at least (n−4)/3 edges (Brouwer's 1981 conjecture for large n). Previous bound n − O(log n / log log n) by Keevash–Pokrovskiy–Sudakov–Yepremyan (2022). Small n is not covered: an argument for a specific order still needs a computation.
- The witness against "every Latin square has a transversal": the Cayley table of Z_n for even n has none. Check exhaustively at small n:

```python
from itertools import permutations
def has_transversal(L):
    n = len(L)
    return any(len({L[i][p[i]] for i in range(n)}) == n for p in permutations(range(n)))
cyclic = lambda n: [[(i + j) % n for j in range(n)] for i in range(n)]
assert [has_transversal(cyclic(n)) for n in range(2, 8)] == [False, True, False, True, False, True]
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
