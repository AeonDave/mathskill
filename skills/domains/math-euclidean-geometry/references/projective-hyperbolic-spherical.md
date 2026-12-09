# Projective, inversive, hyperbolic and spherical computation

Runs: SymPy 1.14 and mpmath (Windows Python); Sage 10.10 `HyperbolicPlane` and SnapPy 3.3.2 (lab), 2026-12-09.

## Projective plane: compute with homogeneous coordinates

- Point p = (x:y:w), line l = (a:b:c), incidence l·p = 0. Line through p, q = p × q; meet of two lines = l × m; three points collinear iff det[p q r] = 0. Points at infinity have w = 0; parallel lines meet there. This removes every "if the lines are not parallel" case split from a proof or a program.
- Euclidean notions are projective relative to the **circular points** I, J = (1 : ±i : 0): circles are the conics through I and J, perpendicularity is harmonic separation by the isotropic lines through I, J, and Laguerre's formula gives angles as (1/2i)·log of a cross-ratio. This is why algebraic provers over C need isotropy exclusions (`automated-proving`).
- Cross-ratio convention: (a,b;c,d) = ((c−a)(d−b))/((c−b)(d−a)) here; sources differ by a permutation, which changes λ to one of 1/λ, 1−λ, 1/(1−λ), (λ−1)/λ, λ/(λ−1). Harmonic means −1 in this convention. State the convention before quoting a value.
- **Concyclicity test**: four distinct points of C are concyclic or collinear iff their cross-ratio is real. Exact, no circle construction needed.
- **Pascal / Brianchon / Desargues / Pappus as tools**: six points lie on a conic iff the 6×6 matrix of (x², xy, y², xw, yw, w²) is singular (exact test); Pascal's line then exists, and Brianchon is its dual for six tangents. Desargues holds in every projective plane coordinatized by a division ring, Pappus exactly when the ring is commutative; both can fail in non-Desarguesian finite planes (`math-combinatorial-designs`). Projective statements proved over C transfer to any field only if the proof avoids characteristic-specific steps (in characteristic 2, the diagonal points of a complete quadrangle are collinear, Fano).

## Conics and pencils

- Conic = symmetric 3×3 matrix C, p on it iff pᵀCp = 0; tangent at p is Cp; dual conic adj(C); degenerate iff det C = 0 (rank 2: two lines, rank 1: a double line).
- Intersecting two conics: the pencil C1 + λC2 has degenerate members at the roots of the cubic det(C1 + λC2) = 0. Split one degenerate member into two lines and intersect each with C1. Cost in field degree: a cubic, then square roots, so intersections of two conics need not be constructible by ruler and compass.

```python
from sympy import I, Rational as R, im, simplify, Matrix, symbols, expand, sqrt
cr = lambda a, b, c, d: (c - a)*(d - b)/((c - b)*(d - a))
P = [R(5), 3 + 4*I, -4 + 3*I, -5*I]          # on |z| = 5
Q = [R(5), 3 + 4*I, -4 + 3*I, 1 - 5*I]       # last point moved off the circle
assert im(simplify(cr(*P))) == 0 and im(simplify(cr(*Q))) != 0
x, y, l = symbols('x y l')
C1 = Matrix([[1, 0, 0], [0, 1, 0], [0, 0, -25]])     # x^2 + y^2 = 25
C2 = Matrix([[1, 0, 0], [0, 4, 0], [0, 0, -40]])     # x^2 + 4 y^2 = 40
assert expand((C1 + l*C2).det() + 5*(l + 1)*(4*l + 1)*(8*l + 5)) == 0   # roots -1, -1/4, -5/8
# l = -1 gives -3y^2 + 15 = 0: the line pair y = +-sqrt(5); intersect with C1
pts = [(sx*2*sqrt(5), sy*sqrt(5)) for sx in (1, -1) for sy in (1, -1)]
assert all(simplify(px**2 + py**2 - 25) == 0 and simplify(px**2 + 4*py**2 - 40) == 0 for px, py in pts)
```

## Inversive geometry and Möbius maps

- Möbius maps z ↦ (az+b)/(cz+d), ad − bc ≠ 0, form PGL(2,C) acting on the Riemann sphere; they preserve the complex cross-ratio and map circles-or-lines to circles-or-lines. Inversion in |z − c| = r is z ↦ c + r²/conj(z − c): anti-holomorphic, it sends the cross-ratio to its conjugate.
- A Möbius map is determined by three point images: solve via cross-ratio equality (z, z1; z2, z3) = (w, w1; w2, w3). Classify by trace² /det: real in [0,4) elliptic, = 4 parabolic (or identity), real > 4 hyperbolic, otherwise loxodromic.
- To prove a tangency or concyclicity statement, invert at a point where many circles meet: they become lines, and the claim becomes linear.

## Hyperbolic plane: models and conversions (curvature −1)

| Model | Distance | Geodesics, angles |
|---|---|---|
| Poincaré disk, metric 4|dz|²/(1−|z|²)² | cosh d = 1 + 2|z−w|²/((1−|z|²)(1−|w|²)); stable: d = 2 asinh(|z−w|/√((1−|z|²)(1−|w|²))) | circle arcs orthogonal to the boundary; conformal |
| Klein disk | cosh d = (1 − u·v)/√((1−|u|²)(1−|v|²)) | straight chords; **not conformal** |
| Hyperboloid t² − X² − Y² = 1, t > 0 | cosh d = tT − xX − yY (minus the Minkowski product) | plane sections through 0; isometries are SO⁺(2,1) matrices |
| Upper half plane | cosh d = 1 + |z−w|²/(2 Im z Im w) | semicircles orthogonal to R; isometries PSL(2,R) |

Conversions (disk z): Klein k = 2z/(1+|z|²), back z = k/(1+√(1−|k|²)); hyperboloid (t, X, Y) = (1+|z|², 2 Re z, 2 Im z)/(1−|z|²), back z = (X + iY)/(1 + t).

Pitfalls: (1) Metrics |dz|/(1−|z|²) or 2|dz|/(1−|z|²) differ by factors (curvature −4 versus −1); check the curvature before comparing areas or lengths. (2) The Cayley map is not unique: Sage's `PD → UHP` is w = (z + i)/(iz + 1) (0 ↦ i), not the textbook i(1+z)/(1−z). (3) `acosh` of a number near 1 loses half the digits for short distances; on the hyperboloid, far points lose all digits to cancellation. Use the asinh form or more precision.

```python
import math
import mpmath as mp
mp.mp.dps = 30
eps = mp.mpf(10)**-25
to_klein = lambda z: 2*z/(1 + abs(z)**2)
from_klein = lambda k: k/(1 + mp.sqrt(1 - abs(k)**2))
def to_hyperboloid(z):
    s = 1 - abs(z)**2
    return ((1 + abs(z)**2)/s, 2*z.real/s, 2*z.imag/s)
to_uhp_sage = lambda z: (z + 1j)/(1j*z + 1)
d_disk = lambda z, w: 2*mp.asinh(abs(z - w)/mp.sqrt((1 - abs(z)**2)*(1 - abs(w)**2)))
d_klein = lambda u, v: mp.acosh((1 - (u.real*v.real + u.imag*v.imag))/mp.sqrt((1 - abs(u)**2)*(1 - abs(v)**2)))
d_hyp = lambda P, Q: mp.acosh(P[0]*Q[0] - P[1]*Q[1] - P[2]*Q[2])
d_uhp = lambda z, w: mp.acosh(1 + abs(z - w)**2/(2*z.imag*w.imag))
z, w = mp.mpc('0.3', '0.4'), mp.mpc('-0.5', '0.1')
D = d_disk(z, w)
assert abs(D - mp.mpf('1.96302403290563')) < 1e-13                 # Sage H.PD() dist, lab run
for other in (d_klein(to_klein(z), to_klein(w)), d_hyp(to_hyperboloid(z), to_hyperboloid(w)),
              d_uhp(to_uhp_sage(z), to_uhp_sage(w))):
    assert abs(other - D) < eps
assert abs(from_klein(to_klein(z)) - z) < eps
assert abs(to_uhp_sage(z) - mp.mpc(4, 5)/3) < eps                 # Sage prints 1.333.. + 1.666..*I
# Ideal tetrahedron, dihedral angles a+b+c = pi: volume L(a)+L(b)+L(c), L(t) = Cl_2(2t)/2
L = lambda t: mp.clsin(2, 2*t)/2
assert abs(2*3*L(mp.pi/3) - mp.mpf('2.029883212819307250042405108549')) < eps  # SnapPy volume of 4_1
# Spherical distance between unit vectors: atan2(|u x v|, u.v) is accurate where acos is not
uf, vf = [1.0, 0.0, 0.0], [math.cos(1e-9), math.sin(1e-9), 0.0]
assert math.acos(sum(a*b for a, b in zip(uf, vf))) == 0.0
assert abs(math.atan2(abs(uf[0]*vf[1] - uf[1]*vf[0]), sum(a*b for a, b in zip(uf, vf))) - 1e-9) < 1e-24
```

Sage (lab): `H = HyperbolicPlane(); P = H.PD(); P.get_point(I/2).dist(P.get_point(0))` returns `arccosh(5/3)` exactly; with `CC` input it returns floats. Models: `H.UHP()`, `H.PD()`, `H.KM()`, `H.HM()`.

## Trigonometry for computation

- Hyperbolic (curvature −1): cosh c = cosh a cosh b − sinh a sinh b cos γ; sinh a / sin α = sinh b / sin β; area = π − (α+β+γ); triangles are determined up to congruence by their angles. Right angle at γ: cosh c = cosh a cosh b.
- Spherical (unit sphere): cos c = cos a cos b + sin a sin b cos γ; area = α+β+γ−π. For small sides use haversines or the atan2 form above; l'Huilier's formula gives the area from side lengths without angles. Near-antipodal points make the shortest arc non-unique.
- Curvature K ≠ ±1: scale lengths by √|K| before applying the formulas, and areas by 1/|K|.

## Ideal polyhedra and volumes

An ideal hyperbolic tetrahedron is determined by its dihedral angles α+β+γ = π (opposite edges equal) and has volume Л(α)+Л(β)+Л(γ), with Л(θ) = −∫₀^θ log|2 sin t| dt = Cl₂(2θ)/2 (mpmath `clsin(2, 2*t)/2`). The regular one (all π/3) has volume 1.01494160640965362502…, and the figure-eight knot complement is two of them: the snippet reproduces SnapPy's verified value. For volumes of cusped 3-manifolds, shapes from gluing equations and verified hyperbolicity (`M.volume(verified=True, bits_prec=100)` returned `2.029883212819307250042405109?`; `M.verify_hyperbolicity()[0]` returned `True`), go to `math-low-dimensional-topology`. A float `M.volume()` is not a proof of hyperbolicity.
