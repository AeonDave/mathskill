# Audit a small-root claim

## Identify the modulus before quoting the exponent

| Stated problem | Applicable result and boundary |
|---|---|
| Monic univariate f of fixed degree D over ℤ/Nℤ | Coppersmith's full-modulus exponent is 1/D. A direct construction targets a box of order N^(1/D−ε) for ε>0; the endpoint N^(1/D) is obtained with additional work, not by setting ε=0. Distinguish the all-roots theorem from one implementation with one chosen dimension. [Coppersmith (2001), §2](https://cr.yp.to/bib/2001/coppersmith.pdf) |
| Root only modulo b dividing N with b≥N^β | The exponent in the usual univariate construction is β²/D, **not** β/D. β is a lower bound on divisor size, not the known fraction of key bits. With β<1 an accepted root need not vanish modulo N. [Sage, dense NTL polynomial `small_roots`](https://doc.sagemath.org/html/en/reference/polynomial_rings/sage/rings/polynomial/polynomial_modn_dense_ntl.html) |
| Irreducible bivariate **integer** equation F(x,y)=0 | Let D bound each variable's degree separately, W=max |Fᵢⱼ|XⁱYʲ. Coppersmith's condition XY<W^(2/(3D)) permits finding all roots in the box for fixed D; Coron's simpler theorem uses slack in the exponent. Replacing exact equality by a congruence invalidates this theorem. [Coron (2004), Theorems 2 and 4, §5](http://www.crypto-uni.lu/jscoron/publications/bivariate.pdf) |
| Several unknowns in a modular equation | Jochemsz–May select polynomial multiples according to the monomial support; Herrmann–May linearize selected products and retain their defining relations. Determinant estimates concern short *coefficient vectors*. The next step, obtaining enough equations that isolate the root, is not guaranteed by rank. [Jochemsz–May (2006), §2 with Assumption 1](https://doi.org/10.1007/11935230_18); [analysis of Herrmann–May](https://www.nature.com/articles/s41598-025-10019-9) |

**Where the lifting proof lives.** Let g have w nonzero coefficients, X>0 and |r|≤X. If g(r)≡0 mod M and √w ‖coeff(g(Xx))‖₂ < M, then g(r)=0 over ℤ: Cauchy–Schwarz bounds the absolute value strictly below the modulus. The modular premise and the strict norm inequality are separate obligations. For a modulus power use that same power on *both* sides. Failure of the inequality proves nothing about whether g(r)=0. [Howgrave–Graham argument as presented by Coppersmith, §1 with Remarks 2–3](https://cr.yp.to/bib/2001/coppersmith.pdf)

**Check the lemma independently of search.** Here a public quadratic modulo 11·13 has two signed roots in the stated box. For the larger box the same sufficient certificate no longer fires; the old roots do not disappear.

```python
from flint import fmpz_poly

N = 11 * 13
f = fmpz_poly([N - 9, 0, 1])
g = fmpz_poly([-9, 0, 1])
assert f - g == fmpz_poly([N])  # supplies the modular premise
for X in (4, 12):
    a = [int(c) * X**i for i, c in enumerate(g.coeffs()) if c]
    certified = len(a) * sum(v*v for v in a) < N*N
    roots = [r for r in range(-X, X + 1) if int(f(r)) % N == 0]
    assert all(int(g(r)) == 0 for r in roots)
    assert (certified, roots) == (X == 4, [-3, 3])
    print(X, certified, roots)
```

Expected: `4 True [-3, 3]` and `12 False [-3, 3]`. Exhaustion proves completeness **in these boxes**; the lift inequality supplies a different implication. The same check needs only integer evaluation without FLINT.

**Recover a planted root and test it in the original congruence.** A 200-bit toy modulus is generated inside; `m` is the multiplicity and `t` the number of extra shifts. The norm assertion is the lemma's hypothesis for the reduced row, so the example fails when reduction does not deliver it: without `.lll()`, or with X=2^70>N^(1/3), that assertion raises.

```python
from random import Random
from flint import fmpz_mat, fmpz_poly
from sympy import nextprime

rng = Random(7)
p, q = (nextprime(rng.getrandbits(100) | 1 << 99) for _ in range(2))
N, d, X = p * q, 3, 2**40                 # X = N^0.2 < N^(1/3)
pad, r = rng.randrange(N), rng.randrange(-X, X)
f = fmpz_poly([pad, 1])**d
f -= int(f(r)) % N                        # monic, f(r) = 0 mod N; r is not used below until the check
m, t, x = 2, 2, fmpz_poly([0, 1])
G = [x**j * N**(m - i) * f**i for i in range(m) for j in range(d)] + [x**j * f**m for j in range(t)]
n = len(G)                                # every g in G vanishes mod N^m at a root of f mod N
B = fmpz_mat([[int(g[k]) * X**k for k in range(n)] for g in G])
row = [int(v) for v in B.lll().tolist()[0]]
assert n * sum(v * v for v in row) < N**(2 * m)
h = fmpz_poly([v // X**k for k, v in enumerate(row)])
hits = [int(a) for a, _ in h.roots() if abs(int(a)) <= X and int(f(int(a))) % N == 0]
assert hits == [r]
print(n, N.bit_length(), hits == [r])
```

Expected: `8 200 True`. The modulus in the lemma is N^m, not N.

## Interpret tool and RSA claims

- [Sage interface](https://doc.sagemath.org/html/en/reference/polynomial_rings/sage/rings/polynomial/polynomial_modn_dense_ntl.html) and [implementation, `small_roots`](https://raw.githubusercontent.com/sagemath/sage/develop/src/sage/rings/polynomial/polynomial_modn_dense_ntl.pyx): the NTL path requires monicity (otherwise `ArithmeticError`), 0<β≤1, and defaults to β=1, ε=β/8. Automatic X is ceil(½ N^(β²/D−ε)). Lowering ε increases the multiplicity parameter roughly as β²/(Dε) and thus the dimension; giving a huge explicit X does not upgrade the theorem. Check the signed representative, the intended box and the original modulus/divisor condition. The docstring says roots larger than X may be returned; the source read on 2026-12-09 takes integer roots of the **first** reduced row only, keeps those with |r|≤X and gcd(N, f(r))≥N^β, and returns them as residues modulo N, so a negative root appears as N−|r|. An empty list under arbitrary parameters is not an exclusion certificate.
- [`cuso`, EUROCRYPT 2025 artifact](https://artifacts.iacr.org/eurocrypt/2025/a13/readme.html) automates multivariate small-root search. Preserve the revision and the equations returned, not just a success flag. Existence of an artifact does not establish active maintenance: the [repository metadata](https://api.github.com/repos/keeganryan/cuso) consulted 2026-12-09 reported a last push on 2025-04-22. For elimination, check that the resulting ideal has isolated the candidate; e.g., x and xy are linearly independent as coefficient vectors but their common zeros include the whole line x=0.
- For partial key exposure, specify *which quantity* is partial. High bits of p leave an interval; low bits leave an arithmetic progression within the size range; scattered known bits need not yield either single interval of the same width. For a prime divisor root, verifying a gcd/divisor condition is appropriate; requiring vanishing mod N can reject a correct witness. A bit count for p does not transfer to d or to the CRT residues. [Coppersmith, §5](https://cr.yp.to/bib/2001/coppersmith.pdf); [Sage, unknown-factor example](https://doc.sagemath.org/html/en/reference/polynomial_rings/sage/rings/polynomial/polynomial_modn_dense_ntl.html).
- Distinguish global small d ([Boneh–Durfee](https://crypto.stanford.edu/~dabo/pubs/abstracts/lowRSAexp.html)'s exponent 1−1/√2, approximately 0.2929, in the balanced, large-public-exponent regime; the [EUROCRYPT 1999 text, §4](https://doi.org/10.1007/3-540-48910-X_1) states that the attack is a heuristic and cannot be claimed as a theorem) from small CRT exponents d mod (p−1), d mod (q−1). The latter are different variables: [Jochemsz–May (CRYPTO 2007), Theorem 1](https://doi.org/10.1007/978-3-540-74143-5_22) needs **both** below N^0.073 for balanced primes, under a heuristic elimination assumption, and [Takayasu–Lu–Peng](https://eprint.iacr.org/2017/092) report N^0.122 (abstract read 2026-12-09; recheck for later work). Theorem 1 of the 2006 strategy paper cited above is a different case: known difference between the two CRT exponents, exponent (4−√13)/4≈0.099. Do not present an asymptotic exponent as a finite-size recovery guarantee. Even two constructions advertised with the same rounded exponent need not have the same analysis: [Kalam, Karmakar and Sarkar (2025)](https://www.nature.com/articles/s41598-025-10019-9) report 0.292256 for the original Herrmann–May construction and restore the Boneh–Durfee exponent for a modified construction. This correction concerns the asymptotic calculation, not a proof of the elimination heuristic.
