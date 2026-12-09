# Open problems, records and how to check a claimed configuration or bound

Status checked 2026-12-09 against the sources linked. Every line is a snapshot: re-open the source (arXiv versions, journal acceptance, the cited table) before quoting it as current, and before claiming a new record or optimum.

## Status table

| Problem | Best known, as of 2026-12-09 | Source | Note for a checker |
|---|---|---|---|
| Heilbronn, unit square: Δ(n) = max over n points of the min triangle area | Lower Ω(log n / n²) (Komlós–Pintz–Szemerédi 1982); upper n^(−7/6+o(1)) | Upper: Cohen, Pohoata, Zakharov, [arXiv:2409.07658](https://arxiv.org/abs/2409.07658) (2024; Invent. Math. 240 (2025) 1045–1118, [doi:10.1007/s00222-025-01331-2](https://doi.org/10.1007/s00222-025-01331-2)), "attains the high-low limit" of their earlier n^(−8/7−1/2000), [arXiv:2305.18253](https://arxiv.org/abs/2305.18253) (2023), the first gain over KPS's 1981 n^(−8/7) exp(c√log n) | Exponent 7/6 is the limit of their method, not a conjectured truth |
| Heilbronn, small n | Optimal values proved for n ≤ 8 in the square (n = 6 gives 1/8); 7–12 best known from simulated annealing (Comellas–Yebra) | [Wikipedia summary](https://en.wikipedia.org/wiki/Heilbronn_triangle_problem) with primary refs; n = 7 proof split the configuration space into 226 subproblems | A new configuration is a lower bound; optimality needs an exhaustive certified search |
| Distinct distances in the plane | ≥ c N / log N (Guth–Katz); grid gives O(N/√log N) | [arXiv:1011.4105](https://arxiv.org/abs/1011.4105) (2010) | Gap is √log N; incidence machinery lives in `math-discrete-geometry` |
| Unit distances u(n) | Upper ≈ 1.936 n^(4/3) (Spencer–Szemerédi–Trotter 1984 exponent, constant refined through Ágoston–Pálvölgyi 2022); lower n^(1+c/log log n) (Erdős 1946) | [Wikipedia](https://en.wikipedia.org/wiki/Unit_distance_graph); exact values [OEIS A186705](https://oeis.org/A186705), offset 1, terms 0, 1, 3, 5, 7, 9, 12, 14, 18, 20, … through n = 21 (a(21) = 57) | Exponent 4/3 has stood since 1984; Valtr's norm attaining n^(4/3) shows a proof must use Euclidean structure |
| Chromatic number of the plane | 5 ≤ χ ≤ 7 | de Grey, [arXiv:1804.02385](https://arxiv.org/abs/1804.02385) (2018, 1581-vertex graph); smallest known 5-chromatic unit-distance graph 509 vertices (Polymath16, 2021, per [Wikipedia](https://en.wikipedia.org/wiki/Hadwiger%E2%80%93Nelson_problem)) | Verify unit distances exactly in a number field and 4-colourability by SAT with a DRAT proof |
| Moving sofa | Gerver's sofa, area 2.2195…, lower bound since 1992; upper 2.37 (Kallus–Romik, computer-assisted, [arXiv:1706.06630](https://arxiv.org/abs/1706.06630)) | Baek, "Optimality of Gerver's Sofa", [arXiv:2411.19826](https://arxiv.org/abs/2411.19826), 119 pp., claims Gerver's 18-section sofa is optimal | On 2026-12-09 the arXiv record has only v1 (2024-11-29) and no journal reference; cite as a claim unless publication or formal verification has since been confirmed |
| Thomson (Coulomb energy on S²) | Proved optimal: N = 2, 3, 4, 5 (triangular bipyramid, Schwartz, computer-assisted, [arXiv:1001.3702](https://arxiv.org/abs/1001.3702)), 6 (Yudin 1992), 8 (square antiprism, Kryvonos–Liehr–Taylor, [arXiv:2609.22077](https://arxiv.org/abs/2609.22077), Sept 2026, all Riesz s in (−2, ∞), computer-assisted and verified in Lean), 12 (Andreev 1996) | [Wikipedia list](https://en.wikipedia.org/wiki/Thomson_problem) of putative minima | N = 7 (pentagonal bipyramid): claimed proved 2026-09-28 by Hung Tran, a 17,895-line Lean proof importing Mathlib only ([Vals AI blog](https://www.vals.ai/blogs/thomson-n7-lean-proof)); no paper or peer review seen on 2026-12-09, so cite as a formal claim and re-check. All larger N are numerical putative minima |

## How to check a claim

**A claimed configuration (lower bound for a max problem, upper for a min problem).**
1. Get exact coordinates or a certified enclosure; never accept printed decimals as the configuration.
2. Recompute the objective exactly (rational/algebraic) or in interval arithmetic (`math-rigorous-numerics`): Heilbronn: the min over all C(n,3) signed areas, including collinear triples (area 0 kills the claim); sofa: the area of the shape and the feasibility of the motion for every rotation angle, not a sample; Thomson: the energy sum.
3. Compare with the record at its source, at the same normalization (unit square vs unit-area triangle vs convex region for Heilbronn; unit sphere and 1/r for Thomson; corridor width 1 for the sofa).
4. A numerical local optimum is a bound, not an optimum. A first-order check (gradient zero on the constraint manifold) plus a positive-definite Hessian gives local optimality only.

**A claimed optimum.** Needs a proof covering the whole configuration space: branch-and-bound with certified bounds on each cell (Schwartz's energy estimate for N = 5; the 226-subproblem split for Heilbronn n = 7), an LP/SDP bound that matches (`math-optimization`, `math-discrete-geometry`), or a formal proof. Ask for the cell list, the bound per cell and a checker; a bare optimizer log is no certificate.

**A claimed asymptotic bound.** Check which parameter regime it covers ("for sufficiently large n" in CPZ), whether constants are effective, and whether it improves the exponent or only the lower-order factor. A bound attaining a method's stated limit (n^(−7/6) above) redirects work: further progress needs a new idea, not a sharper run of the same argument.

**A new unit-distance graph or colouring claim.** Coordinates in an explicit number field, every claimed unit edge verified exactly (minimal polynomial of the squared distance minus 1 is zero), non-k-colourability by a SAT solver with a checked DRAT/LRAT proof (`math-combinatorics`, `math-graph-theory`).

## Discriminating check: Thomson N = 5

```python
from sympy import sqrt, Rational, simplify, symbols, N
from itertools import combinations
def energy(pts):
    return sum(1/sqrt(sum((a - b)**2 for a, b in zip(p, q))) for p, q in combinations(pts, 2))
c, s = Rational(-1, 2), sqrt(3)/2
bipyramid = [(0, 0, 1), (0, 0, -1), (1, 0, 0), (c, s, 0), (c, -s, 0)]
E = simplify(energy(bipyramid))
assert simplify(E - (Rational(1, 2) + 3*sqrt(2) + sqrt(3))) == 0
assert abs(N(E, 15) - 6.474691495) < 1e-9                      # Wikipedia table value
# The square pyramid, even at its best height, is worse: a plausible competitor that loses
h = symbols('h', real=True)
r = sqrt(1 - h**2)
pyr = [(0, 0, 1), (r, 0, h), (0, r, h), (-r, 0, h), (0, -r, h)]
Ep = energy(pyr)
best = min(N(Ep.subs(h, Rational(k, 1000)), 20) for k in range(-300, 300))
assert best > N(E, 20) + 0.002
```

The grid minimum over h is an upper bound on the square pyramid's best energy only up to grid resolution; the margin (> 0.002) is a numerical observation, not a proof. Schwartz's theorem is what excludes all configurations.

## Frontier pointers that redirect work

- Heilbronn upper bounds now run through incidence and projection theory (point–tube incidences); a purely combinatorial argument is unlikely to reach n^(−7/6).
- Distinct distances in the plane are settled up to √log N; open variants (higher dimensions, other norms, structured sets) belong to `math-discrete-geometry`.
- Sofa upper bounds by the Kallus–Romik scheme converge in principle to the true constant but are computer-assisted at every step; reuse their SofaBounds program (github.com/ykallus/SofaBounds) rather than re-implementing.
- For other energies on the sphere (Riesz, logarithmic), linear-programming and SDP bounds are the usual proof route when they are sharp (`math-optimization`).
