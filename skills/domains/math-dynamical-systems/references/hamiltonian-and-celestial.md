# Hamiltonian dynamics, celestial mechanics, billiards, certified periodic orbits

## Perturbation theory: hypotheses and strength

| Result | Hypotheses | Conclusion | Does not give |
|---|---|---|---|
| KAM (classical form, [Pöschel's lecture, arXiv:0908.2234](https://arxiv.org/abs/0908.2234), Thm. in §1) | H = h(p) + f(q,p) real analytic on D × Tⁿ; h nondegenerate (frequency map ∂h/∂p a diffeomorphism onto its image); frequencies ω Diophantine: \|⟨k,ω⟩\| ≥ α/\|k\|^τ for all k ≠ 0, with τ > n − 1 fixed; \|f\| ≤ ε small relative to α² | Every unperturbed torus with frequency in the (α-shrunk) Diophantine set persists as a slightly deformed Lagrangian torus; the persisting tori fill phase space up to measure O(α) | An open stable set; stability between tori for n ≥ 3 degrees of freedom; any statement for resonant tori, which are generically destroyed |
| Nekhoroshev 1977 (English translation in [Topics in Modern Math. (1985) 1–58](https://doi.org/10.1007/978-1-4684-1653-4_1)) | Analytic, h steep (convex is the standard case) | \|p(t) − p(0)\| ≤ C ε^b for \|t\| ≤ exp(C' ε^{−a}) on all orbits | Infinite-time stability |
| Arnold diffusion, 2.5 degrees of freedom ([Kaloshin–Zhang, arXiv:1212.1150](https://arxiv.org/abs/1212.1150); book, [Princeton 2020](https://doi.org/10.23943/princeton/9780691202525.001.0001)) | H₀(p) + εH₁(θ,p,t), θ ∈ T², strictly convex H₀, "generic" time-periodic H₁ | A ρ-dense orbit in T² × B² × T for small ε | Systems with more degrees of freedom: claimed in separate work; check the current literature and its genericity notion before citing a general statement |

- For two degrees of freedom (autonomous), KAM tori are 2-dimensional in a 3-dimensional energy surface and separate it: actions are stable for all time. From 2.5 or 3 degrees of freedom on, tori do not separate and diffusion is possible. This dimension count decides which claim is even available.
- KAM needs a small parameter far below physical values unless constants are made explicit; computer-assisted KAM (explicit-constant Newton schemes with interval arithmetic) closes that gap for concrete systems. Route the proof mechanics to `math-rigorous-numerics`.
- Good long-time energy behaviour of a symplectic integrator is evidence, not proof, of stability: the integrator follows a modified Hamiltonian, and bounded energy error says nothing about drift of the actions. Integrator choice belongs to `math-differential-equations`.

## n-body problem

| Question | Status (re-check) | Source |
|---|---|---|
| Figure-eight choreography, three equal masses | Exists (variational, minimizing action over a symmetry class), 2000 | [Chenciner–Montgomery, arXiv:math/0011268](https://arxiv.org/abs/math/0011268) |
| Local uniqueness and convexity of the eight; Gerver's SuperEight (4 bodies); a 6-body chain | Computer-assisted proofs (interval Krawczyk on a Fourier or shooting formulation), 2003 | [Kapela–Zgliczyński, arXiv:math/0304404](https://arxiv.org/abs/math/0304404) |
| Finitely many central configurations, n = 4, positive masses | Proved, Hampton–Moeckel ([Invent. Math. 163 (2006) 289–312](https://doi.org/10.1007/s00222-005-0461-0)) with BKK/Bernstein counting; also Albouy–Kaloshin; extended to all nonzero masses in [arXiv:2103.08906](https://arxiv.org/abs/2103.08906) (2021) | |
| Finitely many planar central configurations, n = 5 | Proved except possibly on a codimension-2 subvariety of mass space ([Albouy–Kaloshin, Ann. of Math. 176 (2012)](https://doi.org/10.4007/annals.2012.176.1.10)); exceptional cases treated by computer-assisted counts ([arXiv:2601.01165](https://arxiv.org/abs/2601.01165)); a full positive-mass proof is claimed in [arXiv:2610.28168](https://arxiv.org/abs/2610.28168) (October 2026, not refereed as of 2026-12-09) | |
| n ≥ 6 | Finiteness open (Smale's 6th problem, Chazy–Wintner) | |

- Counting central configurations numerically (homotopy continuation, Gröbner bases) for given masses gives a count only if the solver is certified: route to `math-algebraic-geometry` for certified polynomial-system solving.
- Variational existence of a choreography needs exclusion of collisions in the minimizer; this is the hard part of every such proof, not the minimization.

## Triangle billiards

- For the **whole unit-speed flow** on a nondegenerate Euclidean triangle, normalized area times uniform direction, test whether at least one angle divided by π is irrational. The [2026 Lean target](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/IrrationalTriangleBilliard.lean#L97-L121) gives ergodicity with the flow law a.e. The later [weak-mixing manuscript](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Weak-mixing-of-triangular-billiards-with-an-irrational-angle-October-5-2026/build/sections/introduction.tex#L3-L33) claims ergodicity of the product flow. A single direction has measure zero. In rational triangles the reflection group on directions is finite. Saturate a sufficiently short arc of positive length under this group to get a nonconstant invariant indicator, even when individual unfolded directional flows are ergodic.
- For a **periodic trajectory**, [Forni (2026), Theorem 1.1](https://arxiv.org/pdf/2606.10102#page=1) claims a regular periodic orbit for every finite bounded polygon. For an explicit word unfold along the specified reflections. Check that the straight segment hits the required open sides in order, never a corner, and returns after folding to the same position **and direction**. An almost-everywhere assertion does not settle this test.

For rational squared side lengths, clear denominators by a common factor. Return a witness 2cos(2θ) = (b+c−a)²/(bc)−2 for the angle opposite squared length a. At a rational multiple of π it is a rational algebraic integer (sum of a root of unity and its inverse), hence integral. Conversely the only possible integers −2 through 2 all give rational angles in units of π. No numerical rational reconstruction is needed.

```python
from fractions import Fraction
from operator import index

def irrational_angle(squares):
    x,y,z = map(index, squares)
    assert min(x,y,z) > 0 and 4*y*z > (y+z-x)**2
    for a,b,c in ((x,y,z), (y,z,x), (z,x,y)):
        u = Fraction((b+c-a)**2,b*c) - 2
        if u.denominator != 1:
            return u
    return None

assert irrational_angle([1,1,1]) is None
assert irrational_angle([1,3,4]) is None
assert irrational_angle([9,16,25]) == Fraction(14,25)
n = 10**20
assert (n+1)/n == 1
assert irrational_angle([n*n,(n+1)**2,n*n+(n+1)**2]) is not None
```

## Certify a periodic orbit

1. Formulate zeros of a map: fixed points of the Poincaré map Pᵏ(x) − x, or a multiple-shooting system G(x₀,…,x_{k−1}) = (f(x_i) − x_{i+1})_i, which is better conditioned for long periods; for flows add a section or a phase condition and the period as an unknown.
2. Compute an approximate zero in floating point (Newton, continuation).
3. Run interval Newton or Krawczyk on a box around it with interval enclosures of the map and its derivative (for flows, CAPD-type Taylor integrators supply both). Success proves existence and local uniqueness in that box.
4. Exclude lower periods (the image box is disjoint from the box), and enclose the eigenvalues or Floquet multipliers if stability is claimed.

```python
from flint import arb, arb_mat, fmpq
a, b = arb(fmpq(7, 5)), arb(fmpq(3, 10))          # Henon map, exact parameters
def H(x, y):  return 1 - a*x*x + y, b*x
def DH(x, y): return arb_mat([[-2*a*x, 1], [b, 0]])
def F(x, y):
    u, v = H(x, y); p, q = H(u, v)
    return arb_mat([[p - x], [q - y]])
def DF(x, y):
    u, v = H(x, y)
    return DH(u, v) * DH(x, y) - arb_mat([[1, 0], [0, 1]])
m = [arb("-0.47580005"), arb("0.29274002")]          # float approximation, untrusted
X = [m[0] + arb(0, "1e-4"), m[1] + arb(0, "1e-4")]
C = arb_mat([[c.mid() for c in row] for row in DF(*m).inv().tolist()])
I = arb_mat([[1, 0], [0, 1]])
K = arb_mat([[m[0]], [m[1]]]) - C*F(*m) + (I - C*DF(*X)) * arb_mat([[X[0] - m[0]], [X[1] - m[1]]])
assert all(X[i].contains_interior(K[i, 0]) for i in range(2))   # Krawczyk: unique zero of H∘H − id in X
u, v = H(*X)
assert not (X[0].overlaps(u) and X[1].overlaps(v))              # minimal period 2, not a fixed point
print(K[0, 0], K[1, 0])                                         # [-0.4758001 +/- 9.32e-8] [0.2927400 +/- 4.64e-8]
```

Scaling: the same test runs on periodic orbits of period hundreds with multiple shooting, and on flows with rigorous Taylor integration; the bottleneck is the wrapping effect of the enclosure, not the Krawczyk step. A failed inclusion is no information: shrink the box, raise precision or improve the preconditioner.
