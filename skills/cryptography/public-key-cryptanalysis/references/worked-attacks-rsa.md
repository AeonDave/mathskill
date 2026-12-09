# Worked RSA attacks

Each Python block runs alone (SymPy 1.14, Python 3.14), builds its own instance, checks the result on that instance; only some blocks include a negative case. Instances are sized to finish in seconds; the scaling line says what changes at real sizes. Hypotheses and sources are in [rsa-attacks.md](rsa-attacks.md).

## Wiener: small d from the convergents of e/N

```python
import random
from math import gcd, isqrt
from sympy import randprime, integer_nthroot

def wiener(N, e):
    a, b, k0, d0, k1, d1 = e, N, 0, 1, 1, 0
    while b:
        t, a, b = a // b, b, a % b
        k0, d0, k1, d1 = k1, d1, t * k1 + k0, t * d1 + d0      # k1/d1: next convergent of e/N
        if k1 and (e * d1 - 1) % k1 == 0:
            s = N - (e * d1 - 1) // k1 + 1                    # candidate p + q
            r = isqrt(max(s * s - 4 * N, 0))
            if r * r == s * s - 4 * N:
                return d1, (s + r) // 2, (s - r) // 2

def key(dbits):
    while True:
        q = randprime(2**255, 2**256); p = randprime(q + 1, 2 * q)   # q < p < 2q
        d = random.getrandbits(dbits) | 1 << (dbits - 1) | 1
        if gcd(d, (p - 1) * (q - 1)) == 1:
            return p * q, pow(d, -1, (p - 1) * (q - 1)), d, p

random.seed(1)
N, e, d, p = key(125)
assert 3 * d < integer_nthroot(N, 4)[0] and wiener(N, e) == (d, p, N // p)
N, e, d, p = key(140)                                         # d ~ N^0.27: beyond Wiener, inside Boneh-Durfee
assert wiener(N, e) is None
```

Scaling: O(log N) convergents, each one exact division and one square root; a 4096-bit key takes milliseconds. A `None` records a miss on that instance, not a converse to Wiener's theorem; the block does not run or certify a lattice attack.

## Håstad broadcast: CRT, then an exact integer root

```python
import random
from math import gcd
from sympy import randprime, integer_nthroot
from sympy.ntheory.modular import crt

random.seed(2)
def modulus(e):
    while True:
        p, q = randprime(2**511, 2**512), randprime(2**511, 2**512)
        if gcd(e, (p - 1) * (q - 1)) == 1: return p * q

e = 3
Ns = [modulus(e) for _ in range(e)]
m = random.randrange(min(Ns) >> 8, min(Ns))                   # full size, unpadded, the same for every recipient
x, _ = crt(Ns, [pow(m, e, N) for N in Ns])                    # equals m^e over the integers because m^e < N1*N2*N3
root, exact = integer_nthroot(int(x), e)
assert exact and root == m
x2, _ = crt(Ns[:2], [pow(m, e, N) for N in Ns[:2]])           # e - 1 ciphertexts: m^e exceeds the product
assert not integer_nthroot(int(x2), e)[1]
x3, _ = crt(Ns, [pow(m + i + 1, e, N) for i, N in enumerate(Ns)])   # per-recipient known offset: plain CRT fails
assert not integer_nthroot(int(x3), e)[1]
```

Scaling: e ciphertexts and one e-th root of an e·n-bit integer; e = 65537 needs 65537 recipients of the same unpadded message. Known per-recipient padding needs Coppersmith with more than e·deg(pad) ciphertexts. Always test `exact`: a rounded root is a wrong plaintext.

## Franklin–Reiter: gcd of two polynomials modulo N

```python
import random
from sympy import randprime

random.seed(3)
N, e = randprime(2**255, 2**256) * randprime(2**255, 2**256), 17

def pmod(f, g):                      # coefficient lists, low degree first; pow(.., -1, N) raises ValueError
    f, inv = f[:], pow(g[-1], -1, N)  # exactly when a leading coefficient shares a factor with N
    while len(f) >= len(g):
        c, s = f[-1] * inv % N, len(f) - len(g)
        f = [(a - c * g[i - s]) % N if i >= s else a for i, a in enumerate(f)]
        while f and f[-1] == 0: f.pop()
    return f

def pgcd(f, g):
    while g: f, g = g, pmod(f, g)
    return [a * pow(f[-1], -1, N) % N for a in f]

def shifted_power(a, b, c):          # (a*x + b)^e - c
    f = [1]
    for _ in range(e):
        f = [((f[i - 1] * a if i else 0) + (f[i] * b if i < len(f) else 0)) % N for i in range(len(f) + 1)]
    return [(f[0] - c) % N] + f[1:]

m2, a, b = random.randrange(N), 1, 2**64 + 12345               # public relation m1 = a*m2 + b
c1, c2 = pow(a * m2 + b, e, N), pow(m2, e, N)
g = pgcd(shifted_power(a, b, c1), shifted_power(1, 0, c2))
assert len(g) == 2 and (-g[0]) % N == m2                      # the gcd is x - m2
```

Scaling: this Euclid is O(e²) multiplications modulo N, fine to e of a few thousand; e = 65537 needs a half-gcd. In Sage 10.10 `f.gcd(g)` over `Zmod(N)[x]` can raise `NotImplementedError` for large composite N (not all composite N): write the loop `f, g = g, f % g.monic()`.

**Short pad (Sage 10.10 fragment; the instance and run parameters are not included).** Two encryptions of the same message with unknown k-bit random pads, e = 3, 1024-bit N. `resultant` refuses `Zmod(N)`, so eliminate over ℤ and reduce.

```sage fragment
S.<X, Y> = ZZ[]; R.<x> = Zmod(N)[]
h = (X^3 - c1).resultant((X + Y)^3 - c2, X).univariate_polynomial().change_ring(Zmod(N)).monic()
roots = h.small_roots(X=2^k, beta=1, epsilon=eps)            # degree 9; the root is r2 - r1, returned mod N
def pgcd(f, g):
    while g: f, g = g, f % g.monic()
    return f.monic()
for d in roots: print(pgcd(x^3 - c1, (x + d)^3 - c2).degree())
```

Reported timings for the original instance, not output of the fragment by itself: `k=80, eps=1/40`: one root in 0.6 s, gcd of degree 1, message recovered. `k=100, eps=1/80`: one root in 10.2 s, recovered. The limit is 113 bits (n/9); the default `epsilon` returns nothing at this degree.

## Batch GCD with a product tree and a remainder tree

```python
import random
from math import gcd, prod
from sympy import randprime

random.seed(4)
P = [randprime(2**127, 2**128) for _ in range(204)]
Ns = [P[2 * i] * P[2 * i + 1] for i in range(100)]            # independent keys
Ns += [P[0] * P[200], P[201] * P[202], P[201] * P[203]]       # a prime of Ns[0] reused; one shared pair
Ns += [P[2] * P[5]]                                           # both of its primes occur in other keys

def batch_gcd(Ns):
    tree = [Ns]
    while len(tree[-1]) > 1:
        tree.append([prod(tree[-1][i:i + 2]) for i in range(0, len(tree[-1]), 2)])
    rem = tree.pop()                                          # [product of everything]
    for level in reversed(tree):
        rem = [rem[i // 2] % (n * n) for i, n in enumerate(level)]
    return [gcd(n, r // n) for n, r in zip(Ns, rem)]

g = batch_gcd(Ns)
assert g == [gcd(n, prod(Ns) // n) for n in Ns]               # agrees with the quadratic definition
hit = {i: v for i, v in enumerate(g) if v > 1}
assert set(hit) == {0, 1, 2, 100, 101, 102, 103} and hit[0] == P[0] and hit[101] == hit[102] == P[201]
assert hit[103] == Ns[103] and gcd(Ns[103], Ns[1]) == P[2]    # "gcd = N" is a hit: split it pairwise
```

Scaling: quasi-linear in the total bit length. Memory is the constraint: every tree level is as large as the input, so millions of keys need levels on disk or a split into batches with cross terms. New keys can be tested against a stored product.

## Fermat: close primes

```python
import random
from math import isqrt
from sympy import nextprime

def fermat(N, limit):
    a = isqrt(N - 1) + 1
    for steps in range(limit):
        b = isqrt(a * a - N)
        if b * b == a * a - N: return a - b, a + b, steps
        a += 1

random.seed(5)
p = nextprime(random.getrandbits(512) | 1 << 511)
q = nextprime(p + (random.getrandbits(266) | 1 << 265))       # |p - q| ~ 2^10 * N^(1/4)
x, y, steps = fermat(p * q, 10**6)
assert (x, y) == (p, q) and abs(steps - (q - p)**2 // (8 * isqrt(p * q))) <= 2 and 2**16 < steps < 2**19
assert fermat(p * nextprime(p + 2**280), 10**4) is None       # 2^24 * N^(1/4) apart would take about 2^45 steps
```

Scaling: steps ≈ (p−q)²/(8√N), each one square root of an n-bit number. The step count depends only on the gap measured against N^{1/4}.

## CRT fault: one faulty signature

```python
import random
from math import gcd
from sympy import randprime

random.seed(8)
p, q = randprime(2**511, 2**512), randprime(2**511, 2**512)
N, e = p * q, 65537
d = pow(e, -1, (p - 1) * (q - 1))

def sign_crt(m, flip=None):
    sp, sq = pow(m, d % (p - 1), p), pow(m, d % (q - 1), q)
    if flip is not None: sp ^= 1 << flip                      # any error confined to the mod-p half
    return (sq + q * ((sp - sq) * pow(q, -1, p) % p)) % N

m = random.randrange(N)                                       # padded message representative
s, bad = sign_crt(m), sign_crt(m, flip=100)
assert pow(s, e, N) == m and pow(bad, e, N) != m
assert gcd(pow(bad, e, N) - m, N) == q                        # one faulty signature and the known m
assert gcd(s - bad, N) == q                                   # or a correct and a faulty one, m unknown
```

Scaling: one exponentiation and one gcd at any size. The same check `pow(s, e, N) == m` before release is the countermeasure.

## Further checks

```python
import hashlib, random
from math import gcd, prod, log2
from sympy import integer_nthroot, prime, isprime, n_order, randprime, factorint
from sympy.ntheory.residue_ntheory import discrete_log

random.seed(11)
# 1. e = 3 forgery against a verifier that ignores bytes after the hash: an integer cube, no modulus needed.
head = b"\x00\x01\xff\x00" + bytes.fromhex("3031300d060960864801650304020105000420") + hashlib.sha256(b"msg").digest()
def forge(nbytes):
    s = integer_nthroot(int.from_bytes(head + bytes(nbytes - len(head)), "big"), 3)[0] + 1
    return s if (s**3).to_bytes(nbytes, "big").startswith(head) else None
assert forge(256) and forge(162) and forge(161) is None       # 440 prefix bits: possible from 3*440 - 25 = 1295 bits

# 2. ROCA fingerprint: N mod r lies in <65537> for every prime r | M (necessary; the paper tests the log mod M).
rs = [prime(i) for i in range(2, 40)]; M = 2 * prod(rs)       # P_39#, key sizes 512..960
order = n_order(65537, M)
assert max(factorint(order)) == 83 and round(log2(order), 2) == 61.09
fingerprint = lambda N: all(pow(N % r, n_order(65537, r), r) == 1 for r in rs)
def roca_prime():
    while True:
        p = random.getrandbits(37) * M + pow(65537, random.randrange(order), M)
        if isprime(p): return p
Nr = roca_prime() * roca_prime()
assert fingerprint(Nr) and pow(65537, discrete_log(M, Nr % M, 65537), M) == Nr % M   # the paper's exact test
assert not any(fingerprint(randprime(2**255, 2**256) * randprime(2**255, 2**256)) for _ in range(100))

# 3. Any (e, d) factors N; the same m under coprime exponents and one modulus is public.
p, q = randprime(2**255, 2**256), randprime(2**255, 2**256); N, phi = p * q, (p - 1) * (q - 1)
t = 65537 * pow(65537, -1, phi) - 1
while True:
    x = pow(random.randrange(2, N), t >> ((t & -t).bit_length() - 1), N)
    while x not in (1, N - 1) and pow(x, 2, N) != 1: x = pow(x, 2, N)
    if x not in (1, N - 1): break
assert gcd(x - 1, N) in (p, q)
m, e1, e2 = random.randrange(N), 65537, 257
u = pow(e1, -1, e2); v = (u * e1 - 1) // e2                    # u*e1 - v*e2 = 1
assert pow(pow(m, e1, N), u, N) * pow(pow(m, e2, N), -v, N) % N == m
```

Among uniformly random units mod M, the per-prime ROCA test accepts a fraction ≈2^−27.8 (product of ord_r(65537)/(r−1)). This is a model frequency, not a measured false-positive rate on deployed keys. The paper's full test is stricter. Smooth p − 1, real run with GMP-ECM 7.0.7 on a 1041-bit N whose p − 1 has only prime factors below 2^20: `echo N | ecm -pm1 1100000` printed `Found prime factor of 159 digits` after a 0.6 s step 1 and exited with status 14; with `B1=1e5` it found nothing and exited 0, because several factors of p − 1 exceed B1.
