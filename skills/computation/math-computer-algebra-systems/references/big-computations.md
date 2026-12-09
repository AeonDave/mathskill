# Making an exact computation feasible

Examples run with Python 3.14, SymPy 1.14 and python-flint 0.9 (2026-12-09); FLINT behaviour is quoted from its documentation.

## Decision map

| Obstacle | Method | Proof-grade stop | Where it fails |
|---|---|---|---|
| Integer/rational answer, coefficients explode (det, solve, resultant, gcd, charpoly) | Multimodular: compute mod many word-size primes, CRT | Product of primes > 2B for a proved bound B on |answer| (Hadamard for det; Hadamard + Cramer for solutions) | Unlucky primes (rank or degree drops mod p): detect by disagreement in degree/rank, discard |
| Rational answer, unknown denominators | CRT or p-adic lifting + rational reconstruction | Modulus > 2·N·D for proved bounds |num| ≤ N, den ≤ D; or check the candidate exactly | Without a bound and a check the stop is Monte Carlo |
| Linear system over Q, dense | Dixon p-adic lifting ([Dixon 1982, Numer. Math. 40, 137–141](https://doi.org/10.1007/BF01459082)): one inverse mod p, then O(log) lifting steps | Exact substitution A·x = b | Singular A mod p: change p; singular over Q: needs kernel handling |
| Factor over Z, Z[x] or number fields | Factor mod p (or p-adically), Hensel lift, recombine (van Hoeij/LLL) | Lift precision from a coefficient bound of factors (Mignotte/Landau below) | Exponential recombination without LLL for many modular factors |
| Groebner basis over Q | Modular/tracer F4 (msolve; Singular `LIB "modstd.lib"; modStd(i);`, run; Magma) | Only with a final verification (S-pair reduction) | Default modular results are probabilistically checked (see `trust-model`) |
| Huge sparse matrix over F_p | Wiedemann ([IEEE Trans. IT 32 (1986) 54–62](https://doi.org/10.1109/TIT.1986.1057137)), block Wiedemann/Lanczos; LinBox ([linalg.org](https://linalg.org)) | Check the produced kernel vector or solution; rank via preconditioners is Monte Carlo | Fill-in kills sparse elimination; black-box methods need only mat-vec |
| Dense matrix over F_p or Z/2 | FLINT `nmod_mat`, M4RI/M4RIE (Sage `GF(2)` and `GF(2^e)` matrices are `Matrix_mod2_dense`, `Matrix_gf2e_dense`), Magma | Exact | Memory n² words |
| Symbolic expression swell | Evaluate–interpolate; work in `QQ[x]` not SR; fraction-free Bareiss | Degree bound on the result fixes the number of evaluation points | Unknown degree: interpolate with early termination, then verify |

FLINT's own policy is a good default to imitate: `fmpz_mat_det` uses cofactor expansion for n ≤ 4, Bareiss for 5 ≤ n ≤ 24 and otherwise word-size primes with CRT "governed by Hadamard's bound, unless a large divisor of the determinant is found first"; with `proved = 0` "the iteration also stops once the reconstructed value has not changed while more than 100 bits of primes were added, which is correct with high probability but not proven"; a zero determinant "is certified with an exact kernel vector" ([FLINT det](https://flintlib.org/doc/fmpz_mat/det.html)). FLINT 3.0 (2023-10-20) merged Arb, Calcium and Antic ([history](https://flintlib.org/doc/history/flint3/v3-0.html)); use python-flint or Sage for the same functions without C.

## Bounds that make the stop a proof

- **Hadamard**: |det A| ≤ ∏ᵢ ‖rowᵢ‖₂. Stop CRT when the modulus exceeds 2H and take the symmetric residue. Cramer: each solution coordinate is det(Aᵢ)/det(A), so the same bound with b substituted bounds numerators.
- **Factor coefficients**: if g divides f in Z[x] and deg g = k, then |g_j| ≤ C(k,j)·M(g) ≤ C(k,j)·M(f) ≤ C(k,j)·‖f‖₂, where M is the Mahler measure (M(g) ≤ M(f) because M of the cofactor is at least its leading coefficient; M(f) ≤ ‖f‖₂ by Landau). Mignotte's original inequality is [Math. Comp. 28 (1974) 1153–1157](https://doi.org/10.1090/S0025-5718-1974-0354624-3). Hensel-lift until p^e exceeds twice this bound times the leading coefficient.
- **Rational reconstruction** (Wang): given a mod m, there is at most one n/d with |n|, d ≤ √(m/2) and n ≡ a·d (mod m); the extended Euclidean algorithm finds it. Without bounds N, D satisfying 2ND < m, the reconstructed value is only a candidate.
- **Early termination** (stop when k consecutive primes do not change the value) is probabilistic: a wrong value survives with probability about the chance that every new prime divides (true − current), so it is not a proof unless the candidate is then verified exactly (substitution, multiplication, Freivalds with a stated error bound).

## Runnable checks

Determinant by CRT with a Hadamard stop (12×12, 21-bit entries; the bound needs 252 bits, five 61-bit primes):

```python
import random
from math import isqrt, prod
from sympy import Matrix, nextprime

random.seed(1)
n = 12
A = [[random.randint(-10**6, 10**6) for _ in range(n)] for _ in range(n)]

def det_mod(M, p):
    M = [[x % p for x in row] for row in M]
    d = 1
    for c in range(len(M)):
        r = next((r for r in range(c, len(M)) if M[r][c]), None)
        if r is None:
            return 0
        if r != c:
            M[c], M[r] = M[r], M[c]
            d = -d
        d = d * M[c][c] % p
        inv = pow(M[c][c], -1, p)
        for r in range(c + 1, len(M)):
            f = M[r][c] * inv % p
            M[r] = [(a - f * b) % p for a, b in zip(M[r], M[c])]
    return d % p

# Hadamard: |det A| <= prod of row 2-norms; use an integer upper bound H.
H = prod(isqrt(sum(x * x for x in row)) + 1 for row in A)
residue, modulus, p = 0, 1, 2**61
while modulus <= 2 * H:                      # proof-grade stopping rule
    p = nextprime(p)
    r = det_mod(A, p)
    t = (r - residue) * pow(modulus, -1, p) % p   # CRT step
    residue, modulus = residue + modulus * t, modulus * p
det = residue if residue <= modulus // 2 else residue - modulus   # symmetric residue
assert det == Matrix(A).det(method="bareiss")
assert (H.bit_length(), modulus.bit_length()) == (252, 306)
```

Freivalds check of a claimed product. If AB ≠ C, a nonzero row d of AB − C has d·v = 0 for at most half of the 0/1 vectors v (fix all coordinates but one where d is nonzero), so k rounds miss with probability ≤ 2^(−k); over F_q with v uniform in a set S the bound per round is 1/|S|:

```python
import random

rng = random.Random(7)
n = 60
A = [[rng.randint(-99, 99) for _ in range(n)] for _ in range(n)]
B = [[rng.randint(-99, 99) for _ in range(n)] for _ in range(n)]
C = [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]

def matvec(M, v):
    return [sum(a * b for a, b in zip(row, v)) for row in M]

def freivalds(A, B, C, rounds, rng):
    for _ in range(rounds):
        v = [rng.randint(0, 1) for _ in range(len(C))]
        if matvec(A, matvec(B, v)) != matvec(C, v):
            return False          # a definite disproof: v is the witness
    return True                   # "equal" with error probability <= 2**-rounds

assert freivalds(A, B, C, 30, rng)
C[17][42] += 1                    # one corrupted entry
assert not freivalds(A, B, C, 30, rng)
```

Early termination made safe by an exact check (solve over Q by CRT + rational reconstruction):

```python
from fractions import Fraction
from math import isqrt
from sympy import Matrix, nextprime

A = Matrix([[3, 1, 4, 1], [5, 9, 2, 6], [5, 3, 5, 8], [9, 7, 9, 3]])
b = Matrix([2, 7, 1, 8])

def ratrecon(a, m):
    bound = isqrt(m // 2)
    r0, r1, s0, s1 = m, a % m, 0, 1
    while r1 > bound:
        q = r0 // r1
        r0, r1, s0, s1 = r1, r0 - q * r1, s1, s0 - q * s1
    if s1 == 0 or abs(s1) > bound:
        return None
    return Fraction(r1, s1)

res, mod, p, prev = None, 1, 10**4, None
while True:                                   # stop when the reconstruction repeats: Monte Carlo
    p = nextprime(p)
    xp = A.inv_mod(p) * b % p
    res = xp if res is None else Matrix([r + mod * ((x - r) * pow(mod, -1, p) % p) for r, x in zip(res, xp)])
    mod *= p
    guess = [ratrecon(int(r), mod) for r in res]
    if None not in guess and guess == prev:
        break
    prev = guess
x = Matrix(guess)
assert A * x == b                             # exact substitution turns the stop into a proof
assert x == A.LUsolve(b)
```

## Certificates for linear algebra

| Claim | Certificate | Check cost |
|---|---|---|
| rank A ≥ r | an r×r minor nonzero mod some prime p (nonzero mod p implies nonzero over Q) | one det mod p |
| rank A ≤ r | n − r vectors in the kernel, linearly independent, verified exactly | mat-vec products |
| det A = d | CRT with Hadamard stop; or d·A⁻¹ integral with A·(adj) = d·I | one exact product |
| A x = b solvable / unsolvable | x with A x = b; or y with yA = 0, y·b ≠ 0 | one product |
| Smith form D | unimodular U, V with U A V = D (check det U, det V = ±1 and divisibility chain) | two products, two dets |
| A·B = C | Freivalds (probabilistic, stated error) or full product | O(n²) per round |

A rank drop mod p proves nothing over Q; a rank computed mod one prime is a lower bound only when witnessed by a nonzero minor.

## Before launching

- Estimate: time the computation at sizes n, 2n, 4n and fit the exponent; for multimodular jobs time one prime and multiply by ⌈log₂(2B)/61⌉ primes. A Groebner basis has no reliable a priori estimate: run with `-g 1` (msolve leading monomials) or in characteristic p first; the mod-p time and degree of regularity predict the Q run.
- Choose the ring: explore in GF(p) or with random specialization of parameters; use `ZZ`/`QQ` polynomial rings (FLINT/Singular kernels), never the symbolic ring; use a number field instead of `QQbar` when the field is known; sparse representations for sparse inputs.
- Checkpoint: multimodular computations are embarrassingly parallel and restartable; store (p, image) per prime in a text file and combine at the end. For long single runs, PARI `writebin`, Sage `save`, GAP `PrintTo` of intermediate data (see `running-and-scripting`); none of these systems checkpoint a running process.
- Record the bound used for the stop in the receipt: "CRT to 2H, H = Hadamard" is a proof; "stable for 3 primes" is not.
