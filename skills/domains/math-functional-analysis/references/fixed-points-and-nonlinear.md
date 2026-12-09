# Fixed points and nonlinear existence

Use this to pick the existence argument for a nonlinear equation F(u) = 0 or u = T(u) in a Banach space, to check the compactness or monotonicity it needs, and to turn a numerical approximation into a proof.

## Decision map

| Problem shape | Machinery | Exact hypotheses | Yields | Where it stops |
|---|---|---|---|---|
| T maps a closed set into itself, Lipschitz constant q < 1 | Banach | Complete metric space; q < 1 in the chosen norm | Unique fixed point, ‖u − u_n‖ ≤ qⁿ/(1−q)‖u₁ − u₀‖ | q depends on the norm: try weighted norms (Bielecki e^{−Lt}) before giving up |
| T continuous, maps a closed bounded convex set C into a compact subset of C | Schauder | Compactness of T(C) (e.g. Arzelà–Ascoli or a compact embedding) | Existence, no uniqueness, no algorithm | Without compactness false: on the unit ball of ℓ², T(x) = (√(1−‖x‖²), x₁, x₂, …) has no fixed point (Kakutani) |
| A priori bound available, compactness of T | Leray–Schauder (Schaefer form) | T compact; {u : u = λT(u), λ ∈ [0,1]} bounded | Existence | The a priori estimate is the whole proof; homotopy must stay compact |
| Set-valued map, game or equilibrium | Kakutani–Fan–Glicksberg | Nonempty compact convex set in a locally convex Hausdorff space; upper hemicontinuous, nonempty closed convex values | Fixed point of the correspondence | Convex values are essential |
| Count or continue solutions, bifurcation | Leray–Schauder degree; Krasnoselskii/Rabinowitz global bifurcation | Compact perturbation of the identity, no solutions on the boundary | Nonzero degree ⇒ solution; global continua | Degree 0 gives nothing; non-compact (e.g. Fredholm index 0 maps) need other degree theories |
| Monotone operator equation | Minty–Browder | A: X → X* monotone, hemicontinuous, coercive, X reflexive | Existence; uniqueness if strictly monotone | Reflexivity matters (L¹ settings fail); for pseudomonotone operators use Brézis' extension |
| Critical point of a C¹ functional bounded below | Direct method; Ekeland | Weak lower semicontinuity and coercivity on a reflexive space; Ekeland: complete metric space, lsc bounded below | Minimizer; Ekeland gives almost-minimizers with ‖I′‖ small | Coercivity failing at infinity or at a critical exponent |
| Saddle-type critical point | Mountain pass (Ambrosetti–Rabinowitz 1973) | I ∈ C¹(X), I(0) = 0, I ≥ α > 0 on a sphere, I(e) ≤ 0 outside, Palais–Smale (PS) at the minimax level | Critical point at level c ≥ α | PS fails for critical Sobolev exponents and on ℝ^n: use concentration–compactness or Brezis–Nirenberg energy thresholds |
| F(u, λ) = 0 near a known solution, smooth in Banach spaces | Implicit function theorem | F C¹, D_uF(u₀, λ₀) an isomorphism | Local smooth branch | If D_uF is only injective with dense range, or its inverse loses derivatives, IFT fails |
| Linearization invertible only with loss of derivatives | Nash–Moser | Tame Fréchet spaces, tame smooth F, tame family of right inverses of DF (Hamilton, Bull. AMS 7 (1982) 65–222) | Local solution by smoothed Newton iteration | Requires estimates in a whole scale of norms; KAM and isometric embedding are the classic uses |

- Palais–Smale is the usual hidden gap: a "mountain pass solution" without a PS check at the minimax level is not a proof. Weaker Cerami condition suffices for the mountain pass theorem.
- Weak solutions from monotonicity or minimisation live in the energy space; their regularity is a separate argument owned by `math-partial-differential-equations`.
- Schauder in a non-compact setting: replace it by a contraction (accept stronger hypotheses), by Darbo/Sadovskii with a measure of noncompactness, or by a compact embedding (Rellich) after proving an a priori bound in a stronger norm.

## Exact contraction constants

A floating-point estimate of q < 1 is a heuristic. Compute q in exact arithmetic for the actual operator, not only its discretization; if only a discretization is available, add a rigorous bound for the discretization error before concluding.

```python
import sympy as sp
s, t = sp.symbols('s t', nonnegative=True)
K = (s + t) / 4                                    # kernel on [0,1]^2, K >= 0
# operator norm on (C[0,1], sup) is sup_s int_0^1 |K(s,t)| dt; here the integrand is linear in s
q = sp.Max(*[sp.integrate(K, (t, 0, 1)).subs(s, v) for v in (0, 1)])
assert q == sp.Rational(3, 8)                      # exact: T u = 1 + int K u is a contraction
T = lambda u: 1 + sp.integrate(K * u.subs(s, t), (t, 0, 1))
a, b = sp.symbols('a b')                           # degenerate kernel: fixed point is a + b s
sol = sp.solve(sp.Poly(sp.expand(a + b*s - T(a + b*s)), s).coeffs(), [a, b])
u_star = sol[a] + sol[b] * s
assert sp.simplify(u_star - T(u_star)) == 0
u = [sp.Integer(1)]
for _ in range(5):
    u.append(sp.expand(T(u[-1])))
sup = lambda w: sp.Max(*[abs(sp.expand(w).subs(s, v)) for v in (0, 1)])   # w linear in s
assert sup(u_star - u[5]) <= q**5 / (1 - q) * sup(u[1] - u[0])        # Banach a priori bound holds
```

Scaling up: for a general kernel, bound sup_s ∫|K| by interval arithmetic over a subdivision of [0,1] (python-flint `arb`), never by sampling s.

## From numerics to proof: Newton–Kantorovich and the radii polynomial

For F: X → Y smooth, an approximate zero x̄ and an approximate inverse A of DF(x̄), the map T(x) = x − AF(x) is a contraction on the ball B(x̄, r) if the radii polynomial

p(r) = Z₂ r² − (1 − Z₀) r + Y₀, with ‖AF(x̄)‖ ≤ Y₀, ‖I − A DF(x̄)‖ ≤ Z₀, sup_{B(x̄,r)} ‖A D²F‖ ≤ Z₂,

is negative at r (and A is injective); then F has a unique zero in B(x̄, r). In infinite dimensions X is typically a weighted ℓ¹ space of Fourier or Chebyshev coefficients, A is a finite matrix inverse plus a diagonal tail, and every bound is computed with interval arithmetic, including the tail. The scalar run below is the full logic in miniature:

```python
from flint import arb, ctx
ctx.prec = 64
xbar = arb("1.4142")
A = 1 / (2 * xbar)                 # approximate inverse of DF(xbar); its accuracy only affects Z0
Y0 = abs(A * (xbar**2 - 2))        # residual
Z0 = abs(1 - A * 2 * xbar)         # defect of the approximate inverse
Z2 = 2 * abs(A)                    # |A| sup |F''|
r = arb("0.001")
p = Z2 * r**2 - (1 - Z0) * r + Y0
assert p < 0                       # ball arithmetic: proves a unique zero of x^2 - 2 within 0.001 of 1.4142
assert abs(arb(2).sqrt() - xbar) < r
```

Real output of the run (python-flint 0.9.0): `Y0 = [1.3562438127563e-5 +/- 3.53e-19]`, `p = [-0.0009857304483099986 +/- 8.14e-20]`. An `arb` comparison is true only when it holds for every point of both balls, so `p < 0` is a proof, and an inconclusive ball makes the assertion fail rather than pass. Interval arithmetic, tail estimates and full computer-assisted proofs are owned by `math-rigorous-numerics`.

- Choose the space first: the weight ν > 1 of ℓ¹_ν encodes analyticity strip width; a Banach algebra norm makes Z₂ bounds for polynomial nonlinearities one line.
- Degree and continuation can be validated the same way (rigorous continuation of branches), but a validated zero at one parameter proves nothing between grid points without a uniform bound in the parameter.
