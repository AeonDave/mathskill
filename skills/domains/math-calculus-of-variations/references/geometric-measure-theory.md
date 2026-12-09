# Geometric measure theory as a toolkit

## Pick the object by what the problem must allow

| Problem | Object | Existence route | What it misses |
|---|---|---|---|
| Oriented Plateau problem, any dimension m and codimension | Integral current T, ∂T = B, minimize mass M(T) | Federer–Fleming closure + l.s.c. of mass | Non-orientable minimizers (Möbius band) and soap-film triple junctions: wrong class |
| Non-orientable surfaces, triple junctions | Flat chains / currents mod p (mod 2: unoriented; mod 3: Y-junctions) | Closure mod p | Interior singular set can have dim m−1 ([arXiv:1909.05172](https://arxiv.org/abs/1909.05172): dim ≤ m−1 for every p; (m−1)-rectifiable for odd p) |
| Limits of minimizing, stationary or min–max surfaces; multiplicity and cancellation must not be lost | Varifolds (unoriented, mass and tangent planes only) | Compactness of integral varifolds with locally bounded first variation (Allard 1972) | No boundary operator; regularity much weaker than for minimizers |
| Codimension-one problems with volume terms: isoperimetric, phase boundaries, image segmentation | Sets of finite perimeter, BV functions | BV compactness in L¹_loc, l.s.c. of perimeter | Higher codimension |
| Soap films with prescribed topology-free boundary | Almgren (M,0,δ)-minimal sets, Reifenberg / sliding formulations | Reifenberg (1960), Čech-homology boundary | Heavier existence theory |

The varieties of "minimal": area-minimizing (compared with all competitors with the same boundary) ⇒ stationary (first variation zero) ⇒ nothing more. Every regularity theorem below needs to know which.

## Area and coarea formulas (Lipschitz maps)
- Area: f: R^m → R^n Lipschitz, m ≤ n: ∫_A J f dx = ∫_{R^n} #(A ∩ f⁻¹(y)) dH^m(y), J f = √det(Df^T Df). Use it for the mass of a parametrized current and for changes of variables in non-injective maps (multiplicity counts).
- Coarea: f: R^n → R^k Lipschitz, n ≥ k: ∫_A J_k f dx = ∫_{R^k} H^{n−k}(A ∩ f⁻¹(y)) dy, J_k f = √det(Df Df^T). The Jacobians differ (Df^T Df vs Df Df^T); swapping them is the usual error.
- BV coarea: \|Du\|(Ω) = ∫_R Per({u > t}; Ω) dt, so almost every superlevel set of a BV function has finite perimeter ([Maggi, *Sets of Finite Perimeter and Geometric Variational Problems*, Ch. 13](https://www.cambridge.org/core/books/abs/sets-of-finite-perimeter-and-geometric-variational-problems/reduced-boundary-and-de-giorgis-structure-theorem/C952D8706844F99D473441990E45800D)). This reduces total-variation problems (ROF denoising, Cheeger sets) to perimeter problems level by level.
- Slicing a current by a Lipschitz map is the current version of coarea and gives the induction on dimension in Federer–Fleming.

## Compactness and existence
- Federer–Fleming closure (Annals 1960, Thm 8.12): integral currents T_j with sup (M(T_j) + M(∂T_j)) < ∞, supported in a fixed compact set, converging weakly, have an integral limit. With l.s.c. of mass this gives existence for the oriented Plateau problem ([Fleming, *De Giorgi and GMT*, §4–5](https://www.dam.brown.edu/people/documents/DeGiorgiandGeometricMeasureTheory_000.pdf)). Weak convergence alone can cancel mass (two sheets of opposite orientation); varifold convergence keeps it.
- Sets of finite perimeter: a sequence with bounded perimeter in a bounded set has an L¹-convergent subsequence and Per is l.s.c. (Maggi Ch. 12, the direct method for perimeter). On noncompact manifolds a minimizing sequence can lose volume at infinity: existence of isoperimetric regions there needs an extra argument (concentration-compactness, or a growth/symmetry condition).

## De Giorgi structure theorem and boundaries
- For E of locally finite perimeter, the reduced boundary ∂*E is countably (n−1)-rectifiable, \|Dχ_E\| = H^{n−1} restricted to ∂*E, and Gauss–Green holds with the measure-theoretic outer normal (Maggi Ch. 15). Federer: ∂*E and the essential boundary differ by an H^{n−1}-null set.
- The topological boundary can have positive Lebesgue measure for a set of finite perimeter; state every boundary condition and normal on ∂*E, and normalize E by its Lebesgue points before speaking of its boundary.

## Monotonicity and ε-regularity
- Stationary m-varifold in R^N: the density ratio θ(x,r) = \|V\|(B_r(x))/(ω_m r^m) is nondecreasing in r; with generalized mean curvature H ∈ L^p, p > m, a corrected ratio e^{C r^{1−m/p}}θ is. Consequences: density exists everywhere, is upper semicontinuous, ≥ 1 on the support of an integral varifold; tangent cones exist and are cones.
- Allard regularity: a rectifiable m-varifold with density ≥ 1 and H ∈ L^p, p > m, is a C^{1,α} graph near any point whose density ratio is close enough to 1. The proof rests on monotonicity, tied to the symmetries of area; for anisotropic integrands no monotonicity formula is available and the analogue is "extremely hard and widely open" in general ([De Rosa–Tione, introduction](https://cvgmt.sns.it/media/doc/paper/4899/Regularity%20for%20graphs%20with%20bounded%20anisotropic%20mean%20curvature.pdf), who prove it for Lipschitz graphs under a new ellipticity condition near area).
- Allard gives regularity on an open dense subset of a stationary integral varifold, not almost everywhere; full-measure regularity of stationary integral varifolds is a long-standing open problem. Do not transfer theorems for minimizers to stationary or min–max objects without checking which class they cover.
- Other monotone quantities used the same way: Almgren's frequency (multivalued Dir-minimizers, branch points, thin obstacle) and Weiss's energy (free boundaries; see [regularity-and-computation.md](regularity-and-computation.md)).

## Regularity of area-minimizing currents (status as of 2026-12-09)

| Setting | Singular set | Sharpness and source |
|---|---|---|
| Codimension one: minimizing hypersurface I^{n−1} in M^n (or perimeter minimizer in R^n) | dim ≤ n−8 (Federer, [Bull. AMS 76 (1970) 767–771](https://doi.org/10.1090/s0002-9904-1970-12542-3)); (n−8)-rectifiable with locally finite H^{n−8} measure ([Naber–Valtorta, arXiv:1505.03428](https://arxiv.org/abs/1505.03428)) | Simons cone in R^8 is minimizing (Bombieri–De Giorgi–Giusti, Invent. Math. 7 (1969)); hence smooth for n ≤ 7. Same papers: entire minimal graphs over R^k are affine iff k ≤ 7 |
| Codimension > 1: m-dimensional integral current | dim ≤ m−2 (Almgren, *Big Regularity Paper*, World Scientific monograph 2000, announced Bull. AMS 1983; new proof De Lellis–Spadaro, [arXiv:1306.1195](https://arxiv.org/abs/1306.1195), [1306.1191](https://arxiv.org/abs/1306.1191), [1306.1194](https://arxiv.org/abs/1306.1194)) | Sharp: holomorphic curves (calibrated) have branch points. Countably (m−2)-rectifiable with unique tangent cones H^{m−2}-a.e. ([De Lellis–Minter–Skorobogatova, arXiv:2304.11553](https://arxiv.org/abs/2304.11553), series of 2023 preprints) |
| Codim > 1 inside a C^{2,α} submanifold Σ | dim ≤ m−2 | [arXiv:2404.17407](https://arxiv.org/abs/2404.17407) (2024) |
| Currents mod p | dim ≤ m−1 | arXiv:1909.05172 |
| Semicalibrated currents | (m−2)-rectifiable | [arXiv:2409.03037](https://arxiv.org/abs/2409.03037) (2024) |

Pitfalls: "n−7" (n = dimension of the hypersurface) and "n−8" (n = ambient dimension) state the same theorem. Codimension-one regularity uses that a minimizer is locally a boundary of a perimeter minimizer; it does not extend to higher codimension, where branch points force Almgren's multivalued-function machinery (center manifold, frequency). Boundary regularity is a separate theory with multiplicity issues (Allard-type boundary theorems with multiplicity Q: [arXiv:2111.02991](https://arxiv.org/abs/2111.02991) (2-dimensional currents), [arXiv:2410.04566](https://arxiv.org/abs/2410.04566)).

## Isoperimetric problems
- Euclidean: balls are the unique minimizers among sets of finite perimeter (De Giorgi; Maggi Ch. 14). Quantitative form: Per(E) − Per(B) ≥ c(n)·α(E)²·Per(B) with α the Fraenkel asymmetry; exponent 2 is sharp (Fusco–Maggi–Pratelli, Ann. Math. 2008, as summarized in [this Oxford abstract](https://www.maths.ox.ac.uk/node/8539)). Use it to turn near-optimal energy into closeness to a ball, e.g. in stability of liquid drops.
- Multi-bubble problem (q−1 bubbles of prescribed volumes, q ≤ n+2), status as of 2026-12-09:

| Case | Status | Source |
|---|---|---|
| Double bubble R^3 | Proved (Hutchings–Morgan–Ritoré–Ros) | cited in [Milman–Neeman, arXiv:2205.09102](https://arxiv.org/abs/2205.09102) |
| Double bubble R^n, S^n (n ≥ 2); triple R^n, S^n (n ≥ 3); quadruple (n ≥ 4) | Proved, with uniqueness | Milman–Neeman, arXiv:2205.09102, Acta Math. 234 (2025) 71–188 |
| Quintuple S^n (n ≥ 5); quintuple R^n (n ≥ 5) | Proved; on R^n without uniqueness | [Milman–Neeman, arXiv:2307.08164](https://arxiv.org/abs/2307.08164) |
| All q ≤ n+1 on S^n, R^n | Conditional on higher-dimensional Plateau laws for the singularities | same |
| Gaussian measure, q ≤ n+1 cells | Proved: simplicial clusters, unique | [Milman–Neeman, arXiv:1805.10961](https://arxiv.org/abs/1805.10961) |

- Method stack: existence in the class of clusters of finite perimeter, then regularity (Almgren, Taylor-type structure in low dimensions), then a stability or symmetrization argument to identify the minimizer. A numerical cluster (Surface Evolver, phase field) is evidence for which configuration wins, never a proof of minimality.
