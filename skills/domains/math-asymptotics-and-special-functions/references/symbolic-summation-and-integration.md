# Symbolic summation and integration: deciding identities

Runs on 2026-12-09: SymPy 1.14.0 and mpmath 1.3.0 (Windows); Maxima's `zeilberger` package inside the lab's SageMath 10.10. Not installed anywhere reachable, so doc-verified only: Sigma, HolonomicFunctions, fastZeil, Mathematica, Maple, FriCAS, ore_algebra (absent from the lab's Sage).

## Which algorithm decides which question

| Question | Algorithm | Implementations | Output and what it proves |
|---|---|---|---|
| Σ_{k=0}^{m-1} t(k) for hypergeometric t, closed form in m | Gosper | SymPy `gosper_sum(t, (k, 0, m-1))`; Maxima `Gosper(t,k)`, `AntiDifference(t,k)`; fastZeil `Gosper` | Check whether the solver recognized a rational shift ratio before drawing a negative conclusion |
| Σ_k F(n,k) with F hypergeometric in both | Zeilberger (creative telescoping) | Maxima `Zeilberger(F,k,n)`; Maple `SumTools[Hypergeometric][Zeilberger](T,n,k,En)` (searches orders up to `_MAXORDER`, default 6); Mathematica fastZeil `Zb` ([RISC page](https://risc.jku.at/sw/fastzeil/)) | Operator L in n and certificate R(n,k) with L·F = G(n,k+1) − G(n,k), G = R·F |
| Does a recurrence have a closed-form solution | Petkovšek's Hyper | SymPy `rsolve_hyper(coeffs, 0, n)` (Abramov + Petkovšek, per its docstring) | The complete Hyper algorithm decides this over its coefficient field. Audit root enumeration in the implementation |
| Identity Σ_k F(n,k) = const | WZ pair | Any Zeilberger implementation with the summand normalized by the right side | Certificate R; check below |
| Nested sums, harmonic numbers, products in the summand | Karr's ΠΣ difference fields, Schneider's refinements | Sigma (Mathematica, free for researchers by e-mail from RISC; [Sigma page](https://risc.jku.at/sw/sigma/)) | Telescoping, creative telescoping and recurrence solving in a ΠΣ-field; "no solution" is relative to the constructed field |
| Multivariate D-finite sums and integrals, mixed difference-differential | Holonomic systems, Chyzak / Koutschan creative telescoping | HolonomicFunctions 1.7.3 (Mathematica 5.2–11; [RISC page](https://risc.jku.at/sw/holonomicfunctions/)): `Annihilator`, `CreativeTelescoping`; Sage `ore_algebra` ([README](https://github.com/mkauers/ore_algebra): closure properties, creative telescoping, guessing, rigorous numerical analytic continuation); SymPy `sympy.holonomic` (univariate) | An annihilating ideal; equality needs one operator annihilating both sides plus enough initial values |
| Elementary antiderivative or proof none exists | Risch | FriCAS `integrate` (its [feature list](https://fricas.github.io/features.html) cites the Risch algorithm); SymPy `risch_integrate` | Antiderivative or `NonElementaryIntegral` = proof of non-elementarity |
| Definite integral depending on parameters | Almkvist–Zeilberger (hyperexponential), holonomic creative telescoping | HolonomicFunctions, ore_algebra, Maple `DEtools` | Differential/recurrence equation in the parameter; boundary terms owed |

Zeilberger's algorithm always succeeds on proper hypergeometric summands ([A=B](https://sites.math.rutgers.edu/~zeilberg/AeqB.pdf), ch. 6), but the telescoper need not be the minimal recurrence of the sum: in A=B §8.10 it has order 3, Hyper finds a hypergeometric solution (4n+7)(2n)!/((n+1)!(n+2)!) that does not match the sum's initial values, and factoring L = L₁L₂ settles the case. A hypergeometric solution counts only after matching initial values. Use Sigma or holonomic methods as soon as the summand contains H_n, a nested sum, or a non-hypergeometric factor: Gosper/Zeilberger do not apply there.

## Two false negatives in SymPy 1.14

[Gosper's implementation](https://github.com/sympy/sympy/blob/sympy-1.14.0/sympy/concrete/gosper.py#L96-L146) uses the same sentinel for failed recognition and failed summation. On integer n, n² and n have the same parity. Rewrite before asking for the ratio. [`rsolve_hyper`](https://github.com/sympy/sympy/blob/sympy-1.14.0/sympy/solvers/recurr.py#L548-L591) loops over roots returned by `roots`, which can omit algebraic roots. Compare multiplicities against degree. For constant coefficients use `all_roots` over ℚ and test each characteristic root directly.

```python
from sympy import symbols, hypersimp, roots, Poly, rsolve_hyper
from sympy.concrete.gosper import gosper_sum
n, z = symbols("n z", integer=True)
t = (-1)**(n**2)
assert hypersimp(t, n) is None and gosper_sum(t, n) is None
F = -(-1)**n / 2
assert (F.subs(n,n+1) - F - (-1)**n).simplify() == 0

p = Poly(z**5 - z - 1, z)
assert roots(p) == {} and rsolve_hyper([-1,-1,0,0,0,1], 0, n) == 0
assert len(set(p.all_roots())) == 5 and p.eval(0) != 0
# Each root r gives u(n) = r**n since u(n+5)-u(n+1)-u(n) = r**n*p(r).
```

## Checking a WZ or Zeilberger certificate

Check the rational identity on the common support. Then restore the **undivided** terms at every zero of a cancelled factor, including k where a shift enters the support. Sum over the actual range, with endpoint contributions for moving limits. To propagate an order-d recurrence from n₀, supply d initial terms and the value at m+d for every integer m ≥ n₀ where the leading coefficient vanishes.

```python
from sympy import symbols, binomial, combsimp, cancel
n, k = symbols('n k', integer=True)
F = binomial(n, k)**2 / binomial(2*n, n)                    # claim: sum_k F(n,k) = 1
R = -k**2*(3*n + 3 - 2*k) / (2*(2*n + 1)*(n + 1 - k)**2)    # WZ certificate, G = R*F
a = combsimp(F.subs(n, n + 1) / F)                          # F(n+1,k)/F(n,k), rational
b = combsimp(F.subs(k, k + 1) / F)                          # F(n,k+1)/F(n,k)
assert cancel((a - 1) - (R.subs(k, k + 1)*b - R)) == 0      # F(n+1,k)-F(n,k) = G(n,k+1)-G(n,k)
# Maxima: Zeilberger(binomial(n,k)^2, k, n) printed
#   [[-((k^2*(3*n-2*k+3))/(n-k+1)^2),[-(2*(2*n+1)),n+1]]]  i.e. operator (n+1)S_n - 2(2n+1)
f = binomial(n, k)**2
c = -k**2*(3*n - 2*k + 3) / (n - k + 1)**2
lhs = (n + 1)*combsimp(f.subs(n, n + 1)/f) - 2*(2*n + 1)
rhs = c.subs(k, k + 1)*combsimp(f.subs(k, k + 1)/f) - c
assert cancel(lhs - rhs) == 0
# At k=n+1 the quotient has a pole. G there is NONZERO.
# Rewrite k*binomial(n,k)/(n+1-k) as binomial(n,k-1).
# For 0 <= k <= n+1, strip the common factor binomial(n+1,k)^2 / binomial(2*n,n).
w = ((n+1-k)/(n+1))**2
g = -(3*n+3-2*k)*(k/(n+1))**2 / (2*(2*n+1))
g_next = -(3*n+1-2*k)*w / (2*(2*n+1))
ratio = (n+1)/(2*(2*n+1))  # binomial(2*n,n)/binomial(2*n+2,n+1)
assert cancel(ratio - w - (g_next - g)) == 0
assert g.subs(k,0) == g_next.subs(k,n+1) == 0
assert cancel(g.subs(k,n+1) + ratio) == 0
assert F.subs({n:0,k:0}) == 1
```

The normalized sum is constant because the end terms G(n,0) and G(n,n+2) vanish. Setting G(n,n+1) to zero by support would lose the very term added by the shift.

For a genuine negative result, the Franel sum Σₖ binom(n,k)³ admits no fixed finite linear combination of hypergeometric terms ([A=B, Thm. 8.8.1, p. 160](https://sites.math.rutgers.edu/~zeilberg/AeqB.pdf#page=170)). Cite the complete argument. The `0` returned by SymPy for its order-two recurrence would be insufficient on its own.

## Karr–Schneider and holonomic: what "no closed form" means

- Sigma decides telescoping in the ΠΣ-field that it builds for the summand. A negative answer means "not expressible in this field"; adjoining a new sum (e.g. a cyclotomic harmonic sum) can change it. Report the field.
- **Holonomic equality**. With fixed endpoints and justified interchange, Lₓ f = ∂ₜG gives Lₓ ∫ f dt = G(b)−G(a). Matching nonzero forcing terms cancel in the difference of two sides. With moving endpoints add the Leibniz terms. Check enough initial data for uniqueness of the homogeneous difference, treating singular points separately.
- Guessed operators (`ore_algebra` `guess`, gfun) are heuristic: `math-experimental` owns guessing; return here to prove the guess.

## Risch: what implementations decide

- SymPy `risch_integrate` implements transcendental exponential/logarithmic towers only (docstring: "Only transcendental functions are supported"). A returned `NonElementaryIntegral` is a proof of non-elementarity; `NotImplementedError` means no decision. Run on 2026-12-09:

```python
from sympy import exp, log, symbols
from sympy.integrals.risch import risch_integrate, NonElementaryIntegral
x = symbols('x')
assert isinstance(risch_integrate(exp(-x**2), x), NonElementaryIntegral)   # proof: no elementary antiderivative
assert risch_integrate(exp(x)*log(x) + exp(x)/x, x) == exp(x)*log(x)
```

- SymPy `integrate` also runs the heuristic Risch algorithm, Meijer G and manual rules; an unevaluated `Integral` from it proves nothing. `integrate(f, x, risch=True)` restricts to the full Risch path, where `NonElementaryIntegral` again means proved.
- FriCAS covers algebraic and mixed cases best among free systems (doc-verified; the lab has no FriCAS binary). Mathematica and Maple combine algorithms with heuristics and do not certify non-elementarity.
- For special-function antiderivatives (erf, Li₂, Ei) the elementary Risch answer "non-elementary" is the expected one; extend with the Liouvillian/special-function variants or check a candidate by differentiation.

## Why a CAS evaluation of an integral needs checking

| Failure | Mechanism | Check |
|---|---|---|
| Antiderivative with a jump | atan(tan(x/2)…) or log branch crosses a cut inside the interval; FTC across the jump is wrong | Locate discontinuities of the antiderivative on the interval; SymPy 1.14 adds `floor` corrections for 1/(2+cos x) but not in general |
| Simplification valid on a subset | `sqrt(z**2) -> z`, `log(a*b) -> log a + log b`, `(a*b)**c -> a**c*b**c` under `force=True` or missing assumptions | Declare `real`/`positive` symbols; never use `force=True` in a proof |
| Generic-parameter answers | Result assumes Re(s) > 0, a ≠ 0, n ≠ −1; SymPy returns `Piecewise`/`conds`, Mathematica `ConditionalExpression` | Read every condition; taking `.args[0]` drops them |
| Definite vs indefinite | A definite integral obtained by limits of a valid antiderivative is correct only if it is continuous on the closed interval | Differentiate, then check continuity |
| Interchange of sum/limit/integral | CAS integrates term by term | `math-real-analysis` owns the justification |

```python
from sympy import symbols, sqrt, cos, pi, powdenest, integrate, Abs
import mpmath
x = symbols('x')                                    # no assumptions, as in most sessions
g = sqrt(2*cos(x/2)**2)                             # equals sqrt(1 + cos x) for every real x
naive = powdenest(g, force=True)                    # sqrt(2)*cos(x/2): false where cos(x/2) < 0
wrong = integrate(naive, (x, 0, 2*pi))
true = mpmath.quad(lambda t: mpmath.sqrt(1 + mpmath.cos(t)), [0, mpmath.pi, 2*mpmath.pi])
assert wrong == 0 and abs(true - 4*mpmath.sqrt(2)) < 1e-12
xr = symbols('x', real=True)                        # declaring the domain keeps the absolute value
assert powdenest(sqrt(2*cos(xr/2)**2), force=True).has(Abs)
```

SymPy's own `integrate(sqrt(1+cos(x)), (x, 0, 2*pi))` stays unevaluated here; Maxima (lab) returns `2^(5/2)`, which is correct. Agreement between two systems is not a proof (they share algorithms); the numeric comparison in each sign region of the integrand is the cheap check, and a validated quadrature (`math-rigorous-numerics`) is the certificate.
