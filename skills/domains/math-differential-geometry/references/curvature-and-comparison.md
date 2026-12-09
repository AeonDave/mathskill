# Curvature conventions, comparison theorems, curvature and topology

## Conventions that flip signs or factors
Fix each line below before comparing a formula with a paper, a CAS output or a second source. Test on the unit round sphere, where every sectional curvature is +1.

| Quantity | Variants in use | Check |
|---|---|---|
| Curvature operator | R(X,Y)Z = ∇_X∇_Y Z − ∇_Y∇_X Z − ∇_[X,Y]Z (Petersen, Lee, SageManifolds) or its negative (do Carmo) | sec(X,Y) = g(R(X,Y)Y,X)/|X∧Y|² in the first; do Carmo writes ⟨R(X,Y)X,Y⟩ |
| Index placement | R^a_{bcd} with Ric_{bd} = R^a_{bad} (SageManifolds, SymPy diffgeom: unit S² gives `R[0,1,0,1] = sin(θ)²`, `R[0,1,1,0] = −sin(θ)²`) vs Ric contracted on the last index | Round S^n: Ric = (n−1)g |
| Scalar curvature | Unit S^n: scal = n(n−1); surfaces scal = 2K. Kähler texts often write S = g^{j k̄}R_{j k̄}, half the Riemannian scalar curvature | CP¹ with the Fubini–Study form of your source |
| Laplacian | Δ = div grad ≤ 0 (analysis) vs Δ = d*d ≥ 0 (Hodge, spectral geometry) | Lichnerowicz: Ric ≥ (n−1)k > 0 ⇒ λ₁ ≥ nk (unit Sⁿ: λ₁ = n), stated for the positive operator |
| Mean curvature | Sum vs average of principal curvatures; sign set by the normal | Sphere of radius r: H = n/r, 1/r, or −n/r for the outward normal |
| Ricci flow | ∂g/∂t = −2Ric (Hamilton); Kähler–Ricci flow ∂ω/∂t = −Ric(ω) differs by the factor in ω ↔ g | Round sphere shrinks in finite time |
| Curvature tensor norm | |Rm|² = R_{abcd}R^{abcd} (unit S^n: 2n(n−1)) vs sums over a < b, c < d (a quarter) | The Gauss–Bonnet–Chern constant below |

Gauss–Bonnet–Chern in dimension 4 with the full norms: χ(M) = (1/32π²)∫(|Rm|² − 4|Ric|² + scal²) dV. The constant 1/8π² appears with the other norm convention and gives χ(S⁴) = 8 if mixed. For a 4-manifold, the signature is τ = (1/12π²)∫(|W⁺|² − |W⁻|²) dV; an Einstein metric forces 2χ ≥ 3|τ| (Hitchin–Thorpe). Use these integrals as consistency checks on any computed curvature.

```python
import sympy as sp
x = sp.symbols('x0:4'); n = 4
# round unit S^4 in hyperspherical coordinates
f = [1, sp.sin(x[0])**2, (sp.sin(x[0])*sp.sin(x[1]))**2, (sp.sin(x[0])*sp.sin(x[1])*sp.sin(x[2]))**2]
g = sp.diag(*f); gi = g.inv()
Gam = [[[sp.simplify(sum(gi[a, d]*(sp.diff(g[d, b], x[c]) + sp.diff(g[d, c], x[b]) - sp.diff(g[b, c], x[d]))
          for d in range(n))/2) for c in range(n)] for b in range(n)] for a in range(n)]
# R^a_{bcd} = d_c Gam^a_{db} - d_d Gam^a_{cb} + Gam^a_{ce} Gam^e_{db} - Gam^a_{de} Gam^e_{cb}
def R(a, b, c, d):
    return sp.simplify(sp.diff(Gam[a][d][b], x[c]) - sp.diff(Gam[a][c][b], x[d])
        + sum(Gam[a][c][e]*Gam[e][d][b] - Gam[a][d][e]*Gam[e][c][b] for e in range(n)))
Rm = [[[[R(a, b, c, d) for d in range(n)] for c in range(n)] for b in range(n)] for a in range(n)]
Ric = sp.Matrix(n, n, lambda b, d: sp.simplify(sum(Rm[a][b][a][d] for a in range(n))))
scal = sp.simplify(sum(gi[b, d]*Ric[b, d] for b in range(n) for d in range(n)))
assert scal == n*(n-1)                      # positive in this convention
assert sp.simplify(Ric - (n-1)*g) == sp.zeros(n)
Rm2 = sp.simplify(sum((g[a, a]*Rm[a][b][c][d])**2*gi[a, a]*gi[b, b]*gi[c, c]*gi[d, d]
        for a in range(n) for b in range(n) for c in range(n) for d in range(n)))
Ric2 = sp.simplify(sum(Ric[a, b]**2*gi[a, a]*gi[b, b] for a in range(n) for b in range(n)))
assert (Rm2, Ric2) == (2*n*(n-1), n*(n-1)**2)
chi = (Rm2 - 4*Ric2 + scal**2)*sp.Rational(8, 3)*sp.pi**2/(32*sp.pi**2)   # vol(S^4) = 8pi^2/3
assert chi == 2
```

## Comparison and rigidity theorems: exact hypotheses
Completeness is a hypothesis of every global statement below; an open subset of the round sphere satisfies every curvature bound and none of the conclusions.

| Theorem | Hypotheses | Conclusion | Shortcut it defeats |
|---|---|---|---|
| Bonnet–Myers | Complete, Ric ≥ (n−1)k with k > 0 | diam ≤ π/√k, π₁ finite; equality in diameter only for the round sphere (Cheng) | Ric > 0 is not enough: the paraboloid z = x² + y² is complete, K > 0, noncompact |
| Synge | Compact, sec > 0 | Even dimension: orientable ⇒ simply connected; odd dimension ⇒ orientable | RP^{2m} and RP³ show the parity split is sharp |
| Cartan–Hadamard | Complete, sec ≤ 0 | exp_p is a covering; universal cover diffeomorphic to Rⁿ | Ricci ≤ 0 gives nothing like this |
| Rauch | Geodesics of equal length in M, N, dim N ≥ dim M, sec_M ≤ sec_N, no conjugate points on the N-geodesic | Jacobi field norms compare | Fails past the first conjugate point |
| Toponogov | Complete, sec ≥ k | Geodesic triangles and hinges are fatter than in the model of curvature k | Needs a sectional, not Ricci, lower bound |
| Bishop–Gromov | Complete, Ric ≥ (n−1)k | vol B(p,r)/V_k(r) nonincreasing in r; gives Gromov precompactness | Only volume growth; no control of topology alone |
| Cheeger–Gromoll splitting | Complete, Ric ≥ 0, contains a line (a geodesic minimizing on all of R) | Isometric to R × N | A ray is not enough; Ric ≥ −ε is not enough |
| Soul theorem | Complete, sec ≥ 0 | M diffeomorphic to the normal bundle of a compact totally geodesic soul; Perelman 1994: sec > 0 at one point ⇒ soul is a point | Ric ≥ 0 versions fail |
| Rauch–Berger–Klingenberg | Compact, simply connected, 1/4 < sec ≤ 1 | Homeomorphic to Sⁿ | The bound 1/4 is attained by CP^m, HP^m, CaP² |
| Brendle–Schoen | Compact, pointwise strictly 1/4-pinched sectional curvature | Ricci flow deforms g to constant curvature, so M is diffeomorphic to a spherical space form ([arXiv:0705.0766](https://arxiv.org/abs/0705.0766), abstract; the proof shows positive isotropic curvature is preserved in all dimensions) | Pinching is pointwise, not global; weak pinching admits the rank-one symmetric spaces |
| Grove–Shiohama | Complete, sec ≥ 1, diam > π/2 | Homeomorphic to Sⁿ | |

## Positive scalar curvature
- Never obstructed in the negative direction: on a closed manifold of dimension ≥ 3 every function negative somewhere is the scalar curvature of some metric (Kazdan–Warner trichotomy). Only positive and zero scalar curvature carry topology.
- Spin obstruction: a closed spin manifold with Â(M) ≠ 0, or more generally α(M) ≠ 0 in KO_n, has no PSC metric (Lichnerowicz, Hitchin). PSC survives surgery in codimension ≥ 3 (Gromov–Lawson).
- Simply connected, n ≥ 5: non-spin always carries PSC; spin carries PSC iff α(M) = 0 (Gromov–Lawson, Stolz 1992). Outside this range the question is open in general: do not extrapolate.
- Minimal-hypersurface and soap-bubble method: Chodosh–Li prove closed aspherical 4- and 5-manifolds have no PSC, and T^n # M has no complete PSC metric for n ≤ 7 ([arXiv:2008.11888](https://arxiv.org/abs/2008.11888), abstract, 2020). Schoen–Yau extend the minimal-hypersurface approach to all dimensions in [arXiv:1704.05490](https://arxiv.org/abs/1704.05490) (2017 preprint): check publication status before citing it as a theorem for n ≥ 8.
- PSC-preserving deformations and h-principle-type statements are about the space of PSC metrics; existence questions are about π₀ of it being nonempty. Keep them apart.

## Positive sectional curvature and open problems
- Hopf conjectures, open as of 2026-12-09 (re-check): S² × S² admits no metric of positive sectional curvature; an even-dimensional closed manifold with sec > 0 has χ > 0. The χ > 0 statement is proved when an isometric torus action has dimension bounded below by a logarithmic function of n ([Kennard, arXiv:1203.3808](https://arxiv.org/abs/1203.3808), abstract, 2012); that paper does not address S² × S². Most results in this area assume symmetry (Grove's program).
- Examples are scarce: beyond the compact rank-one symmetric spaces, known simply connected examples are homogeneous spaces and biquotients in low dimensions plus a cohomogeneity-one 7-manifold homeomorphic to T₁S⁴ ([Grove–Verdiani–Ziller, arXiv:0809.2304](https://arxiv.org/abs/0809.2304), 2008). A claimed new example should be compared against this short list before any novelty claim.
- Yau's 1982 problem list: the infinitely-many-minimal-surfaces problem is settled (see `geometric-flows-and-minimal-surfaces.md`); for any other item cite the list and search for progress before calling it open.

## Characteristic classes as checks
- For a computed metric on a closed 4-manifold, evaluate χ and τ from the integrals above and compare with topology (`math-topology` computes the right side).
- Chern–Weil forms are closed and their periods integral after the standard 1/2π normalization: a non-integer computed Chern number signals a convention or computation error, not a new manifold.
- Einstein 4-manifolds: Hitchin–Thorpe 2χ ≥ 3|τ| is necessary, not sufficient; K3 attains equality with a Ricci-flat metric.
