# Symbolic curvature, exact verification, discrete differential geometry

## Which tool
| Task | Tool and call | Status here |
|---|---|---|
| Curvature of an explicit (pseudo-)Riemannian metric, any dimension | SageManifolds: `M = Manifold(n, 'M', structure='Riemannian')` (or `'Lorentzian'`), chart, `g = M.metric('g')`, then `g.christoffel_symbols()`, `g.riemann()`, `g.ricci()`, `g.ricci_scalar()`, `g.weyl()`, `g.schouten()`, `g.cotton()`, `g.kretschmann_scalar()` ([Sage reference: PseudoRiemannianMetric](https://doc.sagemath.org/html/en/reference/manifolds/sage/manifolds/differentiable/metric.html)) | Run in Sage 10.10, 2026-12-09 |
| Same, pure Python | `sympy.diffgeom`: `metric_to_Christoffel_2nd`, `metric_to_Riemann_components`, `metric_to_Ricci_components`; no scalar-curvature function (contract by hand); `intcurve_series`, `intcurve_diffequ` for integral curves | Run, SymPy 1.14 |
| Abstract tensor algebra, perturbation theory, Riemann invariants | xAct (Mathematica: xTensor, xCoba, xPert, Invar; [xact.es](http://www.xact.es/), release of 2025-12-29 listed); Cadabra 2 (`evaluate(ex, rules, rhsonly=True)` on component rules, [Schwarzschild notebook](https://cadabra.science/notebooks/schwarzschild.html)) | Doc-verified only |
| Curvature of an embedded surface, closed-form | SymPy with first and second fundamental forms (recipe below) | Run |
| Mesh Laplacian, geodesic distance, parallel transport | `potpourri3d`: `cotan_laplacian(V, F)`, `MeshHeatMethodDistanceSolver(V, F).compute_distance(i)`, `EdgeFlipGeodesicSolver(V, F).find_geodesic_path(i, j)`, `MeshVectorHeatSolver` ([README](https://github.com/nmwsharp/potpourri3d)); libigl offers the same family | Doc-verified only (not installed) |
| Geodesics of a smooth metric, numerically | Integrate the geodesic ODE with `scipy.integrate.solve_ivp`; use `math-rigorous-numerics` for validated enclosures | Standard |

## SageManifolds smoke test (real output)
Run in the lab with `python file.py` after `from sage.all import *`:

```sage
M = Manifold(2, 'S2', structure='Riemannian'); U = M.open_subset('U')
X = U.chart(r'th:(0,pi) ph:(0,2*pi)'); th, ph = X[:]
g = U.metric('g'); g[0,0] = 1; g[1,1] = sin(th)**2
print(g.ricci()[:]); print(g.ricci_scalar().expr()); print(g.riemann()[0,1,0,1].expr())
m0 = var('m0'); N = Manifold(4, 'N', structure='Lorentzian')
Y = N.chart(r't r:(0,+oo) th:(0,pi) ph'); t, r, th2, ph2 = Y[:]
h = N.metric('h'); h[0,0] = -(1-2*m0/r); h[1,1] = 1/(1-2*m0/r); h[2,2] = r**2; h[3,3] = (r*sin(th2))**2
print(h.ricci().is_zero())
```

```
[        1         0]
[        0 sin(th)^2]
2
sin(th)^2
True
```

Total 4.3 s including import (Sage 10.10). Components are indexed from 0 by default; `riemann()` is type (1,3), `R^a_{bcd}` with Ricci contracted on the first and third slots, so `Ric = g` on the unit sphere. An earlier job that formed |Rm|² through Python loops over `K.up(h)[i,j,k,l]` (recomputing the raised tensor each iteration) exceeded 240 s: raise indices once, or use `kretschmann_scalar()`.

## Verifying a claimed metric property exactly
- Einstein, Ricci-flat, constant curvature, locally conformally flat: compute the tensor (Ric − λg, Ric, Rm − k(g∧g), Weyl for n ≥ 4, Cotton for n = 3) and show every component is identically 0. `simplify` returning a nonzero expression is inconclusive; for rational-function metrics, clear denominators and expand to a polynomial identity, which is decisive.
- Numerical spot checks at random points refute a claimed identity with one nonzero value; they never prove it. Use exact rationals at the sample point to avoid mistaking roundoff for a counterexample.
- Chart domains matter: a metric that is Einstein on a chart need not extend; check the boundary behaviour (completeness, conical singularities) separately, e.g. by the period of the angular coordinate.
- Independent second computation: for surfaces compute K from the metric (Theorema Egregium) and from the shape operator; for closed manifolds integrate to Gauss–Bonnet–Chern (`curvature-and-comparison.md`).

```python
import sympy as sp
u, v, a, c = sp.symbols('u v a c', positive=True)
b = a + c                                       # torus needs b > a
def gauss_two_ways(r, z):
    """Surface (r(u)cos v, r(u)sin v, z(u)): K from the metric alone and from the shape operator."""
    X = sp.Matrix([r*sp.cos(v), r*sp.sin(v), z])
    Xu, Xv = X.diff(u), X.diff(v)
    E, F, G = Xu.dot(Xu), Xu.dot(Xv), Xv.dot(Xv)
    assert sp.simplify(F) == 0
    K_intr = -sp.diff(sp.diff(sp.sqrt(G), u)/sp.sqrt(E), u)/sp.sqrt(E*G)     # orthogonal metric
    N = Xu.cross(Xv); N = N/sp.sqrt(N.dot(N))
    L, M, Nn = X.diff(u, 2).dot(N), X.diff(u, v).dot(N), X.diff(v, 2).dot(N)
    K_extr = (L*Nn - M**2)/(E*G - F**2)
    return sp.simplify(K_intr), sp.simplify(K_extr), sp.sqrt(E*G)
K1, K2, dA = gauss_two_ways(a*sp.sin(u), a*sp.cos(u))           # sphere radius a, u in (0, pi)
assert sp.simplify(K1 - 1/a**2) == 0 and sp.simplify(K2 - 1/a**2) == 0
K1, K2, dA = gauss_two_ways(b + a*sp.cos(u), a*sp.sin(u))      # torus
assert sp.simplify(K1 - K2) == 0 and sp.simplify(dA**2 - (a*(b + a*sp.cos(u)))**2) == 0
assert sp.simplify(K1 - sp.cos(u)/(a*(b + a*sp.cos(u)))) == 0
total = sp.integrate(sp.integrate(sp.simplify(K1*a*(b + a*sp.cos(u))), (u, 0, 2*sp.pi)), (v, 0, 2*sp.pi))
assert total == 0                                               # Gauss-Bonnet: 2*pi*chi(T^2) = 0
```

SymPy pitfall seen in this recipe: with `b` an unconstrained positive symbol, `integrate` of `sqrt(E*G)` fails on the undecidable `b ≥ a`; encode the inequality in the symbols (`b = a + c`, `c > 0`).

## Discrete differential geometry: what converges
- Discrete Gauss–Bonnet is exact: the angle defects 2π − Σ angles sum to 2πχ on any closed triangulated surface, whatever the mesh quality. Use it as a mesh sanity check, not as evidence that pointwise curvature is right.
- Hausdorff convergence of meshes does not give convergence of area, normals, curvature or the Laplacian; the Schwarz lantern is the witness. Convergence of these quantities needs convergence of normals as well (in practice, shape-regular triangles and mesh size → 0).
- Cotangent Laplacian: the weight of edge ij is (cot α + cot β)/2 with α, β the opposite angles; it is negative when α + β > π (a non-Delaunay edge), and the discrete maximum principle then fails. Use an intrinsic Delaunay triangulation (`use_robust=True` in potpourri3d) before relying on positivity.
- Heat-method distance ([Crane–Weischedel–Wardetzky, arXiv:1204.6216](https://arxiv.org/abs/1204.6216)) is approximate, smoothed by the time step (`t_coef`), and poor on very coarse meshes (potpourri3d README). `EdgeFlipGeodesicSolver` shortens a path to a locally shortest one; global minimality is not certified. For exact polyhedral distance use an exact (MMP-type) algorithm.

```python
import numpy as np
def lantern(m, n, r=1.0, h=1.0):
    """Schwarz lantern on the unit cylinder: n+1 rings of m points, odd rings rotated by pi/m."""
    ang = lambda i, j: (2*j + (i % 2))*np.pi/m
    V = np.array([(r*np.cos(ang(i, j)), r*np.sin(ang(i, j)), h*i/n) for i in range(n + 1) for j in range(m)])
    T = []
    for i in range(n):
        for j in range(m):
            a, b = i*m + j, i*m + (j + 1) % m
            c, d = (i + 1)*m + j, (i + 1)*m + (j + 1) % m
            T += [(a, b, c), (b, d, c)] if i % 2 == 0 else [(a, b, d), (a, d, c)]
    T = np.array(T)
    return 0.5*np.linalg.norm(np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]), axis=1).sum()
exact = 2*np.pi                                  # lateral area of the unit cylinder of height 1
A_fine, A_bad = lantern(64, 64), lantern(16, 2000)
assert abs(A_fine - exact) < 0.05 and A_bad > 30*exact
assert 1 - np.cos(np.pi/16) < 0.02               # both meshes lie within 0.02 of the cylinder
```

```python
import numpy as np
p = (1 + 5**0.5)/2                               # icosahedron, then distorted radially
V = np.array([(-1, p, 0), (1, p, 0), (-1, -p, 0), (1, -p, 0), (0, -1, p), (0, 1, p),
              (0, -1, -p), (0, 1, -p), (p, 0, -1), (p, 0, 1), (-p, 0, -1), (-p, 0, 1)], float)
F = [(0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),(11,10,2),(10,7,6),(7,1,8),
     (3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),(4,9,5),(2,4,11),(6,2,10),(8,6,7),(9,8,1)]
V = V*np.random.default_rng(0).uniform(0.5, 2.0, (12, 1))
defect = np.full(12, 2*np.pi)
for f in F:
    for k in range(3):
        i, j, l = f[k], f[(k + 1) % 3], f[(k + 2) % 3]
        e1, e2 = V[j] - V[i], V[l] - V[i]
        defect[i] -= np.arccos(e1 @ e2/np.linalg.norm(e1)/np.linalg.norm(e2))
chi = len(V) - 30 + len(F)
assert chi == 2 and abs(defect.sum() - 2*np.pi*chi) < 1e-12
```

Scaling: the symbolic recipes are fine to dimension 4 with diagonal metrics; for dense 4D metrics prefer SageManifolds or xAct with `simplify_full` per component. Mesh routines scale to millions of vertices; the convergence caveats do not improve with size unless triangle shape is controlled.
