# Conformal maps, univalent functions, quasiconformal maps, Riemann surfaces

Run versions: SciPy 1.18.1 (Windows), SageMath 10.10 (lab), 2026-12-09. SC Toolbox (MATLAB) and Zipper (Fortran) were not run: doc-verified only.

## Decision map

| Task | Machinery or tool | Hypotheses and output | Where it stops |
|---|---|---|---|
| Existence of a conformal bijection onto D | Riemann mapping theorem | Simply connected proper subdomain of C; unique once f(z₀) = 0, f'(z₀) > 0 | Non-constructive (normal families); gives no formula, no error bound |
| Map onto or from a polygon | Schwarz–Christoffel; [SC Toolbox](https://github.com/tobydriscoll/sc-toolbox) classes `diskmap`, `hplmap`, `stripmap`, `rectmap`, `extermap`, `crdiskmap` (cross-ratio form against crowding), `riesurfmap` | Solves a nonlinear parameter problem for the prevertices, then evaluates by quadrature; accuracy reported a posteriori | Prevertices crowd exponentially for elongated regions: switch to `crdiskmap`, `stripmap` or `rectmap`, not to more digits in `diskmap` |
| Map onto a general Jordan region | [Zipper](https://sites.math.washington.edu/~marshall/zipper.html) (Marshall): composition of elementary slit maps, map and inverse, bounded or unbounded Jordan regions | Boundary given by points | Heuristic error; refine boundary sampling and compare |
| Rational surrogate of a map or function from samples | AAA, `scipy.interpolate.AAA(x, y, rtol=None, max_terms=100, clean_up=True, clean_up_tol=1e-13)`; [Nakatsukasa–Sète–Trefethen 2018, arXiv:1612.00337](https://arxiv.org/abs/1612.00337) | Barycentric rational interpolant; exposes `poles()`, `roots()`, `residues()` | Error controlled only at sample points; too tight `rtol` gives Froissart doublets (spurious pole–zero pairs), removed by `clean_up` |
| Harmonic measure ω(z, E, Ω) | Map Ω to D with z ↦ 0; ω = normalized length of the image of E | Conformal invariance; needs boundary correspondence (Carathéodory extension for Jordan domains) | Numerical unless the map is explicit |
| Period matrix of an algebraic curve | Sage `RiemannSurface(f, prec, certification=True, integration_method='rigorous')` | Certified homotopy continuation, error-controlled integration (defaults) | Returns a floating-point matrix, not balls: cross-check τ against an exact invariant |

AAA smoke test (real run): recovers the poles ±π/2 of tan from 400 samples on \|z\| = 1, with a support set of about 8 points; the error is measured only where it was sampled.

```python
import numpy as np
from scipy.interpolate import AAA
z = np.exp(2j*np.pi*np.arange(400)/400)
r = AAA(z, np.tan(z), rtol=1e-11)
p = r.poles()                                      # may include spurious far poles (Froissart doublets)
assert min(abs(p - np.pi/2)) < 1e-6 and min(abs(p + np.pi/2)) < 1e-6
assert np.max(abs(r(z) - np.tan(z))) < 1e-9       # sample error only: not a sup-norm bound
```

Sage period-matrix check (lab, Sage 10.10): for y² = x³ − 1 the output `riemann_matrix()` is `[0.50000000000000000 + 0.86602540378443865*I]`, i.e. τ = e^{iπ/3}, consistent with j = 0. Import it with `from sage.schemes.riemann_surfaces.riemann_surface import RiemannSurface`; it is not in the global namespace of `sage file.sage`.

## Univalent functions: sharp constants (class S: univalent on D, f(0) = 0, f'(0) = 1)

All bounds below are sharp, with equality only for a rotation of the Koebe function k(z) = z/(1 − z)², whose image misses (−∞, −1/4].

| Quantity, r = \|z\| < 1 | Bound | Source |
|---|---|---|
| Disk in f(D) | radius 1/4 (Koebe 1/4) | Bieberbach 1916; [Koebe theorem](https://en.wikipedia.org/wiki/Koebe_quarter_theorem) |
| \|f(z)\| | r/(1+r)² ≤ \|f\| ≤ r/(1−r)² | Koebe distortion (Pommerenke 1975, pp. 21–22) |
| \|f'(z)\| | (1−r)/(1+r)³ ≤ \|f'\| ≤ (1+r)/(1−r)³ | same |
| \|z f'/f\| | (1−r)/(1+r) ≤ · ≤ (1+r)/(1−r) | same |
| \|a_n\| | ≤ n | de Branges, [Acta Math. 154 (1985) 137–152](https://doi.org/10.1007/BF02392821), via the Milin conjecture, which also gives Robertson's conjecture |
| Odd f, \|b₅\| | max = 1/2 + e^{−2/3} = 1.013… > 1 | Fekete–Szegő 1933: the Littlewood–Paley "≤ 1" for odd functions is false |

- Before 1985 only partial bounds held (Littlewood 1925: \|a_n\| ≤ e·n). Do not "improve" a coefficient estimate in S without checking against de Branges; for subclasses (convex, starlike, close-to-convex, bounded) the sharp constants differ.
- Univalence tests: Nehari (1949): \|S_f(z)\| ≤ 2(1−\|z\|²)^{−2} on D implies f univalent; Kraus–Nehari: univalent implies \|S_f\| ≤ 6(1−\|z\|²)^{−2} (S_f the Schwarzian; Lehto 1987, p. 60). Between 2 and 6 neither direction decides. Noshiro–Warschawski: Re f' > 0 on a convex domain implies univalent. A nonvanishing derivative gives only local injectivity.
- Status (re-check before citing; dated 2026-12-09):
  - Brennan's conjecture (for conformal φ: Ω → D, ∫_Ω \|φ'\|^p dA < ∞ for 4/3 < p < 4): October 2026 preprints by OpenAI claim a proof and a disproof of Kraetzer's t²/4 integral-means conjecture at t = −1; Binder–Ivrii–Prause–Smirnov give a shorter proof of a stronger statement in [arXiv:2610.23853](https://arxiv.org/abs/2610.23853) (v2). Not yet refereed as far as the arXiv record shows.
  - Krzyż conjecture (nonvanishing f with \|f\| < 1 on D: \|c_n\| ≤ 2/e, extremal exp((zⁿ−1)/(zⁿ+1))): a 2009 proof claim (Krushkal, [arXiv:0908.2587](https://arxiv.org/abs/0908.2587), no journal reference) and a local version (Stupin–Sheretov, Vestnik TvGU 2005: strict local maximum in a special topology; posted to arXiv only in Nov 2026 as [arXiv:2611.39854](https://arxiv.org/abs/2611.39854), a translation of the 2005 paper). Treat the global statement as open unless a refereed proof is found.

## Quasiconformal maps

- Measurable Riemann mapping theorem (Ahlfors–Bers, Ann. of Math. 72 (1960)): for measurable μ on C with ‖μ‖_∞ < 1 there is a unique quasiconformal homeomorphism f of C fixing 0, 1, ∞ with f_z̄ = μ f_z; same on D. The dilatation is K = (1+k)/(1−k), k = ‖μ‖_∞. ‖μ‖_∞ = 1 (degenerate Beltrami equation) is outside the theorem.
- Use it to build maps with prescribed dynamics or geometry (surgery, Teichmüller deformations): solve for f, then conjugate. Complex-dynamics surgery belongs to `math-dynamical-systems`.
- Boundary values: a self-homeomorphism of R extends to a quasiconformal self-map of the upper half-plane exactly when it is quasisymmetric (Beurling–Ahlfors extension). A conformal map's boundary values need not be quasisymmetric (they are when the domain is a quasidisk).

## Riemann surfaces and uniformization

- Uniformization: every simply connected Riemann surface is conformally the sphere, C or D. Hence a compact surface of genus ≥ 2 is D/Γ for a Fuchsian group Γ, genus 1 is C/Λ, and a plane domain whose complement has at least 2 points is covered by D (hyperbolic metric exists).
- For an algebraic curve the computable invariant is the period matrix (Sage `RiemannSurface`, above); the uniformizing Fuchsian group is in general not computable in closed form. The Schwarzian ODE gives it for circular-arc polygons, which is the Schwarz–Christoffel generalization.
