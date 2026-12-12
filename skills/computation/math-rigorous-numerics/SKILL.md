---
name: math-rigorous-numerics
description: "Turn a floating-point computation into a theorem: enclose values with interval or ball arithmetic, certify zeros, eigenvalues, integrals and ODE flows, and structure or audit a computer-assisted proof."
license: MIT
metadata:
  author: AeonDave
---

# Rigorous Numerics

## Triage by problem shape

Tool versions run while writing (2026-12-09): python-flint 0.9.0 (Arb inside FLINT), mpmath 1.3.0, SageMath 10.10, PARI/GP from the Sage build. Julia, INTLAB, CAPD, COSY, MPSolve and ore_algebra were not run: doc-verified only.

| Shape | Machinery | Call | What a success certifies, or the barrier | Load |
|---|---|---|---|---|
| Sign of an explicit expression, inequality at a point | Ball arithmetic, exact inputs | `arb("…")`, `ctx.workprec(p)`, `x > 0` | `True` proves; `False` from `<`/`>` may mean "undecided" | interval |
| Inequality on a box | Subdivision + mean-value or Taylor form | adaptive bisection of `arb(mid, rad)` | Proved on the union of accepted boxes; dependency effect forces subdivision, not precision | interval |
| Zero of f: existence, uniqueness | Interval Newton, Krawczyk, Kantorovich, radii polynomial | `m - f(m)/f'(X)` and `X.contains_interior(N)` | Unique zero in X only; nothing outside X | solving |
| Roots of a polynomial | Exact isolation | `fmpz_poly.complex_roots()`, `acb_poly.roots()`, PARI `polrootsreal`, Sage `p.roots(RIF)` | Disjoint enclosures with multiplicities; `acb_poly.roots` needs squarefree input | solving |
| Linear system, eigenvalues | Verified solve, Rump/van der Hoeven–Mourrain | `arb_mat.solve`, `acb_mat.eig()` | All eigenvalues isolated and simple, or an exception; `multiple=True` gives clusters | solving |
| Definite integral | Petras adaptive Gauss–Legendre | `acb.integral(f, a, b)` honouring `analytic` | Enclosure; a wrong enclosure if the branch-cut flag is ignored | solving |
| ODE flow, periodic orbit, invariant set | Taylor/Lohner, Taylor models | CAPD `dynsys`, COSY, `ore_algebra` for D-finite | Enclosure of the flow over a time span; wrapping effect grows with time | solving |
| PDE or functional equation | A posteriori validation of an approximate solution in a Banach space | Radii polynomial, Newton–Kantorovich | Show AF = 0 implies F = 0, including on the tail. A contraction alone can miss an equation | solving, proofs |
| Whole computer-assisted proof | Reduction to finitely many inequalities + code + data | Lanford, Tucker, Hales, Hass–Schlafly, Chen–Hou templates | Accepted only with released code, versions and reproducible logs | proofs |
| "Is my rigorous computation actually rigorous?" | Failure-mode audit | Checklist | Decimal literals, libm, FMA, unvalidated steps | pitfalls |

Siblings, optional: `math-numerical-methods` (non-rigorous methods and error analysis), `math-experimental` (high precision for discovery and integer relations), `math-dynamical-systems` and `math-partial-differential-equations` (the mathematics being proved), `math-optimization` (SOS/SDP certificates with exact rounding), `math-algebraic-geometry` (certified polynomial-system solving), `math-lean-formalization`.

## Trust flags

- python-flint `arb`/`acb` arithmetic and special functions: proved enclosures. Comparisons `<`, `>`, `<=`, `>=`, `==` return `True` only when proved for every point of the balls; undecided returns `False` for all of them, so `not (x < 0)` does not mean `x >= 0`. Upgrade: raise `ctx.prec` with inputs rebuilt, or subdivide.
- `arb(0.1)` is the exact double 0.1000000000000000055…, not 1/10; `arb("0.1")` and `arb(fmpq(1,10))` enclose 1/10. mpmath `iv.mpf(0.1)` has the same trap. mpmath `iv` is "still experimental, and many functions do not yet properly support intervals" (mpmath docs): use it only for the basic operations it documents.
- `acb_mat.eig()` default: certified, raises if eigenvalues cannot be isolated; `algorithm="approx"` and `arb_mat.solve(..., algorithm="approx")` return floats "without error bounds". `nonstop=True` turns failure into NaN, not into an answer.
- `acb.integral(f, a, b)`: proved only if `f` returns a non-finite ball when `analytic=True` and `f` is not analytic on the ball; `x.sqrt()` without `analytic=a` returns the false enclosure [4.66941489478101 ± 7.48e-15] for ∫₁⁴√x = 14/3.
- PARI `polroots`: floats without enclosures (relative accuracy is documented as guaranteed only for rational coefficients). `polrootsreal`: Uspensky isolation, "barring bugs" guaranteed. MPSolve: inclusion radii.
- SciPy `quad`/`solve_ivp`, `numpy.linalg.eig`, mpmath `mp` at any precision: heuristic. Raising digits until they stop changing is not a bound.
- Python floats: round-to-nearest only, no directed-rounding control; `math.fma` (3.13+) rounds once, so `math.fma(0.1, 10, -1)` is 5.55e-17 while `0.1*10 - 1` is 0.0. Results of floating-point code can change with compiler contraction.
- Sage `RIF` (MPFI) and `RBF`/`CBF` (Arb): proved; Sage `RR`, `RDF`, `CC`: heuristic.

## Load on demand

- Load [interval-and-ball-arithmetic.md](references/interval-and-ball-arithmetic.md) when choosing an enclosure model or library, constructing exact inputs, or proving an inequality on a box.
- Load [validated-solving.md](references/validated-solving.md) when checking a radii polynomial, certifying zeros, polynomial roots, linear systems, eigenvalues, integrals, ODE flows, global minima or zeta/L-function values.
- Load [computer-assisted-proofs.md](references/computer-assisted-proofs.md) when structuring, writing up or refereeing a computer-assisted proof, or formalizing its numerical part.
- Load [pitfalls-and-checklist.md](references/pitfalls-and-checklist.md) when auditing a claimed rigorous computation, tightening an enclosure that is too wide, or wording the result.
