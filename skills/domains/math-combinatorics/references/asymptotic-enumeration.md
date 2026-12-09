# Asymptotic enumeration: from a generating function or from terms

## Decision map

| GF shape | Method | Hypothesis to prove | Output | Failure mode |
|---|---|---|---|---|
| Finite radius ρ, algebraic-logarithmic singularity | Singularity analysis (Flajolet–Odlyzko transfer; Flajolet–Sedgewick, *Analytic Combinatorics*, Ch. VI) | f is Δ-analytic at ρ: analytic in \|z\| < R for some R > ρ minus a sector \|arg(z − ρ)\| ≤ φ, φ < π/2; all dominant singularities listed | Full expansion C·ρ⁻ⁿ·n^{α−1}/Γ(α)·(1 + Σ c_k n⁻ᵏ) with a big-O error | Several dominant singularities: sum their contributions (periodicity, cancellation); a natural boundary kills Δ-analyticity |
| Smooth on the circle except finitely many points | Darboux | f is k times differentiable on \|z\| = ρ | o(ρ⁻ⁿ n^{−k}) remainders only | Weaker errors than singularity analysis; useless for log factors and for fast error terms |
| Entire, or essential singularity (Bell, involutions, set partitions) | Saddle point; Hayman admissibility | Hayman admissible (closure: e^f with f admissible; e^P for a real polynomial P whose Taylor coefficients are eventually positive; FS Thm VIII.5) | a_n ~ f(r)/(rⁿ·√(2π b(r))), with r a(r) = n | Not admissible when coefficients have periodic gaps; check aperiodicity |
| Positive polynomial system y = P(z, y), strongly connected, nonlinear | Drmota–Lalley–Woods square-root singularity (FS Ch. VII) | Strong connectivity, aperiodicity, positivity | C·ρ⁻ⁿ·n^{−3/2} | Non-strongly-connected or linear systems can give exponents other than −3/2: check the dependency graph first |
| Diagonal or directional coefficient of a multivariate rational F = G/H | ACSV ([Melczer, *An Invitation to Analytic Combinatorics*, 2021]; Pemantle–Wilson) | Minimal critical points, finitely many, non-degenerate (smooth case); nonnegative expansion | n^{(1−d)/2}·ρ⁻ⁿ·(C + ...) along direction r | Non-smooth or non-minimal points need stratified methods; see sage_acsv below |
| Parameter χ on objects of size n, bivariate F(z, u) | Quasi-powers (Hwang 1998; FS Thm IX.8) | PGF ≈ A(u)·B(u)^{β_n} uniformly near u = 1, β_n → ∞, non-degenerate variance B''(1)+B'(1)−B'(1)² ≠ 0 | Gaussian limit with mean and variance linear in β_n, speed O(1/√β_n) | Variance zero: degenerate law; movable singularity versus fixed: different regimes |

## Exponents: what algebraicity and D-finiteness permit

- Algebraic GF: each dominant singularity contributes ρ⁻ⁿ·n^α with α ∈ ℚ∖{−1, −2, ...} and no log n (FS Ch. VII, Newton–Puiseux). An integer exponent or a log factor in a proved asymptotic rules out algebraicity.
- D-finite GF: if a_n ~ K·μⁿ·n^α then μ and α are algebraic (Birkhoff–Trjitzinsky, Turrittin, as cited in [Bostan–Raschel–Salvy 2014, §2.2](https://arxiv.org/abs/1205.3300)); for integer coefficients, μ transcendental or α irrational rules D-finiteness out (BRS Thm 3). A stretched exponential factor e^{c√n} rules out algebraic, and is incompatible with integer-coefficient D-finite series of finite radius.
- The exponent used must be proved. A fit from 50 terms is a conjecture and cannot carry a non-D-finiteness proof.

## Tools

Sage built-in singularity analysis (lab run, Sage 10.10, 2026-12-09):

```sage
A = AsymptoticRing('QQ^n * n^QQ', QQ, names=('n',))
A.coefficients_of_generating_function(lambda z: (1-sqrt(1-4*z))/(2*z), singularities=(QQ(1)/4,), precision=3)
# 1/sqrt(pi)*4^n*n^(-3/2) - 9/8/sqrt(pi)*4^n*n^(-5/2) + 145/128/sqrt(pi)*4^n*n^(-7/2) + O(4^n*n^(-4))
```

Pass the singularity as an exact rational: `1/4` in a plain `.py` file is a float and fails with `TypeError: bad operand type for unary ~: 'float'`. The call trusts the `singularities` argument; it does not find or certify them.

Sage multivariate (Raichev's `FractionWithFactoredDenominatorRing`, bundled but not exported by `sage.all`, so import it; lab run): Delannoy numbers, F = 1/(1 − x − y − xy), direction (1,1), at the critical point x = y = √2 − 1 obtained from `F.smooth_critical_ideal([1,1])`:

```sage
from sage.rings.asymptotic.asymptotics_multivariate_generating_functions import FractionWithFactoredDenominatorRing
R.<x,y> = QQ[]; FFPD = FractionWithFactoredDenominatorRing(R)
F = FFPD(1, [(1 - x - y - x*y, 1)])
F.asymptotics({x: sqrt(2)-1, y: sqrt(2)-1}, [1,1], 1, numerical=10)
# (0.5726816326*5.828427125^r/sqrt(r), 5.828427125, 0.5726816326/sqrt(r))
```

You choose the point: minimality (no other singularity of F in the closed polydisc it defines) is your obligation. The same constant 1.015051765/√π = 0.5726816 appears in sage_acsv.

[sage_acsv](https://acsvmath.github.io/sage_acsv/) (not in the lab; documentation 0.4.0, PyPI 0.3.0 checked 2026-12-09; install `sage -pip install sage-acsv`): `diagonal_asymptotics_combinatorial(F, r=None, expansion_precision=1, return_points=False, ...)` finds and checks minimal critical points with exact algebraic arithmetic ([Hackl–Luo–Melczer–Selover–Wong 2023](https://arxiv.org/abs/2303.09603); non-smooth case [arXiv:2504.09790](https://arxiv.org/abs/2504.09790)). It **assumes** F has a combinatorial (nonnegative) expansion and raises `ACSVException: No smooth minimal critical points found.` or `No contributing points found.` otherwise. Documented outputs: `1/(1-x-y)` gives `1/sqrt(pi)*4^n*n^(-1/2) + O(4^n*n^(-3/2))`; the Apéry ζ(3) diagonal gives base 12√2 + 17 ≈ 33.97 with exponent −3/2. Use `get_expansion_terms` to read constants as algebraic numbers.

## Estimating from terms only

Ratio method: r_n = a_n/a_{n−1} = μ(1 + g/n + O(n⁻²)) for a_n ~ K μⁿ n^g. Plot r_n against 1/n and extrapolate; estimate g from n(r_n/μ − 1). Differential approximants fit a low-order linear ODE with polynomial coefficients to the series and read critical points and exponents from its indicial equation (Guttmann's method). All of this is heuristic: the quoted error is the spread across approximants, not a confidence interval, and it is blind to confluent or stretched-exponential corrections.

```python
from fractions import Fraction
from math import comb, sqrt, log

cat = [comb(2 * n, n) // (n + 1) for n in range(401)]
mu = 4
def g_est(a, n):                      # n (r_n / mu - 1), r_n = a_n / a_{n-1}; tends to the exponent g
    return n * (Fraction(a[n], a[n - 1]) / mu - 1)
raw = float(g_est(cat, 400))
extrap = float((400 * g_est(cat, 400) - 200 * g_est(cat, 200)) / 200)   # remove the O(1/n) term
assert abs(raw + 1.5) > 3e-3 and abs(extrap + 1.5) < 1e-4            # exponent -3/2

# Same estimator on 4^n * n^(-3/2) * 0.5^sqrt(n): the "exponent" never settles.
b = lambda n: n * log(4) - 1.5 * log(n) + sqrt(n) * log(0.5)
g_b = lambda n: n * (2.718281828459045 ** (b(n) - b(n - 1)) / mu - 1)
assert g_b(100) - g_b(1600) > 4                                    # drifts like -(log 2 / 2) sqrt(n)
```

Drift of the estimated exponent with n is the signature of a missing factor. This is not hypothetical: for 1324-avoiders, series analysis to n = 50 supports B·μⁿ·μ₁^{√n}·n^g with μ = 11.600 ± 0.003, μ₁ = 0.0400 ± 0.0005, g = −1.1 ± 0.1 ([Conway–Guttmann–Zinn-Justin 2018](https://arxiv.org/abs/1709.01248)), against rigorous bounds 10.271 ≤ μ ≤ 13.5 ([Bevan–Brignall–Elvey Price–Pantone 2020](https://arxiv.org/abs/1711.10325)). Status as checked 2026-12; recheck both.

## Calibration case: self-avoiding walks (square lattice unless stated)

| Quantity | Rigorous | Numerical estimate | Source |
|---|---|---|---|
| Connective constant μ, honeycomb | = √(2+√2), proved | — | [Duminil-Copin–Smirnov](https://arxiv.org/abs/1007.0575) (Annals 2012) |
| μ, square, lower | 2.625622 < μ (irreducible bridges, Kesten's method) | — | [Jensen 2004, §4](https://arxiv.org/abs/cond-mat/0409381) |
| μ, square, upper | μ < 2.679192495 (finite-memory automata) | — | [Pönitz–Tittmann 2000, EJC 7 R21](https://doi.org/10.37236/1499) |
| μ, square | — | 2.63815853032790(3), ruling out the old quartic-root conjecture 581x⁴ + 7x² − 13 = 0 in the 12th digit | [Jacobsen–Scullard–Guttmann 2016](https://arxiv.org/abs/1607.02984) |
| Exact counts c_n | c_0..c_79 | — | [Jensen 2013](https://arxiv.org/abs/1309.6709); OEIS A001411 b-file to n = 79 |

The rigorous interval has width about 0.054 while the estimate has 14 digits: a claimed "improvement" must say which column it improves. The values above are those found in the cited papers, checked 2026-12-09; newer bounds may exist, so search before claiming a record. The exponent γ in c_n ~ A μⁿ n^{γ−1} is predicted (43/32 in 2D from Coulomb-gas arguments) and not proved; do not use it as an input to a rigorous bound.
