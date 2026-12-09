# High-precision evaluation: N digits and knowing which are right

Tested 2026-12-09 with mpmath 1.3.0 and python-flint 0.9.0 (Windows, Python 3.14) and PARI/GP 2.17.4. Proving the final digits (interval Newton, validated quadrature with error bounds, ODE enclosures) belongs to `math-rigorous-numerics`; this file gets the digits and the evidence that they are stable.

## Decide what kind of digits you need

| Need | Instrument | Status of the digits |
|---|---|---|
| Input for PSLQ/LLL (hundreds of digits) | mpmath or PARI at 2× the target, two methods | Heuristic, made credible by agreement |
| A theorem about the value ("> 0", "≠ π²/6") | python-flint `arb`/`acb`, `acb.integral`, Arb special functions | Proved enclosure, conditional on a correct implementation |
| Thousands of digits of a classical constant | Specialised formulas (binary splitting); y-cruncher-type programs | Outside this file; cite the record holder's verification method |

## mpmath: calls and how they fail

`mp.dps` sets decimal digits; `mp.workdps(n)` scopes it. Build constants as `mpf(9)/10`, not `mpf(0.9)`: the binary float carries a 1e-17 error that no later precision removes (∫₀¹ x^(-0.9) with the float exponent is 10.0000000000000022).

- `quad(f, [a, c1, c2, b])`: default tanh-sinh, `method='gauss-legendre'` as the second method. Pass every kink, jump and interior singularity as a breakpoint. Tanh-sinh handles a log endpoint singularity exactly; an algebraic one x^(-α) loses about half the digits (1/√x: 9 correct at dps 15, 16 at dps 30, and the docs' remedy of raising the working precision recovers none of them) and a strong one (x^(-0.9)) stalls at about 3 digits. `error=True` returns an estimate (it reported 1e-3 there, which was honest, but it is not a bound). Substitute (x = t^10 here) to remove the singularity. [mpmath integration docs](https://mpmath.org/doc/current/calculus/integration.html)
- `quadosc(f, [a, inf], omega=ω)` (or `period=`, `zeros=`) sums integrals between zeros and accelerates; `quad` on sin(x)/x over [0, ∞) is wrong in the first digit. `quadsubdiv` (present in 1.3.0) subdivides adaptively for spiky integrands.
- `nsum(f, [a, inf], method=...)`: default `'r+s'` (Richardson + Shanks); also `'levin'` (with `levin_variant='u'|'t'|'v'`), `'sidi'`, `'e'` (Euler–Maclaurin, needs a smooth f), `'d'` (direct). Richardson suits rational-like terms, Shanks geometric and alternating, Levin u logarithmic power-law terms such as ζ(1.1). [nsum docs](https://mpmath.org/doc/current/calculus/sums_limits.html)
- **Acceleration lies.** Σ1/k returns 10.92. Σ_{k≥2} 1/(k log²k) = 2.10974280123689… converges like 1/log N; `'r+s'` and `'levin'` both return 1.93997… and `'e'` returns 2.09898…, each without warning. The cure is an explicit tail: sum to N, then add ∫_N^∞ f plus Euler–Maclaurin corrections, whose remainder you can bound.
- `findroot(f, x0)` checks |f(x)|² ≤ `tol`, not the distance to the root. At a double root the default tolerance raises `ValueError`; loosening to `tol=1e-20` returned 1.0000005 for (x−1)², wrong in the 7th digit. Use `solver='mnewton'` (or `multiplicity=`) for multiple roots, and certify a simple root by a sign change or interval Newton in Arb.
- Other slow limits: `limit(f, inf)` samples f(n) and extrapolates by Richardson or Shanks (`method=` as in `nsum`; `exp=True` samples n = 2^k); `richardson`, `shanks`, `levin` act on a list of partial sums you supply, so you control which terms are used.

```python
from mpmath import mp, mpf, quad, quadosc, nsum, inf, log, sin, pi, zeta, diff, fsum

mp.dps = 30
# Endpoint singularity x^(-9/10): tanh-sinh stalls at about 3 digits and says so only via error=True.
v, err = quad(lambda x: x**(mpf(-9)/10), [0, 1], error=True)
assert abs(v - 10) > mpf('1e-3') and err >= mpf('1e-3')
assert abs(quad(lambda t: 10*t**9 * t**-9, [0, 1]) - 10) < mpf('1e-25')   # x = t^10 removes it
# Interior kink: pass the breakpoint.
g = lambda x: abs(x - mpf(1)/3)
assert abs(quad(g, [0, 1]) - mpf(5)/18) > mpf('1e-6')
assert abs(quad(g, [0, mpf(1)/3, 1]) - mpf(5)/18) < mpf('1e-25')
# Oscillatory infinite range: quad is wrong in the first digit, quadosc is right.
assert abs(quad(lambda x: sin(x)/x, [0, inf]) - pi/2) > 1
assert abs(quadosc(lambda x: sin(x)/x, [0, inf], omega=1) - pi/2) < mpf('1e-25')
# Logarithmic convergence: every built-in accelerator agrees on a wrong value.
f = lambda k: 1/(k*log(k)**2)
N = 10**4                       # Euler-Maclaurin tail with explicit terms
ref = fsum(f(k) for k in range(2, N)) + 1/log(N) + f(N)/2 - diff(f, N)/12 + diff(f, N, 3)/720
assert abs(ref - mpf('2.1097428012368919744792')) < mpf('1e-20')
for m in ('r+s', 'levin', 'e'):
    assert abs(nsum(f, [2, inf], method=m) - ref) > mpf('0.01')
assert nsum(lambda k: 1/k, [1, inf]) < 11            # a divergent series "sums" to 10.92
assert abs(nsum(lambda k: k**mpf('-1.1'), [1, inf]) - zeta(mpf('1.1'))) > 1
assert abs(nsum(lambda k: k**mpf('-1.1'), [1, inf], method='levin') - zeta(mpf('1.1'))) < mpf('1e-20')
```

## python-flint (Arb): the rigorous cross-check

`ctx.prec` is in bits (`ctx.dps` in digits). Every `arb`/`acb` result is a ball [mid ± rad] that contains the true value if the implementation is correct. Special functions (`zeta`, `gamma`, `hypgeom`, `polylog`, `bessel_j`, `elliptic_k`, `modular_j`, …) are methods of `acb`.

- `acb.integral(f, a, b)` with `f(x, analytic)`: for functions with branch cuts or non-analytic points forward the flag (`x.sqrt(analytic=a)`, `x.log(analytic=a)`, `x.real_abs(analytic=a)`); otherwise the ball can be wrong, as the docstring itself demonstrates. Meromorphic integrands need no flag. Options: `rel_tol`, `abs_tol`, `deg_limit`, `eval_limit`, `depth_limit`. [python-flint acb docs](https://python-flint.readthedocs.io/en/latest/acb.html)
- A non-finite result (`nan`) means the integrator could not bound the integrand, for instance at an integrable endpoint singularity; it is not a value. Split off or substitute the singular part.
- Agreement of mpmath and Arb on N digits is the standard evidence for those digits; the Arb radius is the certificate.

```python
from flint import acb, arb, ctx

ctx.prec = 128
bad = acb.integral(lambda x, _: x.sqrt(), 1, 4)             # branch cut ignored: wrong ball
good = acb.integral(lambda x, a: x.sqrt(analytic=a), 1, 4)
exact = acb(14)/3
assert good.overlaps(exact) and not bad.overlaps(exact)
assert good.rad() < 1e-30
# Integrable endpoint singularity: Arb returns nan instead of a value; substitute x = t^2.
assert not acb.integral(lambda x, a: x.rsqrt(analytic=a), 0, 1).is_finite()
assert acb.integral(lambda t, a: acb(2), 0, 1).overlaps(acb(2))
# Non-analytic but piecewise analytic integrand: real_abs forwards the flag.
assert acb.integral(lambda x, a: x.real_abs(analytic=a), -1, 2).overlaps(acb(5)/2)
```

## PARI/GP numerics: syntax and stated status

The [PARI manual, "Sums, products, integrals and similar functions"](https://pari.math.u-bordeaux.fr/dochtml/html/Sums__products__integrals_and_similar_functions.html) calls `limitnum` "purely numerical and heuristic", `asympnum` "heuristic", `sumalt` and `sumpos` "best used heuristically" (their rigorous hypotheses are "hard to check"), and the Lagrange-type `sumnum` variants "brittle".

- `intnum(x = [a, α], b, f)` declares an endpoint singularity (x−a)^α; `[oo, β]` with β > 0 for decay like exp(−βx) (required: plain `oo` overflows on exp(−2x)), β < −1 for slow decay like x^β, and `[oo, -k*I]` / `[oo, k*I]` for sin(kx)/cos(kx) oscillation. A wrong exponent or frequency loses digits silently (the manual's sin(2x)/x with k = 1 gives an error of 0.06).
- `sumnum(n = a, f)` (Euler–Maclaurin, needs f C^∞ and positive); `sumnummonien` (fewer evaluations, needs f(1/z) holomorphic near [0,1]); `sumnumrat` for rational f; `sumalt` (Cohen–Villegas–Zagier, relative error O(5.83^(−n)) after n terms when a_k are moments of a positive measure on [0,1]; `flag=1` faster when terms are costly); `sumpos` (van Wijngaarden; evaluates f at integers of order 2^(b/α) for f(n) = O(n^(−α−1)), so f must accept large arguments).
- `limitnum(n -> u(n), α)` assumes u(n) = ℓ + Σ aᵢ n^(−iα); `asympnum(n -> u(n), α)` returns the rational coefficients aᵢ "of reasonable height"; `asympnumraw` returns floats. Give u as a closure returning the vector [u(1..N)] when terms are computed recursively.

```gp
default(realprecision, 38);
intnum(x=0,1,x^(-9/10))                 \\ 9.9999839078827082322597506389554143342
intnum(x=[0,-9/10],1,x^(-9/10))         \\ 10.000000000000000000000000000000000000
intnum(x=0,[oo,-I],sin(x)/x) - Pi/2     \\ 0.E-38
sumalt(k=1,(-1)^(k+1)/k) - log(2)       \\ 0.E-38
limitnum(n->sum(k=1,n,1./k)-log(n)) - Euler   \\ 0.E-38
asympnum(n->n!/(sqrt(2*Pi*n)*(n/exp(1))^n))
\\ [1, 1/12, 1/288, -139/51840, -571/2488320, 163879/209018880, 5246819/75246796800]
```

The `asympnum` line returns the Stirling coefficients; the rational recognition is itself a guess (see the relations reference for confirming by precision doubling).

## Precision-loss diagnostics

1. **Double and compare.** Recompute at 2× `dps` (and, in PARI, 2× `realprecision`); keep only digits that agree. Agreement at two precisions with the same method does not catch a method failure (all three `nsum` methods above are stable and wrong), so also:
2. **Change the method.** Tanh-sinh vs Gauss–Legendre vs Arb; Levin vs explicit tail; `sumnum` vs `sumalt` on an alternating rewrite.
3. **Known-answer control.** Run the same code on a neighbour with a closed form (ζ(2) for a zeta-type sum, a test integrand with the same singularity).
4. **Cancellation.** Alternating sums of large terms and hypergeometric series with large parameters lose digits roughly as log₁₀ of (largest term / result); set working precision above target by that amount. Arb shows the loss in the radius.
5. **Analytic continuation.** A series or integral representation evaluated outside its domain (a power series beyond its radius, Σn^(−s) at Re s ≤ 1) can return plausible numbers through accelerators (`sumalt` and `nsum` both "sum" some divergent series, as the PARI manual says). Use a representation valid at the point (functional equation, Euler–Maclaurin, `zeta`/`polylog` built-ins) and check against Arb.

## Constants defined by slow limits

For c = lim u(n) with u(n) − c ~ Σ aᵢ n^(−iα): compute u(n) exactly (rationals) or at high precision for n in a geometric or arithmetic range, then apply Richardson in n (`limitnum`) and check the stability of the extrapolated value as the range shifts. Log terms (n^(−1) log n), oscillation in n, or an unknown α break Richardson: fit α first (see the guessing reference on fitted exponents) or find a representation that converges geometrically (Euler–Maclaurin with a bounded remainder, a series acceleration with a proof such as `sumalt`'s moment condition). Report the digits that agree across two independent extrapolation ranges, and say which assumption on the asymptotic shape they rely on.
