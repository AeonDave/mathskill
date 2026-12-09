# Worked checks

Evaluate these expressions in a Python session with SymPy.

```python
from sympy import Matrix, Rational
A = Matrix([[2,1,0],[1,3,1],[0,1,2]])
A.rank(), A.nullspace()                      # (3, []): rank + nullity = 3 = n
P, D = A.diagonalize(); P, D                 # A = P*D*P**-1 with D = diag(1, 2, 4)
X = Matrix([[1,1],[1,2],[1,3]]); b = Matrix([1,2,2])
X.solve_least_squares(b, method='QR').T      # Matrix([[2/3, 1/2]]): least squares via QR
Matrix([[3,0],[0,2],[0,0]]).singular_values()    # [3, 2]: sqrt of the eigenvalues of A.T*A
Matrix([[1,1],[1,Rational(11,10)]]).condition_number().evalf(4)   # 42.08: ill-conditioned
```

```python
from sympy import Matrix
from sympy.polys.matrices import DomainMatrix
from sympy.polys.domains import GF
def gf2(M): return DomainMatrix.from_Matrix(M).convert_to(GF(2))
H = Matrix([[1,0,1,1],[0,1,1,1],[1,1,0,1]]); s = Matrix([1, 0, 1])   # parity checks over 4 bits, observed syndromes
r, piv = gf2(H).rref(); r.to_Matrix(), piv      # (Matrix([[1,0,1,0],[0,1,1,0],[0,0,0,1]]), (0, 1, 3))
gf2(H).rank(), gf2(H.row_join(s)).rank()        # (3, 3): equal -> consistent; nullity 1 -> 2 solutions
T = Matrix([[0,1,0,0],[0,0,1,0],[0,0,0,1],[1,1,0,0]])   # LFSR x_{t+4} = x_{t+1} + x_t (x^4 + x + 1)
e1 = Matrix([[1,0,0,0]]); z = [1, 0, 1, 1, 1, 1, 0, 0]  # 8 output bits of state (1,0,1,1)
M = Matrix([list(e1 * T**t) for t in range(8)])
gf2(M[:4, :]).rank()                            # 4: these four observation rows suffice
rec = (M[:4,:].inv_mod(2) * Matrix(z[:4])).applyfunc(lambda v: v % 2); list(rec)   # [1, 0, 1, 1]: recovered state
```
