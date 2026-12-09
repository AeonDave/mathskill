# Worked checks

Evaluate these expressions in a Python session with SymPy, NumPy, SciPy.

```python
import numpy as np, sympy as sp
from scipy.integrate import quad
from sympy.abc import x
np.finfo(np.float64).eps                                        # np.float64(2.220446049250313e-16) == 2**-52
np.linalg.cond(np.array([[1., 1., 1.], [.5, 1/3, .25], [1/3, .25, .2]]))   # np.float64(482.922...): up to roughly three decimal digits of sensitivity in this norm
quad(lambda x: np.exp(-x**2), 0, np.inf)                        # (0.8862269254527579, 7.101e-09)
sp.integrate(sp.exp(-x**2), (x, 0, sp.oo))                      # sqrt(pi)/2 = 0.886226925452758...
x0 = 1.0
for _ in range(4):
    x0 = (x0 + 2/x0)/2; print(f"{x0!r}  err={abs(x0 - 2**0.5):.3e}")   # err 8.6e-02, 2.5e-03, 2.1e-06, 1.6e-12: quadratic
```
