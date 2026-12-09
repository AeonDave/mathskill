# Cryptanalysis patterns in Sage

Each block ran with `sage file.sage` on SageMath 10.10 in about a second, on toy sizes chosen for that. The mathematics (bounds, parameter choices, when an attack applies) belongs to `math-lattice-cryptanalysis`, `math-public-key-cryptanalysis`, `math-elliptic-curve-cryptography` and `math-symmetric-cryptanalysis`; this file owns the Sage constructions.

## Technique map

| Pattern | Sage pieces | Scaling note |
|---|---|---|
| Rotate/XOR algebra on n-bit words | `PolynomialRing(GF(2))`, `quotient(z^n+1)`, `factor`, int↔bit-polynomial helpers | `z^n+1 = (z+1)^n` for n a power of 2, so `1+z^r` is never invertible; solve by divisibility, `gcd` or linear algebra over `GF(2)` |
| Curve orders over GF(p) and GF(p^3), logs on lifted points | `EllipticCurve(GF(p),[a,b])`, `E.order()`, `E.base_extend(GF(p^3,'u'))`, `E3(P)`, `Q.log(P)` | `E.order()` counts points through PARI; `log` costs sqrt of the largest prime of the point order |
| Truncated or stereotyped values, univariate | `PolynomialRing(Zmod(N))`, `f.small_roots(X=, beta=)` | for an unknown factor p ≥ N^beta, set `beta` (0.5 for a balanced RSA prime) and make `f` monic |
| Two equations, three unknowns | `polygens(F,'x,e1,e2')` or `PolynomialRing(ZZ,'x,e1,e2')`, `g1.sylvester_matrix(g2, x).det()` = `resultant` | then a bivariate small-root step: not in Sage; [defund/coppersmith](https://github.com/defund/coppersmith) provides `small_roots(f, bounds, m, d)` but calls the removed `coefficient_matrix()`: replace with `coefficients_monomials()` |
| Partial information, hidden number | `identity_matrix`, `zero_matrix`, `augment`, `stack`, `vector(QQ, ...)`, `L.LLL()`; a scaling weight such as `next_prime(2^k)` or `B/p` | success needs the target norm below the Gaussian heuristic of the lattice; past ~60 dimensions use `BKZ` or fpylll |
| Shamir shares | `PolynomialRing(GF(p),'x').lagrange_polynomial(points)`, constant term | k shares of a degree k-1 polynomial; extra shares detect corruption |
| EC-LCG or nonlinear PRNG state | `Sequence(polys, R)`, `F.coefficients_monomials()`, `change_ring(ZZ)`, `block_matrix`, `identity_matrix`, `zero_matrix`, `LLL` | linearize monomials, put the modulus rows below, weight unknown-size columns |

## Rotation and XOR over GF(2)

```sage
n = 128
P.<z> = PolynomialRing(GF(2))
assert z^n + 1 == (z + 1)^n and list((z^n + 1).factor()) == [(z + 1, n)]
Q.<zb> = P.quotient(z^n + 1)
to_poly = lambda v: Q(P(ZZ(v).digits(2)))
to_int = lambda f: ZZ(f.lift().list(), 2)
rotl = lambda v, r: ((v << r) | (v >> (n - r))) & (2^n - 1)
v = ZZ.random_element(2^n); r = 37
assert to_poly(rotl(v, r)) == zb^r * to_poly(v) and to_int(to_poly(v)) == v
y = v.__xor__(rotl(v, r))                       # y = v XOR rotl(v, r)
assert to_poly(y) == to_poly(v) * (1 + zb^r)
assert [s for s in range(1, n) if to_poly(v) * (1 + zb^s) == to_poly(y)] == [r]
```

## Curve orders over an extension and logs on lifted points

```sage
p = 1000003
E = EllipticCurve(GF(p), [3, 7])
t = p + 1 - E.order()
E3 = E.base_extend(GF(p^3, 'u'))
assert E3.order() == p^3 + 1 - (t^3 - 3*p*t)    # Frobenius trace recurrence
P = E.random_point(); Q = 4321 * P
assert E3(Q).log(E3(P)) == 4321 % P.order()
R.<x> = PolynomialRing(GF(next_prime(2^127)))
f = R([12345, 678, 91011])
assert R.lagrange_polynomial([(i, f(i)) for i in (2, 5, 9)])[0] == 12345   # Shamir
```

## Coppersmith and Sylvester elimination

```sage
set_random_seed(1)
p = random_prime(2^256, lbound=2^255); q = random_prime(2^256, lbound=2^255)
N = p*q; e = 3
m = (2^400 + 0xC0FFEE) * 2^48 + 0xBEEF12345        # 48 unknown low bits
c = power_mod(m, e, N)
known = m - m % 2^48
x = PolynomialRing(Zmod(N), 'x').gen()
roots = ((known + x)^e - c).small_roots(X=2^48, beta=1)
assert known + roots[0] == m
S.<X, e1, e2> = PolynomialRing(ZZ)
g1 = (X + e1)^2 - 17; g2 = (X + e2)^3 - 5
h = g1.sylvester_matrix(g2, X).det()
assert h == g1.resultant(g2, X) and X not in h.variables()
```

Real sizes: for a monic degree-e polynomial the reachable root size is about N^(1/e) (about 680 bits for e = 3 and a 2048-bit N); near the bound, lower `epsilon` (bigger lattice) instead of concluding there is no root.

## Hidden-number lattice

```sage
set_random_seed(2)
p = next_prime(2^127); n = 6; B = 2^40            # b_i = a_i*x + e_i mod p, 0 <= e_i < B
x = ZZ.random_element(p)
a = [ZZ.random_element(p) for _ in range(n)]
b = [(ai*x + ZZ.random_element(B)) % p for ai in a]
top = (p * identity_matrix(QQ, n)).augment(zero_matrix(QQ, n, 2))
ra = matrix(QQ, 1, n, a).augment(matrix(QQ, [[B/p, 0]]))
rb = matrix(QQ, 1, n, b).augment(matrix(QQ, [[0, B]]))
L = (p * top.stack(ra).stack(rb)).change_ring(ZZ)  # clear the denominator before LLL
cands = [(row[n] // B * sign(-row[-1])) % p for row in L.LLL() if abs(row[-1]) == p*B]
assert x in cands
```

## Linearization matrix

```sage
p = 10007
R.<u, v> = PolynomialRing(GF(p))
F = Sequence([u*v + 3*u - 1, 2*u^2 + v + 5], R)
A, mons = F.coefficients_monomials()               # A * mons == vector(F)
assert A * mons == vector(F) and mons.list() == [u^2, u*v, u, v, 1]
AZ = A.change_ring(ZZ); k, m = AZ.dimensions()
L = block_matrix(ZZ, [[AZ.transpose(), identity_matrix(ZZ, m)],
                      [p * identity_matrix(ZZ, k), zero_matrix(ZZ, k, m)]])
assert L.dimensions() == (m + k, k + m) and L.LLL().rank() == L.rank()
```

## Design patterns

1. Pick the field or ring first (`GF(p)`, `GF(2^n, modulus=...)`, `Zmod(N)`, `ZZ`) and build every unknown as a generator of it; substitute numbers late.
2. Keep unknowns symbolic in a polynomial ring until the system is final; `Sequence` collects it for `coefficients_monomials`, `ideal`, `groebner_basis`.
3. Eliminate before searching: `resultant`/`sylvester_matrix`, Groebner elimination orders, or `I.elimination_ideal([vars])`.
4. Bounded noise, truncation or small unknowns go to a lattice: weight columns by the bounds, lift with `change_ring(ZZ)` (centered when signed), reduce, read candidates.
5. Separate transport, math and adapter: input parsing and network I/O in plain Python, the Sage block takes and returns `int`/`bytes`, an adapter formats the answer (decimal, hex point, `p,e` pairs).

## Reliability checklist

- Print `parent(...)` of every intermediate that crosses a boundary; `GF(p)` versus `Zmod(N)` versus `ZZ` versus `QQ` errors are silent.
- State the small-root assumption numerically (unknown bits, `X`, `beta`) and replay each candidate in the original equations, not the derived ones.
- Assert after each stage so a wrong branch fails at once; test the whole pipeline on a self-generated instance with known secret first.
- Make conversions explicit at the boundary: `int`, `Integer`, field element, bytes with length and endianness ([parents-coercion-and-trust](parents-coercion-and-trust.md)).
- Fix seeds (`set_random_seed`) when random points or primes enter the attack, so a failed run reproduces.

## Counting Sage usage in a corpus

A file mentions `sage` far more often than it uses Sage. Count it as Sage-powered only if it has `from sage.all import`/`import sage.all`, is a `.sage` file or loads one, or calls Sage-only constructors (`GF(`, `Zmod(`, `EllipticCurve(`, `PolynomialRing(`, `.LLL(`, `.small_roots(`, `Sequence(`). Strings in comments, CTF write-up prose and `sagemath` in a Dockerfile are false positives.
