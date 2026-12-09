# Symbolic solution: what is decidable, what systems do, how to check them

Run 2026-12-09: SymPy 1.14 (Windows), SageMath 10.10 with Maxima (lab). Maple, Mathematica and FriCAS lines are doc-verified from the pages linked; ore_algebra is not installed in the lab.

## What decides closed-form solvability

| Question | Decision procedure | Exact scope | Output |
|---|---|---|---|
| Does a y'' + b y' + c y = 0, a, b, c ∈ Q̄(x), have a Liouvillian solution | Kovacic's algorithm ([J. Symbolic Comput. 2 (1986) 3–43](https://doi.org/10.1016/S0747-7171(86)80010-4)) | Second order, rational-function coefficients over an algebraically closed constant field | Either a Liouvillian solution, or a proof that none exists. Cases are the algebraic subgroups of SL₂: reducible, imprimitive (dihedral), finite primitive (tetrahedral, octahedral, icosahedral), or SL₂ itself (no Liouvillian solution) |
| Same, any order n | Singer ([Amer. J. Math. 103 (1981) 661](https://doi.org/10.2307/2374045)) | Linear, coefficients in Q̄(x) | Decidable; the general procedure is impractical beyond small order, so expect implementations only for order 2 (and some order-3 cases) |
| Is the generic solution of a nonlinear first-order ODE classical | Differential Galois theory / Umemura classical functions | Painlevé equations: generic solutions are transcendental, special parameter values give rational, algebraic or classical (Airy, Bessel, hypergeometric) solutions ([DLMF §32.2(i)](https://dlmf.nist.gov/32.2)) | Non-classicality theorems, not an algorithm for arbitrary equations |

- "Liouvillian" includes nested exponentials of integrals and algebraic functions; it excludes Airy, Bessel of non-half-integer order, ₂F₁ in general. A solution in special functions can exist where Kovacic proves none is Liouvillian: y'' = xy (Airy) has projective Galois group SL₂.
- Kovacic needs the equation irreducible for its explicit branch in FriCAS: the package `Kovacic(F, UP)` by Bronstein, `kovacic(a0, a1, a2)` returns `"failed"` or a polynomial P with solutions e^{∫(−a1/2a2)}e^{∫u} for P(u) = 0, and states "The equation must be already irreducible over the rational functions" ([kovacic.spad](https://github.com/fricas/fricas/blob/master/src/algebra/kovacic.spad)). Factor the operator first (Maple `DEtools[DFactor](L, [Dx, x])` returns irreducible right factors for rational-function coefficients).
- Maple `DEtools[kovacicsols](ode, y(x))` "returns a list of Liouvillian solutions of a second order linear differential equation with rational coefficients"; when the projective group is A4, S4 or A5 it presents them as ₂F₁ pullbacks unless `_Env_kovacicsols_pullback := false` ([help page](https://www.maplesoft.com/support/help/maple/view.aspx?path=DEtools/kovacicsols)). SymPy and Sage/Maxima have no Kovacic implementation (no "kovacic" string in the SymPy 1.14 source tree).

## What the solvers actually do

| System | Call | Default behaviour that changes conclusions |
|---|---|---|
| SymPy | `dsolve(eq, f(x), hint=..., ics={...})`, `classify_ode(eq)` lists 45 hints, `hint='all'` returns every applicable one | Pattern-matched heuristics. No singular-solution search. `'Liouville'` is the Liouville *ODE form* y'' + g(y)y'² + f(x)y' = 0, not Liouvillian solutions. When only `2nd_power_series_ordinary` matches, the answer is a truncated series with `O(x**6)` |
| Sage | `desolve(de, y, ics=..., contrib_ode=True)` (Maxima `ode2`, then `contrib_ode`) | Without `contrib_ode` raises `NotImplementedError` on y'' = xy; `contrib_ode=True` returned the Clairaut singular solution (below). Implicit answers like `2*sqrt(y(x)) == _C + x` are relations, not explicit functions |
| Mathematica | `DSolve[eqn, y[x], x]`, `DSolveValue` | Option `IncludeSingularSolutions` defaults to `False` ([DSolve options](https://reference.wolfram.com/language/ref/DSolve.html)); returns unevaluated when it cannot interpret or solve. `DifferentialRoot` represents a D-finite solution without a closed form |
| Maple | `dsolve`, `DEtools[odeadvisor]` (classifies by Kamke/Murphy type), `DEtools[symgen]`, `kovacicsols` | Abel equations: solved by equivalence to integrable classes ([Cheb-Terrab–Roche, arXiv:math-ph/0001037](https://arxiv.org/abs/math-ph/0001037)); a classification hit is a solution, a miss is not a proof |
| FriCAS | `solve(eq, y, x)`; `Kovacic` package; `guessADE` for guessing | Free system with a Kovacic implementation (above); quadratures go to its Risch integrator |

Real outputs (2026-12-09):

```text
SymPy  dsolve(y'' - (x^2+1) y)  ->  Eq(y(x), x**5*r(3)/20 + C2*(x**4/8 + x**2/2 + 1) + C1*x*(x**4/20 + 1) + O(x**6))
        (true solution e^{x^2/2} is Liouvillian; the stray r(3) is an artifact of the series hint)
SymPy  dsolve(y = x y' + y'^2)   ->  Eq(y(x), C1*(C1 + 2*x)/4)            (misses y = -x^2/4)
Sage   desolve(y == x*y' + y'^2, y, contrib_ode=True) -> [y(x) == _C^2 + _C*x, y(x) == -1/4*x^2]
Sage   desolve(y'' - x*y == 0, y) -> NotImplementedError: Maxima was unable to solve this ODE.
```

## Check every returned solution

1. Residual: substitute and reduce to exactly zero (`checkodesol`, or `simplify` of the residual). `(True, 0)` proves the identity of expressions; with `sqrt`, `log` or `RootOf` declare symbol assumptions, because the identity can hold on one branch only.
2. Domain: find where the formula and every branch choice are valid; a formula can solve the ODE on a half-line only.
3. Initial or boundary data: substitute them; constants solved from data can be non-unique or absent.
4. Completeness: look for equilibria (f(x, y0) ≡ 0), envelopes (eliminate p from F(x,y,p) = 0 and ∂F/∂p = 0 for implicit F(x,y,y') = 0) and solutions lost by dividing. Every point where uniqueness fails is a candidate junction of solutions.

```python
import sympy as sp
x = sp.symbols('x', real=True); C1 = sp.Symbol('C1'); y = sp.Function('y')
p = y(x).diff(x)
eq = sp.Eq(y(x), x*p + p**2)                       # Clairaut
sol = sp.dsolve(eq)                                # Eq(y(x), C1*(C1 + 2*x)/4)
assert sp.checkodesol(eq, sol) == (True, 0)
sing = sp.Eq(y(x), -x**2/4)                        # envelope: x + 2p = 0
assert sp.checkodesol(eq, sing) == (True, 0)
assert sp.Poly(sol.rhs - sing.rhs, x).coeff_monomial(x**2) == sp.Rational(1, 4)  # no C1 gives it
eq2 = sp.Eq(p, sp.sqrt(y(x)))
s2 = sp.dsolve(eq2)                                # (x + C1)^2/4
r = (s2.rhs.diff(x) - sp.sqrt(s2.rhs)).subs(C1, 0)
assert r.subs(x, 1) == 0 and r.subs(x, -1) == -1   # valid only for x >= -C1
assert sp.checkodesol(eq2, sp.Eq(y(x), 0)) == (True, 0)   # equilibrium not in the family
s3 = sp.dsolve(y(x).diff(x, 2) + y(x), ics={y(0): 1, p.subs(x, 0): 0})
assert s3.rhs == sp.cos(x)                         # initial data imposed and checked
```

At (0,0) both y ≡ 0 (C1 = 0) and y = −x²/4 pass: Clairaut equations lose uniqueness on the envelope, so an IVP there has several solutions.

## Nonlinear equations: symmetries, integrals, Painlevé

- Lie point symmetries: a symmetry with infinitesimals (ξ, η) gives an integrating factor 1/(η − ξf) for y' = f(x,y), and reduces order by one in general. SymPy: `from sympy.solvers.ode.lie_group import infinitesimals`; `infinitesimals(Eq(y(x).diff(x), y(x)/x + x), hint='abaco1_simple')` returned `[{xi(x, y(x)): 0, eta(x, y(x)): x}]`. The determining PDEs are solved by ansatz, so "no symmetry found" is not "no symmetry exists". Maple `DEtools[symgen](ODE, y(x), way=...)` runs nine internal algorithms (`abaco1`, `abaco2`, `pdsolve`, ...) selectable by `way`.
- Painlevé property: no movable branch points; poles and movable essential singularities are allowed. Up to Möbius transformations there are fifty second-order equations y'' = F(y', y, z) (F rational in y', y, analytic in z) with it; all reduce to linear equations, elliptic functions or P-I to P-VI ([DLMF §32.2(i)](https://dlmf.nist.gov/32.2)). The Painlevé test (Ablowitz–Ramani–Segur, [J. Math. Phys. 21 (1980) 715](https://doi.org/10.1063/1.524491)) is a local Laurent-series check: passing is necessary evidence, not proof; failing (a non-integer resonance, an unremovable log term) proves the property fails.
- Algebraic non-integrability: Yoshida's criterion for quasi-homogeneous systems ([Celest. Mech. 31 (1983) 363](https://doi.org/10.1007/BF01230292)) uses Kovalevskaya exponents (see `special-classes.md`); Morales–Ruiz–Ramis theory ([book, 1999](https://doi.org/10.1007/978-3-0348-0723-4_4)) proves meromorphic non-integrability of a Hamiltonian system when the identity component of the Galois group of the variational equation along a particular solution is non-abelian. That Galois group is computed with Kovacic after reducing the normal variational equation to second order.

## D-finite (holonomic) solutions

- If the coefficients are polynomials, the solution space is D-finite: represent it by the operator plus initial values and stop looking for a closed form. Closure under +, ×, algebraic substitution, and power series / recurrence conversion are exact algorithms. Sage `ore_algebra` (Kauers et al., [GitHub](https://github.com/mkauers/ore_algebra), needs `sage -pip install`) provides closure, `guess`, desingularization, local solutions at regular singular points and rigorous ball enclosures of solutions along a path (`numerical_solution`, `numerical_transition_matrix`; route to `rigorous-numerics`). Guessing an ODE from series coefficients is `experimental-mathematics`.
- Equality of two D-finite functions is decided by one annihilating operator (LCLM) plus agreement of enough initial terms: past the largest integer root of the indicial/leading data. Two numerically equal series without that count prove nothing.
