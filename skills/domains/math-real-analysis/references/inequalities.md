# Inequalities: exact hypotheses, sharp constants, equality cases, computer proofs

State the measure space, the exponent range and whether the constant is sharp and attained. A "sharp" constant is best over the stated class; attained and not attained lead to different proofs (compactness of maximising sequences vs a sequence that loses mass or concentrates).

## Toolbox

| Inequality | Exact hypotheses | Sharp constant, extremisers | Trap |
|---|---|---|---|
| Hölder ∫\|fg\| ≤ ‖f‖_p‖g‖_q | 1/p + 1/q = 1, 1 ≤ p ≤ ∞, any measure | 1; equality iff α\|f\|^p = β\|g\|^q a.e. (1 < p < ∞), plus phase alignment for ∫fg | For 0 < p < 1 the inequality reverses (reverse Hölder) and ‖·‖_p is not a norm |
| Minkowski | p ≥ 1 | Equality iff f, g nonnegatively proportional (1 < p < ∞) | Reversed for 0 < p < 1 and f, g ≥ 0 |
| Young ‖f∗g‖_r ≤ C‖f‖_p‖g‖_q on ℝⁿ | 1 ≤ p, q, r ≤ ∞, 1/p + 1/q = 1 + 1/r | C = (A_p A_q A_{r'})ⁿ, A_m = (m^{1/m}/m'^{1/m'})^{1/2}, C < 1 for 1 < p, q, r < ∞; equality only for Gaussians (Beckner 1975, [Ann. Math. 102](https://doi.org/10.2307/1970980); Brascamp–Lieb 1976, Adv. Math. 20) | On a group with a compact open subgroup H (ℤ, compact groups) C = 1 is attained by 1_H; the Beckner constant is specific to ℝⁿ |
| Brascamp–Lieb ∫Π f_j(B_j x)^{c_j} ≤ C Π‖f_j‖_1^{c_j} | Linear surjections B_j, exponents c_j ≥ 0 | C is the supremum over centred Gaussians (Lieb 1990, "Gaussian kernels have only Gaussian maximizers", Invent. Math. 102); C < ∞ iff n = Σ c_j n_j and dim V ≤ Σ c_j dim(B_j V) for every subspace V ([Bennett–Carbery–Christ–Tao 2008, GAFA](https://arxiv.org/abs/math/0505065)) | Hölder, Young, Loomis–Whitney are special cases: compute C from the Gaussian problem rather than guessing |
| Jensen φ(∫f) ≤ ∫φ∘f | Probability measure, φ convex on a closed convex set containing f a.e., f and φ∘f integrable (mathlib `ConvexOn.map_integral_le`) | Equality for strictly convex φ iff f a.e. constant | Fails for non-probability measures without renormalising |
| Hardy ∫_0^∞ ((1/x)∫_0^x f)^p ≤ (p/(p−1))^p ∫ f^p | f ≥ 0, 1 < p < ∞ | Sharp, never attained: equality iff f = 0 a.e. Maximising sequences x^{−1/p} truncated | ℝⁿ version ‖f/\|x\|‖_p ≤ p/(n−p) ‖∇f‖_p, 1 ≤ p < n, sharp ([Hardy's inequality](https://en.wikipedia.org/wiki/Hardy%27s_inequality)) |
| Hardy–Littlewood–Pólya rearrangement ∫fg ≤ ∫f*g* | f, g ≥ 0 vanishing at infinity; * = symmetric decreasing rearrangement | Riesz–Sobolev for three functions; Pólya–Szegő ‖∇u*‖_p ≤ ‖∇u‖_p | Use to reduce a variational problem to radial functions before computing |
| Riesz–Thorin | Linear T bounded L^{p_i} → L^{q_i}, complex scalars | ‖T‖_θ ≤ M_0^{1−θ} M_1^θ | The complex-analytic proof forces the scalar field to be ℂ; real interpolation methods give worse intermediate constants and behave worse off the diagonal, and sublinear operators (maximal functions) need them (Marcinkiewicz) ([Riesz–Thorin](https://en.wikipedia.org/wiki/Riesz%E2%80%93Thorin_theorem)) |
| Marcinkiewicz | Sublinear T of weak types (p_0,q_0), (p_1,q_1), p_i ≤ q_i, p_0 ≠ p_1 | Constant blows up as θ → 0, 1 | Gives strong type only strictly between endpoints; off-diagonal needs Lorentz spaces |
| Sobolev ‖u‖_{2*} ≤ S_n^{−1/2}‖∇u‖_2 on ℝⁿ, n ≥ 3 | u in the homogeneous space Ḣ¹ (vanishing at infinity) | S_n = πn(n−2)(Γ(n/2)/Γ(n))^{2/n}; extremisers c(a + b\|x − x₀\|²)^{−(n−2)/2} (Aubin 1976, Talenti 1976; general p: Talenti) | Invariant under dilations and translations: maximising sequences can concentrate; bounded domains never attain S_n |
| Gagliardo–Nirenberg ‖D^j u‖_p ≤ C‖D^m u‖_r^θ‖u‖_q^{1−θ} | Scaling relation fixes p; j/m ≤ θ ≤ 1 | Sharp constants only in special families | Exceptions: θ = 1 is excluded when r > 1 and m − j − n/r is a nonnegative integer; for j = 0, q = ∞, rm < n, u must decay ([GN](https://en.wikipedia.org/wiki/Gagliardo%E2%80%93Nirenberg_interpolation_inequality)) |
| Poincaré ‖u − u_Ω‖_p ≤ C‖∇u‖_p | Bounded connected domain with an extension property (Lipschitz suffices) | p = 2: C² = 1/μ₂ (first nonzero Neumann eigenvalue); convex Ω: μ₂ ≥ π²/diam² (Payne–Weinberger 1960, [ARMA 5](https://doi.org/10.1007/bf00252910)) | Fails on domains with outward cusps or rooms-and-passages; Dirichlet version needs no regularity |
| Isoperimetric | Sets of finite perimeter in ℝⁿ | Balls only; quantitative form: Fraenkel asymmetry ≤ C(n)·(deficit)^{1/2}, exponent 1/2 sharp ([Fusco–Maggi–Pratelli 2008, Ann. Math. 168](https://doi.org/10.4007/annals.2008.168.941)) | Perimeter is the De Giorgi perimeter, not the Hausdorff measure of the topological boundary |
| Prékopa–Leindler | 0 < λ < 1, f, g, h ≥ 0 measurable, h((1−λ)x + λy) ≥ f(x)^{1−λ}g(y)^λ | ∫h ≥ (∫f)^{1−λ}(∫g)^λ; implies Brunn–Minkowski and log-concavity of marginals | Essential-sup form needed when h is defined only a.e. ([Prékopa–Leindler](https://en.wikipedia.org/wiki/Pr%C3%A9kopa%E2%80%93Leindler_inequality)) |

Check a claimed sharp constant against its extremiser before using it. The run below confirms the Aubin–Talenti value for n = 3 on the bubble exactly, and the Beckner constant for (p, q) = (4/3, 3/2) by maximising over Gaussian widths (scale invariance leaves one parameter); about two seconds.

```python
from sympy import symbols, integrate, oo, pi, Rational, simplify, gamma
from mpmath import mp, mpf, sqrt, exp, findroot, diff
r = symbols('r', positive=True); n = 3
u = (1 + r**2)**Rational(-1, 2)                                   # Aubin-Talenti bubble
grad_sq = 4*pi*integrate(r**2 * u.diff(r)**2, (r, 0, oo))         # ||grad u||_2^2
u6_sq = (4*pi*integrate(r**2 * u**6, (r, 0, oo)))**Rational(1, 3)  # ||u||_6^2
S3 = pi*n*(n - 2)*(gamma(Rational(n, 2))/gamma(n))**Rational(2, n)
assert simplify(grad_sq/u6_sq - S3) == 0 and simplify(S3 - 3*(pi/2)**Rational(4, 3)) == 0

mp.dps = 30
p, q = mpf(4)/3, mpf(3)/2; rr = 1/(1/p + 1/q - 1)
conj = lambda m: m/(m - 1)
A = lambda m: sqrt(m**(1/m) / conj(m)**(1/conj(m)))
C = A(p)*A(q)*A(conj(rr))
nrm = lambda c, s: (mp.pi/(c*s))**(1/(2*s))                      # ||exp(-c x^2)||_s
ratio = lambda t: sqrt(mp.pi/(1 + exp(t))) * nrm(exp(t)/(1 + exp(t)), rr) / (nrm(1, p)*nrm(exp(t), q))
t = findroot(lambda s: diff(ratio, s), 0.0)
assert abs(ratio(t) - C) < mpf(10)**-20 and C < 1                 # 0.8706327458...
```

## Proving an inequality by computer

| Inequality shape | Route | Certificate and checker | Where it stops |
|---|---|---|---|
| Polynomial p ≥ 0 on ℝⁿ | SOS: find Q ⪰ 0 with p = mᵀQm by SDP (`math-algebraic-geometry`, `math-optimization`) | Rational Q, exact identity and exact PSD check (LDLᵀ or principal minors over ℚ) | Nonnegative ≠ SOS (Hilbert 1888): Motzkin x⁴y² + x²y⁴ − 3x²y² + 1 is ≥ 0 by AM–GM and not SOS. Multiply by (Σx_i²)^k or use rational-function SOS (Artin) |
| Polynomial p ≥ 0 on a semialgebraic set | Putinar/Schmüdgen Positivstellensatz with degree bound | Multipliers σ_i SOS, identity checked exactly | Degree of certificate not bounded a priori; exact boundary zeros make SDP ill-conditioned |
| Analytic inequality on a box, strict | Interval bisection (Arb via `python-flint`, see `math-rigorous-numerics`) | The list of boxes, each with a positive enclosure | Cannot close a touching point; handle a neighbourhood of each zero by Taylor expansion with a remainder bound |
| One-variable polynomial on an interval | Sturm sequence or exact real-root isolation | Root count = 0 in the interval | Exact coefficients only |

A float SDP solution is a lead: round, then verify exactly. For the p below, CVXPY 1.9.4 with SCS (lab, 2026-12-09) returned status `optimal` and an interior Gram matrix with Q₀₁ = −1.100607, Q₂₂ = 1.201213, not the rank-2 Q in the block: Gram matrices are not unique, and the rounded Q₀₁ = −11/10, Q₂₂ = 6/5 passes the same exact checks. The block shows both certificates on small instances (seconds); SOS in n variables of degree 2d needs Gram matrices of size C(n+d, d), and interval bisection scales exponentially in dimension, so use Taylor models or monotonicity in each variable beyond a few dimensions.

```python
from itertools import combinations
from sympy import symbols, Matrix, expand, Rational
from flint import arb, fmpq, ctx
x, y = symbols('x y')
p = 2*x**4 + 2*x**3*y - x**2*y**2 + 5*y**4
z = Matrix([x**2, y**2, x*y]); Q = Matrix([[2, -3, 1], [-3, 5, 0], [1, 0, 5]])
assert expand((z.T*Q*z)[0] - p) == 0                               # identity p = z^T Q z
assert all(Q.extract(list(I), list(I)).det() >= 0 for k in (1, 2, 3) for I in combinations(range(3), k))
assert expand(Rational(1, 2)*(2*x**2 - 3*y**2 + x*y)**2 + Rational(1, 2)*(y**2 + 3*x*y)**2 - p) == 0

ctx.prec = 64                                                       # Fejer-Jackson: positive on (0, pi)
g = lambda b: b.sin() + (2*b).sin()/2 + (3*b).sin()/3
def certify(lo, hi, depth=0):
    if g(arb(lo).union(arb(hi))) > 0:                               # enclosure of g over [lo, hi]
        return 1
    assert depth < 30
    mid = (lo + hi)/2
    return certify(lo, mid, depth + 1) + certify(mid, hi, depth + 1)
assert certify(fmpq(1, 10), fmpq(3)) == 8                           # 8 boxes cover [1/10, 3]
```

The interval check proves g > 0 on [1/10, 3] only; g vanishes at 0 and π, where a separate local argument is required.
