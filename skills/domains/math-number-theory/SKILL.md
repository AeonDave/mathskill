---
name: math-number-theory
description: "Decide and certify integer questions: solvability or complete solution sets of Diophantine equations, local obstructions, primality, factorization and discrete logarithms, with proof-grade use of PARI/GP and Python tools."
license: MIT
metadata:
  author: AeonDave
  topic-source: "https://skilldb.dev/skills/mathematics-skills/number-theory"
---

# Number Theory

## Triage by problem shape

Do not divide a generalized Fermat solution by its gcd as if all exponents were equal; distinguish primitive solutions from arbitrary integral ones.

| Shape | Machinery | Watch for |
|---|---|---|
| Linear system, congruences | Bézout, CRT, Smith/Hermite form, `matsolvemod` | Congruences mod m and n are compatible iff they agree mod gcd(m,n) |
| Quadratic form = 0 over Q | Hasse–Minkowski, `qfsolve`, `qfparam` | Local-to-global fails from cubics on, and for integral representation |
| x² − Dy² = N, binary forms | `qfbsolve`, `bnfisintnorm`, compact units | A maximal-order norm solution need not lie in Z[√D] |
| Irreducible binary form F(x,y)=m, deg F ≥ 3 | Thue: Baker bound + reduction, `thueinit(F,1)` | The default can depend on GRH |
| Right side has unknown prime powers | Thue–Mahler, S-unit solvers | No PARI built-in |
| y² = cubic, Mordell | Provable Mordell–Weil basis, then elliptic logs + LLL | A non-basis can silently miss points |
| Unknown exponents | Linear forms in logs (Matveev, Laurent) + Baker–Davenport/LLL | Raw bounds near 10^20 need reduction |
| x^p + y^q = z^r | Survey table of solved signatures; modular method | Some solved cases assume GRH |
| Curve of genus ≥ 2 | Chabauty–Coleman (rank < genus suffices), MW sieve, quadratic Chabauty | Hand off to `math-arithmetic-geometry` |
| Quadratic in each variable | Vieta involutions, descent to minimal solutions | Markoff-type surfaces violate the integral Hasse principle |
| Primality, factorization, DLP | Certificates and method selection by size and shape | Defaults are often probabilistic |

Siblings, optional: `math-analytic-number-theory` (sieves, circle method, explicit prime estimates), `math-algebraic-number-theory` (class groups, units, local fields), `math-arithmetic-geometry` (elliptic curves, modular forms, rational points), `math-lattice-cryptanalysis` (LLL mechanics, Coppersmith), `math-public-key-cryptanalysis` (RSA/DH attack triage).

## Trust flags

- PARI `isprime` proves; `ispseudoprime` tests and `nextprime` searches for probable primes. `default(factor_proven,1)` proves the factors of a full integer factorization, not every primality test. SymPy's `isprime` guarantee above 2^64 depends on the code path. python-flint `fmpz.is_prime()` proves; `is_probable_prime()` need not. GMP-ECM's “prime” means PRP. PARI can export a checkable ECPP certificate (`primecert`/`primecertisvalid`); its APRCL test returns only a decision.
- A fixed Miller–Rabin base set is valid only below its proved bound: ψ₁₂ = 318665857834031151167461 passes the first 12 prime bases.
- `bnfinit` class group and unit data are conditional on GRH until `bnfcertify` succeeds on that BNF; `bnfisintnorm` and `bnfsunit` inherit this for completeness. `quadclassunit` is conditional. For unconditional Thue solutions use `thueinit(F,1)`; the default has exceptions (see [PARI conditions](references/pari-gp.md)). For negative D the default `qfbclassno` guarantee stops at |D| < 2·10^10.
- `contfrac` of a finite-precision real can end in a spurious partial quotient (√13 at 38 digits ends in 7). A Jacobi symbol of 1 does not make a number a square (2 mod 15).
- `ellrank` returns bounds on the rank. `ellanalyticrank` estimates analytic rank numerically; it does not certify algebraic rank. Completeness by elliptic logarithms needs a proved basis modulo torsion.
- `factor(n, D)` can return a composite entry. SymPy's Pythagorean parametrization can miss scaled triples; its `cubic_thue` classifier is not a solver.
- A factor found on a subfamily does not establish a uniform bit-complexity bound. For a negative search result specify the height (minimum and maximum coordinate bounds are different) and prove the tail separately.
- For abc distinguish a count of exceptional scales from a bound on the last one. Hilbert's tenth problem is undecidable over the integers of every number field; this does not extend to its fraction field by scalar extension. For the separate 2026 claim over Q see the Diophantine reference.

## Load on demand

- Load [diophantine-equations.md](references/diophantine-equations.md) when an equation must be solved completely, shown to have no or finitely many solutions, or matched to a method and its hypotheses.
- Load [primality-factoring-dlp.md](references/primality-factoring-dlp.md) when a primality, factorization or discrete-log claim, a certificate, a tool default or a feasibility/record estimate is at stake.
- Load [pari-gp.md](references/pari-gp.md) when running PARI/GP or judging whether its output is proved, conditional or probabilistic.
- Load [height-cutoffs.md](references/height-cutoffs.md) for abc, optimizing a radical multiplier or bounding all hyperbolic Fermat–Catalan signatures at once.
- Load [worked-checks.md](references/worked-checks.md) for determinant divisibility across primes and executable checks on proposed solutions.
