# Convexity and geometric inequalities: Brunn–Minkowski, mixed volumes, volume products, ellipsoids

## Decision map

| Shape | Machinery | Exact hypotheses and yield | Where it stops |
|---|---|---|---|
| Lower bound vol(K + L) | Brunn–Minkowski | vol(K+L)^{1/n} ≥ vol(K)^{1/n} + vol(L)^{1/n} for nonempty compact sets; for convex bodies equality iff homothetic | Equality analysis of non-convex sets and quantitative stability need separate results |
| Volume of λ₁K₁ + … + λ_mK_m, root counts | Mixed volumes; polarization | n!·V(K₁,…,K_n) = Σ_{S⊆[n]} (−1)^{n−|S|} vol(Σ_{i∈S} K_i), exact for lattice polytopes | Exponential in n; BKK root counts via mixed volume belong to `math-algebraic-geometry` |
| Quadratic inequality among mixed volumes | Alexandrov–Fenchel: V(K₁,K₂,K₃,…)² ≥ V(K₁,K₁,K₃,…)·V(K₂,K₂,K₃,…) | Gives log-concavity of mixed-volume sequences (Minkowski's quadratic inequality; Stanley's log-concavity for linear extensions of posets) | Equality cases fully known only for polytopes (below) |
| Minimum volume product | Symmetric vs general Mahler statements | Different constants and equality classes | For a moving center certify a lower bound by polar centroids |
| Hyperplane sections of an isotropic body | Slicing / isotropic constant L_n | L_n bounded by an absolute constant (2024) | Constant not explicit in a useful range |
| Union or intersection area after moving balls apart | Kneser–Poulsen | Plane: union area does not decrease, intersection does not increase | d ≥ 3 open in general |
| Best ellipsoid inside or around K | John / Löwner; log-det convex program | E ⊆ K ⊆ nE (√n·E for symmetric K) | Numerical output; certify by contact points |

## Results with status

- Alexandrov–Fenchel equality cases: settled for convex polytopes by Shenfeld–van Handel ([arXiv:2011.04059](https://arxiv.org/abs/2011.04059), final version), with three mechanisms: translation, support and dimensionality. For general (non-polytope) convex bodies the extremal characterization is still open beyond special classes; Schneider's conjectures were shown incomplete. Do not quote "equality iff homothetic" for AF: polytope extremals include non-homothetic bodies through the support mechanism.
- [Symmetric 3D proof and equality, Iriyeh–Shibata](https://arxiv.org/abs/1706.01749). For arbitrary dimension and a center certificate see below.
- Slicing: Guan proved L_n ≤ C log log n ([arXiv:2412.09075](https://arxiv.org/abs/2412.09075), Dec 2024), and Klartag–Lehec ([arXiv:2412.15044](https://arxiv.org/abs/2412.15044), Dec 2024) used it with Milman's M-ellipsoids, stochastic localization and Eldan–Mikulincer stability to prove: every convex body K ⊂ R^n of volume one has a hyperplane section of (n−1)-volume > c, c universal. Cite both arXiv versions and check the journal status; the constant c is not given numerically in a form useful for small n.
- Kneser–Poulsen: Bezdek–Connelly prove the planar case for arbitrary (not only continuous) rearrangements that do not decrease any pairwise centre distance ([math/0108098](https://arxiv.org/abs/math/0108098)). In R³ and above the general statement is open as of their paper; re-check partial results (continuous contractions, few balls) before relying on one.
- John: B^n is the maximal-volume ellipsoid in K ⊇ B^n iff there are contact points u_i ∈ ∂K ∩ S^{n−1} and weights c_i > 0 with Σ c_i u_i u_iᵀ = I_n and Σ c_i u_i = 0. After a numerical solve, round the contact points and weights and check these identities exactly: that is the certificate, not the solver status.

## Computing

- Minimum-volume enclosing ellipsoid of points x_i: maximize log det A subject to |A x_i + b| ≤ 1, A ⪰ 0. CVXPY 1.9.4 in the lab, square vertices plus an interior point: status `optimal`, solver `SCS`, A ≈ `[[0.707109, 1e-06], [1e-06, 0.707106]]`, i.e. the circle of radius √2 with error about 1e-6. Treat as numerical; certify by John's condition for the transformed body. The inscribed (John) ellipsoid of an H-polytope {a_jᵀx ≤ b_j} is the analogous program with |B a_j| + a_jᵀd ≤ b_j.
- Volumes and lattice-point counts of polytopes: exact with Normaliz or Sage (`polytopes-and-lattice-points.md`); never with floating hull volumes when the claim is an equality case.

## Runnable checks

The Ehrhart polynomial of a lattice polytope fixes the volume (leading coefficient) but lattice points alone do not: the Reeve tetrahedra T_r = conv{0, e₁, e₂, (1,1,r)} all contain exactly four lattice points, have volume r/6, and for r ≥ 13 a negative linear coefficient. Brute-force counts of tT_r match L(t) = (r/6)t³ + t² + (2 − r/6)t + 1, the formula Normaliz and Sage print for r = 3 and r = 13.

```python
from fractions import Fraction as F
from itertools import product

def count(r, t):  # lattice points of t*T_r; facets z >= 0, ry >= z, rx >= z, rx + ry - z <= r t
    return sum(1 for x, y, z in product(range(t + 1), range(t + 1), range(r * t + 1))
               if r * y >= z and r * x >= z and r * x + r * y - z <= r * t)

def ehrhart(r, t):
    return F(r, 6) * t**3 + t**2 + (2 - F(r, 6)) * t + 1

for r in (1, 3, 13):
    assert all(count(r, t) == ehrhart(r, t) for t in range(1, 5))
    assert count(r, 1) == 4          # four lattice points for every r: no Pick formula in dimension 3
assert 2 - F(13, 6) < 0              # negative linear Ehrhart coefficient
```

Minkowski's inequality V(K,L)² ≥ vol(K)·vol(L) in the plane (the n = 2 case of Alexandrov–Fenchel), strict for a square and a triangle, equality for homothetic squares; mixed area by polarization with exact hulls:

```python
from fractions import Fraction as F

def hull(pts):  # Andrew monotone chain, exact
    pts = sorted(set(pts))
    cross = lambda o, a, b: (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])
    lo, up = [], []
    for p in pts:
        while len(lo) > 1 and cross(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) > 1 and cross(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]

def area(P):
    return F(sum(P[i][0]*P[i-1][1] - P[i-1][0]*P[i][1] for i in range(len(P))), -2)

def mixed(K, L):  # V(K,L) = (|K+L| - |K| - |L|) / 2
    return (area(hull([(a[0]+b[0], a[1]+b[1]) for a in K for b in L])) - area(K) - area(L)) / 2

sq, tri = hull([(0, 0), (1, 0), (0, 1), (1, 1)]), hull([(0, 0), (1, 0), (0, 1)])
big = hull([(0, 0), (3, 0), (0, 3), (3, 3)])
assert mixed(sq, tri) == 1 and mixed(sq, tri)**2 > area(sq) * area(tri)   # strict: not homothetic
assert mixed(sq, big)**2 == area(sq) * area(big)                           # equality: homothetic
```

The same polarization in dimension n needs exact volumes of 2^n − 1 Minkowski sums (Normaliz or Sage `volume()`); for mixed volumes of many polytopes in BKK applications use a dedicated mixed-volume code (`math-algebraic-geometry`).

## Certify a polar volume product when the center is unknown

For a compact convex K with interior in Rⁿ, n≥1, the [definition of the Santaló product](https://github.com/openai/math/blob/0a7d702ba75d/preprints/The-Mahler-Conjecture-for-General-Convex-Bodies-September-22-2026/build/sections/00-introduction.tex#L8-L31) minimizes `F(z)=|K|·|(K−z)°|` over interior z. An arbitrary center gives an **upper** bound. It suffices to refute a proposed universal lower bound if the computed value falls strictly below it. A larger value cannot certify the lower bound.

Use the September 2026 statements with the right equality criterion.

- The [symmetric declaration](https://github.com/openai/math/blob/0a7d702ba75d/lean/OAI/Analysis/Mahler/MainTheorem.lean#L12-L17) states `F(0) ≥ 4ⁿ/n!` for K=−K. [Equality](https://github.com/openai/math/blob/0a7d702ba75d/lean/OAI/Analysis/Mahler/Classification.lean#L534-L541) allows every invertible linear image of a Hanner body, including both cube and cross-polytope.
- The [general declaration](https://github.com/openai/math/blob/0a7d702ba75d/lean/OAI/Geometry/Convex/GeneralMahler/Theorem.lean#L17-L28) states `min_z F(z) ≥ (n+1)^(n+1)/(n!)²`, with equality exactly for simplices. These are geometric statements. A functional extension requires separate input.

**Independent rational bracket.** Put `P=(K−z)°`. Moving the center by h maps P onto the new polar by `y ↦ y/(1−h·y)`. This follows by rescaling its defining inequalities, with inverse given by −h. For an interior new center the denominator is bounded away from zero. The Jacobian determinant is `(1−h·y)^(−n−1)` by the rank-one determinant formula. Integrating shows F is strictly convex, with

`∇F(z)=(n+1)F(z) centroid(P)`.

A zero centroid of the **polar** certifies the optimum. The centroid of K can fail this test. For a rational polytope triangulate P, weighting simplex centroids by exact determinant volumes. Each probe gives a global affine lower bound `L_i(x)=F(z_i)+∇F(z_i)·(x−z_i)`. Choose nonnegative rational weights summing to one so the weighted gradients cancel. The resulting constant bounds the minimum from below. If a residual gradient remains, minimize the affine sum over the vertices of K. Use the smallest probe value as upper bound.

Example with trapezoid vertices (±1,0),(±2,1). Reflection puts the minimizing center at (0,t). The polar vertices are (0,−1/t), (0,1/(1−t)) and (±1/(1+t),−1/(1+t)). The two diagonals give area `1/(t−t³)`. The primal area is 3 and its centroid has height 5/9.

```python
from fractions import Fraction as Q
def F(t): return 3/(t-t**3)
def slope(t): return 3*(3*t*t-1)/(t-t**3)**2

a,b = Q(4,7),Q(7,12)
w = slope(b)/(slope(b)-slope(a))
assert 0<w<1 and w*slope(a)+(1-w)*slope(b)==0
lo = w*(F(a)-a*slope(a))+(1-w)*(F(b)-b*slope(b))
hi = min(F(a),F(b))
assert Q(779,100)<lo<hi<F(Q(5,9))
assert lo**2 < Q(243,4) < hi**2
```

Here differentiation gives t=1/√3 and exact product 9√3/2, checking the bracket independently. The same affine certificate works when no algebraic optimizer is available.
