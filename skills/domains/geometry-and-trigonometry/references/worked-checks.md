# Worked checks

Evaluate these expressions in a Python session with SymPy.

```python
import sympy as sp
from sympy import symbols, sin, cos, pi, Rational, diff, simplify, trigsimp, expand_trig, Abs, asin, N
from sympy.geometry import Point, Circle, convex_hull
x = symbols("x", real=True)
# Triangle A=60deg, B=45deg, a=5 by the law of sines (2R = a/sin A), then cross-checked with the law of cosines
A, B, a_ = pi/3, pi/4, 5; C = pi - A - B; twoR = a_/sin(A)
b_, c_ = simplify(twoR*sin(B)), simplify(twoR*sin(C))      # 5*sqrt(6)/3, 5*sqrt(6)/6 + 5*sqrt(2)/2
simplify(a_**2 + b_**2 - 2*a_*b_*sp.cos(C) - c_**2)        # 0
N(asin(7*sin(pi/3)/5))                                      # 1.5707963267949 - 0.64080124040799*I: a=5, A=60deg, b=7 has no real triangle (b*sin A > a)
# Here two circles meet transversely and the third circle selects one candidate
c12 = Circle(Point(0, 0), 5).intersection(Circle(Point(8, 0), 5))          # [Point2D(4, -3), Point2D(4, 3)]
[p for p in c12 if simplify(p.distance(Point(4, 8)) - 5) == 0]            # [Point2D(4, 3)]
Circle(Point(0, 0), 1).intersection(Circle(Point(3, 0), 1))                # []: disjoint circles have no solution
# Identities and curvature of y = f(x): kappa = |f''| / (1 + f'^2)^(3/2)
trigsimp(sin(x)**2 + cos(x)**2), expand_trig(cos(2*x))                      # (1, 2*cos(x)**2 - 1)
(Abs(diff(sin(x), x, 2)) / (1 + diff(sin(x), x)**2)**Rational(3, 2)).subs(x, pi/2)   # 1
convex_hull(Point(0, 0), Point(4, 0), Point(4, 3), Point(0, 3), Point(1, 1))   # Polygon(Point2D(0, 0), Point2D(4, 0), Point2D(4, 3), Point2D(0, 3)); the interior point drops out
```
