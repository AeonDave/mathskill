# Which planar event survives the limit?

## Critical interfaces and actual crossings

Check the observable before reusing a 2026 preprint. The square-lattice laws below include every lattice vertex and every closed nearest-neighbour segment in the closure of a simple lattice polygon. Require uniform convergence of the counterclockwise boundary parametrizations with distinct tracked marks. Convergence of unmarked sets in Hausdorff distance alone leaves room for a long thin fjord.

- **Dobrushin strand.** At p=√q/(1+√q), κ=4π/arccos(−√q/2). For each fixed 1 ≤ q ≤ 4 the [October interface theorem](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Conformal-Limits-of-Critical-Square-Lattice-Random-Cluster-Interfaces-October-5-2026/build/sections/introduction.tex#L24-L147) gives chordal SLE_κ as an ordered curve up to reparametrization in bounded Jordan domains. Free arc a→b counterclockwise, other arc wired including both marks, its boundary edges open for drawing. The accompanying nested CLE claim concerns the whole plane. For [0 < q < 1](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Self-dual-random-cluster-interfaces-below-one-September-23-2026/build/sections/00-introduction.tex#L28-L92) use the separate self-dual interface result with a **smooth** Jordan boundary. A critical FK–Ising exploration (q=2, κ=16/3) differs from an [Ising spin interface (κ=3)](https://arxiv.org/abs/1312.0533).
- **Cardy observable.** For a,b,c,d counterclockwise, send a,c,d to 0,1,∞ in the upper half-plane and let x be the image of b. For the crossing ab↔cd the limit is the regularized beta Iₓ(1/3,1/3). Cycling the four labels one step takes x to 1−x. The symmetric square misses this implementation error. The [square bond theorem](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Square-lattice-FK-interfaces-and-nested-loops-for-1-leq-q-lt-4-September-23-2026/build/sections/introduction.tex#L225-L255) samples **all** edges, including boundary edges, independently at 1/2. Test an actual path between the closed arcs. The [annealed Voronoi theorem](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Cardys-formula-for-critical-Poisson-Voronoi-percolation-September-23-2026/build/sections/00-introduction.tex#L14-L50) uses closed black cells of a full-plane Poisson process of intensity ε⁻² at fair colors, confined to the closed quad. Both allow bounded Jordan quads. These are separate crossing statements. Touching a boundary arc is discontinuous for uniform curve convergence.
- **Exponents.** For square **bond** percolation the [separate corollary](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Square-lattice-FK-interfaces-and-nested-loops-for-1-leq-q-lt-4-September-23-2026/build/sections/introduction.tex#L259-L305) gives decay powers 5/48 for one arm and (4k²−1)/12 for 2k cyclically alternating primal/dual arms, fixed k and sufficiently large fixed inner radius. It gives 5/36 for density as p decreases to 1/2 from above, 43/18 for susceptibility counting finite clusters only and 4/3 for second-moment correlation length (both sides for the last two), with o(1) exponent errors. This supplies neither monochromatic multi-arm powers nor an extension to square **site** percolation.

### Detect a boundary or slope bug on four vertices

At finite volume use weights p^m(1−p)^{|E|−m}q^{k_ξ}, m open edges, k_ξ components after the boundary identifications including isolates. Start with free boundary and keep the sampled edges fixed. If the event A is existence of an actual path between two specified vertices, identifying just these two multiplies its **odds** by q. Indeed k decreases by one precisely on Aᶜ. For several boundary vertices the weight ratio depends on how many distinct components touch the wired set. For fixed q and boundary partition, differentiating the normalized weights gives

    dP(A)/dp = Cov(1_A,m) / [p(1−p)].

Under independent bonds and increasing A this equals the expected number of pivotal bonds, by varying their Bernoulli parameters one at a time. Substituting the pivotal count at q≠1 can give the wrong scale.

```python
from fractions import Fraction as Q
from itertools import product

edges = [(0,1),(1,2),(2,3),(3,0)]
def parts(A,wire):
    c = [{i} for i in range(4)]
    for i,j in [edges[k] for k in A]+list(wire):
        group = c[i]|c[j]
        for x in group: c[x] = group
    return c[0],sum(min(b)==i for i,b in enumerate(c))
def cross(A):
    return int(2 in parts(A,())[0])
def check(p,q,wire=()):
    num = den = joint = count = piv = 0
    for bits in product((0,1),repeat=4):
        A = {i for i,b in enumerate(bits) if b}
        m = len(A)
        w = p**m*(1-p)**(4-m)*q**parts(A,wire)[1]
        num += w*cross(A)
        den += w
        count += w*m
        joint += w*m*cross(A)
        piv += w*sum(cross(A|{i})-cross(A-{i}) for i in range(4))
    return num/den,(joint*den-count*num)/(den**2*p*(1-p)),piv/den
assert check(Q(1,2),1)==(Q(7,16),Q(3,2),Q(3,2))
assert check(Q(2,3),4)==(Q(5,21),Q(72,49),Q(8,7))
assert check(Q(2,3),4,[(0,2)])==(Q(5,9),Q(2),Q(4,3))
```

## Obtain a joint threshold vector from one colored geometry

The [2026 near-critical theorem](https://github.com/openai/math/blob/0a7d702ba75d/preprints/From-critical-crossings-to-quenched-near-critical-universality-in-Voronoi-percolation-October-5-2026/build/sections/01-introduction.tex#L69-L194) takes the annealed Cardy law as input. Use rational polygonal quads with rational marks. For each mesh **and model separately**, let M be the expected number of color pivotals for a left-to-right unit-square crossing at p=1/2. Average over both Poisson geometry and colors for Voronoi. Use p=clip(1/2+λ/M,0,1). A random normalization depending on the realized geometry changes the conditional law. The claim is weak convergence of the conditional joint threshold law **in probability over the environment** to the triangular reference, without a coupling across meshes.

1. Certify the finite Poisson window. Triangulate the closed quad. For each triangle exhibit **one** sampled nucleus within R of all three corners. Convexity puts the whole triangle within R. Require the distance from the quad to the unsampled exterior to exceed R. Subdivide or extend the window until this passes. Include nuclei outside the quad.
2. Intersect each closed cell with each closed triangle. Make a vertex per nonempty piece, join intersecting pieces, and attach terminals at the two target arcs. Include point contacts. Using a single vertex for a disconnected clipped cell can invent a path. In the U-shaped polygon with vertices (0,0),(4,0),(4,4),(3,4),(3,1),(1,1),(1,4),(0,4), the rectangle [−1,5]×[2,3] touches both outside vertical edges in **different** components. It is a possible Voronoi cell in a finite configuration. Put a nucleus at its centre and four more at its reflections across the sides. With these five nuclei and the two outside vertical edges as terminals, crossing occurs exactly when the bottom nucleus (2,3/2) is black. Merging disconnected pieces gives 1−(1−p)³ instead of p because the centre and top cells each spuriously span the gap.
3. Draw one uniform mark per **nucleus**, shared across its pieces, all quads and densities. Activate a nucleus's pieces together in increasing order and union only geometrically adjacent active pieces. The first terminal connection has density h=min_paths max_marks. Store the attaining path and the reachable set using marks strictly below h for a checkable upper and lower bound. On a nondegenerate finite crossing problem the λ threshold is M(h−1/2) almost surely.
4. With other marks fixed, compute h_on and h_off by making one color permanently black or white (use ±∞ for always or never crossing). Its pivotal interval is [h_on,h_off). Sum indicators at 1/2 to measure M after averaging. Joining disconnected fragments just because they share a mark breaks this test too.

### Check the conditional claim with two replicas

A scalar annealed curve, even its full derivative, cannot diagnose concentration over geometries. Let X be any bounded real statistic of the joint threshold vector. On each independently sampled environment η generate **two independent sets of marks**, preserving the coupling within each. Then

    Varη E[X|η] = E[X₁ X₂] − (E X)².

For an unbiased estimate of the second term pair across independent geometries. For weak convergence use bounded continuous cylinder tests of transformed thresholds (e.g. arctan). For indicators of hard cuts check the limiting boundary mass. A toy environment chooses two bonds in series or parallel equiprobably. The averaged connection curve is (p²+2p−p²)/2=p, identical to a single bond even after pivotal normalization. At p=1/2 the conditional means are 1/4 and 3/4, giving between-environment variance 1/16 versus zero for the single bond. Redrawing the geometry between replicas destroys the distinction.
