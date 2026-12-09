# Resolutions, Betti tables, regularity and local cohomology

Macaulay2 1.26.11 in the lab (2026-12-09), packages BoijSoederberg, SimplicialComplexes, SimplicialDecomposability, Depth; outputs pasted from that run. Computing Tor/Ext, pruning presentations and D-module `localCohom` for non-maximal ideals belong to `math-homological-algebra`.

## Betti tables

- `betti res M` for homogeneous M over k[x_1..x_n]: the tally key `(i,{j},j) => b` is β_{i,j} = dim_k Tor_i(M,k)_j; the printed table puts β_{i,j} in column i, row j − i. Regularity is the last nonzero row. Inhomogeneous input gives a non-minimal resolution (see `math-homological-algebra`).
- Betti numbers depend on the field. The 6-vertex triangulation of RP² (facets 123 134 145 156 126 235 245 246 346 356):

```macaulay2
needsPackage "Depth"; needsPackage "SimplicialComplexes";
S = QQ[e_1..e_6];
D = simplicialComplex {e_1*e_2*e_3, e_1*e_3*e_4, e_1*e_4*e_5, e_1*e_5*e_6, e_1*e_2*e_6,
     e_2*e_3*e_5, e_2*e_4*e_5, e_2*e_4*e_6, e_3*e_4*e_6, e_3*e_5*e_6};
fVector D                                     -- {1, 6, 15, 10}
I = ideal D; (depth(S^1/I), dim(S^1/I))      -- (3, 3): CM over QQ
betti res I                                   -- 1; 10 in degree 3; 15 in degree 4; 6 in degree 5
S3 = ZZ/3[e_1..e_6]; I3 = substitute(I, S3);
(depth(S3^1/I3), betti res I3)               -- depth 3; the same table over ZZ/3
S2 = ZZ/2[e_1..e_6]; I2 = substitute(I, S2);
depth(S2^1/I2)                                -- 2: not CM
betti res I2                                  -- the same plus (3,{6},6) => 1 and (4,{6},6) => 1
```
  A QQ computation therefore certifies nothing over ZZ/p; the converse also fails. Passing to an initial ideal can only raise graded Betti numbers (upper semicontinuity), so `betti res monomialIdeal leadTerm I` is an upper bound, not the answer.

## Boij–Söderberg theory as a tool

- Theorem (Eisenbud–Schreyer, [arXiv:0712.1843](https://arxiv.org/abs/0712.1843), JAMS 2009; over any field): the Betti table of a graded CM module over a polynomial ring is a positive rational combination of pure tables whose degree sequences form a chain. Boij–Söderberg ([arXiv:0803.1645](https://arxiv.org/abs/0803.1645)) extended this to all graded modules, using pure tables of varying length.
- The pure table with degrees d_0 < … < d_c has β_i proportional to ∏_{j≠i} 1/|d_j − d_i|; `pureBetti {0,2,3}` returns `{1, 3, 2}`.
- Use it to rule tables out: a candidate table that `decompose` cannot write with nonnegative coefficients is the table of no module. The converse fails: lying in the cone only guarantees that some integer multiple is a Betti table.

```macaulay2
needsPackage "BoijSoederberg"; T = QQ[a,b,c,d]; R = QQ[x,y,z,w];
decompose betti res minors(2, matrix{{a,b,c},{b,c,d}})   -- (1)*(table 1,3,2): pure, CM
decompose betti res (R^1/intersect(ideal(x,y),ideal(z,w)))
-- (1/3)*(pure 1,6,8,3 in degrees 0,2,3,4) + (2/3)*(pure 1,3,2 in degrees 0,2,3): non-CM, mixed lengths
```

- Consequence: the Herzog–Huneke–Srinivasan multiplicity bounds. For S/I CM of codimension c with minimal shifts m_i and maximal shifts M_i, ∏ m_i / c! ≤ e(S/I) ≤ ∏ M_i / c! (Eisenbud–Schreyer); the upper bound holds without CM (Boij–Söderberg abstract). The twisted cubic cone has shifts 2, 3, so e = 6/2 = 3, matching `degree`.

## Castelnuovo–Mumford regularity

- reg M = max{j − i : β_{i,j} ≠ 0} = max{a_i(M) + i}, where a_i(M) is the top nonzero degree of H^i_m(M). Compute with `regularity`; read local cohomology through the Ext groups below when you need which a_i is responsible.
- Gruson–Lazarsfeld–Peskine: reg I_C ≤ deg C − codim C + 1 for a nondegenerate reduced irreducible curve; the rational quartic attains it (`regularity J` = 3, `degree J` = 4, codim 2).
- The Eisenbud–Goto conjecture (the same bound for nondegenerate primes in general) is false: McCullough–Peeva ([JAMS 31 (2018) 473–496](https://doi.org/10.1090/jams/891)) prove that the regularity of nondegenerate homogeneous prime ideals is not bounded by any polynomial function of the degree, over any field. Their Rees-like algebra method turns an ideal into a prime with controlled pd, reg, degree and depth; reuse it when building counterexamples. The bound does hold for projective curves, smooth surfaces, smooth threefolds in P⁵, ACM varieties and codimension-2 toric varieties, and it fails for nondegenerate surfaces in P⁴ (Han–Kwak, [arXiv:2210.07174](https://arxiv.org/abs/2210.07174), Trans. AMS 377 (2024) 5561–5581): re-check the status for your class.

## Local cohomology

| Statement | Hypotheses | Source |
|---|---|---|
| depth_I M = min{i : H^i_I(M) ≠ 0} | A Noetherian, M finite, IM ≠ M | [Stacks 0AVZ](https://stacks.math.columbia.edu/tag/0AVZ) |
| Grothendieck vanishing: H^i_I(M) = 0 for i > dim Supp M; so cd(A, I) ≤ dim A | I finitely generated, M finite | [Stacks 0DXC](https://stacks.math.columbia.edu/tag/0DXC) |
| Grothendieck non-vanishing: H^{dim M}_m(M) ≠ 0 | (A, m) Noetherian local, M ≠ 0 finite | Bruns–Herzog Thm 3.5.7 |
| Hartshorne–Lichtenbaum: cd(A, I) < dim A | A Noetherian local; dim V(IÂ + p) ≥ 1 for every minimal prime p of Â with dim Â/p = dim A | [Stacks 0EB6](https://stacks.math.columbia.edu/tag/0EB6) |
| Čech bound: H^i_I = 0 for i > ara(I), the number of elements generating I up to radical | any ring | Čech complex |

- Graded recipe over S = k[x_1..x_n]: H^i_m(M) is the graded k-dual of Ext^{n−i}_S(M, S(−n)) (local duality; statement and hypotheses in `math-homological-algebra`). So `Ext^(n-i)(M, S^{-n}) == 0` decides H^i_m(M) = 0, its dimension and degree measure it, and M is generalized CM iff Ext^{n−i}_S(M, S) has finite length for every i < dim M.

```macaulay2
R = QQ[x,y,z,w]; M = R^1/intersect(ideal(x,y), ideal(z,w));
apply(0..4, i -> (i, dim Ext^i(M, R^{-4}), degree Ext^i(M, R^{-4})))
-- ((0,-1,0),(1,-1,0),(2,2,2),(3,0,1),(4,-1,0)): H^2_m top (dim 2, mult 2), H^1_m of length 1, so depth 1
```

- Cohomological dimension certifies non-generation up to radical. For I = (x,y) ∩ (z,w) in S = k[x,y,z,w], Mayer–Vietoris with H^i_{(x,y)}(S) = H^i_{(z,w)}(S) = 0 for i ≠ 2 gives H³_I(S) ≅ H⁴_m(S) ≠ 0. So cd = 3 > ht I = 2: the two planes are not cut out set-theoretically by 2 equations, although no Gröbner computation shows that.

## Monomial and Stanley–Reisner ideals

- Hochster's formula: β_{i,σ}(k[Δ]) = dim_k H̃_{|σ|−i−1}(Δ_σ; k) for each squarefree degree σ, with Δ_σ the restriction to σ; Hochster's local cohomology formula reads H^i_m(k[Δ]) from links. Reisner's criterion: k[Δ] is CM over k iff H̃_j(lk F; k) = 0 for every face F (including ∅) and j < dim lk F. Both are field-dependent through H̃(−; k). Eagon–Reiner: I_Δ has a linear resolution iff k[Δ^∨] is CM (Alexander dual: `dual D`). Source: Miller–Sturmfels, *Combinatorial Commutative Algebra*, GTM 227, Ch. 1 and 5.
- Pure shellable ⇒ CM over every field. `isShellable` also accepts non-pure complexes (Björner–Wachs shellability, giving only sequential CM):

```macaulay2
needsPackage "SimplicialComplexes"; needsPackage "SimplicialDecomposability"; needsPackage "Depth";
Q = QQ[e_1..e_5]; D = simplicialComplex {e_1*e_2*e_3, e_3*e_4, e_4*e_5};
ideal D                       -- ideal(e_1*e_4, e_2*e_4, e_1*e_5, e_2*e_5, e_3*e_5)
fVector D                     -- {1, 5, 5, 1}
isShellable D                 -- true   (SimplicialDecomposability)
(depth(Q^1/ideal D), dim(Q^1/ideal D))   -- (2, 3): not CM
hilbertSeries(Q^1/ideal D, Reduce=>true) -- (1+2*T-2*T^2)/((1-T)^3)
```

```python
from itertools import combinations, combinations_with_replacement as cwr
from math import comb

# Delta on vertices 1..5 with facets 123, 34, 45 (non-pure, contractible).
facets = [{1, 2, 3}, {3, 4}, {4, 5}]
faces = {frozenset(s) for F in facets for r in range(len(F) + 1) for s in combinations(sorted(F), r)}
f = [sum(1 for s in faces if len(s) == j) for j in range(4)]      # f_{-1}, f_0, f_1, f_2
assert f == [1, 5, 5, 1]
# k[Delta] has a k-basis of monomials whose support is a face (Stanley-Reisner).
def H_count(i):
    return sum(1 for m in cwr(range(1, 6), i) if frozenset(m) in faces)
def H_formula(i):            # monomials of degree i with support exactly a j-face: C(i-1, j-1)
    return 1 if i == 0 else sum(f[j] * comb(i - 1, j - 1) for j in range(1, 4))
assert all(H_count(i) == H_formula(i) for i in range(9))
# h-vector: h(t) = sum_j f_{j-1} t^j (1-t)^(d-j), d = dim k[Delta] = 3
d = 3
h = [0] * (d + 1)
for j in range(d + 1):
    for a in range(d - j + 1):
        h[j + a] += f[j] * comb(d - j, a) * (-1) ** a
assert h == [1, 2, -2, 0]    # Macaulay2: hilbertSeries = (1+2T-2T^2)/(1-T)^3
assert min(h) < 0            # so k[Delta] is not CM, although Delta is (non-pure) shellable
```

- Scaling: Hochster's formula turns a Betti number into a homology computation on induced subcomplexes, which is cheaper than a resolution once n exceeds about 15 vertices; compute H̃ over the field in question (`math-topology` for homology software). Combinatorial properties of Δ (shellability, f- and h-vectors, the g-theorem) are owned by `math-combinatorics`.
