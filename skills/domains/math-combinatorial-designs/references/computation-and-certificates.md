# Computation and certificates

Run 2026-12-09 in the lab: SageMath 10.10, CaDiCaL 3.1.0, drat-trim. GAP's DESIGN package is not installed there; its calls come from the DESIGN 1.8.2 manual. Mechanics of nauty/bliss belong to `math-graph-theory`; the general finite-search and certificate method to `math-research`.

## Certificates by claim

| Claim | Certificate | Checker |
|---|---|---|
| 2-(v,k,λ) design | Block list or v×b incidence matrix N | Binary entries, distinct columns if simple, column sums k and N Nᵀ = (r−λ)I + λJ; for t ≥ 3 count every t-subset |
| Difference set D in G | k distinct group elements | Count dd′⁻¹ for ordered d ≠ d′. Every nonidentity must occur λ times. A general symmetric design need not be presented by a difference set |
| Hadamard matrix | Square H of order n | Check every entry is ±1, then H Hᵀ = nI in wide enough integers. 2I₄ passes the Gram test alone. [Sage checker](https://doc.sagemath.org/html/en/reference/combinat/sage/combinat/matrices/hadamard_matrix.html#sage.combinat.matrices.hadamard_matrix.is_hadamard_matrix) |
| k MOLS of order n | n² rows (i,j,L₁(i,j),…,Lₖ(i,j)), i.e. OA(k+2,n) | Check the alphabet and every pair of columns for each ordered pair exactly once. Omitting i,j loses the Latin tests |
| Isomorphism D ≅ D' | Point and block permutations | Apply and compare; or equal canonical forms |
| Nonisomorphism | Canonical forms, or a differing invariant | Same canonical-labelling tool on both |
| Nonexistence by search | DRAT/LRAT proof plus a separate argument for every symmetry-breaking or case-split step | drat-trim / cake_lpr; the reduction is checked by hand or formally |
| Classification count | The list of canonical forms plus the search's exhaustiveness argument | Rerun with an independent method (orderly generation vs canonical augmentation) and compare counts |

Incidence-matrix check of PG(2,3) built from the Singer set {0,1,3,9} mod 13:

```python
import numpy as np
from itertools import combinations
D, v = {0, 1, 3, 9}, 13                          # Singer difference set: PG(2,3) as a (13,4,1) design
diffs = sorted((a - b) % v for a in D for b in D if a != b)
assert diffs == list(range(1, v))                # every nonzero residue exactly once (lambda = 1)
blocks = [{(d + s) % v for d in D} for s in range(v)]
N = np.array([[int(p in B) for B in blocks] for p in range(v)])
k, lam = 4, 1
r = lam * (v - 1) // (k - 1)
assert (N.sum(axis=0) == k).all()                                        # block sizes
assert (N @ N.T == (r - lam) * np.eye(v, dtype=int) + lam).all()         # N N^T = (r - lam) I + lam J
assert not any(len(B1 & B2) != lam for B1, B2 in combinations(blocks, 2))  # symmetric: blocks meet in lam
```

Paley I Hadamard matrices (q ≡ 3 mod 4 prime; the same code with GF(q) arithmetic covers prime powers, and order 2(q+1) for q ≡ 1 mod 4 needs Paley II):

```python
import numpy as np
def paley_I(q):                       # q prime, q % 4 == 3  ->  Hadamard of order q + 1
    chi = [0] + [1 if pow(x, (q - 1) // 2, q) == 1 else -1 for x in range(1, q)]
    Q = np.array([[chi[(j - i) % q] for j in range(q)] for i in range(q)])
    H = np.ones((q + 1, q + 1), dtype=int)
    H[1:, 1:] = Q + np.eye(q, dtype=int)
    H[1:, 0] = -1
    return H
def hadamard(H):
    n = len(H)
    if n == 0 or H.shape != (n,n) or not np.isin(H, [-1,1]).all():
        return False
    A = H.astype(np.int64)
    return np.array_equal(A @ A.T, n * np.eye(n, dtype=np.int64))
for q in (11, 43):
    assert hadamard(paley_I(q))
assert not hadamard(2*np.eye(4, dtype=int))
bad = np.ones((256,256), dtype=np.int8)
assert not (bad @ bad.T).any() and not hadamard(bad)  # narrow products wrap
```

## Sage designs module (run)

```sage
B = designs.balanced_incomplete_block_design(7,3); B.is_t_design(return_parameters=True)   # (True, (2, 7, 3, 1))
designs.balanced_incomplete_block_design(46,6,existence=True)    # False   (hard-coded nonexistence)
designs.balanced_incomplete_block_design(111,11,existence=True)  # Unknown (plane of order 10: actually nonexistent)
designs.projective_plane(10,existence=True), designs.projective_plane(12,existence=True)  # (False, Unknown)
H = designs.HughesPlane(Integer(9)); P = designs.projective_plane(9)
H.automorphism_group().order(), P.automorphism_group().order(), H.is_isomorphic(P)       # (33696, 84913920, False)
designs.steiner_triple_system(15).is_t_design(return_parameters=True)                     # (True, (2, 15, 3, 1))
```

- Three-valued answers: `True` means Sage can build it, `False` means proved nonexistent (divisibility, BRC, a few hard-coded cases such as k = 6, v ∈ {36, 46}), `Unknown` means Sage has no construction ([bibd docs](https://doc.sagemath.org/html/en/reference/combinat/sage/combinat/designs/bibd.html)). `Unknown` covers known-nonexistent cases (above) and known-existent ones the library lacks.
- In a `.py` script run with `from sage.all import *`, pass Sage integers: `designs.HughesPlane(9)` raises `AttributeError: 'int' object has no attribute 'is_square'`; `.sage` files are preparsed and do not need this.
- `IncidenceStructure` has `is_t_design`, `automorphism_group`, `is_isomorphic`, `canonical_label`, `incidence_matrix`; export blocks with `.blocks()` and re-verify with your own checker.

## GAP DESIGN (manual-verified only)

DESIGN 1.8.2 (Soicher) needs GRAPE fully installed (GRAPE calls nauty). `BlockDesigns(rec(v:=21, blockSizes:=[4,5], tSubsetStructure:=rec(t:=2, lambdas:=[1]), requiredAutSubgroup:=H))` classifies all designs with those parameters invariant under H; the manual's example with H = C_20 returns one design with `BlockNumbers` [20, 9] and `Size(AutGroupBlockDesign(D))` = 80. Further calls in that chapter: `AllTDesignLambdas`, `TDesignFromTBD`, `IsSimpleBlockDesign`, `PartitionsIntoBlockDesigns` (resolutions). The `requiredAutSubgroup` record field is the Kramer–Mesner idea in GAP form: the result is complete only for designs admitting H.

## Isomorphism and automorphisms

Encode a design as its Levi (incidence) graph with points and blocks in two colour classes and run nauty/bliss canonical labelling; for MOLS use the rows/columns/symbols tripartite graph with cells as vertices, deciding first which equivalence is meant (isotopy, main class, or paratopy). Sage's `canonical_label` on the Hughes plane of order 9 took under 0.1 s. Repeated blocks: give each block vertex its multiplicity as a colour, or the graph conflates designs.

## Exhaustive search and the order-10 model

- Lam–Thiel–Swiercz (1989) excluded the projective plane of order 10 by combining the binary code of the putative plane with a large custom search (survey: Lam, Amer. Math. Monthly 98 (1991)); an independent 2011 search agreed; neither produced certificates. Bright, Cheung, Stevens, Kotsireas and Ganesh redid it with SAT solvers plus computer algebra and produced nonexistence certificates checkable by a third party, and found consistency issues in both earlier searches ([arXiv:2012.04715](https://arxiv.org/abs/2012.04715), AAAI 2021). Treat any uncertified exhaustive nonexistence result as needing this standard.
- The weak points in such proofs are outside the SAT core: symmetry-breaking clauses, the case split, and the encoding. A DRAT proof certifies only the CNF it was checked against.

## Kramer–Mesner

For G ≤ S_v take one row per orbit of t-subsets, one column per orbit of k-subsets. Aᵢⱼ counts blocks of orbit j containing **one fixed** representative of row i. Solve Ax = λ·1 with binary variables for simple designs, nonnegative integer orbit multiplicities if repeated blocks are allowed. A negative result excludes only designs admitting G.

For λ = 1, **discard** every column with an entry above one before using exact cover. Replacing counts by support changes feasibility. For S₄ on four points with t=2 and k=3 there is one orbit of each kind. Both triples through a fixed pair occur in the block orbit, so A=[2]. Binarizing gives a false cover. [Kramer–Mesner reduction for Steiner designs, §2, (1) and good orbits](https://arxiv.org/pdf/2504.04293#page=4).

## SAT/ILP encodings

One variable per candidate block (or per incidence), exact-one constraints per t-subset (pairwise at-most-one or a cardinality encoding), then symmetry breaking: fix a canonical first block or first rows, lex-leader constraints on the incidence matrix, or isomorph rejection by orderly generation. Recipe with a certificate, on the case 2-(6,3,1) (excluded by divisibility, so the expected verdict is known):

```python fragment
from itertools import combinations
v, k = 6, 3
blocks = list(combinations(range(v), k)); var = {b: i + 1 for i, b in enumerate(blocks)}
cls = []
for p in combinations(range(v), 2):
    S = [var[b] for b in blocks if set(p) <= set(b)]
    cls.append(S)                                            # pair covered at least once
    cls += [[-a, -b] for a, b in combinations(S, 2)]         # and at most once
open("sts6.cnf", "w").write(f"p cnf {len(blocks)} {len(cls)}\n" + "".join(" ".join(map(str, c)) + " 0\n" for c in cls))
```

```sh
cadical -q sts6.cnf sts6.drat      # s UNSATISFIABLE, exit status 20
drat-trim sts6.cnf sts6.drat 2>&1  # ... s VERIFIED (35 of 105 clauses in core)
```

Keep the CNF, the proof and the generator script together; the generator is part of what a reviewer must check.
