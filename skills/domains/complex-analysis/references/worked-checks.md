# Worked checks that refute common shortcuts

Each block runs alone (SymPy 1.14, mpmath 1.3.0, NumPy; 2026-12-09) and asserts the fact it illustrates.

1. Closing arcs: the arc term vanishes for P/Q only with a degree gap of 2, and for e^{iz}g(z) by Jordan's lemma. SymPy returns `nan` for the divergent ∫ x/(x²+1) (its principal value is 0, the arc contributes iπ) and π for ∫ sin x/x, which needs an indentation at 0 and Jordan's lemma.
2. Keyhole branch: for ∫₀^∞ x^{a−1}/(x²+1) dx = π/(2 sin(πa/2)), 0 < a < 2, the residue at −i must use arg = 3π/2 (cut on [0, ∞)); the principal arg −π/2 gives a complex, wrong answer.
3. Annulus: the z^{−1} coefficient of 1/(z(z−1)) at 0 is the residue −1, while on \|z\| > 1 the expansion starts at z^{−2}.
4. Sampled winding numbers alias: z^600 sampled at 500 points on the unit circle "winds" 100 times.

```python
import numpy as np, mpmath, sympy as sp
x = sp.symbols('x', real=True); z = sp.symbols('z')

# 1. arcs
assert sp.integrate(x/(x**2 + 1), (x, -sp.oo, sp.oo)) is sp.nan
assert sp.integrate(sp.sin(x)/x, (x, -sp.oo, sp.oo)) == sp.pi

# 2. keyhole: branch of z^(a-1) with arg in (0, 2*pi)
a = mpmath.mpf('0.6')
exact = mpmath.pi/(2*mpmath.sin(mpmath.pi*a/2))
def keyhole(arg_minus_i):
    res = lambda p, argp: mpmath.exp((a - 1)*(mpmath.log(abs(p)) + 1j*argp))/(2*p)   # Res at simple pole p
    return 2j*mpmath.pi*(res(1j, mpmath.pi/2) + res(-1j, arg_minus_i))/(1 - mpmath.exp(2j*mpmath.pi*a))
assert abs(keyhole(3*mpmath.pi/2) - exact) < 1e-12                 # correct branch
assert abs(keyhole(-mpmath.pi/2) - exact) > 1                       # principal branch: wrong
assert abs(mpmath.quad(lambda t: t**(a - 1)/(t**2 + 1), [0, 1, mpmath.inf]) - exact) < 1e-9

# 3. Laurent data depend on the annulus
f = 1/(z*(z - 1))
assert sp.residue(f, z, 0) == -1
outer = sp.series(f, z, sp.oo, 5).removeO()
assert sp.expand(outer*z).coeff(z, 0) == 0                          # no 1/z term on |z| > 1

# 4. aliasing in a sampled argument principle
t = np.linspace(0, 2*np.pi, 500, endpoint=False)
v = np.exp(600j*t); v = np.append(v, v[0])
assert round(np.sum(np.diff(np.unwrap(np.angle(v))))/(2*np.pi)) == 100   # true count of zeros: 600
```

For a proved count use the interval winding test in [contours-and-residues.md](contours-and-residues.md); for library branch disagreements see [several-variables-and-tools.md](several-variables-and-tools.md).
