---
name: math-real-analysis
description: "Justify or refute a limit interchange, a measure-theoretic or integrability claim, or an analytic inequality with its sharp constant, and find the counterexample that breaks a real-analysis proof."
license: MIT
metadata:
  author: AeonDave
  topic-source: "https://skilldb.dev/skills/mathematics-skills/real-analysis"
---

# Real Analysis

## Triage by problem shape

| Shape | Machinery | Tool call or theorem | What it certifies, or the barrier | Load |
|---|---|---|---|---|
| Swap lim/Σ/∫/d/dt/sup | MCT, DCT, Vitali, Tonelli then Fubini, Moore–Osgood | mathlib `tendsto_integral_of_dominated_convergence`, `integral_prod` | The swap, once the usually missing hypothesis (one majorant, σ-finiteness, UI, domination near t₀) is shown | interchange |
| Which mode of convergence implies which | Finite vs infinite measure, Egorov, Riesz subsequence | Implication table | a.e. ⇏ in measure on infinite measure; in L^p ⇏ a.e. (typewriter) | interchange |
| Is f integrable, in which sense | Lebesgue vs Riemann vs Henstock–Kurzweil | Lebesgue criterion; HK FTC | Every derivative is HK-integrable, not always Lebesgue | measure |
| Density, derivative of a measure, F' = f | Lebesgue differentiation, Radon–Nikodym, BV/AC | `VitaliFamily.ae_tendsto_rnDeriv` | a.e. statements; singular parts (Cantor) survive any a.e. argument | measure |
| Change of variables with a rough map | Area formula (Lipschitz), Sobolev W^{1,n} with Lusin (N) | `integral_image_eq_integral_abs_det_fderiv_smul` | Needs injectivity or a multiplicity count; fails without Lusin (N) | measure |
| Hausdorff dimension or singularity | Frostman, exact affine collisions, block entropy | Compare signed slopes and offsets | Full dimension and Fourier decay allow singularity | measure, overlap |
| Projection, image or "set of x such that ∃y" | Analytic sets, Suslin | — | Measurable (universally) but need not be Borel | measure |
| Inequality with a sharp constant or equality case | Young (Beckner), Hardy, Sobolev (Aubin–Talenti), Brascamp–Lieb, interpolation | Evaluate on the extremiser exactly | Constant and extremisers; whether they are attained | inequalities |
| Prove a polynomial/analytic inequality by computer | SOS/SDP with exact rounding; interval bisection with Arb | CVXPY SDP, then exact rational Gram check; `flint.arb` | Proof only after the exact or interval certificate is checked | inequalities |
| Does the proof need this hypothesis | Counterexample catalogue | Gelbaum–Olmsted | The specific witness that kills the shortcut | counterexamples |

Siblings, optional: `math-functional-analysis` (operators, weak topologies), `math-harmonic-analysis` (Fourier series, maximal functions, Kakeya), `math-probability-theory`, `math-asymptotics-and-special-functions` (series, integrals, closed forms), `math-rigorous-numerics` (validated quadrature), `math-algebraic-geometry` and `math-optimization` (SOS, SDP), `math-lean-formalization`.

## Trust flags

- SymPy `integrate`/`limit`/`summation`: heuristic. The default `conds='piecewise'` returns a `Piecewise` whose conditions are part of the answer (`integrate(exp(-a*x),(x,0,oo))` is `1/a` only for \|arg a\| < π/2); `conds='none'` silently drops them. An unevaluated `Integral` proves nothing. Upgrade: differentiate the antiderivative on the domain, or enclose the integral with intervals.
- `scipy.integrate.quad`, `mpmath.quad`, a maximum over a grid: heuristic (the error is an estimate; a grid maximum is not a supremum). Upgrade: `flint.acb.integral(f, a, b)` returns a ball for analytic integrands (python-flint 0.9: `[1.98999249660044 +/- 8.19e-15]` for ∫_0^3 sin); `flint.arb` bisection for suprema; see `math-rigorous-numerics`.
- SDP/SOS solvers (CVXPY with SCS/Clarabel/MOSEK): floating point, so "feasible" is heuristic and "infeasible" proves nothing about non-negativity. Upgrade: round the Gram matrix to rationals, re-check Q ⪰ 0 exactly (LDLᵀ over ℚ) and p = mᵀQm by polynomial identity.
- Arb interval bisection: proved on the covered boxes if every box is evaluated as a ball and the cover is complete; it cannot close a touching zero without a local argument.
- mathlib: proved, up to the axioms `#print axioms` lists. Read the instance arguments before transferring a statement: `integral_prod` assumes `SFinite`, Vitali `IsFiniteMeasure`, Jensen `IsProbabilityMeasure`.
- A "sharp" constant is best over the stated class; check whether it is attained (Hardy: never; Sobolev: Aubin–Talenti bubbles) and the normalisation used.
- "Every set of reals is measurable" holds in Solovay's model of ZF + DC (from an inaccessible), never in ZFC; a witness built with choice does not refute a claim about Borel or analytic sets.

## Load on demand

- Load [interchange-and-convergence.md](references/interchange-and-convergence.md) when exchanging a limit, sum, integral, derivative or supremum, or comparing modes of convergence.
- Load [self-similar-measures.md](references/self-similar-measures.md) for all-depth overlap tests, entropy bounds and singular measures with Fourier decay.
- Load [measure-and-integration.md](references/measure-and-integration.md) when choosing an integral, differentiating a measure, changing variables with a Lipschitz or Sobolev map, computing a Hausdorff dimension, or handling projections and non-measurable sets.
- Load [inequalities.md](references/inequalities.md) when stating an inequality with exact hypotheses, a sharp constant or equality case, or proving a polynomial or analytic inequality by computer.
- Load [counterexamples.md](references/counterexamples.md) when testing whether a hypothesis is needed or a plausible lemma is false.
- Load [worked-checks.md](references/worked-checks.md) when a quick exact SymPy check of a failed interchange or mode-of-convergence claim is enough.
