# Incidence and combinatorial geometry: incidences, distances, Tverberg-type and Ramsey-type configurations

Statuses checked against the cited abstracts on 2026-12-09; re-check before calling any of them open or settled.

## Incidence bounds

| Shape | Machinery | Bound and hypotheses | Where it stops |
|---|---|---|---|
| m points, n lines in R² | Szemerédi–Trotter | I = O(m^{2/3}n^{2/3} + m + n), tight up to constants (grid) | Uses the order or topology of R; see the finite-field witness below |
| Same, short proof wanted | Crossing lemma (Székely) or polynomial partitioning | Polynomial partitioning reproves Szemerédi–Trotter and low-crossing spanning trees (Kaplan–Matoušek–Sharir, [arXiv:1102.5391](https://arxiv.org/abs/1102.5391)) | Partitioning needs real algebraic geometry (Stone–Tukey polynomial ham sandwich) |
| Points and lines in R³ with few lines per plane or regulus | Guth–Katz polynomial partitioning + ruled-surface analysis | Drives the distinct-distance bound | The degree-reduction argument is specific to lines; curves and higher dimensions need separate theorems |
| Distinct distances among N points in the plane | Elekes–Sharir reduction to line incidences in R³ + Guth–Katz | ≥ c N / log N ([arXiv:1011.4105](https://arxiv.org/abs/1011.4105), 2010) | The √N × √N grid has O(N/√log N): a √log N gap remains |
| Unit distances among n points in the plane | Szemerédi–Trotter for unit circles, or the crossing lemma | O(n^{4/3}) | Grid lower bound n^{1+c/log log n}; the exponent gap 1 vs 4/3 is open |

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

## Diameter and colouring

- Borsuk's conjecture (split any bounded set in R^n into n + 1 parts of smaller diameter) fails in high dimensions from Kahn–Kalai (1993); the lowest dimension with a known counterexample is 64, a two-distance set in R^64 needing at least 71 parts (Jenrich, [arXiv:1308.0206](https://arxiv.org/abs/1308.0206), with a computer-free version by Jenrich–Brouwer; Bondarenko had dimension 65). Check the current lowest dimension before claiming one. The original proof rests on a combinatorial computation shipped as a program (G24CHK, about a second), the certificate style to copy.
- Hadwiger–Nelson: χ(R²) ≥ 5 from a finite unit-distance graph that is not 4-colourable; de Grey's smallest had 1581 vertices ([arXiv:1804.02385](https://arxiv.org/abs/1804.02385), 2018). The upper bound 7 comes from a hexagonal tiling. Later work found smaller 5-chromatic unit-distance graphs: look up the current minimum before quoting one; colouring and SAT certificates belong to `math-graph-theory`.
