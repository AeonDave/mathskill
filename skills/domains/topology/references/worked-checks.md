# Worked checks

Evaluate these expressions in a Python session with SymPy.

```python
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form
def chi(counts): return sum((-1)**k * c for k, c in enumerate(counts))     # chi = sum (-1)^k c_k over cell counts
def betti(boundaries, n_cells):                                             # Betti numbers over Q (torsion ignored); boundaries[k] = d_{k+1}
    r = [0] + [Matrix(d).rank() for d in boundaries] + [0]
    return [n_cells[k] - r[k] - r[k + 1] for k in range(len(n_cells))]
chi([4, 6, 4]), chi([1, 2, 1])                                              # (2, 0): tetrahedron = S^2; torus CW structure (1 vertex, 2 loops, 1 face)
d1 = Matrix([[0, 0]])                                                       # both edges of the torus / Klein bottle CW structure are loops at the single vertex
betti([d1, Matrix([[0], [0]])], [1, 2, 1]), betti([d1, Matrix([[2], [0]])], [1, 2, 1])   # ([1, 2, 1], [1, 1, 0]): torus (H_1 = Z^2); Klein bottle (face abab^-1)
smith_normal_form(Matrix([[2], [0]]), domain=ZZ)                            # Matrix([[2], [0]]): the diagonal entry 2 is the Z/2 torsion in the Klein bottle's H_1
betti([Matrix([[0]]), Matrix([[2]])], [1, 1, 1])                            # [1, 0, 0]: RP^2, chi = 1, H_1 = Z/2
# Graphs as 1-dimensional complexes: path (3 vertices, 2 edges) vs triangle (3 vertices, 3 edges)
betti([Matrix([[-1, 0], [1, -1], [0, 1]])], [3, 2]), betti([Matrix([[-1, -1, 0], [1, 0, -1], [0, 1, 1]])], [3, 3])   # ([1, 0], [1, 1]): tree has no cycle, triangle has one
# smith_normal_form(Matrix([[Rational(1, 2)]]), domain=ZZ) raises CoercionFailed: it needs an integer matrix
```
