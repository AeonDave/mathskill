# Worked checks

Evaluate these expressions in a Python session with SymPy.

```python
from sympy import (symbols, limit, integrate, series, summation, oo, sin, cos, exp, log,
                   sqrt, pi, simplify, Matrix)
x, a, t = symbols('x a t')
n = symbols('n', integer=True, positive=True)   # declare n integer/positive: (-1)**n and cos(pi*n) then simplify
r, th = symbols('r theta', positive=True)

# 1. epsilon-delta sanity check: the limit exists although the expression is undefined at x = 1
limit((x**2 - 1)/(x - 1), x, 1)                              # 2

# 2. Taylor polynomial with remainder term: exp to order 5, log(1+x) to order 4
series(exp(x), x, 0, 6)                                      # 1 + x + x**2/2 + x**3/6 + x**4/24 + x**5/120 + O(x**6)
series(log(1 + x), x, 0, 5)                                  # x - x**2/2 + x**3/3 - x**4/4 + O(x**5)

# 3. absolute vs conditional convergence: the ratio test gives L = 1 for both; compare or use the alternating test
summation(1/n**2, (n, 1, oo)), summation((-1)**(n + 1)/n, (n, 1, oo))    # pi**2/6, log(2)
limit((1/(n+1)**2)/(1/n**2), n, oo), limit((1/(n+1))/(1/n), n, oo)       # 1, 1: ratio test inconclusive for both

# 4. Fourier sine coefficient of f(x) = x on [-pi, pi]: b_n = (1/pi) * integral(x*sin(n*x), -pi, pi)
simplify(integrate(x*sin(n*x), (x, -pi, pi))/pi)             # -2*(-1)**n/n  (= 2*(-1)**(n+1)/n)

# 5. Jacobian determinant of the polar change of variables (x, y) = (r cos theta, r sin theta)
simplify(Matrix([r*cos(th), r*sin(th)]).jacobian([r, th]).det())   # r

# 6. failure cases: SymPy defaults to the right-hand limit at a finite point; a real antiderivative depends on the interval
limit(1/x, x, 0), limit(1/x, x, 0, dir='+'), limit(1/x, x, 0, dir='-')   # oo, oo, -oo: the two-sided limit does not exist; check both sides
integrate(1/x, x)                                            # log(x): valid for x > 0; write log|x| for the antiderivative on x < 0
```
