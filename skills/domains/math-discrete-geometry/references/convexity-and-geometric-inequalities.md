# Convexity and geometric inequalities: Brunn–Minkowski, mixed volumes, volume products, ellipsoids

Statuses checked against the cited abstracts on 2026-12-09.

## Decision map

| Shape | Machinery | Exact hypotheses and yield | Where it stops |
|---|---|---|---|
| Lower bound vol(K + L) | Brunn–Minkowski | vol(K+L)^{1/n} ≥ vol(K)^{1/n} + vol(L)^{1/n} for nonempty compact sets; for convex bodies equality iff homothetic | Equality analysis of non-convex sets and quantitative stability need separate results |
| Volume of λ₁K₁ + … + λ_mK_m, root counts | Mixed volumes; polarization | n!·V(K₁,…,K_n) = Σ_{S⊆[n]} (−1)^{n−|S|} vol(Σ_{i∈S} K_i), exact for lattice polytopes | Exponential in n; BKK root counts via mixed volume belong to `math-algebraic-geometry` |
| Quadratic inequality among mixed volumes | Alexandrov–Fenchel: V(K₁,K₂,K₃,…)² ≥ V(K₁,K₁,K₃,…)·V(K₂,K₂,K₃,…) | Gives log-concavity of mixed-volume sequences (Minkowski's quadratic inequality; Stanley's log-concavity for linear extensions of posets) | Equality cases fully known only for polytopes (below) |
| Volume product vol(K)·vol(K°) | Mahler conjecture: minimum 4^n/n! for symmetric K (cube, cross-polytope) | Proved n = 2 and symmetric n = 3 | Open for n ≥ 4; non-symmetric (simplex) version separate |
| Hyperplane sections of an isotropic body | Slicing / isotropic constant L_n | L_n bounded by an absolute constant (2024) | Constant not explicit in a useful range |
| Union or intersection area after moving balls apart | Kneser–Poulsen | Plane: union area does not decrease, intersection does not increase | d ≥ 3 open in general |
| Best ellipsoid inside or around K | John / Löwner; log-det convex program | E ⊆ K ⊆ nE (√n·E for symmetric K) | Numerical output; certify by contact points |

## Results with status

- Alexandrov–Fenchel equality cases: settled for convex polytopes by Shenfeld–van Handel ([arXiv:2011.04059](https://arxiv.org/abs/2011.04059), final version), with three mechanisms: translation, support and dimensionality. For general (non-polytope) convex bodies the extremal characterization is still open beyond special classes; Schneider's conjectures were shown incomplete. Do not quote "equality iff homothetic" for AF: polytope extremals include non-homothetic bodies through the support mechanism.
- Mahler: symmetric case in dimension 3 proved with its equality condition by Iriyeh–Shibata ([arXiv:1706.01749](https://arxiv.org/abs/1706.01749), Duke 169 (2020)). Dimension 2 is Mahler's own theorem. For n ≥ 4 only a c^n-factor (Bourgain–Milman type) is known. A numerical search over zonotopes or Hanner polytopes meets many equality cases (all Hanner polytopes have product 4^n/n!), so a numerical minimizer is not evidence of uniqueness.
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
