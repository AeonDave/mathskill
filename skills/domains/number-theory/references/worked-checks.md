# Worked checks

Evaluate these expressions in a Python session with SymPy.

```python
from sympy import gcdex, totient, factorint, legendre_symbol, primitive_root, n_order
from sympy.ntheory.modular import crt                      # crt(moduli, residues)
from sympy.ntheory.primetest import mr                     # Miller-Rabin
from sympy.ntheory.continued_fraction import continued_fraction_periodic, continued_fraction_convergents
gcdex(240, 46)                                # (-9, 47, 2): 240*(-9) + 46*47 = 2
crt([3, 5, 7], [2, 3, 2])                     # (23, 105): x = 23 (mod 105)
totient(1001), factorint(1001)                # (720, {7: 1, 11: 1, 13: 1})
mr(221, [5, 7]), mr(221, [174])               # (False, True): 221 = 13*17 and 174 is a strong liar
legendre_symbol(2, 7), legendre_symbol(2, 5), primitive_root(7), n_order(3, 7)   # (1, -1, 3, 6)
continued_fraction_periodic(0, 1, 13)         # [3, [1, 1, 1, 1, 6]]: sqrt(13) = [3; 1, 1, 1, 1, 6, ...]
[c for c in continued_fraction_convergents([3, 1, 1, 1, 1, 6, 1, 1, 1, 1, 6])][4::5]   # [18/5, 649/180]: 18^2 - 13*5^2 = -1, 649^2 - 13*180^2 = 1
```
