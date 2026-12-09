# Transcendence, irrationality and differential algebra

## Citable theorems and their exact hypotheses

| Theorem | Hypotheses | Conclusion | Typical misuse |
|---|---|---|---|
| Lindemann–Weierstrass | α_1, …, α_n distinct algebraic | e^{α_1}, …, e^{α_n} linearly independent over Q̄; equivalently, Q-linearly independent algebraic α_i give algebraically independent e^{α_i} | applying it to non-algebraic exponents such as e^{π} |
| Gelfond–Schneider | α, β algebraic, α ∉ {0, 1}, β ∉ Q | every value of α^β is transcendental; equivalently log β / log α is rational or transcendental | treating it as covering α^β with β transcendental (2^e, π^e are open) |
| Baker | α_i nonzero algebraic, log α_1, …, log α_n linearly independent over Q | 1, log α_1, …, log α_n linearly independent over Q̄ ([statement](https://en.wikipedia.org/wiki/Baker%27s_theorem)) | quoting it as algebraic independence of logarithms (that is conjectural); the effective lower bounds (Matveev, Laurent) are in `math-number-theory` |
| Nesterenko (1996) | 0 < \|q\| < 1 | at least three of q, P(q), Q(q), R(q) (Ramanujan's Eisenstein series) are algebraically independent; hence π, e^{π}, Γ(1/4) are algebraically independent | inferring anything about e and π together, which is open |

Consequences worth quoting: e^{α}, log α, sin α, cos α are transcendental for nonzero algebraic α (α ≠ 1 for log); e^{π} = (−1)^{−i} is transcendental (Gelfond–Schneider). Open, as of 2026-12-09: irrationality of e + π, eπ, π^e, Euler's γ; at least one of e + π, eπ is transcendental.

**Schanuel's conjecture** (z_1, …, z_n Q-linearly independent ⇒ trdeg Q(z, e^z) ≥ n) implies the algebraic independence of e and π and contains the theorems above. It is a conjecture: label every consequence conditional. Macintyre–Wilkie proved the decidability of the real exponential field assuming it ([summary](https://en.wikipedia.org/wiki/Schanuel%27s_conjecture)).

## Zeta values and L-values (moving frontier; recheck arXiv before quoting)

- ζ(3) irrational (Apéry 1979). Infinitely many ζ(2k+1) irrational (Rivoal 2000); at least one of ζ(5), ζ(7), ζ(9), ζ(11) irrational (Zudilin 2001; see [Lai–Lupu–Sprang 2025](https://arxiv.org/abs/2505.23088) for the statement and its p-adic analogue).
- **ζ(5) irrational**: proof posted by Fauzan on 2026-09-17, used as a known result in [Lai, arXiv 2610.06838](https://arxiv.org/abs/2610.06838) and [Fischler–Lai–Sprang–Zudilin, arXiv 2611.16156](https://arxiv.org/abs/2611.16156); an independent proof with Lean-verified inequalities is claimed in [Davidson, arXiv 2612.06858](https://arxiv.org/abs/2612.06858). As of 2026-12-09 these are recent preprints; check refereeing before citing as settled.
- 1, ζ(3), ζ(4) are Q-linearly independent, so ζ(3)/π^4 is irrational (Lai 2026, preprint above). For s large and odd, at least 2.78·√(s log log s / log s) of ζ(3), ζ(5), …, ζ(s) are irrational (Fischler–Lai–Sprang–Zudilin 2026).
- L(2, χ_{−3}) is irrational and 1, ζ(2), L(2, χ_{−3}) are Q-linearly independent ([Calegari–Dimitrov–Tang 2024](https://arxiv.org/abs/2408.15403)); their arithmetic holonomy bounds also give effective irrationality measures ([2025](https://arxiv.org/abs/2510.04156)).
- Catalan's constant, ζ(2k+1) for any single k ≥ 3, and γ are not known to be irrational as of this date.

## Irrationality measures (records, dated)

| Number | Published bound | Newer claim | Status to recheck |
|---|---|---|---|
| π | μ(π) ≤ 7.103205334137… ([Zeilberger–Zudilin 2020](https://sites.math.rutgers.edu/~zeilberg/mamarim/mamarimhtml/pimeas.html), Moscow J. Comb. Number Theory 9) | μ(π) < 7.101862832357 ([Bai, arXiv 2609.11276](https://arxiv.org/abs/2609.11276), Sep 2026) | preprint |
| ζ(3) | μ(ζ(3)) < 5.513891 (Rhin–Viola 2001) | μ(ζ(3)) < 5.5138800 ([Niedbala Giraudin, arXiv 2609.26980](https://arxiv.org/abs/2609.26980), Sep 2026) | preprint |
| arctan(1/2) | — | ≤ 8.585166 ([Bai, arXiv 2608.19782](https://arxiv.org/abs/2608.19782)) | preprint |
| e, algebraic irrationals | μ = 2 (continued fraction of e; Roth) | — | settled |

A 2026 web report that μ(π) = 2 had no arXiv-listed proof when checked on 2026-12-09: treat such claims as unverified. Almost every real has μ = 2, so "μ = 2" is the expected truth, not a record. Denominator growth and the Hankel/Gram determinant methods of 2026 move these numbers quickly: search arXiv (`ti:irrationality`, sorted by date) before claiming a bound as best known.

## Periods as a heuristic for deciding equalities

- A period (Kontsevich–Zagier, ["Periods", 2001](https://www.ihes.fr/~maxim/TEXTS/Periods.pdf)) is an absolutely convergent integral of a rational function with rational coefficients over a domain in R^n cut out by polynomial inequalities with rational coefficients. Their conjecture: two integral representations of the same period are related by additivity, algebraic change of variables and Stokes' formula alone. e, 1/π and γ are conjectured not to be periods.
- Practical use: when PSLQ (`math-experimental`) finds a relation among periods of matching weight to hundreds of digits, the relation is very probably true and a proof should exist by those three operations; a relation that mixes e or γ with periods is suspicious. Numerical agreement is never the proof.

## Elementary integrals: Liouville, Risch, differential Galois theory

- **Liouville**: if f in a differential field K of characteristic 0 has an elementary antiderivative with no new constants, then ∫f = v_0 + Σ c_i log v_i with v_i ∈ K and constants c_i. This is why ∫e^{−x²}, ∫e^x/x, ∫1/log x are not elementary.
- **Risch** decides elementarity for elementary integrands when zero-testing in the constant field is decidable (e.g. Q, Q(y)); in general it is a semi-algorithm because of the constant problem ([summary](https://en.wikipedia.org/wiki/Risch_algorithm), section "Decidability").
- **Implementations differ.** SymPy `risch_integrate` handles only the transcendental exponential/logarithmic case; a returned `NonElementaryIntegral` is a proof of non-elementarity, a `NotImplementedError` is nothing. FriCAS (Bronstein's algebraic case) is the most complete. Discriminating example: x/√(x⁴+10x²−96x−71) has an elementary antiderivative (Mathematica ≥ 13, FriCAS); with −72 instead of −71 it does not. A CAS answer in elliptic functions does not mean the integral is non-elementary.
- **Beyond elementary**: whether a primitive is expressible through other given primitives or elliptic integrals is decidable by Ax–Schanuel methods ([Pila–Tsimerman 2022](https://arxiv.org/abs/2202.04023)). For linear ODEs, Liouvillian solvability is a property of the differential Galois group (identity component solvable); Kovacic's algorithm decides it in order 2 (Maple `DEtools`; SymPy 1.14 has no Kovacic hint in `dsolve`). ODE workflows: `math-differential-equations`.

```python
from sympy import exp, log, symbols
from sympy.integrals.risch import risch_integrate, NonElementaryIntegral
x = symbols('x')
assert isinstance(risch_integrate(exp(-x**2), x), NonElementaryIntegral)   # proof of non-elementarity
assert isinstance(risch_integrate(1/log(x), x), NonElementaryIntegral)     # li(x)
assert not risch_integrate(x*exp(x**2), x).has(NonElementaryIntegral)      # elementary: exp(x^2)/2
```

## Ax–Schanuel as a tool

- **Ax (1971)** proved the functional analogue of Schanuel: for power series y_1, …, y_n without constant term that are Q-linearly independent, trdeg_C C(y, e^y) ≥ n + 1 (Ax's theorem; [summary](https://en.wikipedia.org/wiki/Schanuel%27s_conjecture)). Versions for the j-function and for every Shimura variety ([Mok–Pila–Tsimerman 2017](https://arxiv.org/abs/1711.02189)) drive unlikely-intersection proofs (André–Oort, Zilber–Pink cases) through o-minimal point counting.
- Use it when a problem asks for the algebraic relations among exponentials, periods or modular functions of variable arguments: the functional statement is a theorem and often suffices, where the number-theoretic statement would need Schanuel.
