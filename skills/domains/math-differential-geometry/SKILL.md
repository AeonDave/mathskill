---
name: math-differential-geometry
description: "Decide which curvature, comparison, geometric-flow, minimal-surface or special-metric result applies to a Riemannian, Kähler, symplectic, Lorentzian or metric-space problem, compute curvature symbolically or on meshes, and state how far each answer is proved."
license: MIT
metadata:
  author: AeonDave
---

# Differential Geometry

## Triage by problem shape

| Shape | Machinery and call | What the answer certifies, or the barrier | Load |
|---|---|---|---|
| Curvature of an explicit metric | SageManifolds `g.ricci()`, `g.ricci_scalar()`, `g.riemann()`; SymPy `metric_to_Ricci_components` | Exact identity once `simplify` returns 0; fix the sign convention first | tools |
| Topology from a curvature bound | Myers, Synge, Bishop–Gromov, Cheeger–Gromoll, Toponogov, sphere theorems | Each needs completeness and the exact bound (sectional vs Ricci, strict vs weak) | curvature |
| Can M carry positive scalar curvature | Lichnerowicz/α-invariant (spin), Schoen–Yau minimal hypersurfaces, Chodosh–Li soap bubbles, Gromov–Lawson surgery | Simply connected n ≥ 5 decided (non-spin: always PSC; spin: iff α(M) = 0); non-simply connected cases open in general | curvature |
| Positive sectional curvature examples or obstructions | Hopf conjectures, symmetry-rank results | Few examples known; obstructions beyond Synge/Myers/Bonnet are mostly conditional on symmetry | curvature |
| Deform a metric to a canonical one | Ricci flow (Hamilton, Perelman), Brendle–Schoen | 3D topology via surgery; 1/4-pinched → space form | flows |
| Singularities or genericity of mean curvature flow | Huisken monotonicity, Colding–Minicozzi entropy, Bamler–Kleiner multiplicity one | Generic closed surfaces in R³: only spheres and cylinders (2023) | flows |
| Existence of minimal hypersurfaces, Willmore, Plateau | Almgren–Pitts min-max, Marques–Neves, Song | Ambient dimension 3–7 for smooth regularity | flows |
| Einstein, Kähler–Einstein, cscK, Yamabe | Aubin–Yau, Chen–Donaldson–Sun (K-stability), Schoen | Fano KE ⇔ K-polystable; general cscK reduced to a conjecture | flows |
| Geodesics, distance, curvature on a mesh | cotangent Laplacian, angle defect, heat method (`potpourri3d`) | Convergence only under mesh hypotheses; discrete Gauss–Bonnet is exact | tools |
| Symplectic/contact rigidity, Floer counts | Nonsqueezing, Arnold conjecture over Z (2022), Taubes–Weinstein | Floer outputs rest on virtual-technique foundations | other |
| Lorentzian singularity, metric-space curvature | Penrose/Hawking theorems, CAT(0), Alexandrov, RCD | Incompleteness, not blow-up; synthetic bounds need the right model | other |

Siblings, optional: `math-topology` (characteristic classes, homotopy computations), `math-low-dimensional-topology` (geometrization, SnapPy, Regina), `math-partial-differential-equations` (elliptic and parabolic estimates behind flows), `math-dynamical-systems` (geodesic flows, Anosov), `math-euclidean-geometry`, `math-computer-algebra-systems` (running Sage).

## Trust flags

- SageManifolds `ricci()`, `riemann()`, `ricci_scalar()`: exact symbolic computation, proved for the chart and domain declared. A component that does not simplify to 0 is not a disproof: test `(expr).simplify_full()`, then a numerical point, then a different chart. Ricci-flatness of Schwarzschild returned `True` in 4.3 s (Sage 10.10, lab 2026-12-09). A hand-written contraction over all index tuples of a 4D tensor in Python loops ran past 240 s: use built-in contractions.
- SymPy `sympy.diffgeom`: exact but has no scalar-curvature or Lorentzian helper, and `metric_to_Riemann_components` returns unsimplified arrays; slow above dimension 3.
- xAct (Mathematica) and Cadabra 2: doc-verified only here; their curvature sign is a user setting (xAct) or the formula you type (Cadabra). Check the sign on the round sphere before trusting any component.
- Mesh quantities (cotangent Laplacian, angle defect, heat-method distance): heuristic approximations of smooth quantities. Totals obeying discrete Gauss–Bonnet are exact; pointwise curvature and area need normal convergence (the Schwarz lantern defeats Hausdorff convergence). `potpourri3d` heat distance is approximate; `EdgeFlipGeodesicSolver` returns a locally shortest path, not a certified global geodesic.
- Floer-theoretic counts (Arnold conjecture, symplectic capacities from Floer homology): conditional on the regularity/virtual technique used; cite which construction, and the coefficient ring it holds over.
- Records and statuses (Hopf conjectures, Yau's problems, YTD, Arnold over Z, MCF genericity) carry a date: re-check.

## Load on demand

- Load [curvature-and-comparison.md](references/curvature-and-comparison.md) when fixing curvature or Laplacian sign conventions, applying a comparison or sphere theorem, using Gauss–Bonnet–Chern as a check, or deciding positive scalar or sectional curvature questions.
- Load [geometric-flows-and-minimal-surfaces.md](references/geometric-flows-and-minimal-surfaces.md) when using Ricci flow, mean curvature flow, min-max minimal surfaces, harmonic maps, Yamabe, Einstein or Kähler–Einstein existence.
- Load [symbolic-and-numerical-tools.md](references/symbolic-and-numerical-tools.md) when computing curvature of an explicit metric, verifying a claimed metric property exactly, or computing geodesics and curvature on meshes.
- Load [other-geometries.md](references/other-geometries.md) when the problem is symplectic, contact, Kähler, sub-Riemannian, Finsler, Lorentzian or synthetic (Gromov–Hausdorff, CAT(0), Alexandrov, RCD).
