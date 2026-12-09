# Worked checks

Evaluate these expressions in a Python session with SymPy.

```python
from sympy import symbols, limit, integrate, summation, oo, Rational

x = symbols('x', positive=True); n = symbols('n', integer=True, positive=True)

# 1. pointwise vs uniform: x**n -> 0 for every x in [0, 1), but sup_{[0,1)} x**n = 1 for every n
limit(Rational(1, 2)**n, n, oo), limit(x**n, x, 1, dir='-')     # 0, 1: pointwise limit 0 on [0, 1), sup-norm distance 1 -> not uniform

# 2. an interchange that fails: f_n = n*x**n -> 0 pointwise on [0, 1), but the integrals tend to 1
integrate(n*x**n, (x, 0, 1)), limit(n/(n + 1), n, oo)            # n/(n + 1), 1: dominated convergence would force integral 0, contradicting limit 1

# 3. an interchange that holds (dominated by g = 1): x**(1/n) -> 1 a.e. on [0, 1], integrals -> 1
integrate(x**(1/n), (x, 0, 1)), limit(n/(n + 1), n, oo)          # 1/(1 + 1/n), 1 = integral of the limit

# 4. Weierstrass M-test: sum x**n/n**2 on [-1, 1] has M_n = 1/n**2
summation(1/n**2, (n, 1, oo))                                    # pi**2/6 < oo: uniform convergence (sum x**n itself is not uniform on (-1, 1))

# 5. failure case: L^p nesting depends on the measure space. x**(-3/4) is in L^1(0, 1) but not in L^2(0, 1)
integrate(x**(-Rational(3, 4)), (x, 0, 1)), integrate(x**(-Rational(3, 2)), (x, 0, 1))   # 4, oo: the second integral diverges
```
