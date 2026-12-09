# Worked checks

Evaluate these expressions in a Python session with SymPy, NumPy.

```python
import numpy as np, sympy as sp
from sympy import Function, Eq, dsolve, factor, symbols
from sympy.abc import t
r, K, N0 = symbols('r K N_0', positive=True); N = Function('N')
sp.simplify(dsolve(Eq(N(t).diff(t), r*N(t)*(1 - N(t)/K)), ics={N(0): N0}).rhs)   # K*N_0*exp(r*t)/(K + N_0*exp(r*t) - N_0)
S, I, beta, gamma = symbols('S I beta gamma', positive=True)
factor(beta*S*I - gamma*I)                                  # I*(S*beta - gamma): invasion iff S > gamma/beta
rng = np.random.default_rng(1); p_true = 1 - 0.9986501019683699     # P(Z > 3) for Z ~ N(0, 1)
[(n, (rng.standard_normal(n) > 3).mean(), float(np.sqrt(p_true*(1 - p_true)/n))) for n in (10**4, 10**6)]
# [(10000, np.float64(0.0019), 0.000367), (1000000, np.float64(0.00135), 3.67e-05)]: the standard error scales as 1/sqrt(N) for these independent draws
```
