# Worked checks

Evaluate these expressions in a Python session with SymPy, NumPy, SciPy.

```python
from itertools import combinations
from sympy import symbols, Rational, solve, diff
x, y = symbols('x y')
obj = 3*x + 5*y; cons = [x <= 4, 2*y <= 12, 3*x + 2*y <= 18, x >= 0, y >= 0]   # max 3x + 5y
eqs = [c.lhs - c.rhs for c in cons]; verts = set()
for a, b in combinations(eqs, 2):                     # every vertex of the polyhedron is the intersection of 2 active constraints
    for s in solve([a, b], (x, y), dict=True):
        if all(bool(c.subs(s)) for c in cons): verts.add((s[x], s[y]))
sorted((obj.subs({x: u, y: v}), (u, v)) for u, v in verts)[-1]   # (36, (2, 6)): LP optimum on a vertex (5 feasible vertices)
lam, mu1, mu2 = symbols('lam mu1 mu2', nonnegative=True)
f = (x - 1)**2 + (y - Rational(5, 2))**2; g = x + y - 3              # min f s.t. g <= 0, -x <= 0, -y <= 0
solve([diff(f, x) + lam*diff(g, x) - mu1, diff(f, y) + lam*diff(g, y) - mu2, g, mu1, mu2], (x, y, lam, mu1, mu2), dict=True)
# [{lam: 1/2, mu1: 0, mu2: 0, x: 3/4, y: 9/4}]: KKT system with the active set guessed as {g} (bounds inactive); multipliers >= 0, so sufficient for this convex QP
```

```python
import numpy as np
from scipy.optimize import linprog
r = linprog([-3, -5], A_ub=[[1, 0], [0, 2], [3, 2]], b_ub=[4, 12, 18], bounds=[(0, None)]*2)   # min -3x - 5y
-r.fun, r.x, -r.ineqlin.marginals            # (36.0, array([2., 6.]), array([0., 1.5, 1.])): optimum and shadow prices of the three <= rows
d = linprog([4, 12, 18], A_ub=[[-1, 0, -3], [0, -2, -2]], b_ub=[-3, -5], bounds=[(0, None)]*3)  # dual: min 4u + 12v + 18w, u + 3w >= 3, 2v + 2w >= 5
d.fun, d.x                                   # (36.0, array([0. , 1.5, 1. ])): strong duality; dual solution = shadow prices; x = 2 < 4 so u = 0 (complementary slackness)
```

```python
import numpy as np
from scipy.optimize import milp, linprog, LinearConstraint, Bounds
m = milp(c=[-1, -2], constraints=LinearConstraint([[2, 2]], -np.inf, 3), integrality=[1, 1], bounds=Bounds(0, np.inf))   # max x + 2y, 2x + 2y <= 3, integers
-m.fun, m.x                                  # (2.0, array([0., 1.])): integer optimum
linprog([-1, -2], A_ub=[[2, 2]], b_ub=[3], bounds=[(0, None)]*2).fun   # -3.0: LP relaxation optimum (0, 1.5) bounds the IP value 2 from above; LP relaxation gap is 1/3 relative to its bound. The final MIP gap uses its proven search bound: check m.mip_gap, which is zero here.
```
