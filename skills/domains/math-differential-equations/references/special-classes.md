# Special classes: periodic coefficients, singular points, Riccati/Abel, limit cycles, integrability

Run 2026-12-09: SymPy 1.14, SciPy 1.18.1. Theorem numbers "Teschl" refer to G. Teschl, *Ordinary Differential Equations and Dynamical Systems* ([preliminary version](https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf)). Special-function identities, asymptotics and connection formulas in detail: `math-asymptotics-and-special-functions`. Bifurcation of limit cycles as a dynamical question: `math-dynamical-systems`.

## Linear systems with variable coefficients

- Frozen-time eigenvalues decide nothing. Markus–Yamabe: A(t) below has eigenvalues (−1 ± i√7)/4 for every t, yet x = e^{t/2}(−cos t, sin t) solves x' = A(t)x. Slowly varying A (‖A'‖ small relative to the spectral gap) is the only regime where frozen eigenvalues give stability, and the smallness must be quantified.
- Periodic A(t) of period T (Floquet, Teschl Thm 3.15): Π(t) = P(t)e^{tQ} with P periodic (period 2T if a real Q is required). Stability is decided by the monodromy M = Π(T) (fundamental matrix with Π(0) = I): all multipliers inside the unit disc gives asymptotic stability; one outside gives instability; on the circle, need semisimplicity. det M = exp(∫₀ᵀ tr A) (Liouville) is a free accuracy check on a computed M.
- Hill's equation y'' + q(t)y = 0, q periodic: Δ = tr(M)/2; stable if |Δ| < 1, unstable if |Δ| > 1 (Teschl Thm 3.19); |Δ| = 1 is stable only when M = ±I (coexistence). Parametric resonance: instability tongues of Mathieu's equation w'' + (a − 2q cos 2z)w = 0 ([DLMF 28.2.1](https://dlmf.nist.gov/28.2)) emanate from a = n² and are bounded by the characteristic values a_n(q), b_n(q) (`scipy.special.mathieu_a`, `mathieu_b`; mind that other texts write cos t, shifting a by a factor 4).
- Compute M by integrating the n unit initial vectors over one period at tight tolerance; for long periods or large multipliers, use multiple shooting over sub-intervals and a periodic Schur/QR product instead of one product of matrices. A computed multiplier at distance below the integration error from the unit circle decides nothing: enclose M (`math-rigorous-numerics`).

```python
import numpy as np, sympy as sp
from scipy.integrate import solve_ivp
from scipy.special import mathieu_a, mathieu_b
t, lam = sp.symbols('t lam', real=True); c, s = sp.cos(t), sp.sin(t)
A = sp.Matrix([[-1 + sp.Rational(3, 2)*c**2, 1 - sp.Rational(3, 2)*c*s],
               [-1 - sp.Rational(3, 2)*s*c, -1 + sp.Rational(3, 2)*s**2]])
cp = sp.simplify((A - lam*sp.eye(2)).det())
assert sp.expand(cp - (lam**2 + lam/2 + sp.Rational(1, 2))) == 0     # Re(eigs) = -1/4 for all t
x = sp.exp(t/2)*sp.Matrix([-c, s])
assert sp.simplify(x.diff(t) - A*x) == sp.zeros(2, 1)                  # yet a growing solution
def monodromy(a, q):                                                   # Mathieu, period pi
    f = lambda t, u: [u[1], -(a - 2*q*np.cos(2*t))*u[0]]
    return np.array([solve_ivp(f, (0, np.pi), e, method='DOP853', rtol=1e-12,
                               atol=1e-12).y[:, -1] for e in ([1, 0], [0, 1])]).T
M = monodromy(1.0, 0.1)
assert abs(np.linalg.det(M) - 1) < 1e-9                                 # Liouville check
assert mathieu_b(1, 0.1) < 1.0 < mathieu_a(1, 0.1) and abs(np.trace(M)) > 2   # inside tongue
assert abs(np.trace(monodromy(1.5, 0.1))) < 2                           # between tongues
```

## Singular points, Frobenius, Fuchsian equations

- At a regular singular point the indicial equation gives exponents ρ1, ρ2 (Fuchs, Teschl Thm 4.5). If ρ1 − ρ2 ∉ Z there are two Frobenius series; if ρ1 − ρ2 ∈ Z, the second solution may contain log z. "May" is literal: Bessel of order 1/2 (exponents ±1/2) has none, order 1 (exponents ±1) has one. Decide by carrying the recursion to the resonant index and testing whether the obstruction coefficient vanishes; SymPy's `2nd_power_series_regular` hint returns truncated series only.
- Irregular singular points (rank > 0) give divergent formal series: Stokes phenomenon, resummation; route to `math-asymptotics-and-special-functions`.
- Fuchsian second-order equation with finite singular points a1, …, am and ∞, all regular: the sum of all 2(m+1) exponents equals m − 1 (Fuchs relation). Hypergeometric (m = 2): sum 1, and the equation is fixed by its Riemann P-symbol. Heun (m = 3, [DLMF 31.2.1](https://dlmf.nist.gov/31.2)): α + β + 1 = γ + δ + ε gives sum 2, and an accessory parameter q is not fixed by the local exponents. Four or more singular points: the local data do not determine the equation; monodromy and connection coefficients are not given by gamma-function formulas as for ₂F₁. Compute them numerically with rigorous error bounds (ore_algebra `numerical_transition_matrix`, see `math-rigorous-numerics`).
- Reduction test before solving: a Möbius change of variable and a gauge factor zᵃ(z−1)ᵇ map a three-point equation to ₂F₁; a rational pullback can map a four-point equation to ₂F₁ for special parameters. Maple `kovacicsols` uses such pullbacks for finite projective groups (`symbolic-solution.md`).

## Riccati and Abel equations

- Riccati y' = q0 + q1y + q2y² linearizes by y = −u'/(q2u) to q2u'' − (q2' + q1q2)u' + q0q2²u = 0. Solvability in closed form is therefore Kovacic's question for the linear equation (`symbolic-solution.md`). y' = x² + y² linearizes to u'' + x²u = 0, solved by Bessel functions of order 1/4 times √x, and has no Liouvillian solution. One known particular solution reduces the rest to quadratures; three give the general one through the constant cross-ratio of four solutions.
- SymPy `1st_rational_riccati` finds rational particular solutions only; failure says nothing about other closed forms.
- Abel equations of the first kind y' = f3y³ + f2y² + f1y + f0 have no linearization; solvable families are classified by invariants under the equivalence group, and Maple matches against these classes ([Cheb-Terrab–Roche, arXiv:math-ph/0001037](https://arxiv.org/abs/math-ph/0001037); the AIR class maps to Riccati and ₂F₁, Cheb-Terrab alone, [arXiv:math-ph/0402040](https://arxiv.org/abs/math-ph/0402040)). Outside the known classes, no general method exists.

## Limit cycles of planar polynomial fields (Hilbert's 16th problem, second part)

Status as of 2026-12-09; re-check before citing any count as a record.

| Statement | Status and source |
|---|---|
| Each individual planar polynomial vector field has finitely many limit cycles | Proved independently by Ilyashenko (1991) and Écalle (1992); Dulac's 1923 proof had a gap (survey: Ilyashenko, [Bull. AMS 39 (2002) 301–354](https://doi.org/10.1090/S0273-0979-02-00946-1)) |
| A uniform bound H(n) exists for degree n | Open for every n ≥ 2, including quadratic systems |
| Quadratic systems: H(2) ≥ 4 | Examples with four limit cycles (Chen–Wang 1979, Shi 1980); check the survey literature before claiming more |
| Cubic systems: H(3) ≥ 13 | Li–Liu–Yang, [J. Differential Equations 246 (2009) 3609–3619](https://doi.org/10.1016/j.jde.2009.01.038) |
| Growth: H(n) grows at least like n² log n | Christopher–Lloyd, [Proc. R. Soc. Lond. A 450 (1995) 219–224](https://doi.org/10.1098/rspa.1995.0081) |
| Tangential (infinitesimal) problem: limit cycles born from perturbing a degree-n Hamiltonian field | Bounded by a double exponential of n (Binyamini–Novikov–Yakovenko, [Invent. Math. 181 (2010) 227–289](https://doi.org/10.1007/s00222-010-0244-0), [arXiv:0808.2952](https://arxiv.org/abs/0808.2952)) |

- Lower bounds come from constructions: Hopf/Bautin focal values (Lyapunov quantities computed by normal forms; the variety of the focal-value ideal gives necessary centre conditions, and each component needs a sufficiency proof by an integrating factor or a symmetry), Melnikov functions / zeros of abelian integrals for near-Hamiltonian perturbations, and Hilbert numbers via reversible centres. Each step (independence of focal values, simple zeros of the Melnikov function) must be certified symbolically or by interval arithmetic.
- A count from simulation is heuristic: cycles of very different sizes or near a separatrix are easy to miss, and a non-hyperbolic cycle looks like one cycle or none. Certify each cycle by a rigorous Poincaré map with a sign change of P(x) − x on a transversal interval (CAPD `poincare`), and non-existence by Dulac/Bendixson functions.

## Integrability tests for quasi-homogeneous systems

- For x' = f(x) invariant under x → αᵍx, t → α⁻¹t, a balance x = c t^{−g} solves g c + f(c) = 0 with c ≠ 0. The Kovalevskaya matrix K = Df(c) + diag(g) always has eigenvalue −1; the others are the Kovalevskaya exponents (resonances of the Painlevé test). Yoshida ([Celest. Mech. 31 (1983) 363–379](https://doi.org/10.1007/BF01230292)): a weighted-homogeneous algebraic first integral of degree M with nonzero gradient at c forces M to be a Kovalevskaya exponent. Irrational or complex exponents therefore exclude such integrals; integer exponents are necessary evidence only.
- Painlevé I as a test: y'' = 6y² has balance y = t^{−2}, exponents {−1, 6}; the resonance at 6 is where the free constant enters.

```python
import sympy as sp
c1, c2, lam = sp.symbols('c1 c2 lam')
f = sp.Matrix([c2, 6*c1**2])                    # x1' = x2, x2' = 6 x1^2  (y'' = 6y^2)
g = sp.Matrix([2, 3])                           # weights: x1 ~ t^-2, x2 ~ t^-3
bal = sp.solve(list(sp.diag(*g)*sp.Matrix([c1, c2]) + f), [c1, c2], dict=True)
bal = [b for b in bal if b[c1] != 0][0]         # c = (1, -2)
K = f.jacobian([c1, c2]).subs(bal) + sp.diag(*g)
assert bal == {c1: 1, c2: -2} and set(K.eigenvals()) == {-1, 6}
```

- Morales–Ramis is the stronger non-integrability tool for Hamiltonian systems (non-abelian identity component of the variational Galois group): see `symbolic-solution.md`.
