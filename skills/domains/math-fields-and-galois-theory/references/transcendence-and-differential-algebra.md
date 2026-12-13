# Transcendence, irrationality and differential algebra

## Citable theorems and their exact hypotheses

| Theorem | Hypotheses | Conclusion | Typical misuse |
|---|---|---|---|
| Lindemann–Weierstrass | α_1, …, α_n distinct algebraic | e^{α_1}, …, e^{α_n} linearly independent over Q̄; equivalently, Q-linearly independent algebraic α_i give algebraically independent e^{α_i} | applying it to non-algebraic exponents such as e^{π} |
| Gelfond–Schneider | α, β algebraic, α ∉ {0, 1}, β ∉ Q | every value of α^β is transcendental. Hence for nonzero algebraic γ, log γ / log α is rational or transcendental | applying it to 2^e or π^e with transcendental exponent |
| Baker | α_i nonzero algebraic, log α_1, …, log α_n linearly independent over Q | 1, log α_1, …, log α_n linearly independent over Q̄ ([statement](https://en.wikipedia.org/wiki/Baker%27s_theorem)) | quoting Baker for algebraic independence of logarithms; the effective lower bounds (Matveev, Laurent) are in `math-number-theory` |
| Nesterenko (1996) | 0 < \|q\| < 1 | at least three of q, P(q), Q(q), R(q) (Ramanujan's Eisenstein series) are algebraically independent; hence π, e^{π}, Γ(1/4) are algebraically independent | deducing independence of e and π from this input |

## Exponential tuples with a closed transcendence-degree count

When invoking the [December 2026 Schanuel declaration](https://github.com/openai/math/blob/0a7d702ba75d/lean/OAI/NumberTheory/Transcendence/Schanuel.lean#L12-L16), lower-bound trdeg by the **Q-rank of the arguments**. Independently express the arguments and their exponentials using m proposed generators over the algebraic numbers. Rank m certifies their joint algebraic independence. With a surplus generator the gap is real. For example, the single argument log π introduces both log π and π.

Turn the [five-constant proof](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Schanuels-conjecture-December-11-2026/build/main.tex#L227-L251) into a reusable rank test. Write E=e, P=π, L=log π real. The arguments 1,iP give independence of E,P since their exponentials are E,−1. This rules out rational L=a/b by `P^b=E^a`. Adding L gives rational rank 3 and no new exponential generator, so E,P,L are independent.

For extra arguments in Q(i)[E,P,L] keep the original three, expand in monomials and split real and imaginary coefficients **before** computing rational rank. Each independent new argument adds exactly one possible new generator, its exponential. Use the already proved independence at each stage. Treating the rank variables as formal before that step would be circular.

```python
from sympy import I, Matrix, Poly, symbols, sympify
E,P,L = symbols('E P L', real=True)
def rank(args):
    parts = [[Poly(v, E,P,L, domain='QQ') for v in sympify(x).as_real_imag()] for x in args]
    mons = sorted({m for row in parts for f in row for m in f.monoms()})
    return Matrix([[f.coeff_monomial(m) for f in row for m in mons] for row in parts]).rank()

args = [1, I*P, L, P, E*L, E, (E+P)*L]
assert rank(args[:3]) == 3
assert rank(args) == 7
assert rank(args+[P*L, 2*L]) == 7
```

Thus with that input, `e^π, π^e, e^e, π^(e+π)` extend the independent triple. The rejected columns recover actual relations by exponentiation, `π^π = π^(e+π)/π^e` and `exp(2L)=π²`. For e+π and eπ recover the two roots of `X²−(e+π)X+eπ`, so the pair also has transcendence degree two. For real-exponential decidability see `math-logic`.

## Zeta values and L-values

- The [December 2026 joint independence declaration](https://github.com/openai/math/blob/0a7d702ba75d/lean/OAI/NumberTheory/Transcendence/MixedTate/HoffmanBasis.lean#L13-L20) concerns π and ζ(2n+3), n≥0, over the algebraic numbers. It uses a separate input from the exponential argument. For ordered multiple sums and exact depth-two reductions see `math-experimental`.

- ζ(3) irrational (Apéry 1979). Infinitely many ζ(2k+1) irrational (Rivoal 2000); at least one of ζ(5), ζ(7), ζ(9), ζ(11) irrational (Zudilin 2001; see [Lai–Lupu–Sprang 2025](https://arxiv.org/abs/2505.23088) for the statement and its p-adic analogue).
- **ζ(5) irrational**: proof posted by Fauzan on 2026-09-17, used as a known result in [Lai, arXiv 2610.06838](https://arxiv.org/abs/2610.06838) and [Fischler–Lai–Sprang–Zudilin, arXiv 2611.16156](https://arxiv.org/abs/2611.16156); an independent proof with Lean-verified inequalities is claimed in [Davidson, arXiv 2612.06858](https://arxiv.org/abs/2612.06858). As of 2026-12-09 these are recent preprints; check refereeing before citing as settled.
- 1, ζ(3), ζ(4) are Q-linearly independent, so ζ(3)/π^4 is irrational (Lai 2026, preprint above). For s large and odd, at least 2.78·√(s log log s / log s) of ζ(3), ζ(5), …, ζ(s) are irrational (Fischler–Lai–Sprang–Zudilin 2026).
- L(2, χ_{−3}) is irrational and 1, ζ(2), L(2, χ_{−3}) are Q-linearly independent ([Calegari–Dimitrov–Tang 2024](https://arxiv.org/abs/2408.15403)); their arithmetic holonomy bounds also give effective irrationality measures ([2025](https://arxiv.org/abs/2510.04156)).
- Do not insert Catalan’s constant or Euler’s γ into the odd-zeta family. Catalan’s constant involves the character mod 4 at 2.

## Irrationality measures (records, dated)

| Number | Published bound | Newer claim | Status to recheck |
|---|---|---|---|
| π | μ(π) ≤ 7.103205334137… ([Zeilberger–Zudilin 2020](https://sites.math.rutgers.edu/~zeilberg/mamarim/mamarimhtml/pimeas.html), Moscow J. Comb. Number Theory 9) | μ(π) < 7.101862832357 ([Bai, arXiv 2609.11276](https://arxiv.org/abs/2609.11276), Sep 2026) | preprint |
| ζ(3) | μ(ζ(3)) < 5.513891 (Rhin–Viola 2001) | μ(ζ(3)) < 5.5138800 ([Niedbala Giraudin, arXiv 2609.26980](https://arxiv.org/abs/2609.26980), Sep 2026) | preprint |
| arctan(1/2) | — | ≤ 8.585166 ([Bai, arXiv 2608.19782](https://arxiv.org/abs/2608.19782)) | preprint |
| e, algebraic irrationals | μ = 2 (continued fraction of e; Roth) | — | settled |

[PiExponent.main](https://github.com/openai/math/blob/0a7d702ba75d/lean/OAI/NumberTheory/PiExponent/Main.lean#L17-L33) gives an eventual bound for every ν>2. It supplies neither a uniform constant at ν=2 nor a numerical denominator cutoff. The [series application](https://github.com/openai/math/blob/0a7d702ba75d/lean/docs/017.md#scope) is a separate deduction.

### Test a small-divisor series at the boundary

Adapt the [dyadic spacing proof](https://github.com/openai/math/blob/0a7d702ba75d/preprints/The-irrationality-exponent-of-pi-is-2-September-24-2026/build/sections/series.tex#L11-L45). For irrational α, s>0, t>1 and consecutive continued-fraction denominators q,Q, the block

`Σ_{q≤n<Q} n^(−s) ‖nα‖^(−t)`

is comparable to `Q^t/q^s`, with ‖·‖ distance to the nearest integer. Indeed δ=‖qα‖ lies between 1/(q+Q) and 1/Q for large q. The term at q gives the lower bound. All block points are δ-separated from zero and each other by best approximation for denominators <Q. On either semicircle the j-th distance is ≥ jδ, costing at most `2ζ(t)δ^(−t)/q^s`. Thus summability is **equivalent** to summability of these convergent costs. Test the latter when an exponent estimate alone is borderline.

For `sin n` take α=1/π, since `|sin n|` is comparable to `‖n/π‖`. An exponent 2 for π transfers to 1/π by inverting near approximants (comparable denominators and errors). Then `Q ≤ q^(1+ε)` eventually for each ε>0. Convergents grow at least as fast as Fibonacci, giving convergence at s=3,t=2. At s=t even individual convergent terms fail to tend to zero.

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
