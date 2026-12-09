# Contours, residues, zero counting and continuation

Locators: residue theorem, Rouché, Picard and Laurent series are DLMF [§1.10(iii)–(iv)](https://dlmf.nist.gov/1.10); multivalued functions and continuation are §1.10(ii), §1.10(vi). Run versions: python-flint 0.9.0, mpmath 1.3.0, SymPy 1.14 (2026-12-09).

## Decision map for real integrals and sums

| Integrand shape | Contour | Hypothesis usually skipped | What you get |
|---|---|---|---|
| R(cos t, sin t) on [0, 2π] | Unit circle, z = e^{it} | Poles of the transformed rational function on |z| = 1 | Exact value from residues inside |
| P/Q on R, deg Q ≥ deg P + 2, Q ≠ 0 on R | Upper semicircle | ML bound on the arc: πR·max|f| → 0 needs the degree gap of 2 | Exact value |
| e^{iax} g(x), a > 0, g → 0 uniformly on arcs | Upper semicircle (lower for a < 0) | Jordan's lemma: \|∫_{C_R} e^{iaz} g\| ≤ (π/a)·max_{C_R}\|g\| needs only max\|g\| → 0, not a degree gap of 2 | Exact value; take Re/Im after, not before (cos x has no decay in either half-plane) |
| Pole on the real axis | Indent with a small semicircle of radius ε | A simple pole contributes ∓πi·Res (half the residue); at a pole of order ≥ 2 the principal value generally does not exist (only a Hadamard finite part) | Cauchy principal value, not an improper integral |
| x^{a−1} R(x) on (0, ∞), log x · R(x) | Keyhole around [0, ∞) | Convergence at 0 and ∞ (0 < a < 1 for 1/(1+x)); arg = 0 on the upper lip and 2π on the lower lip; the branch is the one with the cut on [0, ∞), not the principal one | Integral times (1 − e^{2πia}) |
| Integrand with two branch points | Dogbone around the cut, plus the residue at ∞ | Sign of the square root on each lip; consistent arg along the whole contour | Exact value |
| Σ f(n) | π cot(πz) f(z) (or π csc for alternating) on squares through half-integers | \|cot πz\| bounded on the squares, and \|z f(z)\| → 0 there | Σ f(n) = −Σ Res of π cot(πz) f(z) at the poles of f |
| Coefficient asymptotics of a generating function | Cauchy integral on a circle, then singularity analysis or saddle point | Dominant singularity on the circle of convergence; Δ-analyticity for transfer theorems | Hand off to `math-asymptotics-and-special-functions` |

Bookkeeping rules that decide correctness:

- Fix the branch on the cut domain before computing a single residue. With z^{a−1} on the keyhole (arg in (0, 2π)), a pole at z = −i contributes e^{i(3π/2)(a−1)}; the principal branch (arg = −π/2) gives a wrong phase. Poles in the upper half-plane happen to agree, which hides the error in symmetric test cases.
- The integral over a full circle around an essential singularity is 2πi times the coefficient of z^{−1}; a finite number of Laurent terms from a CAS series truncation suffices only if you extract that exact coefficient.
- `sympy.integrate` of an oscillatory or divergent improper integral can return a principal value or `nan` without saying so; ∫ x/(x²+1) over R diverges (arc term iπ), while its principal value is 0.
- For a numerical check use `mpmath.quad` at 30 digits on split intervals; for a rigorous enclosure on a finite path use `acb.integral(f, a, b)` with `f(z, analytic)` honouring the flag (python-flint passes `analytic=True` when it needs holomorphy on a neighbourhood; use `z.sqrt(analytic=analytic)`, `z.log(analytic=analytic)`, which return NaN on a ball touching the cut, so the integrator subdivides).

```python
from flint import acb, arb, ctx
ctx.prec = 80
v = acb.integral(lambda t, analytic: 1/(2 + t.cos()), 0, 2*arb.pi())
exact = 2*arb.pi()/arb(3).sqrt()                  # residue at -2+sqrt(3)
assert (v - exact).contains(0) and v.rad() < 1e-15    # rigorous enclosure, not a float estimate
assert not acb(-1, 0).log(analytic=True).is_finite()  # on the cut: the analytic variant refuses
```

## Certified zero counting

The argument principle counts zeros minus poles (with multiplicity) inside a contour on which f has neither. Rouché (DLMF 1.10(iv)): if f, g are analytic on and inside a simple closed contour C and \|g\| < \|f\| on C, then f and f + g have the same number of zeros inside; the strict inequality must hold at every point of C, so a sample of points proves nothing.

- `np.unwrap(np.angle(f(z_k)))` along samples is heuristic: it silently miscounts when f has a zero within one sample spacing of C or when the phase moves by more than π between samples.
- Proof by interval arithmetic: cover C by arcs; for each arc, evaluate f on an `acb` ball that contains the whole arc. If the enclosure lies in an open half-plane (`re > 0`, `re < 0`, `im > 0` or `im < 0`, each a rigorous arb comparison), the continuous change of arg along the arc has modulus < π and equals arg(f(b)/f(a)). Bisect arcs that fail. Sum and require a unique integer.
- Polynomials with integer or exact coefficients: `fmpz_poly(...).complex_roots()` returns isolating balls with multiplicities; `acb_poly(...).roots()` needs squarefree input and raises `ValueError` if it cannot isolate ([python-flint acb_poly](https://python-flint.readthedocs.io/en/latest/acb_poly.html)). Count roots with `abs_upper() < R` or `abs_lower() > R`; a ball straddling \|z\| = R is undecided, so refine with `tol` or change R.
- Zeros of ζ and L-functions: use `acb.zeta_zeros`, Turing's method and the analytic-number-theory machinery (`math-analytic-number-theory`).

```python
from flint import acb, arb, ctx, fmpz_poly
import mpmath
ctx.prec = 64

def winding(f, R, max_depth=24):
    """Proved winding number of f around 0 on |z| = R; raises if a zero may lie near the circle."""
    tau = 2 * arb.pi()
    pt = lambda t: R * acb(0, t).exp()              # t may be an interval: encloses the whole arc
    total, stack = arb(0), [(arb(0), arb(1), 0)]    # arcs as fractions of a full turn
    while stack:
        a, b, d = stack.pop()
        w = f(pt(tau * arb((a + b) / 2, (b - a) / 2)))
        if w.real > 0 or w.real < 0 or w.imag > 0 or w.imag < 0:
            total += (f(pt(tau * b)) / f(pt(tau * a))).arg()
        elif d < max_depth:
            m = (a + b) / 2
            stack += [(a, m, d + 1), (m, b, d + 1)]
        else:
            raise ValueError("cannot exclude a zero near the circle")
    n = (total / tau).unique_fmpz()
    if n is None:
        raise ValueError("winding not pinned to one integer")
    return int(n)

f = lambda z: z.exp() - 3 * z**2          # transcendental, entire
assert winding(f, arb(1)) == 2            # proved: 2 zeros in |z| < 1
assert winding(f, arb(4)) == 3            # proved: 3 zeros in |z| < 4
try:
    winding(lambda z: z - 1, arb(1)); raise AssertionError("zero on the contour was not detected")
except ValueError:
    pass
# floating-point cross-check (not a proof): real zeros near -0.459, 0.910, 3.733
zs = [mpmath.findroot(lambda z: mpmath.exp(z) - 3*z**2, z0) for z0 in (-0.5, 0.9, 3.7)]
assert [abs(z) < 1 for z in zs] == [True, True, False]
# polynomial: isolating balls with multiplicity, then a rigorous count in |z| < 1
roots = fmpz_poly([1, 3, 0, 0, 0, 1]).complex_roots()          # z^5 + 3z + 1
assert sum(m for r, m in roots if r.abs_upper() < 1) == 1
assert sum(m for r, m in roots if r.abs_lower() > 1) == 4
```

Scaling: the cost is the number of arcs, which grows with the phase variation of f on C and blows up near a zero close to C (move the contour). For meromorphic f the count is zeros minus poles; count poles separately. For a rectangle use four segments with the same half-plane test. To locate rather than count, recurse on sub-rectangles and finish each simple zero with an interval Newton or Krawczyk test (`math-rigorous-numerics`).

## Laurent expansions and the annulus

- A function has one Laurent series per annulus of holomorphy around the centre: 1/(z(z−1)) is −1/z − Σ z^n on 0 < \|z\| < 1 and Σ_{n≥2} z^{−n} on \|z\| > 1. The residue at 0 is the z^{−1} coefficient of the expansion on the punctured disk only; on an outer annulus the z^{−1} coefficient is the sum of the residues at all poles enclosed (here −1 + 1 = 0).
- `sympy.series(f, z, 0, n)` expands on the innermost annulus at 0; for another annulus substitute z = 1/w or expand each partial fraction separately.
- Numerical Laurent coefficients: trapezoidal rule on a circle of radius r inside the annulus converges geometrically (aliasing error from coefficients at index n ± kN); it is exact when the nonzero coefficients lie in fewer than N consecutive indices and a heuristic otherwise unless the tail is bounded by Cauchy's estimate M(ρ)/ρ^n on a larger circle.

## Analytic continuation pitfalls

- Natural boundary: a lacunary power series Σ a_k z^{n_k} with n_{k+1}/n_k ≥ λ > 1 and radius 1 cannot be continued across any arc of the circle (Hadamard gap theorem); Σ z^{2^k} is the standard witness. A numerical continuation (Padé, AAA) of such a series produces poles that accumulate on the circle and is meaningless outside the disk.
- Monodromy: continuation along two homotopically different paths around a branch point gives different values; the monodromy theorem needs a simply connected domain free of singularities of every continuation. Track arg continuously along the path (`acb` with `analytic=True` raises instead of switching branch) rather than applying principal-branch formulas pointwise.
- A function defined by a convergent integral or series in a half-plane is not automatically entire: Γ, ζ and hypergeometric functions continue by functional equations or contour integrals (DLMF 1.10(viii)), and a CAS formula valid in one region may encode the principal branch of a different sheet elsewhere. Validate the continued value at one point by an independent route (direct numerical integration, a recurrence).
- Identity theorem traps: agreement on a set with an accumulation point inside the connected domain forces equality; agreement on the integers does not (sin πz). For uniqueness from integer values use Carlson's theorem ([entire functions](entire-and-value-distribution.md)).
