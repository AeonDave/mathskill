# Exact and integer linear algebra

Run versions (2026-12-09): python-flint 0.9.0 and SymPy 1.14 locally; SageMath 10.10 and its bundled PARI/GP in the lab. Magma and standalone LinBox were not run; statements about them are omitted except where Sage documents its own LinBox calls.

## Which normal form answers which question

| Question | Object | Certificate |
|---|---|---|
| Structure of `Z^n / rowspan(A)`, homology `ker ∂ / im ∂`, cokernel of a map of lattices | Smith form `D = U A V`, `d_1 \| d_2 \| …` | `U`, `V` integer with `det = ±1`, `U A V == D`, divisibility; independently `d_1⋯d_k = gcd` of `k×k` minors |
| Are two integer matrices row-equivalent / do two vector sets span the same lattice | Hermite form | HNF is unique: compare HNFs; transform `U` with `det U = ±1` and `U A = H` |
| Is a vector in the lattice | HNF, then triangular back-substitution | the integer coefficient vector |
| Integer points of `ker A`, saturation | Z-basis of `ker A ∩ Z^n` | `A K = 0`, `rank K = #columns K = nullity A` and gcd of maximal minors of `K` equal to 1 |
| Unimodularity of a square `U` | `det U = ±1` (exact det) | the integer inverse `U⁻¹` |
| Two matrices similar over a field `F` | rational canonical (Frobenius) form over `F` | transformation `P` with `P⁻¹ A P = B`; invariant factors equal |
| Similar over `Z` | not decided by Frobenius form; class-number type problem | needs ideal-class or Latimer–MacDuffee machinery, not a normal form |

Elementary divisors of `A` over `Z` give the rank of `A mod p` for every prime at once: it is the number of `d_i` not divisible by `p`. So a rank drop modulo `p` happens exactly when `p | d_r`; use the SNF instead of trying primes.

## Smoke-tested calls

PARI/GP (lab). `matsnf(A,1)` returns `[U,V,D]` with `U*A*V == D`, invariants **decreasing**; `mathnf(A,1)` returns `[H,U]` with `A*U == H` (**column** HNF); `matkerint` returns an LLL-reduced Z-basis of the integer kernel as columns.

```gp
? A=[2,4,4;-6,6,12;10,-4,-16]; matsnf(A)
[12, 6, 2]
? r=matsnf(A,1); r[1]*A*r[2]==r[3]
1
? mathnf(A,1)
[[12, 0, 10; 0, 6, 0; 0, 0, 2], [4, -2, 3; -2, 3, -1; 3, -2, 2]]
? B=[1,2,3,4,5;6,7,8,9,10;11,12,13,14,15]; matkerint(B)
[-1, 0, -1; 1, -1, 1; 1, 1, 0; -1, 1, 1; 0, -1, -1]
? matsnf(B)
[0, 5, 1]
? matrank(B*Mod(1,5))
1
? matfrobenius([1,1,0;0,1,0;0,0,2],1)
[x^3 - 4*x^2 + 5*x - 2]
```

Sage (lab). Row conventions, invariants increasing.

```sage
sage: A = matrix(ZZ,[[2,4,4],[-6,6,12],[10,-4,-16]])
sage: D,U,V = A.smith_form(); D.diagonal(), U*A*V == D, U.det(), V.det()
([2, 6, 12], True, 1, -1)
sage: H,T = A.hermite_form(transformation=True); T*A == H
True
sage: matrix(ZZ,3,5,range(1,16)).right_kernel_matrix()
[ 1 -2  1  0  0]
[ 2 -3  0  1  0]
[ 3 -4  0  0  1]
sage: J = matrix(QQ,[[1,1,0],[0,1,0],[0,0,2]]); J.rational_form(format='invariants')
[[-2, 5, -4, 1]]
sage: J.jordan_form(transformation=True)     # returns (Jordan form, P) with P^-1 J P = form
```

`jordan_form` over `QQ` raises `RuntimeError: Some eigenvalue does not exist in Rational Field` when the characteristic polynomial does not split (lab run on `[[0,-1],[1,0]]`); pass `base_ring=QQbar` or work with `rational_form`. A random 300×300 integer matrix with entries in [−100, 100] took 0.08 s for `det()` in the lab (2769-bit result).

python-flint (local): `fmpz_mat` has `det, rank, snf, hnf, charpoly, minpoly, nullspace, solve, lll, is_hadamard`; `nmod_mat(m, n, entries, p).rank()` for ranks mod `p`; `fmpq_mat` for exact rational solves. `solve(B, integer=True)` returns an integer solution only when `A` is invertible over `Z`; `lll(transform=True)` returns `(L, T)` with `T*M == L`.

## Proof status of the defaults

- FLINT (behind python-flint and Sage's default `det`): determinant, rank, solving, echelon forms, charpoly and products of integer matrices are certified: CRT up to twice the Hadamard bound divided by a known divisor, and a rank drop modulo `p` is certified by an exact kernel vector ([FLINT determinants](https://flintlib.org/doc/fmpz_mat/det.html); [multimodular algorithms](https://flintlib.org/doc/algorithms/linear-algebra/multimodular.html), which states that full rank modulo a prime proves full rank over `Q`). Only `fmpz_mat_det_modular*(…, proved=0)` stops early (value unchanged over more than 100 bits of primes) and is probabilistic. Note the FLINT manual was being rewritten in October 2026 with LLM-generated text flagged on the page; check the source when a guarantee matters.
- `fmpz_mat_hnf_modular(H, A, D)` needs `D` a positive multiple of the lattice determinant and `fmpz_mat_hnf_modular_eldiv` a multiple of the largest elementary divisor; neither is checked ([FLINT HNF](https://flintlib.org/doc/fmpz_mat/hnf.html)). `fmpz_mat_snf_iliopoulos` needs a square nonsingular `A` and a modulus that is a multiple of the largest elementary divisor ([FLINT SNF](https://flintlib.org/doc/fmpz_mat/snf.html)).
- Sage `Matrix_integer_dense.determinant(algorithm='default', proof=None, stabilize=2)`: default `flint`; `proof` matters only for `padic`; `proof=False` accepts a value stable over `stabilize` CRT primes. `algorithm='linbox'` is deprecated and requires `proof=False`. `echelon_form`/`hermite_form(proof=False)` uses a randomized hybrid p-adic determinant. `rank(algorithm='modp')`: full rank modulo one random prime accepted, otherwise LinBox's rank (Sage docstrings, 10.10).
- PARI `matdet`, `matrank`, `matsnf`, `mathnf`, `matker`, `matkerint` over `Z`/`Q` are exact. `mathnf(A, 4)` returns `[H, U]` using LLL along the way, which keeps `U` small; `mathnf(A, 1)` uses a naive algorithm whose `U` can have huge entries (`?mathnf`).

## Integer kernels: the scaling trap

For a full independent set of integer kernel columns K, the gcd of their maximal minors is the index in the saturated kernel. In [Smith form](https://pari.math.u-bordeaux.fr/dochtml/html-stable/Vectors,_matrices,_linear_algebra_and_sets.html#matsnf) `UKV = S` this is the product of the nonzero factors. Replace them by 1 **in place** and multiply by U⁻¹ on the left. PARI pads above the diagonal block for tall matrices. Dividing every entry by the index fails already for `diag(2,3)`. Or use `matkerint` / `right_kernel_matrix` directly.

```gp
? K=[2;3]; [U,V,S]=matsnf(K,1); print([U,V,S,U^(-1)*S])
[[3, -2; -1, 1], Mat(1), [0; 1], [2; 3]]
```

```python
from math import gcd
from flint import fmpz_mat, nmod_mat
v = fmpz_mat([[2], [3]])                  # no unit minor
assert fmpz_mat([[3, -2]]) * v == fmpz_mat([[0]]) and v.snf()[0, 0] == 1
B = fmpz_mat(3, 5, range(1, 16))
X, nullity = B.nullspace()                      # Q-basis of ker B scaled to integers
col0 = [int(X[i, 0]) for i in range(5)]
assert B.rank() == 2 and nullity == 3
assert gcd(*col0) == 5                          # not primitive: not part of any Z-basis of ker B ∩ Z^5
K = fmpz_mat([[1, -2, 1, 0, 0], [2, -3, 0, 1, 0], [3, -4, 0, 0, 1]])   # Sage right_kernel_matrix()
assert B * K.transpose() == fmpz_mat(3, 3, [0] * 9)
assert fmpz_mat([[K[i, j] for j in (2, 3, 4)] for i in range(3)]).det() in (1, -1)  # saturated
assert nmod_mat(3, 5, list(range(1, 16)), 5).rank() == 1   # SNF (1, 5): rank drops exactly mod 5
assert nmod_mat(3, 5, list(range(1, 16)), 7).rank() == 2
```

## Linear systems over Q at scale

- Dixon p-adic lifting: invert `A mod p` once (`p ∤ det A`), lift `A⁻¹B mod p^s`, then rational reconstruction of each entry; the number of steps follows from the Hadamard/Cramer bound on numerators and denominators ([FLINT multimodular, Algorithm 2](https://flintlib.org/doc/algorithms/linear-algebra/multimodular.html)). FLINT: `fmpz_mat_solve_dixon`, `fmpz_mat_solve_dixon_den`, `fmpz_mat_solve_multi_mod_den`, front end `fmpz_mat_solve`.
- Require **common** bounds `|a| ≤ A, 0 < b ≤ B` with b invertible mod m and `2AB < m`. The cross difference of two candidates is divisible by m and smaller in magnitude. Individual tests `2|a|b < m` admit both 2 and −1/2 mod 5. Substitute in the original system.

```python
pairs = [(2, 1), (-1, 2)]
assert all(2*abs(a)*b < 5 and a*pow(b, -1, 5) % 5 == 2 for a,b in pairs)
assert 2*2 != -1*1
```

- Inconsistent systems: a certificate is a vector `y` with `yA = 0`, `yb ≠ 0`. Over `Z` (integer solutions) the obstruction is read from the SNF: `Ax = b` is solvable iff `(U b)_i ≡ 0 mod d_i` for `i ≤ r` and `(U b)_i = 0` for `i > r`. Modular systems: PARI `matsolvemod(M, D, B, 1)` returns a particular solution and a generator matrix of the solution module.

## A rank obstruction when part of the error is divisible

For a cut of a tensor of equality constraints, discard inconsistent assignments on each side. Each fixed pair of internal assignments gives an identity block of size r, the product of crossing alphabet sizes. The blocks are entry-disjoint, so relative Frobenius error ε leaves **some** block with squared error ≤ ε²r. Adapt [Arithmetic tensor geometry, rank theorem](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L432-L518) as follows.

Suppose `I_r = Z + G + E` over R, `DZ` and `G/M` integral for positive integers D, M with M ≥ 2, and `‖E‖_F² ≤ t < r`. G may have arbitrarily large norm. To exclude `rank Z ≤ R` test every integer `r−t ≤ s ≤ r` as the possible rank of B = Z + G.

- On ker B, E is the identity. This spends r−s of the error budget. On its orthogonal complement the triangle inequality gives `‖B‖_F ≤ √s + √(t−r+s)`. By AM–GM on singular values every s-minor has absolute value ≤ `(1+√((t−r+s)/s))^s`.
- Take a nonzero s-minor. If R < s, expand by rows. Terms with j > R rows of Z vanish, the rest are integer multiples of `M^(s−R)/D^R` since `(MD)^(R−j)` is integral. Exclude R if this lower bound strictly beats the upper bound for **every** s.

Testing only s=r would wrongly exclude rank 2 for `Z=diag(1,1,0)`, G=0, D=1, M=8 and t=1. Here s=2.

```python
from fractions import Fraction as Q
# r=8, t=1, M=9, D=2. Exclude R=5 with rational upper bounds.
for s, u in [(7, Q(0)), (8, Q(3, 8))]:
    assert u*u*s >= 1-8+s
    assert 9**(s-5) > 2**5 * (1+u)**s

# Dropping D would wrongly force full rank for this 2 by 2 block.
# G has sole nonzero entry G[0,1]=M, E[1,0]=1/M is the entire error.
from sympy import Matrix, Rational, eye
M = 9
G = Matrix([[0, M], [0, 0]])
E = Matrix([[0, 0], [Rational(1, M), 0]])
Z = eye(2) - G - E
assert Z.rank() == 1 and all(x.is_integer for x in M*Z)
assert E.norm()**2 == Q(1, M*M) and (1 + Q(1, M))**2 < M
```

## Characteristic and minimal polynomials, Frobenius and Jordan forms

- Over `Z`/`Q` compute charpoly by FLINT (`fmpz_mat_charpoly_modular`; no bad primes, fixed number of primes from a coefficient bound) or PARI `charpoly`; Berkowitz (`charpoly_berkowitz`) is division-free and works over any commutative ring.
- Minimal polynomial and invariant factors decide similarity over a field: `A ~ B` over `F` iff their Frobenius forms over `F` agree, and the Frobenius form is the same over every extension (no splitting needed). Use `rational_form(format='invariants')` in Sage or `matfrobenius(M, 1)` in PARI (`flag 2` returns `[F, B]` with the change of basis).
- Jordan form needs the eigenvalues: over `QQbar` it is exact but expensive; the sizes of Jordan blocks are determined by ranks of `(A − λ)^k`, computable exactly over `Q(λ)` or modulo a prime of good reduction. A floating-point Jordan form is meaningless (discontinuous in the entries); use a Schur form numerically.
- Similarity over `Z` (or of integer matrices under `GL_n(Z)`) is not decided by any of these forms: matrices with the same irreducible charpoly correspond to ideal classes of `Z[x]/(f)` (Latimer–MacDuffee), so the count can exceed one.
