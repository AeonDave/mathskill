# Worked checks

Exact checks for three claims that are often settled by a plot or a grid: uniformity of a limit, L^p membership, and a two-sided bound on a product of near-one factors. Each assertion fails if the shortcut were right.

- A pointwise limit is uniform only if no moving witness x_n keeps the error large; for x^n on [0,1) the witness 2^{−1/n} keeps x_n^n = 1/2 while drifting to the endpoint, where a fixed grid never looks.
- L^p inclusions depend on the measure space: on (0,1) larger p is smaller space, on [1,∞) the reverse.
- For n draws from N labels, log P(no repeat) = Σ_{i<n} log(1 − i/N) = −n(n−1)/(2N) − R, and integrating s/(1−s) from 0 to i/N gives B ≤ R ≤ B/(1 − (n−1)/N) with B = n(n−1)(2n−1)/(12N²). This is a certificate for a collision threshold; a difference of large log-gamma values loses the sign of R in double precision, so sum `log1p(-i/N)` at high precision or use the bound.

```python
from sympy import symbols, Rational, integrate, oo, limit
from mpmath import mp, mpf, log1p, fsum

n = symbols('n', integer=True, positive=True)
assert ((Rational(1, 2)**(1/n))**n).simplify() == Rational(1, 2)   # moving witness keeps error 1/2
assert limit(Rational(1, 2)**(1/n), n, oo) == 1

x = symbols('x', positive=True)
assert integrate(x**Rational(-3, 4), (x, 0, 1)) == 4 and integrate(x**Rational(-3, 2), (x, 0, 1)) is oo
assert integrate(x**-2, (x, 1, oo)) == 1 and integrate(x**-1, (x, 1, oo)) is oo

mp.dps = 50
for N, m in [(365, 23), (2**32, 77163), (10**6, 1000)]:
    logP0 = fsum(log1p(-mpf(i)/N) for i in range(m))
    R = -m*(m - 1)/mpf(2*N) - logP0
    B = mpf(m*(m - 1)*(2*m - 1))/(12*mpf(N)**2)
    assert B <= R <= B/(1 - mpf(m - 1)/N)
```
