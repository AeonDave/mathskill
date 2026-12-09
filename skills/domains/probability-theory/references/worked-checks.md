# Worked checks

Evaluate these expressions in a Python session with SymPy.

```python
from sympy import Rational, sqrt, symbols, Matrix, eye
from sympy.stats import P, E, variance, density, Binomial, Normal, Poisson, Exponential
X = Binomial('X', 100, Rational(1, 10)); E(X), variance(X)        # (10, 9)
P(X >= 20).evalf(6)                                              # 0.00197856: rounded value of the exact binomial tail
Y = Normal('Y', E(X), sqrt(variance(X)))                         # CLT approximation; third argument is the SD
P(Y >= Rational(39, 2)).evalf(6), P(Poisson('L', 10) >= 20).evalf(6)   # (0.000770985, 0.00345434): both approx. err at 3.3 sigma
density(Exponential('T', 2))(symbols('t', positive=True))        # 2*exp(-2*t)
Pt = Matrix([[Rational(3, 4), Rational(1, 4)], [Rational(1, 8), Rational(7, 8)]])
pi = (Pt.T - eye(2)).nullspace()[0].T; pi = pi / sum(pi)         # Matrix([[1/3, 2/3]]): the stationary distribution, pi = pi * Pt
Pt.eigenvals()                                                   # {1: 1, 5/8: 1}: second-largest eigenvalue modulus 5/8 sets the mixing rate
```

```python
from math import expm1, fsum, log1p
from fractions import Fraction

sensitivity = Fraction(99, 100)
false_positive_rate = Fraction(1, 1000)
prevalence = Fraction(1, 10000)
ppv = sensitivity * prevalence / (sensitivity * prevalence + false_positive_rate * (1 - prevalence))
assert 0.0900 < float(ppv) < 0.0901
assert 0.99995 < -expm1(10000 * log1p(-float(false_positive_rate))) < 0.99996

def collision_probability(draws, labels):
    # Evaluate the finite product in log space. This is floating-point evidence.
    return -expm1(fsum(log1p(-index / labels) for index in range(draws)))

assert collision_probability(77163, 2**32) < 0.5 < collision_probability(77164, 2**32)
```
