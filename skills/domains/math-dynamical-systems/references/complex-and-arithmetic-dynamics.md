# Complex and arithmetic dynamics, Collatz-type maps

## Complex dynamics: status and machinery

| Question | Machinery | Status (re-check) |
|---|---|---|
| Is the Mandelbrot set locally connected (MLC)? | Renormalization, a priori bounds, Yoccoz puzzles | Open. MLC implies density of hyperbolicity in the quadratic family ([survey, arXiv:1709.09869](https://arxiv.org/abs/1709.09869)). Proved at classes of parameters: some bounded-type satellite parameters ([Dudko–Lyubich 2018, arXiv:1808.10425](https://arxiv.org/abs/1808.10425)), Feigenbaum (bounded-type infinitely renormalizable) parameters ([Dudko–Lyubich 2023, arXiv:2309.02107](https://arxiv.org/abs/2309.02107)); overview [Dudko, arXiv:2512.24171](https://arxiv.org/abs/2512.24171) (Dec 2025) |
| Are hyperbolic parameters dense? | Quasiconformal rigidity | Real one-dimensional case proved: hyperbolic maps are dense among real polynomials and in Cᵏ interval maps ([Kozlovski–Shen–van Strien, Ann. of Math. 166 (2007) 145–182](https://doi.org/10.4007/annals.2007.166.145)). Complex quadratic family: open (follows from MLC) |
| Is a postcritically finite branched cover a rational map? | Thurston's characterization ([Douady–Hubbard, Acta Math. 171 (1993) 263–297](https://doi.org/10.1007/BF02392534)) | Yes iff there is no Thurston obstruction (an invariant multicurve with leading eigenvalue ≥ 1), for hyperbolic orbifold; then unique up to Möbius conjugacy. Algorithmic: test candidate multicurves; the Thurston pullback iteration converges when unobstructed |
| Can a Julia set be drawn to precision 2⁻ⁿ by a program? | Computability theory | Not always: there are quadratic polynomials with computable c whose Julia set is not computable ([Braverman–Yampolsky, STOC 2007](https://doi.org/10.1145/1250790.1250893)); hyperbolic Julia sets are computable, in polynomial time ([Braverman, ENTCS 120 (2005) 17–30](https://doi.org/10.1016/j.entcs.2004.06.031)) |

What a picture shows. Escape-time and inverse-iteration images are heuristic. A pixel coloured "inside" after N iterations is not proved inside; thin hairs and Siegel or Cremer behaviour are invisible; inverse iteration undersamples parts of the Julia set. Upgrades:
- Membership of c in the main cardioid or a hyperbolic component: exhibit an attracting cycle with a certified multiplier (interval Newton on fᵖ(z) = z, then \|(fᵖ)'(z)\| < 1 enclosed); see the Krawczyk recipe in [hamiltonian-and-celestial.md](hamiltonian-and-celestial.md).
- c outside M: a point of the critical orbit with \|z\| > max(2, \|c\|) is a proof of escape, computable in exact or interval arithmetic.
- Rigorous image of a hyperbolic Julia set: cell-mapping with interval arithmetic plus an expansion certificate (hyperbolic metric); a certified Hausdorff dimension needs transfer-operator bounds, not box-counting.

## Arithmetic dynamics

Sage 10.10 (lab, 2026-12-09) has `DynamicalSystem_projective`:

```sage
P = ProjectiveSpace(QQ, 1); x, y = P.gens()
f = DynamicalSystem_projective([x**2 - QQ(29)/16*y**2, y**2])
f.all_preperiodic_points()          # 9 points: ±1/4, ±3/4, ±5/4, ±7/4 and (1 : 0)
f.periodic_points(3, minimal=True)  # [(-7/4 : 1), (-1/4 : 1), (5/4 : 1)]
f.all_periodic_points()             # [(1 : 0), (-1/4 : 1), (-7/4 : 1), (5/4 : 1)]
g = DynamicalSystem_projective([x**2 + 2*y**2, y**2])
g.canonical_height(P(0, 1))         # 0.45478480506111780377542564344 (RealField(100))
```

- `all_preperiodic_points` (there is no `all_rational_preperiodic_points` in 10.10) works over ℚ, or over a number field for polynomial maps via Weil restriction. Its docstring algorithm: bound the possible periods by reduction modulo good primes (`prime_bound`, default [1, 20]), find periodic points of those periods (lifting modulo `lifting_prime`, default 23), then take rational preimages. The output is a complete list by construction; treat it as proved modulo the implementation, and cross-check by reduction modulo a few primes.
- `canonical_height` is a numerical value (`N` iterations, error bound depending on the map): it is not an exact real. Ĥ(P) = 0 iff P is preperiodic (Northcott plus the functional equation ĥ(f(P)) = d·ĥ(P)); proving preperiodicity needs an exact orbit, not a small floating height.

| Conjecture or theorem | Statement | Status (re-check) |
|---|---|---|
| Uniform boundedness (Morton–Silverman, 1994) | Number of K-rational preperiodic points of a degree-d morphism of Pᴺ bounded in terms of N, d, [K:ℚ] only | Open even for z² + c over ℚ; related uniformity results in [arXiv:1206.7104](https://arxiv.org/abs/1206.7104) |
| Periods of rational cycles of z² + c over ℚ | Periods 1, 2, 3 occur (e.g. c = −29/16, cycle −1/4 → −7/4 → 5/4); period 4 impossible (Morton), 5 impossible ([Flynn–Poonen–Schaefer, arXiv:math/9508211](https://arxiv.org/abs/math/9508211)), 6 impossible conditional on BSD for one explicit abelian variety ([Stoll, arXiv:0803.2836](https://arxiv.org/abs/0803.2836)); period ≥ 7 open | |
| Poonen's refined conjecture | If no rational cycles of period ≥ 4 exist, z² + c over ℚ has at most 9 rational preperiodic points, with the possible graphs listed ([arXiv:math/9512217](https://arxiv.org/abs/math/9512217)) | Conditional classification; c = −29/16 attains 9 (run above) |
| Dynamical Mordell–Lang | For an endomorphism φ of a variety X and a subvariety V, {n : φⁿ(x) ∈ V} is a finite union of arithmetic progressions | Proved in special cases (curves in (P¹)ᵍ under split rational maps, [Ghioca–Tucker–Zieve, arXiv:0705.1954](https://arxiv.org/abs/0705.1954); [Benedetto–Ghioca–Kurlberg–Tucker, arXiv:0712.2344](https://arxiv.org/abs/0712.2344); étale maps; further 2026 preprints such as [arXiv:2609.15121](https://arxiv.org/abs/2609.15121)). General case open |

Route heights on abelian varieties and modular-curve methods (the period-4/5/6 proofs reduce to rational points on curves) to `math-arithmetic-geometry`.

## Collatz and 3x+1-type maps

- Best density result: for any f(N) → ∞, Col_min(N) ≤ f(N) for almost all N in logarithmic density ([Tao 2019, arXiv:1909.03562](https://arxiv.org/abs/1909.03562)). Earlier: Col_min(N) ≤ N^θ for θ > log 3/log 4 ≈ 0.7924, almost all in natural density (Korec, as stated in Tao's abstract). Do not upgrade "logarithmic density" to "natural density" or "almost all" to "all". Tao's result is extended to p-Hydra maps on the ring of integers of a number field under a dimension constraint ([Siegel–O'Dwyer, arXiv:2609.33018], 2026 preprint; an archimedean argument, not Tao's 3-adic one).
- Verification: every N < 2⁷¹ reaches 1 ([Barina, J. Supercomputing 81 (2025)](https://doi.org/10.1007/s11227-025-07337-0)); earlier 2⁶⁸ ([Barina 2020](https://doi.org/10.1007/s11227-020-03368-x)). Re-check for a newer bound before quoting; a claimed counterexample below the verified bound is an error.
- Generalized Collatz maps (piecewise affine on residue classes) can encode arbitrary computation: Conway showed that their halting-type questions are undecidable, so a uniform method for the whole family cannot exist. The arithmetic of specific maps (cycle exclusion via continued fractions of log₂3, 2-adic conjugacy) belongs to `math-number-theory`.

```python
from fractions import Fraction as Q
c = Q(-29, 16)
f = lambda z: z*z + c
z0 = Q(-1, 4)
orb = [z0, f(z0), f(f(z0)), f(f(f(z0)))]
assert orb == [Q(-1, 4), Q(-7, 4), Q(5, 4), Q(-1, 4)]   # exact rational 3-cycle of z^2 - 29/16
# a 3-cycle (not a fixed point): z^2 + c - z has no rational root here
assert all(f(w) != w for w in orb)
```
