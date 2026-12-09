# Worked checks

Evaluate these expressions in a Python session with SymPy.

```python
from sympy import symbols, simplify, summation
from sympy.logic import satisfiable, to_cnf, to_dnf
from sympy.logic.boolalg import truth_table, Equivalent, Implies
a, b, c, d, e, f, g, h, n, k = symbols("a b c d e f g h n k")
to_cnf((a & b) | c), to_dnf((a & b) | c)                     # ((a | c) & (b | c), c | (a & b))
to_cnf((a & b) | (c & d) | (e & f) | (g & h))                # (a | c | e | g) & (a | c | e | h) & ... : 16 clauses from 4 two-literal terms
to_cnf((a | b) & (~a | c))                                    # (a | b) & (c | ~a)
satisfiable(a & ~b)                                           # {a: True, b: False}: one model
satisfiable((a | b) & (~a | ~b) & (a | ~b) & (~a | b))        # False: no assignment makes all four clauses true
satisfiable(~Equivalent(Implies(a, b), Implies(~b, ~a)))      # False: the contrapositive equivalence is a tautology
list(truth_table(a ^ b, [a, b]))                              # [([0, 0], False), ([0, 1], True), ([1, 0], True), ([1, 1], False)]
S = summation(k, (k, 1, n))                                   # n*(n + 1)/2
simplify(S.subs(n, k) + (k + 1) - S.subs(n, k + 1))           # 0: the inductive step of sum_{i<=n} i = n(n+1)/2 checks symbolically
```
