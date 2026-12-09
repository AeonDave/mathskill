# Worked checks

Evaluate these expressions in a Python session with SymPy, NumPy.

```python
import numpy as np
from sympy import symbols, I, re, im, diff, integrate, sqrt, pi, oo, exp, cos, residue, simplify, Poly, expand

x, y, t = symbols('x y t', real=True); z = symbols('z')

# 1. Cauchy-Riemann equations and harmonicity for f = z**2 (u = x**2 - y**2, v = 2*x*y)
u = re(expand((x + I*y)**2)); v = im(expand((x + I*y)**2))
diff(u, x) - diff(v, y), diff(u, y) + diff(v, x), diff(u, x, 2) + diff(u, y, 2)   # 0, 0, 0: u_x = v_y, u_y = -v_x, Laplacian of u vanishes
integrate(-diff(u, y), x)                        # 2*x*y: harmonic conjugate from v_x = -u_y (v_y = u_x then fixes it up to a constant)
v2 = im(expand((x - I*y)**2)); diff(u, y) + diff(v2, x)   # -4*y with v2 = -2*x*y: conj(z)**2 fails u_y = -v_x except at y = 0 -> not holomorphic

# 2. residue theorem on the unit circle: integral_0^{2*pi} dt/(2 + cos t) = 2*pi/sqrt(3)
res = residue(2/(I*(z**2 + 4*z + 1)), z, -2 + sqrt(3))   # only the pole -2 + sqrt(3) lies inside |z| = 1
simplify(res), simplify(2*pi*I*res)                     # -sqrt(3)*I/3, 2*sqrt(3)*pi/3
integrate(1/(2 + cos(t)), (t, 0, 2*pi))                 # 2*sqrt(3)*pi/3

# 3. semicircular contour: integral_{-oo}^{oo} dx/(x**2 + 1) = pi; ML bound pi*R*max|f| = pi*R/(R**2 - 1) on the arc
residue(1/(z**2 + 1), z, I), integrate(1/(x**2 + 1), (x, -oo, oo))   # -I/2, pi
[float(pi*R/(R**2 - 1)) for R in (10, 100, 1000)]                      # 0.317, 0.0314, 0.00314 -> 0: the arc contributes nothing
integrate(x/(x**2 + 1), (x, -oo, oo))           # nan: SymPy refuses. z/(z**2 + 1) ~ 1/z on the arc, integral of dz/z over a semicircle is I*pi, so the arc term does not vanish and the improper integral diverges (principal value 0)

# 4. Rouche / argument principle: z**5 + 3*z + 1 has one zero in |z| < 1 (|3z| = 3 > |z**5 + 1| <= 2 on |z| = 1)
[r for r in Poly(z**5 + 3*z + 1).nroots(n=20) if abs(r) < 1]         # [-0.332]
tt = np.linspace(0, 2*np.pi, 20001); fz = np.exp(5j*tt) + 3*np.exp(1j*tt) + 1
np.sum(np.diff(np.unwrap(np.angle(fz))))/(2*np.pi)                    # 1.0: winding number = zeros minus poles

# 5. Joukowski map z + 1/z on the circle |z| = 2 is an ellipse with semi-axes 2 + 1/2 and 2 - 1/2
simplify(expand(2*exp(I*t) + exp(-I*t)/2).rewrite(cos))   # 3*I*sin(t)/2 + 5*cos(t)/2

# 6. DFT = polynomial evaluation at the N-th roots of unity omega^k, omega = exp(-2*pi*I/N) (numpy convention)
X = np.fft.fft([1, 2, 3, 4]); om = np.exp(-2j*np.pi/4); P = lambda w: 1 + 2*w + 3*w**2 + 4*w**3
np.max(np.abs(X - [P(om**k) for k in range(4)])), X   # 1.99e-15, [10.+0.j -2.+2.j -2.+0.j -2.-2.j]
```
