# Worked checks

Evaluate these expressions in a Python session with SymPy.

```python
from sympy import binomial, ff, rsolve, Function, symbols, ceiling, sqrt, log
from sympy.functions.combinatorial.numbers import subfactorial, catalan, stirling
from sympy.logic.boolalg import SOPform
from sympy.combinatorics import Prufer
n = symbols('n', integer=True); f = Function('f'); x, y, z = symbols('x y z')
binomial(40, 20), subfactorial(4), catalan(4), stirling(5, 2), ff(6, 3)   # (137846528820, 9, 14, 15, 120): C(40,20), derangements of 4, Catalan, Stirling 2nd kind, 3-permutations of 6
rsolve(f(n) - 2*f(n-1) - 1, f(n), {f(0): 0})      # 2**n - 1: Tower of Hanoi (non-homogeneous: particular + homogeneous solution)
ceiling(sqrt(2*log(2)) * 2**8)                     # 302: about 1.18 * 2^(k/2) inputs give a 50 % collision chance for k = 16 bits (302 inputs: 0.5007; 301 give 0.4984)
SOPform([x, y, z], [[0, 0, 1], [0, 1, 1], [1, 1, 1]])   # (y & z) | (z & ~x): Quine-McCluskey minimal sum of products for minterms 1, 3, 7
Prufer([[0, 1], [0, 2], [1, 3]]).prufer_repr        # [0, 1]: the bijection trees <-> Pruefer sequences of length n-2 proves Cayley's n^(n-2)
```
