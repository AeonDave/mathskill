---
name: sagemath
description: "Run SageMath for research computation and cryptanalysis: invoke it, find the right API, keep parents and proof flags under control, use its interfaces and fast paths, and know which Sage answers are proved, conditional or heuristic."
license: MIT
metadata:
  author: AeonDave
compatibility: "Every run below used SageMath 10.10 from conda-forge (Python 3.14) on Linux, 2026-12-09; the classical sage-the-distribution build and passagemath are doc-verified only."
---

# SageMath

Choosing between Sage and another system, and the cross-system trust classification, belong to `math-computer-algebra-systems`. This skill owns everything Sage-specific.

## Triage by task shape

| Task shape | Sage construction | What the answer certifies | Where it stops |
|---|---|---|---|
| Primality, factorization | `n.is_prime()`, `n.factor()` | Proved while `proof.arithmetic()` is True (default) | `proof=False`, `is_pseudoprime`, `next_prime(proof=False)` are BPSW-type only |
| Class group, units | `K.class_group()` | Proved by default; the docstring warns it can take "1000s of times longer" than `proof=False` | `proof=False` or `proof.number_field(False)` is GRH-conditional |
| Mordell–Weil rank, generators | `E.rank()`, `E.gens()` (mwrank, Cremona database) | Proved, or `RuntimeError` when mwrank cannot settle it | `proof=False` returns unproved values; `gens_certain()` says which; `analytic_rank()` is numeric (`math-arithmetic-geometry`) |
| Discrete log | `discrete_log(a, b, ord, bounds)`, `Q.log(P)` on curves | Exact when it returns | Generic Pohlig–Hellman + BSGS/rho: cost ~ sqrt(largest prime of the order) |
| Small roots mod N or mod a factor | `f.small_roots(X, beta, epsilon)` over `Zmod(N)` | Each returned root can be replayed | Univariate only; empty output proves nothing; multivariate needs an external script |
| Lattice reduction | `M.LLL()`, `M.BKZ(block_size=k)` | A reduced basis of the same lattice | Shortest-vector claims need `math-lattice-cryptanalysis` |
| Polynomial system, finite solutions | `I.variety(...)`, `I.groebner_basis()` (Singular) | Exact over `QQ`, `GF(p)` | `algorithm='msolve'` refuses to run unless `proof=False` |
| Bit-level cipher algebra | `GF(2)[z]`, `GF(2^n, modulus=...)`, `matrix(GF(2), ...)` (M4RI) | Exact | Default modulus is Conway, not the cipher's polynomial |
| Real or complex value in a proof | `RIF`, `RBF`, `QQbar`, `AA` | Enclosures and exact algebraic numbers | `RR`, `RDF`, `CC` are floating point |

## Trust flags that most often change a conclusion

- Proof flags are global: one `proof.arithmetic(False)` in a loaded library makes every later `is_prime` and `factor` probabilistic. Put `proof.all()` in the receipt; scope changes with `with proof.WithProof('arithmetic', False):`.
- `E.rank()` may read the Cremona database, whose values Sage treats as proved; when mwrank cannot prove the rank it raises `RuntimeError: rank not provably correct (lower bound: 0)`, while `rank(proof=False)` silently returns the unproved value. The docstring's fallback is `algorithm='pari'` (`ellrank`).
- `small_roots` defaults: `beta=1.0`, `epsilon=beta/8`, and when `X` is omitted it picks `ceil(1/2*N^(beta^2/delta - epsilon))`. Missing a root means "outside the parameters", never "no root".
- Symbolic ring `bool(a == b)` is False when undecided; `sqrt(Integer(8))` lands in `SR`. Use `QQbar`, `NumberField`, `isqrt`.
- Default `GF(2^8,'a')` has modulus `x^8+x^4+x^3+x^2+1`; AES needs `modulus=x^8+x^4+x^3+x+1`. `GF(2^128)` defaults to `x^128+x^7+x^2+x+1`, the GCM polynomial, but GCM reads bits reflected.
- In a `.py` file, `^` is XOR even between Sage `Integer`s and `1/2` is `0.5`; a decimal literal moves a polynomial ring to `RR[x]` or `RDF[x]`.
- Sage 10.10 renamed `PolynomialSequence.coefficient_matrix()` to `coefficients_monomials()`: older cryptanalysis scripts (for example defund's multivariate Coppersmith) fail with `AttributeError`.

## Load on demand

- Load [running-and-api-lookup.md](references/running-and-api-lookup.md) when invoking Sage (REPL, `.sage`, Python file, notebook, doctests), loading helper files, finding the exact API name or signature, reading the preparsed Python form, or writing a reproducibility receipt.
- Load [parents-coercion-and-trust.md](references/parents-coercion-and-trust.md) when choosing rings and fields, mixing Python and Sage numbers, converting to ints or bytes, or deciding whether a specific Sage call is proved, conditional or heuristic and how to upgrade it.
- Load [cryptanalysis-patterns.md](references/cryptanalysis-patterns.md) when modelling an attack in Sage: GF(2^n) rotation/XOR algebra, EC orders and logs over extensions, Coppersmith and Sylvester elimination, hidden-number lattices, Shamir interpolation, EC-LCG linearization, or a script split between transport and math.
- Load [performance-and-interfaces.md](references/performance-and-interfaces.md) when a Sage loop is slow, when calling PARI, GAP, Singular, Maxima, Macaulay2 or msolve from Sage, parallelizing, compiling with Cython, or installing Sage (conda-forge, WSL, passagemath).

Siblings, optional: `math-computer-algebra-systems`, `math-lattice-cryptanalysis`, `math-public-key-cryptanalysis`, `math-elliptic-curve-cryptography`, `math-number-theory`.
