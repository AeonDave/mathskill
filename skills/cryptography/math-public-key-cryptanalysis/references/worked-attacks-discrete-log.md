# Worked attacks on discrete-log schemes

Each Python block runs alone (SymPy 1.14, Python 3.14), builds its own instance and asserts the recovered secret or the accepted forgery. Hypotheses and sources are in [discrete-log-attacks.md](discrete-log-attacks.md).

## Pohlig–Hellman on a smooth group order

```python
import random
from math import isqrt, prod
from sympy import isprime, primerange, factorint
from sympy.ntheory.modular import crt
from sympy.ntheory.residue_ntheory import discrete_log

random.seed(6)
small, mid = list(primerange(3, 2000)), list(primerange(2**18, 2**20))
while True:                                                   # about 500-bit p, p-1 = 2 * (primes below 2^20)
    p = 2 * prod(random.choices(small, k=40) + random.choices(mid, k=6)) + 1
    if isprime(p): break
F = factorint(p - 1)                                          # the factorization is the whole attack
g = next(a for a in range(2, 100) if all(pow(a, (p - 1) // r, p) != 1 for r in F))

def bsgs(g, h, r):                                            # log in a subgroup of prime order r: O(sqrt r)
    m, table, acc = isqrt(r) + 1, {}, 1
    for j in range(m): table.setdefault(acc, j); acc = acc * g % p
    step = pow(g, -m, p)
    for i in range(m + 1):
        if h in table: return (i * m + table[h]) % r
        h = h * step % p

def pohlig_hellman(g, h, F):
    n, res, mods = prod(r**k for r, k in F.items()), [], []
    for r, k in F.items():
        gr, x = pow(g, n // r, p), 0
        for j in range(k):                                    # r-adic digits of x mod r^k
            x += bsgs(gr, pow(h * pow(g, -x, p) % p, n // r**(j + 1), p), r) * r**j
        res.append(x); mods.append(r**k)
    return int(crt(mods, res)[0])

x = random.randrange(p - 1)
assert pohlig_hellman(g, pow(g, x, p), F) == x == discrete_log(p, pow(g, x, p), g)
assert max(F).bit_length() == 20 and p.bit_length() > 480
```

Scaling: Σ e_i·√r_i group operations, so the cost is set by the largest prime factor r of ord(g) alone, whatever the size of p; compare √r with the NFS cost for the field before choosing. SymPy's `discrete_log(p, h, g)` factors the group order itself with `factorint` and applies Pohlig–Hellman when the order is composite. PARI 2.17, real runs: `znlog(h, g, [p-1, factor(p-1)])` on a 528-bit p with 20-bit-smooth p − 1 returned in 22 ms; on a 61-bit prime-order subgroup of a 123-bit field `znlog(h, g, q)` aborted with `the PARI stack overflows` at the default stack while `gp` still exited with status 0, and took 23 s once `parisizemax` was set (flags in `math-number-theory`). Check `g^x == h` yourself after every run.

## Short exponent: kangaroo

```python
import random
from math import isqrt
from sympy import isprime, randprime

random.seed(14)
q = randprime(2**255, 2**256)                                 # prime-order subgroup: nothing for Pohlig-Hellman
while True:
    p = 2 * q * random.getrandbits(255) + 1
    if isprime(p): break
g, w = pow(3, (p - 1) // q, p), 2**32                         # exponent known to lie in [0, w)
x = random.randrange(w); h = pow(g, x, p)

k = w.bit_length() // 2 + 1                                   # jump set 2^0 .. 2^(k-1), mean about sqrt(w)/2
jump = [(1 << i, pow(g, 1 << i, p)) for i in range(k)]
def attempt(salt):                                            # the salt changes the pseudorandom walk
    tame, dist = pow(g, w, p), 0                              # tame kangaroo starts at g^w and sets one trap
    for _ in range(4 * isqrt(w)):
        s, gs = jump[(tame + salt) % k]; tame, dist = tame * gs % p, dist + s
    wild, d = h, 0                                            # wild kangaroo starts at h = g^x
    while wild != tame and d <= w + dist:
        s, gs = jump[(wild + salt) % k]; wild, d = wild * gs % p, d + s
    return w + dist - d if wild == tame else None             # x + d = w + dist

found = next(v for v in map(attempt, range(20)) if v is not None)
assert found == x
```

Scaling: this one-trap version costs about 10·√w multiplications per attempt and misses the trap with small probability, hence the retry with another walk. The distinguished-point versions reach 2·√w and parallelize linearly. A 2048-bit p does not help: only the interval width counts. If ord(g) has a smooth part z, first get x mod z by Pohlig–Hellman and run the kangaroo on x = x₀ + z·t.

## Small-subgroup confinement against a static exponent

```python
import random, hashlib
from math import prod
from sympy import isprime, randprime, primerange
from sympy.ntheory.modular import crt

random.seed(7)
q, pool = randprime(2**63, 2**64), list(primerange(2**9, 2**12))
while True:                                                   # DSA-type prime: p - 1 = 2 q r_1 ... r_44
    rs = random.sample(pool, 44); p = 2 * q * prod(rs) + 1
    if isprime(p): break
x = random.randrange(1, q)                                    # static secret, reused across exchanges
tag = lambda v: hashlib.sha256(str(v).encode()).digest()
oracle = lambda y: tag(pow(y, x, p))                          # key confirmation; the victim never checks y^q == 1

res, mods = [], []
for r in rs:
    if prod(mods) > q: break
    y = 1
    while y == 1: y = pow(random.randrange(2, p - 1), (p - 1) // r, p)   # element of order r
    t, acc, k = oracle(y), 1, 0
    while tag(acc) != t: acc, k = acc * y % p, k + 1          # at most r offline trials
    res.append(k); mods.append(r)
assert int(crt(mods, res)[0]) == x and len(mods) <= 8        # 64 bits of x from at most 8 queries
```

Scaling: one query and at most r hash trials per small prime r of the cofactor. When the product of the usable r stays below q, the remainder of x is a kangaroo problem of width q/∏r. Against a safe prime only r = 2 exists and the attack yields one bit.

## DSA: related nonces

```python
import random, hashlib
from sympy import randprime, isprime

random.seed(9)
q = randprime(2**159, 2**160)
while True:
    p = 2 * q * random.getrandbits(350) + 1
    if isprime(p): break
g = pow(2, (p - 1) // q, p); x = random.randrange(1, q)
H = lambda m: int.from_bytes(hashlib.sha256(m).digest(), "big") % q
def sign(m, k):
    r = pow(g, k, p) % q
    return r, pow(k, -1, q) * (H(m) + x * r) % q

k, a, b = random.randrange(1, q), 6364136223846793005, 1442695040888963407
(r1, s1), (r2, s2), (r3, s3) = sign(b"m1", k), sign(b"m2", (a * k + b) % q), sign(b"m3", k)
h1, h2, h3 = H(b"m1"), H(b"m2"), H(b"m3")
# s1*k - r1*x = h1 and (s2*a)*k - r2*x = h2 - s2*b: Cramer's rule modulo q
det = (r1 * s2 * a - s1 * r2) % q
k_rec = (r1 * (h2 - s2 * b) - h1 * r2) * pow(det, -1, q) % q
assert (k_rec, (s1 * k_rec - h1) * pow(r1, -1, q) % q) == (k, x)
assert r3 == r1 and (h1 - h3) * pow(s1 - s3, -1, q) % q == k  # plain reuse shows as a repeated r
```

Scaling: constant work at any size, and identical for ECDSA with the curve order in place of q. j signatures with nonces linked by known affine maps give j equations in two unknowns. Unknown multipliers, truncated outputs or biased nonces are lattice problems: `math-lattice-cryptanalysis`.

## ElGamal signature forgery for generator 2

```python
import random
from sympy import isprime, randprime

random.seed(10)
while True:                                                   # p = 4q + 1 = 5 mod 8, so 2 is a non-residue
    q = randprime(2**254, 2**255); p = 4 * q + 1
    if isprime(p) and pow(2, 2 * q, p) != 1 and pow(2, 4, p) != 1: break   # ord(2) = p - 1
g, x = 2, random.randrange(2, p - 1)
y = pow(g, x, p)                                              # the forger sees only y
verify = lambda h, r, s: 0 < r < p and pow(g, h, p) == pow(y, r, p) * pow(r, s, p) % p

h = random.randrange(p - 1)                                   # hash of any message
w, t = (p - 1) // 2, (p - 3) // 2
z = 0 if pow(y, w, p) == 1 else 1                             # x mod 2: a discrete log in the subgroup of order 2
r = w                                                         # r = (p-1)/g, and r^t = g because p = 1 mod 4
s = t * (h - w * z) % (p - 1)
assert pow(r, t, p) == g and verify(h, r, s)
p3 = next(n for n in range(10**6 + 3, 10**7, 8) if isprime(n))             # p = 3 mod 8: 2 is still a non-residue
assert pow((p3 - 1) // 2, (p3 - 3) // 2, p3) == p3 - 2        # but t is even and r^t = -2: this t fails
```

Scaling: two exponentiations at any size; for a smooth generator g > 2 dividing p − 1 the only extra work is a discrete log in a subgroup of order g. The forged r equals (p − 1)/g, so it is divisible by the large prime factor of p − 1, which is what a hardened verifier rejects.
