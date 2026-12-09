# Parents, coercion and what a Sage answer certifies

Runs: SageMath 10.10 (conda-forge), 2026-12-09. Docstring quotes were read with `sage_getdoc` in the same install. The cross-system classification (proved, conditional, probabilistic, heuristic) and certificate checkers belong to `math-computer-algebra-systems`.

## Proof flags

`proof.all()` printed `{'arithmetic': True, 'elliptic_curve': True, 'linear_algebra': True, 'number_field': True, 'polynomial': True, 'other': True}` at start. Calls with `proof=None` (the default) read the flag of their area at call time, so a flag set by a library, a notebook cell or `load`ed code changes every later answer, including calls made inside other library code ([proof flags](https://doc.sagemath.org/html/en/reference/structure/sage/structure/proof/proof.html)).

```sage
n = 2^607 - 1
with proof.WithProof('arithmetic', False):
    assert proof.arithmetic() is False and n.is_prime()   # a strong pseudoprime test now
assert proof.arithmetic() is True                          # restored on exit
assert n.is_pseudoprime() and n.factor(proof=False) == factor(n)
K = NumberField(polygen(QQ)^2 + 23, 'a')
assert K.class_group(proof=False).order() == 3              # GRH-conditional, cached apart from the proved one
```

## Default trust of common calls

| Call | Default | Upgrade or certificate |
|---|---|---|
| `n.is_prime()`, `is_prime(n)` | Proved (PARI `isprime`) under `proof.arithmetic()` | `is_pseudoprime()` and `proof=False` are strong pseudoprime tests |
| `n.factor()` | Proved; keywords `algorithm` (`'pari'`, `'flint'`, `'qsieve'`, `'ecm'`), `proof`, `limit` | `proof=False` leaves factors unproved; `limit=1000` only trial-divides, so the last factor of `2^64*3*(2^61-1)*(2^89-1)` came back composite |
| `next_prime`, `random_prime` | Follow the global flag | `proof=False` returns a PARI `nextprime` pseudoprime |
| `K.class_group()`, `K.unit_group()` | Proved (docstring: "compute the class group provably correctly"); `proof=None` follows `proof.number_field()` ([source](https://github.com/sagemath/sage/blob/develop/src/sage/rings/number_field/number_field.py)) | `proof=False` or `proof.number_field(False)`: GRH-conditional, often thousands of times faster; certify with PARI `bnfcertify` (`math-computer-algebra-systems`) |
| `E.rank()` over `QQ` | `algorithm='mwrank_lib'`, `use_database=True`; raises `RuntimeError: rank not provably correct (lower bound: 0)` when it cannot prove the rank (docstring example `[1,0,0,0,37455]`); database values count as proved | `algorithm='pari'` (`ellrank`, `pari_effort`); `E.rank_bounds()` when mwrank stalls |
| `E.gens()` | mwrank, saturated at primes below `sat_bound=1000` | after `proof=False`, `E.gens_certain()` reports whether the list is proved to generate |
| `E.analytic_rank()` | PARI numerical order of vanishing (`algorithm='pari'`; `'rubinstein'` needs lcalc) | Not an algebraic rank; `analytic_rank_upper_bound()`; theory in `math-arithmetic-geometry` |
| `discrete_log(a, b, ord, bounds, operation, algorithm='bsgs')` | Exact when it returns; Pohlig–Hellman then BSGS, `'rho'` or `'lambda'` per prime | Cost ~ sqrt of the largest prime factor of `ord`; pass `ord` when factoring the group order is hard and `bounds` for an interval search |
| `Q.log(P)` on an elliptic curve | PARI `elllog`, after Sage's own order checks (bare `elllog` need not terminate when Q is not a multiple of P) | same square-root cost on generic curves; anomalous, MOV or singular cases need the transfers in `math-elliptic-curve-cryptography` |
| `a.log(b)` in `GF(p)` | factors the modulus, then PARI `znlog` | subexponential for large prime fields |
| `f.small_roots(X, beta, epsilon)` | Coppersmith/Howgrave-Graham following May's thesis; `epsilon=beta/8`; may return roots above `X` | Not exhaustive: replay each root, raise lattice dimension by lowering `epsilon`; bounds in `math-lattice-cryptanalysis` |
| `I.variety(..., algorithm='msolve')` | refuses: `ValueError: msolve relies on heuristics; please use proof=False` | default `triangular_decomposition` is exact; re-substitute msolve roots |
| `I.groebner_basis()` | Singular `std`/`slimgb`, exact over `QQ` and `GF(p)` | |
| `bool(expr1 == expr2)` in `SR` | False means "could not prove": `bool(sqrt(x^2) == x)` is False, and `bool(y != 0)` is True for a free variable ([`__bool__`](https://github.com/sagemath/sage/blob/develop/src/sage/symbolic/expression.pyx)) | move to `QQ[x]`, `QQbar`, `NumberField`, `PowerSeriesRing` |
| `integrate`, `solve`, `limit` in `SR` | Maxima (or Giac, SymPy) heuristics; an unevaluated result is a backend failure | differentiate, evaluate numerically with `RBF` |

## Python numbers versus Sage parents

```sage
assert parent(1/2) is QQ and 2^10 == 1024 and int(7)/int(2) == 3.5
assert Integer(5).__xor__(3) == 6                    # what 5^3 means in a .py file, even for Integer
assert parent(sqrt(Integer(8))) is SR and Integer(8).isqrt() == 2
x = polygen(QQ)
assert parent(x + 0.5).base_ring() is RR             # a decimal literal leaves QQ[x] for RR[x]
assert RR(1/3) == 1/3                                # compared after coercion into RR, not in QQ
assert QQ(RR(1)/3) == 1/3 and (RR(1)/3).exact_rational() != 1/3
try:
    RIF(1) + RR(1)
    raise AssertionError("no coercion between intervals and floats was expected")
except TypeError:
    pass
assert QQbar(2).sqrt().minpoly() == x^2 - 2          # exact algebraic number
```

- In a `.py` file `x + 0.5` gave `RDF[x]` (Python float) and `1/2` is `0.5`; write `QQ(1)/2`.
- `QQ(r)` for a float `r` returns the simplest rational in its rounding interval; `r.exact_rational()` returns the binary value. Neither recovers a constant: identify it with `algdep`/LLL under `math-experimental`.
- `RR` is `RealField(53)` (MPFR, correctly rounded per operation); `RDF` is machine double (fast numerics, `numpy` interop); `RealField(200)` raises precision but still has no error bound; `RIF` (MPFI intervals) and `RBF` (Arb balls) enclose the true value (`RBF(1)/3` printed `[0.3333333333333333 +/- 7.04e-17]`). Mixing a float with an interval raises `TypeError` instead of downgrading: convert deliberately.
- `QQbar`/`AA` are exact and decide equality, but each comparison may trigger exact resolution of nested radicals; for many operations on a fixed algebraic number build `NumberField(minpoly)` once and compute there.

## Finite fields, quotients and ring changes

- `GF(p^n,'a')` uses the Conway polynomial when it is in the database and otherwise computes a pseudo-Conway one, which costs time for large p (`GF(next_prime(2^61)^3,'c')` still returned instantly). `modulus=` takes a polynomial or a string (`'primitive'`, or an algorithm of `irreducible_element`); a non-irreducible modulus raises `ValueError`. Cipher fields need their own modulus: `GF(2^8,'a')` defaults to `x^8+x^4+x^3+x^2+1`, AES uses `x^8+x^4+x^3+x+1`.
- `GF(2^128,'w').modulus()` is `x^128+x^7+x^2+x+1`, the GHASH polynomial, but NIST SP 800-38D §6.3 maps the block `x0x1...x127` to `x0 + x1 u + ... + x127 u^127`: bit-reverse each 128-bit block (or reverse the `digits(2)` list) before `K.from_integer`.
- Rotation of n-bit words is multiplication by `z^r` in `GF(2)[z]/(z^n+1)`, a ring with zero divisors, not the field `GF(2^n)` ([cryptanalysis-patterns](cryptanalysis-patterns.md)).
- Leaving a residue ring: `GF(7)(5).lift()` and `Zmod(12)(5).lift()` are in `ZZ`; `Zmod(12)(7).lift_centered()` is `-5`; `matrix(GF(7),[[1,6]]).change_ring(ZZ)` is `[1 6]` and `.lift_centered()` is `[1 -1]`. Use centered lifts before LLL when the hidden values are signed. `f.change_ring(GF(p))` reduces a polynomial; `f.change_ring(ZZ)` of a `Zmod(N)` polynomial lifts coefficients to `[0, N)`.

## Integers and bytes

- `Integer.to_bytes(length=1, byteorder='big', is_signed=False)` mirrors Python: `Integer(258).to_bytes()` raised `OverflowError`; pass the length (`(n.nbits()+7)//8`) and the byte order.
- `Integer(258).digits(256)` is `[2, 1]`, least significant first; `ZZ(list, 256)` inverts it; `ZZ(int.from_bytes(b, 'big'))` reads bytes.
- Convert to `int(...)` before handing values to JSON, `struct`, `hashlib`, socket libraries or `pow` from Python code; `int(GF(p)(a))` and `ZZ(a)` read a prime-field element, `a.lift()` keeps it a Sage `Integer`.
