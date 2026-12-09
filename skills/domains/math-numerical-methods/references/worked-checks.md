# Worked checks

Each block runs alone (NumPy, SciPy; checked 2026-12-09 with NumPy 2.5.1, SciPy 1.18.1) and refutes a shortcut.

Shortcut: an integer k-th root via floating point. Binary64 cannot hold integers above 2^53 exactly; return an integer r and check r^k ≤ n < (r+1)^k in integer arithmetic.

```python
n = (2**60 + 1)**3
r = round(n ** (1/3))
assert r**3 != n                                   # float cube root is off by about 2000
def iroot(n, k):                                   # integer Newton from above: floor(n^(1/k))
    x = 1 << ((n.bit_length() + k - 1)//k)
    while True:
        y = ((k - 1)*x + n//x**(k - 1))//k
        if y >= x:
            return x
        x = y
r = iroot(n, 3)
assert r**3 <= n < (r + 1)**3 and r == 2**60 + 1
```

Shortcut: a small residual means an accurate solution. The backward error is at roundoff level while the forward error is O(1), as cond ≈ 1.8·10^16 predicts (`math-linear-algebra` owns the certificates).

```python
import numpy as np
from scipy.linalg import hilbert
H = hilbert(12); x = np.ones(12); b = H @ x
xh = np.linalg.solve(H, b)
eta = np.linalg.norm(b - H @ xh) / (np.linalg.norm(H)*np.linalg.norm(xh))
assert eta < 1e-15                                 # backward stable
assert np.max(abs(xh - x)) > 1e-2                  # forward error 0.7 in this run
assert np.linalg.cond(H) > 1e15
```

Shortcut: the trapezoid rule is second order, so estimate its error by h². For a periodic analytic integrand over a full period it converges geometrically; Richardson extrapolation with p = 2 is pointless there and an "observed order" grows without bound.

```python
import numpy as np
from scipy.special import i0
exact = 2*np.pi*i0(1)                              # integral of exp(cos t) over [0, 2 pi]
err = [abs(2*np.pi*np.mean(np.exp(np.cos(2*np.pi*np.arange(m)/m))) - exact) for m in (4, 8, 16)]
assert err[0] > 1e-2 and err[1] < 1e-5 and err[2] < 1e-14   # 3.4e-2, 1.3e-6, 0.0
```
