---
name: math-complex-analysis
description: "Choose and justify the machinery for holomorphic and meromorphic functions, conformal maps and several complex variables, and certify residues, zero counts, branch choices and extremal or value-distribution claims on the stated region."
license: MIT
metadata:
  author: AeonDave
  topic-source: "https://skilldb.dev/skills/mathematics-skills/complex-analysis"
---

# Complex Analysis

## Triage by problem shape

| Shape | Machinery, tool or theorem | What the answer certifies, or the barrier | Load |
|---|---|---|---|
| Real integral or sum by residues | Contour + residue theorem; Jordan's lemma, indentation, keyhole | Exact value only after each arc limit and the branch bookkeeping are justified; indentation at a real pole yields a principal value | contours |
| Zeros of f in a region | Argument principle with interval winding (python-flint `acb`); `fmpz_poly.complex_roots()` | Proved count if every arc enclosure avoids 0; a sampled `np.unwrap` winding is heuristic | contours |
| Continuation, singularities, Laurent data | Annulus of convergence, gap theorems, monodromy | Coefficients depend on the annulus; a gap series has a natural boundary | contours |
| Explicit conformal map, crowding, harmonic measure | Schwarz–Christoffel, Zipper, AAA (`scipy.interpolate.AAA`) | Numerical; accuracy is a posteriori; existence alone (Riemann) gives no formula | conformal |
| Univalent-function bound, extremal problem | Koebe 1/4, distortion, de Branges, Nehari | Koebe function extremal in S; Brennan claimed 2026, Krzyż open | conformal |
| Quasiconformal map, Riemann surface | Measurable Riemann mapping (‖μ‖∞ < 1), uniformization | Existence and uniqueness after normalization; no closed form | conformal |
| Growth, factorization, uniqueness of an entire function | Hadamard, Phragmén–Lindelöf, Carlson (type < π on the imaginary axis) | Carlson fails at type π: sin(πz) vanishes on the integers | entire |
| Value distribution, omitted values | Picard, Nevanlinna second main theorem | Defect sum ≤ 2 for meromorphic f; small-function versions differ | entire |
| Polynomial zeros, real-rootedness, Mahler measure | Gauss–Lucas, Eneström–Kakeya, Borcea–Brändén preservers; `complex_roots` | Sendov: large n (Tao 2020), all n claimed 2026; Lehmer open | entire |
| Function of several variables | Hartogs extension, pseudoconvexity, ∂̄ (Hörmander), Cousin, Oka | One-variable intuition fails: no isolated singularities or zeros for n ≥ 2 | several |
| Library value on or near a branch cut | Principal branches; signed zero; ball enclosures | Libraries disagree on the cut itself: pin the convention by test | several |

Siblings, optional: `math-asymptotics-and-special-functions` (saddle points, asymptotic expansions, special functions, DLMF), `math-analytic-number-theory` (L-functions, zero counting for ζ), `math-dynamical-systems` (iteration of rational maps), `math-harmonic-analysis` (H^p, boundary values), `math-real-analysis`, `math-rigorous-numerics` (interval methods beyond this skill).

## Trust flags

- **SymPy `residue`/`integrate`**: exact output, but an improper integral may come back as a principal value or `nan`; arc limits are never checked. Upgrade: bound the arcs by hand; `mpmath.quad` is a numerical check, `acb.integral` a rigorous enclosure on a finite path.
- **Sampled winding** (`np.unwrap(np.angle(...))`): heuristic; aliases under fast phase rotation and misses zeros near C. Upgrade: arcs whose `acb` enclosure lies in an open half-plane, summing `arg(f(b)/f(a))` (proof).
- **Polynomial roots**: `numpy.roots`, `sympy.nroots`, `mpmath.polyroots` are estimates (`error=True` gives an error estimate, not a bound). `fmpz_poly.complex_roots()` returns proved isolating balls with multiplicities; `acb_poly.roots()` needs squarefree input and raises if it cannot isolate.
- **Numerical conformal maps** (SC Toolbox, Zipper, `scipy.interpolate.AAA`): heuristic; error measured only at samples. AAA can create Froissart doublets (`clean_up=True` default removes them). Sage `RiemannSurface` period matrices are floats despite `integration_method='rigorous'`.
- **Branches**: all libraries cut log/sqrt on (−∞, 0] but differ on the cut: `cmath`/NumPy honour signed zero (`sqrt(-1-0j) = -1j`), mpmath returns `+1j`, `acb` encloses both sides; Sage `canonicalize_radical` turns `sqrt(x^2)` into `x`, Mathematica `PowerExpand` assumes (ab)^c = a^c b^c. Proved only after a two-sided numerical test.
- **Status claims** (Sendov, Brennan 2026 AI-assisted proofs; Krzyż, Lehmer open): dated 2026-12-09, mostly preprints; re-check before citing.

## Load on demand

- Load [contours-and-residues.md](references/contours-and-residues.md) when evaluating an integral or sum by residues, counting or isolating zeros with a certificate, expanding in an annulus, or continuing a function past its disk.
- Load [conformal-and-geometric.md](references/conformal-and-geometric.md) when computing or bounding a conformal or quasiconformal map, harmonic measure, a univalent-function coefficient or distortion, or a Riemann-surface/uniformization statement.
- Load [entire-and-value-distribution.md](references/entire-and-value-distribution.md) when growth, factorization, uniqueness from integer values, Picard/Nevanlinna statements, real-rootedness preservers, polynomial zero location or Mahler measure is at stake.
- Load [several-variables-and-tools.md](references/several-variables-and-tools.md) when working in C^n (extension, pseudoconvexity, ∂̄, Cousin) or when a library's branch of log, sqrt or power decides a result.
- Load [worked-checks.md](references/worked-checks.md) for runnable checks that refute common contour and branch shortcuts.
