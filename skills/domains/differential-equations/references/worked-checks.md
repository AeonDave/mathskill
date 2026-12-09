# Worked checks

Evaluate these expressions in a Python session with SymPy.

```python
import sympy as sp
from sympy import Function, Eq, dsolve, laplace_transform, sin, exp
from sympy.abc import t, s, x
f = Function('f')
dsolve(Eq(f(x).diff(x) + f(x)/x, x))               # Eq(f(x), (C1 + x**3/3)/x)
laplace_transform(sin(7*t), t, s)                   # (7/(s**2 + 49), 0, True)
laplace_transform(exp(3*t), t, s)                   # (1/(s - 3), 3, True)
A = sp.Matrix([[0, 1], [-2, -3]]); A.eigenvals()    # {-1: 1, -2: 1}
```
