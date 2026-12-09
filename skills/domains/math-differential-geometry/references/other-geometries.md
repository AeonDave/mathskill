# Symplectic, contact, Kähler, sub-Riemannian, Finsler, Lorentzian and metric geometry

## Symplectic
- No local invariants (Darboux), so every question is global. Rigidity starts with Gromov nonsqueezing (1985): a symplectic embedding B^{2n}(r) → B²(R) × R^{2n−2} forces r ≤ R. Volume-preserving maps squeeze freely; do not argue with volume.
- Capacities (Gromov width, Hofer–Zehnder, ECH capacities in dimension 4) give embedding obstructions only; a capacity inequality that holds does not construct an embedding.
- Arnold conjecture, nondegenerate Hamiltonians on closed symplectic manifolds: number of 1-periodic orbits ≥ rank of homology with coefficients in any field of characteristic p ([Abouzaid–Blumberg, arXiv:2103.01507](https://arxiv.org/abs/2103.01507), 2021), and ≥ an integral total Betti number accounting for torsion of all characteristics ([Bai–Xu, arXiv:2209.08599](https://arxiv.org/abs/2209.08599); [Rezchikov, arXiv:2209.11165](https://arxiv.org/abs/2209.11165), 2022). The degenerate version (cup-length bounds) is a different statement; check the hypotheses of the source you cite.
- Floer theory as a black box: Hamiltonian Floer homology of a closed manifold is isomorphic to quantum cohomology (Novikov coefficients); Lagrangian Floer homology needs monotonicity, exactness or a virtual technique plus bounding cochains, and can be obstructed. When you cite a Floer-theoretic count, record: coefficient ring, the regularity framework (semipositive and classical transversality, Kuranishi structures, polyfolds, global Kuranishi charts), and whether gradings or orientations need spin or relative-spin data.

## Contact
- Weinstein conjecture in dimension 3: every Reeb vector field of a contact form on a closed 3-manifold has a closed orbit ([Taubes, math/0611007](https://arxiv.org/abs/math/0611007), 2006); higher dimensions are open in general.
- Overtwisted contact structures exist on every closed manifold in every homotopy class of almost contact structures and satisfy an h-principle ([Borman–Eliashberg–Murphy, arXiv:1404.6157](https://arxiv.org/abs/1404.6157), 2014). Classification interest is therefore in tight structures; tightness needs a certificate (Stein/strong filling, nonvanishing contact invariant in Heegaard Floer or ECH).

## Complex and Kähler
- Hodge-theoretic necessary conditions for Kähler: odd Betti numbers even, hard Lefschetz, formality (Deligne–Griffiths–Morgan–Sullivan). The Kodaira–Thurston manifold is symplectic and complex but has b₁ = 3, so it is not Kähler; use it to refute "symplectic + complex ⇒ Kähler".
- Kähler scalar curvature is often normalized as half the Riemannian one (see `curvature-and-comparison.md`). Canonical metrics (Calabi–Yau, Kähler–Einstein, cscK, K-stability): `geometric-flows-and-minimal-surfaces.md`.

## Sub-Riemannian
- Chow–Rashevskii: a bracket-generating distribution on a connected manifold makes any two points joinable by a horizontal path; the Carnot–Carathéodory distance induces the manifold topology. Hausdorff dimension exceeds the topological one (the Heisenberg group H¹ has Hausdorff dimension 4).
- Minimizers need not be normal geodesics: abnormal minimizers exist (Montgomery 1994), so the Hamiltonian geodesic equation does not produce every length minimizer. Whether all length minimizers are smooth, and a Sard property for the endpoint map, are open ([Agrachev, Some open problems, arXiv:1304.2590](https://arxiv.org/abs/1304.2590), §II–III, 2013; re-check for progress).

## Finsler
- Volume is not canonical: Busemann–Hausdorff and Holmes–Thompson volumes differ, and filling/systolic inequalities depend on the choice. State the definition.

## Lorentzian: singularity theorems
Statements below follow [Senovilla, A critical appraisal of the singularity theorems, arXiv:2108.07296](https://arxiv.org/abs/2108.07296) (Thms 2.1, 3.1, 3.3). Conclusions are causal geodesic incompleteness, never curvature blow-up.

| Theorem | Curvature | Causality / initial condition | Conclusion |
|---|---|---|---|
| Penrose 1965 | Null convergence Ric(k,k) ≥ 0 | Non-compact Cauchy hypersurface and a closed future-trapped surface | Future null incompleteness |
| Hawking (cosmological) | Timelike convergence along the normal congruence | Cauchy hypersurface with mean curvature (expansion) K ≥ b > 0 | All timelike geodesics past incomplete |
| Hawking–Penrose 1970 | Ric(v,v) ≥ 0 for all causal v, plus the generic condition | No closed timelike curves, and one of: compact achronal spacelike hypersurface, closed trapped surface, point with reconverging light cone | Causal geodesic incompleteness |

- Each hypothesis is needed: the Einstein static universe satisfies the convergence condition, is globally hyperbolic with compact Cauchy slices and has reconverging light cones, yet is geodesically complete; the generic condition fails ([arXiv:2108.07296](https://arxiv.org/abs/2108.07296), §4b).
- Trapped surfaces describe the interior after collapse; forming one from regular data is a separate (largely open) problem.
- Regularity: the classical proofs assume C² metrics; low-regularity versions are a separate line of work. State the regularity you use.

## Metric geometry
- Gromov–Hausdorff precompactness: closed n-manifolds with Ric ≥ −(n−1)k and diam ≤ D (Bishop–Gromov). Limits may be singular and of lower dimension (collapse); Ricci limits are handled by Cheeger–Colding theory, sectional lower bounds give Alexandrov spaces.
- CAT(0) and CAT(κ): checked by triangle comparison; for polyhedral complexes by Gromov's link condition (links CAT(1)), and for cube complexes by flagness of links. CAT(0) gives contractibility and solvable word and conjugacy problems for groups acting geometrically.
- Alexandrov spaces (curvature ≥ k): finite Hausdorff dimension and stratification (Burago–Gromov–Perelman 1992). Sectional lower bounds pass to GH limits; Ricci lower bounds do not give Alexandrov spaces.
- RCD(K, N): Ricci bounds for metric measure spaces, stable under measured GH convergence. Infinitesimal Hilbertianity is what rules out Finsler examples; with it the splitting theorem holds: an RCD(0,N) space containing a line splits off R ([Gigli, arXiv:1302.5555](https://arxiv.org/abs/1302.5555), 2013). CD(K,N) alone includes normed spaces where splitting fails.
