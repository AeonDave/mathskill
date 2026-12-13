# Incidence and combinatorial geometry: incidences, distances, Tverberg-type and Ramsey-type configurations

## Incidence bounds

| Shape | Machinery | Bound and hypotheses | Where it stops |
|---|---|---|---|
| m points, n lines in R² | Szemerédi–Trotter | I = O(m^{2/3}n^{2/3} + m + n), tight up to constants (grid) | Uses the order or topology of R; see the finite-field witness below |
| Same, short proof wanted | Crossing lemma (Székely) or polynomial partitioning | Polynomial partitioning reproves Szemerédi–Trotter and low-crossing spanning trees (Kaplan–Matoušek–Sharir, [arXiv:1102.5391](https://arxiv.org/abs/1102.5391)) | Partitioning needs real algebraic geometry (Stone–Tukey polynomial ham sandwich) |
| Points and lines in R³ with few lines per plane or regulus | Guth–Katz polynomial partitioning + ruled-surface analysis | Drives the distinct-distance bound | The degree-reduction argument is specific to lines; curves and higher dimensions need separate theorems |
| Distinct distances among N points in the plane | Elekes–Sharir reduction to line incidences in R³ + Guth–Katz | ≥ c N / log N ([arXiv:1011.4105](https://arxiv.org/abs/1011.4105), 2010) | The √N × √N grid has O(N/√log N): a √log N gap remains |
| Unit distances among n planar points | [2026 unit-pair bound](https://github.com/openai/math/blob/0a7d702ba75d/lean/OAI/Geometry/UnitDistances/Main.lean#L129-L136) | ≤ C n^β unordered pairs, absolute C>0 and 1≤β<4/3 | The existential exponent supplies no numerical finite-n cutoff |
| Distinct distances, fixed d≥3 | [2026 manuscript, first theorem](https://github.com/openai/math/blob/0a7d702ba75d/preprints/The-higher-dimensional-Erdos-distinct-distances-conjecture-September-23-2026/build/sections/introduction.tex#L18-L29) | ≥ c_d n^(2/d), n≥2 | Global statistic. No uniformity in d or choice of pin |

**Which repetition count to compute.** For each pin x histogram squared distances to the other n−1 points. A bin of size k≥t contributes **k** ordered pairs to R(t). Pooling equal radii across centers changes the problem. The [pinned declaration](https://github.com/openai/math/blob/0a7d702ba75d/lean/OAI/Geometry/PinnedDistances/Main.lean#L12-L31) with its [normalization](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/PinnedDistances.lean#L12-L29) gives `R(n^s)/(n(n−1))→0` uniformly over planar n-point sets for fixed s>0.

For integral t≥2 a pin with ≤D bins contributes at least `n−1−D(t−1)` rich pairs. Divide R(t) by that quantity when positive to cap the number of such pins. With t=⌈n^(ε/2)⌉ and D=⌊n^(1−ε)⌋ this excludes a positive fraction of poor pins for fixed 0<ε<1. A center plus points on its circle can still have a pin with a single bin. For finite data minimize the ratio over t. Only a value just above an observed bin size, or t=2, can improve it.

- Finite-field witness: in AG(2, q) all q² points and q² + q lines give q³ + q² incidences, about N^{3/2} for N ≈ q² points and lines, far above N^{4/3}. A proof of a Szemerédi–Trotter-type bound that never uses the reals (pure double counting, Cauchy–Schwarz on the incidence matrix) proves too much; it can give only the N^{3/2} bound.
- The polynomial method in general (joints, Kakeya over finite fields, cap sets) belongs to `math-extremal-and-probabilistic-combinatorics`; additive energy and sum-product to `math-additive-combinatorics`.

## Ordinary lines: Sylvester–Gallai and beyond

- Real plane, n points not all collinear: at least n/2 ordinary lines for n large, with the extremisers classified, and the orchard problem (most 3-point lines) solved for large n; the structure theorem says that K n ordinary lines force all but O(K) points onto a cubic curve (Green–Tao, [arXiv:1208.4714](https://arxiv.org/abs/1208.4714)). "Large n" is ineffective in practice: small cases need a separate check.
- Complex projective space: Sylvester–Gallai configurations exist off a line (the nine inflection points of a smooth cubic); every one is coplanar (Kelly 1986). Quaternionic ones lie in a 3-dimensional space. Elementary proofs: Elkies–Pretorius–Swanepoel ([math/0403023](https://arxiv.org/abs/math/0403023)). A "real proof" (ordering, Melchior's Euler-characteristic argument) cannot transfer to C.

## Helly, Radon, Tverberg and their topological versions

- Affine Tverberg (any (r−1)(d+1)+1 points in R^d split into r parts with intersecting convex hulls) is a theorem (1966). Topological Tverberg (any continuous map Δ_{(r−1)(d+1)} → R^d identifies points from r disjoint faces) holds for r prime (Bárány–Shlosman–Szűcs 1981) and r a prime power (Özaydin 1987), as recalled in Frick's note.
- It is false for every r that is not a prime power: Frick ([arXiv:1502.00947](https://arxiv.org/abs/1502.00947), 2015) combined the Mabillard–Wagner r-fold Whitney trick ([arXiv:1508.02349](https://arxiv.org/abs/1508.02349)) with the Blagojević–Frick–Ziegler constraint method; his smallest counterexample maps Δ_100 → R^19 for r = 6. Blagojević–Frick–Ziegler ([arXiv:1510.07984](https://arxiv.org/abs/1510.07984)) gave counterexamples for d ≥ 3r; Avvakumov–Mabillard–Skopenkov–Wagner reached d ≥ 2r + 1 ([arXiv:1511.03501](https://arxiv.org/abs/1511.03501)); Avvakumov–Karasev–Skopenkov produce almost r-embeddings of even larger simplices ([arXiv:1908.08731](https://arxiv.org/abs/1908.08731), Combinatorica 2023). Consequence: an equivariant-topology (configuration space / test map) proof of a Tverberg-type statement for non-prime-power r must use more than the Z_r^k-equivariant obstruction; derive non-prime-power cases from prime-power ones by the constraint method or not at all.
- Helly and Radon numbers of a new convexity space: Levi's inequality h ≤ r − 1 lets a brute-force Radon computation on small instances bound the Helly number.

## Ramsey-type point configurations

- Erdős–Szekeres: ES(n) ≥ 2^{n−2} + 1 (1960 construction) and ES(n) ≤ 2^{n+o(n)} (Suk, [arXiv:1604.08657](https://arxiv.org/abs/1604.08657), 2016). Exact values: ES(5) = 9; ES(6) = 17 by exhaustive search (Szekeres–Peters 2006, 1500 CPU hours), re-verified by SAT, now 8.53 CPU seconds; these and the following are quoted from Heule–Scheucher ([arXiv:2403.00737](https://arxiv.org/abs/2403.00737), §1). ES(7) is the next target; the conjecture predicts 33.
- Empty hexagons: every 30 points in general position contain an empty convex hexagon, and the bound is exact (Heule–Scheucher 2024). Certificate chain: CaDiCaL 1.9.3 producing LRAT, checked by the verified checker cakeLPR (§6). Encode with orientation variables for triples of points (chirotope axioms) and break the symmetry of point relabeling; abstract order types can be non-realizable, so a SAT model is only a candidate configuration until coordinates are produced and checked exactly.

## Test which Borsuk obstruction survives sampling

The September 2026 [compact counterexample, Theorem 1](https://github.com/openai/math/blob/0a7d702ba75d/preprints/A-nine-dimensional-counterexample-to-Borsuks-covering-assertion-September-23-2026/build/sections/introduction.tex#L12-L33) uses **all** real lines in dimension 4. Map a representative u≠0 to `P_u=uuᵀ/(uᵀu)`. Trace-one symmetric matrices have affine dimension nine and

`‖P_u−P_v‖²_F = 2(1−(uᵀv)²/((uᵀu)(vᵀv)))`.

The [Euclidean declaration](https://github.com/openai/math/blob/0a7d702ba75d/lean/OAI/Geometry/Borsuk/Main.lean#L117-L128) excludes ten covering sets of diameter strictly below √2. This does not give a finite diameter graph needing eleven colors. On any **finite** sample rotate generically so no coordinate vanishes. Color by orthant modulo overall sign. Eight colors suffice to separate orthogonal pairs since same-color representatives can be signed to have positive dot product. If the sample contains an orthogonal pair, its diameter is √2 and the classes have strictly smaller diameter by finiteness. Without such a pair the sample's actual diameter must be recomputed.

**Transfer with a margin.** Take integer vectors on `max |u_i|=m`, m≥3, identifying antipodes. For a unit direction x round `mx/‖x‖∞` to the nearest integer vector. One coordinate is exact, the error is at most √3/2, and the original length is ≥m. Distance to the rounded line gives sine of angle ≤1/m. Thus the projector sample is a √2/m-net.

Connect distances **at least** `√2(1−2/m)`. A ten-coloring would extend by nearest samples to a forbidden cover because each finite color has a strict margin and moving two endpoints costs at most 2√2/m. Hence the compact result forces an eleven-color lower bound for this relaxed graph. The altered edges are essential. For example, with m=8 the vectors (8,1,1,1) and (1,8,1,1) share an orthant and are adjacent only under the relaxed test.

```python
def dot(x,y): return sum(a*b for a,b in zip(x,y))
def near(u,v,m):
    return m*m*dot(u,v)**2 <= 4*(m-1)*dot(u,u)*dot(v,v)

u,v = (8,1,1,1),(1,8,1,1)
assert dot(u,v)==18 and near(u,v,8) and not near(u,u,8)
assert near((1,3,2,2),(3,3,3,3),3)  # exactly at the threshold
```

For SAT on a subgraph, an uncolorability certificate at the relaxed threshold still proves only the relaxed claim. To certify a finite Borsuk counterexample use edges at the **actual maximum**. Compare the finite [Jenrich configuration, arXiv:1308.0206](https://arxiv.org/abs/1308.0206).

## Colouring the plane

- Hadwiger–Nelson: χ(R²) ≥ 5 from a finite unit-distance graph that is not 4-colourable; de Grey's smallest had 1581 vertices ([arXiv:1804.02385](https://arxiv.org/abs/1804.02385), 2018). The upper bound 7 comes from a hexagonal tiling. Later work found smaller 5-chromatic unit-distance graphs: look up the current minimum before quoting one; colouring and SAT certificates belong to `math-graph-theory`.
