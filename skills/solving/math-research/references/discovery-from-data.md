# From observations to a conjecture that can fail

**Choose how the data could mislead you.** Fix the indexing, normalization and domain. Generate a few terms or objects from the definition using a second method. Keep a region, size or family out of the fit. A sequence search can identify a useful recurrence or a paper; compare definitions, offsets and conventions before treating the identification as evidence.

**Fit a constrained relation.** Pick the simplest basis suggested by a symmetry, dimension, or decomposition. For a recurrence, write a bounded-order ansatz such as Σ pⱼ(n)a(n+j)=0 with specified coefficient degrees. Solve the resulting homogeneous linear system over the intended field. Discard zero multiples and check the first index at which competing candidates disagree. If every held-out term fits, derive the recurrence independently from the definition.

**Recover uniqueness.** To identify two sequences by recurrence, show that both satisfy it, agree on the required starting values and can be propagated across the whole claimed range. For example, n(a(n+1)−a(n))=0 for n≥0 and a(0)=1 allow *any* value of a(1). The coefficient at n=0 vanishes. Supply the missing value or narrow the result. For a recurrence obtained by summing a telescoping identity, check the identity symbolically, evaluate both boundary terms and account for moving summation limits. [Petkovšek, Wilf and Zeilberger, A=B](https://www2.math.upenn.edu/~wilf/AeqB.html)

**For a numerical constant**, integer-relation algorithms such as PSLQ can suggest coefficients relative to a chosen basis. Recompute the inputs independently at higher precision, keep the coefficient-size bound, and compare the residual with the input error. A small residual prioritizes a candidate for a symbolic identity or a rigorous separation bound. [Bailey on integer relations](https://escholarship.org/uc/item/95p4255b)

**For candidate-generating programs**, keep the generator separate from the evaluator. Save its actual output and replay the mathematical predicate on that object. If a surrogate score improves while the verified target stalls, try an input on which the two objectives disagree. Test the generator on a held-out family before generalizing its behavior; a proof of a universal construction needs an argument covering all parameters. Load [AI search loops](ai-search-loops.md) to run such a search. [Romera-Paredes et al.](https://doi.org/10.1038/s41586-023-06924-6)

## How much evidence has been wrong before

| Pattern | Where it breaks | Mechanism | Evidence |
|---|---|---|---|
| ∫₀^∞ ∏ₖ₌₀ⁿ sinc(x/(2k+1)) dx = π/2, sinc(t) = sin(t)/t | True through the denominator 13; adding 15 subtracts about 2.31006·10⁻¹¹ from π/2 | The convolution of the uniform distributions on [−1/(2k+1), 1/(2k+1)] for k ≥ 1 is supported in [−1, 1] exactly when 1/3+…+1/(2n+1) ≤ 1 | [Borwein and Borwein, (10)](https://doi.org/10.1023/A:1011497229317); at the first failure, each tail is a simplex of excess width 46027/45045 − 1 |
| Σₙ₌₁^∞ ⌊n tanh π⌋/10ⁿ = 1/81 | First differing decimal digit is 269 | ⌊n tanh π⌋ first differs from n−1 at n = 269 | Recompute with a tail bound, Σₙ₌ₘ₊₁^∞ n/10ⁿ |
| Pólya: Σₖ≤ₙ λ(k) ≤ 0 for n ≥ 2 | First fails at n = 906150257 | A late sign change | [Tanaka 1980, p. 187](https://doi.org/10.3836/tjm/1270216093); reproduced by a segmented sieve |
| Mertens: \|M(x)\| < √x for x > 1 | Verified for 1 < x ≤ 10¹⁶, yet limsup M(x)/√x > 1.826. The first counterexample lies below exp(1.96·10¹⁹); these results do not exhibit its location | Zeta-zero phases give oscillation bounds; lattice reduction and enumeration help align them without finding x | [Hurst, §6 and Thm. 6.1](https://arxiv.org/abs/1610.08551v2) · [Kim and Nguyen 2025, (1.4) and §4.2](https://arxiv.org/abs/2502.21021) |
| π(x) < li(x) | True on [2, 10¹⁹]; false for at least 10¹⁵³ integers near 1.39822·10³¹⁶ | A late sign change, located analytically | [Büthe, Thm. 2](https://arxiv.org/abs/1511.02032v2) · [Bays–Hudson, abstract](https://doi.org/10.1090/S0025-5718-99-01104-7) |
| π(x;4,3) ≥ π(x;4,1) | First fails at x = 26861 | A bias, not an inequality | Sieve to 30000 |
| gcd(n¹⁷+9, (n+1)¹⁷+9) = 1 for integers n ≥ 0 | First fails at n = 8424432925592889329288197322308900672459420460792433 | The resultant is a 52-digit prime | `sympy.resultant`, gcd modulo that prime |
| 991n²+1 is never a square for positive integers n | First n = 12055735790331359447442538767 | Large fundamental Pell solution | Continued fraction of √991 |
| Cyclotomic coefficients lie in {−1, 0, 1} | Φ₁₀₅ has a coefficient −2 | 105 = 3·5·7 is the first product of three odd primes | `sympy.cyclotomic_poly` |
| 2ⁿ ≡ 3 (mod n) has no solution n > 1 | n = 4700063497 | Sparse solutions | [OEIS A050259](https://oeis.org/A050259); `pow(2, n, n)` |
| Regions cut by all chords of n boundary points of a circle, with no three chords concurrent in its interior: 1, 2, 4, 8, 16 | Next term 31 | The count 1 + C(n, 2) + C(n, 4) agrees with 2ⁿ⁻¹ five times | Each chord adds one plus its number of prior intersections; each quadruple contributes one crossing |

Look for thresholds in the parameters; for sign or bias conjectures about arithmetic functions, test the predictions of the explicit formula. Use the `math-research-conduct` status "numerical evidence up to N" and give the actual range and precision.

## Integer relations and algebraic guesses

Checked with mpmath 1.3 and python-flint 0.9. Every output is a candidate to prove.

```python
from mpmath import mp, mpf, pslq, findpoly, identify, pi, e, sqrt, zeta, atan

mp.dps = 50
assert pslq([zeta(2), pi**2], maxcoeff=10**6, maxsteps=10**5) == [-6, 1]
assert pslq([pi, atan(mpf(1)/5), atan(mpf(1)/239)], maxcoeff=1000, maxsteps=10**5) == [1, -16, 4]
assert pslq([pi, e, 1], maxcoeff=10**6, maxsteps=10**5) is None
assert findpoly(sqrt(2) + sqrt(3), 4, maxcoeff=100) == [1, 0, -10, 0, 1]
with mp.workdps(15):
    a, b, c = pslq([pi, e, 1], maxcoeff=10**8, maxsteps=10**6)
    assert identify(mpf('3.1416')) is not None   # a proposed formula, not an identity
assert mpf('8e-12') < abs(a*pi + b*e + c) < mpf('1e-11')   # false relation
```

- **Precision budget.** Among integer vectors with entries up to H, some combination of n generic reals is as small as about H^(1−n). The spurious vector above has H ≈ 2·10⁵ and n = 3, and its residual at 40 digits is 9·10⁻¹², as that predicts. Work with more than (n−1)·log₁₀H digits plus a margin of 20, then recompute at double precision: a true relation's residual falls to the new precision, a false one stalls.
- `pslq` returning `None` means the run did not find a relation under its coefficient, iteration and precision settings, not that no such relation exists. `findpoly(x, n)` is `pslq` on powers of x; raise `maxcoeff` and `maxsteps` from their small defaults.
- For `identify`, restrict the basis and reject large exponents or denominators.
- PARI's `lindep` and `algdep` return a vector even when no relation exists: at 60 digits `lindep([Pi, exp(1), 1])` gives three 21-digit coefficients. Judge by coefficient size against precision. `lindep([zeta(2), Pi^2])` gives `[-6, 1]~`. (PARI/GP 2.15.4.)

LLL does the same job with exact integers and scales to more terms:

```python
from mpmath import mp, mpf, sqrt, floor
from flint import fmpz_mat
import sympy as sp

mp.dps = 60
x, d, S = sqrt(2) + sqrt(3), 4, 10**40
rows = [[int(i == j) for j in range(d + 1)] + [int(floor(S * x**i + mpf(1)/2))] for i in range(d + 1)]
a = [int(v) for v in fmpz_mat(rows).lll().table()[0]]
assert a == [1, 0, -10, 0, 1, -1]
t = sp.Symbol('t')
assert sum(c*t**i for i, c in enumerate(a[:-1])) == sp.minimal_polynomial(sp.sqrt(2) + sp.sqrt(3), t)
```

The last entry is a rounded scaled residual; verify the polynomial exactly as above.

## Recurrences and closed forms in SymPy 1.14

What exists, with the traps observed in 1.14.0:

- `rsolve(eq, y(n), init)` solves linear recurrences with polynomial coefficients when hypergeometric solutions exist; `rsolve_poly`, `rsolve_ratio`, `rsolve_hyper` are the stages. `rsolve((n+2)*y(n+1) - (4*n+2)*y(n), y(n), {y(0): 1})` returns `4**n*RisingFactorial(1/2, n)/RisingFactorial(2, n)`.
- `gosper_sum` is not a top-level name: `from sympy.concrete.gosper import gosper_sum`. `gosper_sum(k*factorial(k), (k, 0, n))` gives `n*factorial(n) + factorial(n) - 1`; `gosper_sum(1/k, (k, 1, n))` gives `None`: Gosper's algorithm decides that no hypergeometric antidifference exists. SymPy has no Zeilberger implementation.
- `find_linear_recurrence` is a method of a sequence built from a tuple: `sequence((1, 2, 4, 8, 16)).find_linear_recurrence(5)` gives `[2]`. A list raises `AttributeError`. It attempts constant-coefficient fits through order ⌊n/2⌋, and with no extra equations even unrelated data can fit: twelve Catalan numbers return the spurious `[11, -45, 84, -70, 21, -1]`, thirteen return `[]`. With (1, 2, 4, 8, 16, 31) the answer is `[]`; with twelve terms of that sequence it is `[5, -10, 10, -5, 1]`, the degree-4 polynomial. Pass `d` and keep several terms beyond 2d.
- `sympy.concrete.guess` has `find_simple_recurrence`, `guess_generating_function`, `guess` and `rationalize`. `find_simple_recurrence` returns `0` when it finds nothing, as for Catalan numbers. `guess_generating_function` raises `IndexError` on a list starting with 0; drop leading zeros and shift.

None of these guesses a recurrence with polynomial coefficients. The ansatz from the top of this page is a nullspace computation:

```python
from sympy import Matrix, symbols, catalan, factor

n = symbols('n')

def guess_prec(a, r, d, spare=3):
    rows = [[m**i * a[m + j] for j in range(r + 1) for i in range(d + 1)] for m in range(len(a) - r)]
    if len(rows) - (r + 1) * (d + 1) < spare:
        return None
    ker = Matrix(rows).nullspace()
    if len(ker) != 1:
        return None
    return [factor(sum(ker[0][j * (d + 1) + i] * n**i for i in range(d + 1))) for j in range(r + 1)]

p = guess_prec([catalan(i) for i in range(12)], 1, 1)
assert all((u - v).expand() == 0 for u, v in zip(p, [-2*(2*n+1), n+2], strict=True))
assert sum(c.subs(n, 12) * catalan(12+j) for j, c in enumerate(p)) == 0  # held-out equation
assert guess_prec([1, 2, 4, 8, 16, 31, 57, 99, 163, 256, 386, 562], 1, 1) is None
```

The first result reads (n+2)a(n+1) − 2(2n+1)a(n) = 0. `spare` is the number of equations beyond the unknowns; a fit with none left over is not evidence.

## Stronger guessers

Not run here; names taken from the linked documentation.

- **Sage `ore_algebra`**: `from ore_algebra import OreAlgebra, guess`; `guess([SR(1/(i+1)) for i in range(10)], OreAlgebra(QQ['n'], 'Sn'))` returns `(-n - 2)*Sn + n + 1`. The algebra may be a shift, differential, q-shift or commutative one, the last giving algebraic equations; the package also does closure properties and creative telescoping. Needs Sage 9.0 or later. [Repository and install command](https://github.com/mkauers/ore_algebra) · [guessing source and docstrings](https://github.com/mkauers/ore_algebra/blob/master/src/ore_algebra/guessing.py)
- **Maple `gfun`**: `listtorec`, `listtodiffeq`, `listtoalgeq`, `seriestodiffeq`, `guessgf`. [gfun help](https://www.maplesoft.com/support/help/maple/view.aspx?path=gfun)
- **FriCAS**: `guessRat`, `guessPRec`, `guessHolo`, `guessAlg`, `guessADE`, each taking a list of rationals. [Guess package](https://fricas.github.io/api/Guess.html)
- **Ramanujan Machine**: automated search for continued-fraction formulas for constants; its outputs are conjectures by design. [Raayoni et al. 2021](https://doi.org/10.1038/s41586-021-03229-4) · [ramanujantools](https://github.com/RamanujanMachine/ramanujantools)

Prove the guessed operator and verify enough initial values, including at singular indices.
