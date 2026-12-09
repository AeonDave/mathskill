# Worked checks

Each block runs alone with SciPy 1.18.1 and SymPy 1.14 (run 2026-12-09) and asserts the fact that defeats a plausible shortcut.

## Numerical instability is not model instability

Explicit Euler on y' = λy multiplies by 1 + hλ per step; for real λ < 0 it decays iff h < 2/|λ| ([Driscoll–Braun, absolute stability](https://fncbook.com/python/absstab-diffusion/)). At λ = −1000, h = 0.0025 blows up while the true solution decays.

```python
lam = -1000.0
def euler(h, n=400):
    y = 1.0
    for _ in range(n):
        y *= 1 + h*lam
    return abs(y)
assert euler(0.0025) > 1e10 and euler(0.0015) < 1e-10      # |1+h*lam| = 1.5 vs 0.5
```

## Tolerances are local; events need small steps; blow-up shows in `status`

```python
import numpy as np
from scipy.integrate import solve_ivp
g = lambda t, u: [u[1], -u[0]]
s = solve_ivp(g, (0, 100), [1, 0])                          # rtol=1e-3, atol=1e-6
assert abs(s.y[0, -1] - np.cos(100)) > 1e-3                 # global error exceeds rtol
ev = lambda t, y: np.sin(5*y[0]) - 0.9
a = solve_ivp(lambda t, y: [1.0], (0, 100), [0.0], events=ev)
b = solve_ivp(lambda t, y: [1.0], (0, 100), [0.0], events=ev, max_step=0.05)
assert len(a.t_events[0]) == 0 and len(b.t_events[0]) == 160   # all crossings missed by default
r = solve_ivp(lambda t, y: y**2, (0, 2), [1.0])             # exact blow-up at t = 1
assert r.status == -1 and r.t[-1] < 1.0                     # failure, not a value at t = 2
```

## Stiffness shows in the cost, not in the answer

```python
import numpy as np
from scipy.integrate import solve_ivp
f = lambda t, y: -1e4*(y - np.cos(t))
a = solve_ivp(f, (0, 10), [0.0], method='RK45')
b = solve_ivp(f, (0, 10), [0.0], method='Radau', jac=lambda t, y: np.array([[-1e4]]))
assert a.status == 0 and a.nfev > 100*b.nfev                # both succeed; RK45 pays ~2000x
assert abs(a.y[0, -1] - b.y[0, -1]) < 1e-3
```

## Integer exponent difference does not force a logarithm

Bessel's equation of order 1/2 has exponents ±1/2 (difference 1) and the log-free solution cos x/√x.

```python
import sympy as sp
x = sp.symbols('x', positive=True)
y = sp.cos(x)/sp.sqrt(x)
assert sp.simplify(x**2*y.diff(x, 2) + x*y.diff(x) + (x**2 - sp.Rational(1, 4))*y) == 0
```

## Peano without uniqueness

y' = √|y|, y(0) = 0 has y ≡ 0 and, for any t* ≥ 0, y = (t − t*)²/4 for t ≥ t* (0 before).

```python
import sympy as sp
t, ts = sp.symbols('t t_s', nonnegative=True)
y = (t - ts)**2/4
res = y.diff(t) - sp.sqrt(y)
assert sp.simplify(res.subs(t, ts + sp.Symbol('u', nonnegative=True))) == 0   # on t >= t*
```
