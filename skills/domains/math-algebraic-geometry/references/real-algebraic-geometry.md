# Real algebraic geometry: counting, deciding, certifying

Runs: PARI/GP and Sage 10.10 in the lab, CVXPY 1.9.4 (lab), Z3 5.0 (Windows) and SymPy 1.14 (2026-12). QEPCAD B, Mathematica, Maple: documentation only.

## Decide by task

| Task | Machinery | Certifies | Stops at |
|---|---|---|---|
| Real roots of a univariate polynomial with exact coefficients | Sturm sequence, Descartes/Vincent–Uspensky bisection | Count and disjoint isolating intervals | Coefficients given as floats |
| Real solutions of a 0-dim system over Q | msolve (RUR + real isolation); Sage `variety(AA)` | Boxes, each with exactly one solution, **if** the parametrization is right | msolve over Q is probabilistic (see `groebner-and-elimination.md`) |
| Is a semialgebraic set empty; sample point per connected component | Critical-point methods (msolve-based, RAGlib); CAD for small n | Points or emptiness | Probabilistic algorithms need genericity (smooth hypersurface) |
| Quantified statement over R | CAD / QE: QEPCAD B, Mathematica `Reduce`/`Resolve`, Maple RegularChains, Redlog; Z3 `nlsat` for existential problems | Equivalent quantifier-free formula, or sat/unsat | Doubly exponential in n |
| f ≥ 0 on Rⁿ or on a semialgebraic set | SOS / Positivstellensatz via SDP, then exact rational certificate | Identity checked by expansion | Not every nonnegative f is SOS; degree of multipliers unbounded a priori |

## Univariate counting and isolation

- PARI `polsturm(T,{[a,b]})` returns the number of **distinct** real roots (`?polsturm`, GP 2.17): `polsturm((x-1)^2*(x+1))` gives 2. `polrootsreal(T)` isolates by Uspensky's method and prints the roots at the current precision. Infinite endpoints work: `polsturm(x^2-2,[-oo,0])` = 1.
- Sage `real_roots(p)` (import from `sage.rings.polynomial.real_roots`) needs exact coefficients and returns (interval, multiplicity) pairs, each interval containing exactly one root: `real_roots((x-1)^2*(x+1))` gave `[((-1143/1024, -1655/2048), 1), ((13/16, 37/32), 2)]`. With `skip_squarefree=True` and a repeated real root it loops forever (docstring). `retval='algebraic_real'` returns `AA` elements.
- Sage `I.variety(RR)` or `CC` is floating point and may miscount (docstring warns); `variety(AA)` / `QQbar` is exact. `numpy.roots` moves a triple root by about ε^{1/3} and, in this run, into one real root and a complex pair (snippet below).
- Descartes' rule gives an upper bound with the right parity; it is exact only when all roots are real (or after Vincent-type transformations that isolate).

## CAD, quantifier elimination, SMT

- Complexity: Davenport–Heintz construct formulas whose quantifier-free equivalent has length doubly exponential in the number of quantifiers, so CAD can be doubly exponential ([JSC 5 (1988) 29–35, abstract](https://doi.org/10.1016/S0747-7171(88)80004-X)). Collins' CAD costs d^{2^{O(n)}}; for degree-4 inputs it becomes prohibitive beyond about n = 4. The critical-point method decides emptiness and samples every connected component in d^{O(n)} (Basu–Pollack–Roy, *Algorithms in RAG*, Thm 13.22), but the deterministic version is impractical; implemented algorithms are probabilistic with genericity assumptions ([Berthomieu–Gillot–Safey El Din 2026, §1](https://arxiv.org/abs/2605.18110)). Pose existential problems (emptiness, sample points, optimization) to critical-point tools, and full QE with alternations to CAD.
- Mathematica's primary method for real polynomial decision problems is CAD, with faster special-case methods tried first; `CylindricalDecomposition` exposes the CAD and `FindInstance[..., Reals]` returns counterexamples ([Wolfram tutorial, Real Polynomial Systems](https://reference.wolfram.com/language/tutorial/RealPolynomialSystems.html)). QEPCAD B (Brown, SIGSAM Bull. 37(4) 2003) and Tarski expose CAD for QE and simplification; Z3 and Yices use a partial CAD inside NLSAT ([Brown, SC² school slides](https://www.sc-square.org/CSA/school/lectures/SCSC-Brown.pdf)). Maple: CAD-based QE in RegularChains ([Chen–Moreno Maza, JSC](https://www.csd.uwo.ca/~mmorenom/Publications/Quantifier_Elimination_by_Cylindrical_Algebraic_Decomposition_Based_on_Regular_Chains.JSC_version.pdf)). The projection (variable) order is an input of every CAD; try several orders before declaring a problem out of reach.
- Z3: NLSAT (Jovanović–de Moura, IJCAR 2012, LNCS 7364, 339–354) is a complete procedure for quantifier-free nonlinear **real** arithmetic. `unknown` means a resource limit, an incomplete tactic or a non-real theory, never "no counterexample": with integers, a³+b³=c³, a,b,c>0 returned `unknown` (reason `timeout`) after 5 s. `unsat` carries no independently checkable certificate by default ([Ábrahám–Davenport–England–Kremer, arXiv 2108.05320](https://arxiv.org/abs/2108.05320)): for a publishable claim convert it into an SOS/Positivstellensatz identity or a CAD you can audit. Z3 returned `unsat` for Motzkin < 0 in 0.02 s.

## Sums of squares and Positivstellensätze

Statements below are from [Laurent, *Sums of squares, moment matrices and optimization over polynomials*](https://homepages.cwi.nl/~monique/files/moment-ima-update-new.pdf), with her theorem numbers.

- **Hilbert (Thm 3.4)**: every nonnegative polynomial in n variables of degree d is SOS iff n = 1, or d = 2, or (n,d) = (2,4). In every other case an SOS search can fail on a true inequality. Motzkin M = x⁴y² + x²y⁴ − 3x²y² + 1 is the standard witness (n=2, d=6): nonnegative by AM–GM, not SOS.
- **Artin (Cor. 3.14)**: f ≥ 0 on Rⁿ iff f is a sum of squares of rational functions. Multiplier strategy: search for SOS s with (1+Σxᵢ²)^r f = s, or (Σxᵢ²)^r f = s. **Reznick (Thm 3.26)**: for a form f **positive** on Rⁿ∖{0}, (Σxᵢ²)^r f is SOS for some r; for forms with zeros (Motzkin) no uniform r is guaranteed, yet r = 1 works for M (identity below, from [Fawzi, Cambridge lecture notes, lecture 15, eq. (3)](http://www.damtp.cam.ac.uk/user/hf323/lent2017_topics_convex_optimisation/lecture15.pdf)).
- **Krivine–Stengle Positivstellensatz (Thm 3.12)**: with T the preordering of g₁..g_m and K = {g ≥ 0}: K = ∅ iff −1 ∈ T; f > 0 on K iff pf = 1 + q for some p, q ∈ T. No practical a priori degree bound for p, q: search degree by degree.
- **Schmüdgen (Thm 3.16)**: K compact ⇒ every f **strictly** positive on K lies in T. **Putinar (Thm 3.20)**: if the quadratic module M(g) is **Archimedean**, f > 0 on K ⇒ f ∈ M(g) (no cross products). Compactness of K does not make M(g) Archimedean (Ex. 3.19); add the redundant constraint N − Σxᵢ² ≥ 0 when a ball bound is known. Strict positivity matters: for f ≥ 0 with zeros, membership can fail, and Lasserre bounds may converge only asymptotically.
- **Exact certificates from SDP**: an interior-point solution is a floating-point Gram matrix Q with z(x)ᵀQz(x) ≈ f. Round Q to rationals, project onto the affine space {coefficients match f} exactly, and check Q ⪰ 0 exactly (LDLᵀ with rational pivots ≥ 0). This works when the SDP is strictly feasible (Q ≻ 0 possible) ([Peyrl–Parrilo, TCS 409 (2008) 269–281](https://www.mit.edu/~parrilo/pubs/files/PeyrlParrilo-ComputingSumOfSquaresDecompositionsWithRationalCoefficients.pdf)). If f has real zeros, every feasible Q is singular: first restrict the monomial basis (Newton polytope, zeros v(x₀) in ker Q), then round. Macaulay2 package `SumsOfSquares` implements this rounding (doc-verified; needs an external SDP solver). General SDP machinery: `math-optimization`.
- **When a numeric optimum is a proof**: never by itself. A Lasserre lower bound λ from an SDP proves min f ≥ λ − ε only after an exact certificate for f − (λ − ε) as above. Global optimality of an extracted minimizer is certified by the flat extension rank condition on the moment matrix (Laurent Thm 5.20, §6.6), evaluated with exact or interval arithmetic.

## Snippets

Exact SOS certificate. f = 2x⁴ + 2x³y − x²y² + 5y⁴, monomials z = (x², xy, y²). A lab CVXPY run (maximize log det Q subject to zᵀQz = f, Q ⪰ 0) returned Q ≈ [[2,1,−2],[1,3,0],[−2,0,5]] with eigenvalues 0.65, 3.28, 6.07; rounding is exact here. LDLᵀ turns Q into an explicit rational SOS.

```python
from sympy import symbols, Matrix, expand, Rational
x, y = symbols('x y')
f = 2*x**4 + 2*x**3*y - x**2*y**2 + 5*y**4
z = Matrix([x**2, x*y, y**2])
Q = Matrix([[2, 1, -2], [1, 3, 0], [-2, 0, 5]])
assert expand((z.T*Q*z)[0] - f) == 0          # Gram identity
L, D = Q.LDLdecomposition()                    # exact rational LDL^T
assert all(D[i, i] > 0 for i in range(3))      # Q positive definite
sos = sum(D[i, i]*((L.T*z)[i])**2 for i in range(3))
assert expand(sos - f) == 0                    # f = sum d_i * l_i(x,y)^2, d_i > 0
assert [D[i, i] for i in range(3)] == [2, Rational(5, 2), Rational(13, 5)]
```

Motzkin: no SOS of polynomials, but (1+x²+y²)·M is one, which proves M ≥ 0 because the multiplier is positive.

```python
from sympy import symbols, expand, Rational, Poly
x, y = symbols('x y')
M = x**4*y**2 + x**2*y**4 - 3*x**2*y**2 + 1
S = (y**2*(1 - x**2)**2 + x**2*(1 - y**2)**2 + (x**2*y**2 - 1)**2
     + x**2*y**2*(Rational(3, 4)*(x**2 + y**2 - 2)**2 + Rational(1, 4)*(x**2 - y**2)**2))
assert expand((1 + x**2 + y**2)*M - S) == 0
assert M.subs({x: 1, y: 1}) == 0               # zeros at (+-1,+-1): no strictly feasible Gram matrix
# Floating-point root counting is not a count: numpy splits a triple root
import numpy as np
r = np.roots([1, -3, 3, -1])                   # (x-1)^3: roots move by about eps**(1/3)
assert max(abs(r - 1)) > 1e-8
assert Poly((x - 1)**3, x).count_roots() == 1  # distinct real roots, exact
```
