# Several complex variables essentials; branch conventions in software

Run versions (2026-12-09): Python 3.14 `cmath`, NumPy, mpmath 1.3.0, python-flint 0.9.0, SymPy 1.14 (Windows); SageMath 10.10 and Singular (lab). Mathematica: doc-verified only.

## Where one-variable intuition fails (n ≥ 2)

| One-variable habit | Truth in C^n, n ≥ 2 | Consequence |
|---|---|---|
| Every domain carries a function that cannot be continued past any boundary point | False. Hartogs extension: f holomorphic on G \ K, G ⊂ C^n open, K ⊂ G compact, G \ K connected ⇒ f extends holomorphically to G | No isolated singularities and no compactly supported singular sets; a "pole at a point" does not exist |
| Zeros are isolated | The zero set of a holomorphic function is a complex hypersurface (dimension n − 1), never an isolated point | Count zeros of maps C^n → C^n instead (isolated common zeros, local multiplicity) |
| Riemann mapping | The ball and the polydisc in C² are not biholomorphic (Poincaré) | Classify domains by invariants (automorphism groups, Bergman/Kobayashi metrics), not by a mapping theorem |
| Picard: an injective entire map is affine | Fatou–Bieberbach domains: proper subdomains of C² biholomorphic to C² | Injective holomorphic self-maps of C^n can have proper images; the Jacobian conjecture is a separate open problem |
| Mittag-Leffler and Weierstrass always solvable | Cousin I and II depend on the domain | See below |

## Domains of holomorphy and the ∂̄ toolkit

- For a domain Ω ⊂ C^n these are equivalent: Ω is a domain of holomorphy; Ω is holomorphically convex; Ω is pseudoconvex (−log dist(z, ∂Ω) plurisubharmonic, or a smooth plurisubharmonic exhaustion); Ω is Stein. The hard direction (pseudoconvex ⇒ domain of holomorphy) is the Levi problem, solved by Oka (n = 2 in 1942, general n in 1953) and independently by Bremermann and Norguet (1954). For a C² boundary, pseudoconvexity is the Levi form being positive semidefinite on the complex tangent space.
- Test a concrete domain by its defining function: Reinhardt domains are domains of holomorphy iff logarithmically convex and complete (or satisfying the analogous condition off the axes); tubes R^n + iω iff the base ω is convex (Bochner's tube theorem gives the envelope of holomorphy as the convex hull).
- ∂̄-equation: on a pseudoconvex Ω ⊂ C^n with a plurisubharmonic weight φ, every ∂̄-closed (0,1)-form f with ∫ \|f\|² e^{−φ} < ∞ has a solution u of ∂̄u = f with ∫ \|u\|² e^{−φ} (1+\|z\|²)^{−2} ≤ ∫ \|f\|² e^{−φ} (Hörmander's L² theorem, *An Introduction to Complex Analysis in Several Variables*, Thm 4.4.2). This is the standard route to extension (Ohsawa–Takegoshi), interpolation and existence of holomorphic functions with prescribed growth; choose φ to encode the growth.
- Compact support: for n ≥ 2 a compactly supported ∂̄-closed (0,1)-form on C^n has a compactly supported solution; this is the engine of the Ehrenpreis proof of Hartogs extension. For n = 1 it fails (the obstruction is the residue).
- Cousin problems ([summary with Oka's papers](https://en.wikipedia.org/wiki/Cousin_problems)): Cousin I is solvable whenever H¹(M, O) = 0, in particular on every Stein manifold (Cartan's theorem B). On a Stein manifold Cousin II is solvable for all data iff H²(M, Z) = 0; the obstruction is topological (Oka principle). So a divisor on a domain of holomorphy can fail to be the zero set of a single global function.

Local analytic invariants of an isolated hypersurface singularity are algebraic computations in a local ordering (Singular `ds`); lab run: for f = x³ + y⁴, `milnor(f)` and `tjurina(f)` both return 6 (`LIB "sing.lib"; ring r=0,(x,y),ds;`). Deeper singularity theory belongs to `math-algebraic-geometry`.

## Branch conventions: what each library returns

All of these use principal branches with the cut of log, sqrt and z^w on (−∞, 0]; they differ on the cut itself and in symbolic simplification.

| System | log(−1), sqrt(−1) on the cut | Signed zero | Pitfall verified by run or doc |
|---|---|---|---|
| Python `cmath`, NumPy | Value continuous from the side given by the sign of the imaginary zero (Kahan, C99 Annex G; [cmath docs](https://docs.python.org/3/library/cmath.html)) | Yes: `cmath.sqrt(complex(-1, -0.0)) == -1j` | `complex(-1, 0)` and `complex(-1, -0.0)` compare equal but give different square roots |
| mpmath | `sqrt(-4) = 2j`, `sqrt(x) = exp(log(x)/2)` ([docs](https://mpmath.org/doc/current/functions/powers.html)) | No: `mpc(-1, -0.0)` has imag `0.0`, `sqrt` returns `+1j` | Disagrees with `cmath` exactly on the lower lip of the cut |
| python-flint / Arb `acb` | Exact −1 gives iπ and i; a ball meeting the cut returns an enclosure of both sides (`[+/- 3.15]j` for log) | No | `analytic=True` returns NaN on a ball touching the cut; use it inside integrands |
| SymPy | `root(-8, 3)` = 2·(−1)^{1/3} ≈ 1 + 1.732i; `real_root(-8, 3)` = −2; `sqrt(x**2)` stays unsimplified for complex x | No (exact) | `expand_log(..., force=True)` and `powdenest(..., force=True)` apply identities false off the positive reals |
| Sage 10.10 | `log(SR(-1)) = I*pi`; `(-8)^(1/3)` numerically 1 + 1.732i | `CDF(-1,-0.0).sqrt()` returns `1.0*I` while `CDF(-1,-0.0).log()` returns `-3.14…*I` | `sqrt(x^2).canonicalize_radical()` returns `x` (wrong at x = −2); `log(exp(4*I)).simplify_full()` returns `4*I`, not the principal `I*(4 − 2*pi)` |
| Mathematica (doc only) | `Log[z]` has its cut from −∞ to 0 ([Log](https://reference.wolfram.com/language/ref/Log.html)) | No signed-zero semantics documented there | `PowerExpand` rewrites (ab)^c → a^c b^c "whatever the form of c"; correct only for integer c or positive real a, b ([PowerExpand](https://reference.wolfram.com/language/ref/PowerExpand.html)) |

Run this before trusting any closed form that crosses a cut; it pins the conventions above and fails loudly if a library changes:

```python
import cmath, mpmath, numpy as np, sympy as sp
from flint import acb, arb
lower = complex(-1, -0.0)
assert cmath.sqrt(lower) == -1j and np.sqrt(np.complex128(lower)) == -1j     # signed zero honoured
assert mpmath.sqrt(mpmath.mpc(-1, -0.0)) == mpmath.mpc(0, 1)                 # no signed zero: +1j
assert cmath.sqrt(complex(-1, 0.0)) == 1j and complex(-1, 0.0) == lower      # equal inputs, different outputs
w = acb(-1, arb(0, 1e-10)).log()                                             # ball straddling the cut
assert w.imag.contains(arb.pi()) and w.imag.contains(-arb.pi())              # encloses both branches
assert not acb(-1, 0).log(analytic=True).is_finite()
assert sp.real_root(-8, 3) == -2 and abs(complex(sp.N(sp.root(-8, 3))) - (1 + 3**0.5 * 1j)) < 1e-12
assert abs((-8) ** (1 / 3) - (1 + 3**0.5 * 1j)) < 1e-12                      # Python float power is principal
assert sp.expand(sp.simplify(sp.log(sp.exp(4 * sp.I))) - sp.I * (4 - 2 * sp.pi)) == 0      # SymPy keeps the principal value
a, b = mpmath.mpc(-1), mpmath.mpc(-1)
assert abs(mpmath.sqrt(a * b) - mpmath.sqrt(a) * mpmath.sqrt(b)) == 2        # sqrt(ab) != sqrt(a)sqrt(b)
```

Rules that follow:
- Write formulas with an explicit branch (`log z = log|z| + i·arg z`, arg in a stated interval) and check one point on each side of every cut the contour or parameter path crosses.
- When porting between `cmath` and mpmath, values on the negative real axis with imaginary part −0.0 change sign under `sqrt` and `log`; avoid evaluating on the cut, or perturb by a ball and use Arb.
- For a CAS simplification across a cut, compare the original and simplified expressions numerically at points in every quadrant and on both lips; Sage `canonicalize_radical` and Mathematica `PowerExpand` choose branches by design.
