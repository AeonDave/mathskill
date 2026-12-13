# Direct method, convexity notions, Lavrentiev, relaxation, Γ-convergence

Notation: u: Ω ⊂ R^m → R^d, ∇u is a d×m matrix (d components, m variables). Papers swap the roles of m, n, N; translate before comparing sizes.

## Direct method: the hypotheses that actually carry the proof

| Step | Hypothesis | Where it breaks |
|---|---|---|
| Compactness | f ≥ c\|z\|^p − C with 1 < p < ∞ plus boundary data or a constraint giving Poincaré; bounded sequences in W^{1,p} have weakly convergent subsequences | p = 1: W^{1,1} is not reflexive; pass to BV and relax (jump and Cantor parts appear). p = ∞: weak-* in W^{1,∞} |
| Lower semicontinuity, scalar (d = 1 or m = 1) | f(x,u,·) convex, f Carathéodory and bounded below | Nonconvex f: inf not attained in general (Bolza, below) |
| Lower semicontinuity, vectorial | Acerbi–Fusco (1984): for 0 ≤ F(z) ≤ C(1+\|z\|^p), ∫F(∇u) is weakly l.s.c. on W^{1,p} iff F is quasiconvex ([Mingione survey, Appl. Math. 51 (2006), §4, p. 20–21](https://cvgmt.sns.it/media/doc/paper/1537/pasekyfinal.pdf)) | The upper p-growth excludes F → ∞ as det ∇u → 0⁺, i.e. nonlinear elasticity; there use polyconvexity (Ball 1977) |
| Admissible class closed | Boundary trace, det ∇u > 0, injectivity, volume constraints survive weak limits | det ∇u_k ⇀ det ∇u needs more integrability than W^{1,m} gives in general |

Order of implications for finite-valued f on d×m matrices: convex ⇒ polyconvex ⇒ quasiconvex ⇒ rank-one convex. If d = 1 or m = 1 all four collapse to convexity. det is polyconvex and quasiaffine but not convex.

### Morrey's problem (rank-one convex ⇒ quasiconvex?), status as of 2026-12-09
A positive answer in size d×m passes to smaller sizes, a counterexample to larger ones, so a few sizes decide it ([state-of-the-problem table, lean4-morrey README](https://github.com/vltanh/lean4-morrey), read 2026-12-09):

| Size d×m | Answer | Source |
|---|---|---|
| d ≥ 3, m ≥ 2 | No | Šverák (1992), an explicit polynomial-based integrand on R^{3×2} (maps R^2 → R^3) |
| 2×m, m ≥ 3 | No, claimed in 2026 preprints | [Cassese, arXiv:2608.03488](https://arxiv.org/abs/2608.03488) (p-homogeneous examples; an explicit quartic on R^{2×3}); [Agazzi–Bruno–Guerra–Pasqualotto, arXiv:2608.12298](https://arxiv.org/abs/2608.12298) (R^{2×4}, from Grabovsky's R^{8×2} example). Cassese's results are formalized in the Lean repository above |
| 2×2 | Open | Pedregal's claimed positive proof ([arXiv:1905.06571](https://arxiv.org/abs/1905.06571)) is reported to fail by the same Lean audit; do not cite it as a theorem |

- A polynomial counterexample search on 2×2 can impose an SOS certificate for D²f(X)[a⊗b,a⊗b] in X,a,b. [The 2026 density preprint, Theorem 1.2 and Corollary 1.3](https://arxiv.org/pdf/2611.35338#page=4) claims this restriction loses no continuous counterexample over **all degrees**. A strict failure by γ on a fixed Lipschitz test survives uniform approximation within γ/3 on the compact range of the base matrix and perturbed gradients. Failure of an SDP at fixed degree cannot decide the problem. A variable polynomial multiplier of det X in Theorem 1.4 cannot be discarded as a null Lagrangian. For example (det X)² integrates positively for a compactly supported smooth map equal to the identity on an inner ball.
- Certify instead: polyconvexity of a polynomial integrand by an SOS certificate, and the polyconvex envelope pointwise by the moment–SOS hierarchy ([Fantuzzi–Henrion–Kružík–Murali–Weis, arXiv:2604.11124](https://arxiv.org/abs/2604.11124), 2026).
- Bracket an unknown quasiconvex envelope: Pf ≤ Qf ≤ Rf (polyconvex ≤ quasiconvex ≤ rank-one convex envelope). Pf is a linear program over measures on matrices (Dacorogna's formula, see [arXiv:2606.21391](https://arxiv.org/abs/2606.21391)); Rf is reached from above by laminates. Where the two bounds meet, Qf is known.

## A two-sided Lavrentiev test for power-law interpolation

[Manià's example as analysed by Ball–Knowles, (1.1)–(1.4)](https://people.maths.ox.ac.uk/ball/Papers/Ball%20&%20Knowles%20Num.%20Math%201986.pdf#page=1) has k = 3, q = 2, p = 6 in the family

    I(u) = ∫₀¹ |uᵏ−x|^q |u′|^p dx,    u(0)=0, u(1)=1.

Let k ≥ 2 be integral and p,q > 0. Over W^{1,1} the minimum is zero at x^(1/k). Set β = 1 + q − p(1−1/k). A gap to Lipschitz competitors occurs **exactly when β ≤ 0**.

- Patch x^(1/k) linearly from 0 to its value at h. The resulting Lipschitz function has energy h^β ∫₀¹ (y−yᵏ)^q dy by substitution. This gives recovery for β > 0. Divergence of this particular patch would not by itself prove a gap.
- For β ≤ 0 take any competitor in W^{1,k/(k−1)}. Hölder on [0,x] gives |u(x)| = o(x^(1/k)). Fix 0 < a < 1 and take the first positive contact t = inf{x > 0 : |u(x)| ≥ a x^(1/k)}. Continuity and u(1)=1 give equality at t. Before it, |uᵏ−x| ≥ (1−aᵏ)x. Bound a t^(1/k) by ∫₀ᵗ |u′| and apply Hölder with factors x^(q/p)|u′| and x^(−q/p). Since p > q+1, this yields

      I(u) ≥ (1−aᵏ)^q a^p ((p−1−q)/(p−1))^(p−1) t^β.

  With t ≤ 1 this is uniform. Optimize at aᵏ = p/(p+kq). For β < 0 any such sequence converging a.e. to x^(1/k) has energies tending to infinity because its first contacts tend to zero. At β = 0 the linear patch shows why this stronger conclusion fails.

For Manià the lower bound is 243/50000 even on arbitrary conforming P1 meshes. On an interpolant the first cell alone costs 8/(105h), yet both endpoint samples vanish. The exact integrand on each cell is a polynomial of degree at most six. Changing meshes cannot close the gap. A formulation that decouples the value and derivative, as in [Ball–Knowles, §2](https://people.maths.ox.ac.uk/ball/Papers/Ball%20&%20Knowles%20Num.%20Math%201986.pdf), needs a separate convergence argument.

```python
from fractions import Fraction as Q
from math import comb

def patch(k,q,p,N):
    # h = N^(-k), integer k,q,p. Compute by integrating the cell polynomial.
    assert k>=2 and q>=1 and p>0 and N>=1
    h = Q(1,N**k)
    slope = N**(k-1)
    return sum(Q((-1)**i*comb(q,i)*slope**(p+k*i),j+1)*h**(j+1)
               for i in range(q+1) for j in [q+(k-1)*i])

for N in (1,2,7,100):
    assert patch(3,2,6,N) == Q(8,105)*N**3
    assert patch(2,1,4,N) == Q(1,6)
    assert patch(3,2,4,N) == Q(8,105*N)
assert Q(3,5)**5/16 == Q(243,50000)
```

**Autonomous countertest.** With only u(0)=0, [Cerf–Mariconda, Proposition 3.1](https://arxiv.org/pdf/2209.03820#page=5) use L(y,v) = v²(v²−1/(4y²))² for y ≠ 0, L(0,v)=1. The curve √x pays zero. A Lipschitz departure from zero would pay at least a constant times ∫ |(1/u)′|² near the departure, impossible on a finite interval with 1/u unbounded. Thus only the zero path has finite Lipschitz cost, equal to one. Dropping explicit x-dependence alone does not remove gaps.

## Relaxation: when the infimum is not attained
- The relaxed functional is the sequentially weakly l.s.c. envelope. For ∫f(∇u) with p-growth it is ∫Qf(∇u) (scalar: f**). Relaxed minimum = original infimum; relaxed minimizers are weak limits of minimizing sequences, whose fine oscillation (microstructure) is recorded by gradient Young measures.
- Relaxation changes the Euler–Lagrange equation and can make the minimizer non-unique; it is the problem to compute, not a technicality.

```python
# Bolza: inf of int_0^1 (u'^2 - 1)^2 + u^2 with u(0) = u(1) = 0 is 0, not attained (energy 0 needs
# u = 0 and |u'| = 1 a.e.). Sawtooth energies are 1/(12 k^2). The convex envelope W** computed as an
# LP over probability measures on a slope grid matches ((p^2 - 1)_+)^2, and u = 0 attains the relaxed 0.
import numpy as np
from scipy.optimize import linprog
W = lambda p: (p**2 - 1)**2
x = (np.arange(200000) + 0.5) / 200000
for k in (1, 4, 16, 64):
    u = 0.5 / k - np.abs((x * k) % 1 - 0.5) / k        # k teeth, slopes +-1, W(u') = 0 a.e.
    assert abs(np.mean(u**2) - 1 / (12 * k**2)) < 1e-6
grid = np.linspace(-3, 3, 601)
def W_conv(p):
    r = linprog(W(grid), A_eq=np.vstack([np.ones_like(grid), grid]), b_eq=[1, p],
                bounds=(0, None), method="highs")
    return r.fun
for p in (0.0, 0.5, 0.99, 1.5, 2.0):
    assert abs(W_conv(p) - max(p**2 - 1, 0)**2) < 1e-3
```

## Γ-convergence
Metric space X: F_ε Γ-converges to F if (liminf) x_ε → x implies F(x) ≤ liminf F_ε(x_ε), and (recovery) for each x some x_ε → x has F_ε(x_ε) → F(x). Locators below are in [Braides, *A handbook of Γ-convergence*](https://cvgmt.sns.it/media/doc/paper/57/Handbook.pdf).

- Compactness (Prop. 2.14): in a separable metric space every sequence has a Γ-convergent subsequence. Γ-limits are l.s.c.; the constant sequence F converges to its l.s.c. envelope, not to F. Convexity, homogeneity and being a quadratic form pass to the limit (Prop. 2.13).
- Fundamental theorem (Thm 2.10): if (F_ε) is equicoercive, min F = lim inf_X F_ε and cluster points of asymptotically minimizing sequences minimize F. Not every minimizer of F is a limit of minimizers (Rem. 2.11: F_ε(t) = εt²). Without equicoercivity nothing follows about minima; choosing the topology is the main modelling decision (§1).
- Stability: F_ε + G → F + G only for G continuous in the chosen topology. A volume constraint ∫u = C is closed under L¹(Ω)-convergence, so the limit stays constrained; what needs its own construction is a recovery sequence that respects it (§7.2.2, Prop. 7.8).
- Modica–Mortola (Thm 7.3): W ≥ 0 vanishing exactly at 0 and 1, F_ε(u) = ∫ W(u)/ε + ε\|Du\|², Γ-limit in L¹: c_W·Per({u = 1}) on {0,1}-valued u, c_W = 2∫_0^1 √W. The constant depends on the normalization: with (ε/2)\|Du\|² it becomes ∫√(2W). A runnable profile check is in [regularity-and-computation.md](regularity-and-computation.md).
- Higher-order Γ-development: rescale (F_ε − min F)/δ_ε to select among the minimizers of F (handbook, development by Γ-convergence).

## Homogenization by Γ-convergence
For ∫f(x/ε, ∇u) with f periodic in y and p-growth, the Γ-limit is ∫f_hom(∇u), with f_hom given by an asymptotic formula over cubes of growing size (Braides, Thm 5.1).
- Convex f(y,·): a single periodic cell problem suffices (§5.2).
- Vectorial nonconvex: the single-cell formula is false (Müller, ARMA 99 (1987) 189–212); even its quasiconvexification can differ from f_hom ([Barchiesi–Gloria, ARMA 195 (2010) 991–1024](https://cvgmt.sns.it/document/1537)). Compute with the multi-cell formula or bound f_hom from both sides.
- Polyconvexity is not preserved by homogenization; convexity is (Braides, Rem. 5.5). Linear case: the effective tensor is not the average of the coefficients.

## Euler–Lagrange equation: when a minimizer is a weak solution
- Differentiating u ↦ ∫f(x, u+tφ, ∇u+t∇φ) at t = 0 needs domination: e.g. \|D_z f\| ≤ C(1+\|z\|^{p−1}) and a matching bound on D_u f. Without it, singular minimizers can fail the weak Euler–Lagrange equation (Ball–Mizel 1985, cited in Ball–Knowles §1); test against φ ∈ C_c^∞ only after checking integrability of D_z f(∇u).
- Conversely, a weak solution of the vectorial Euler–Lagrange system need not be a minimizer nor regular: Müller–Šverák (Ann. Math. 157 (2003) 715–742) build Lipschitz, nowhere C¹ weak solutions for smooth strongly quasiconvex integrands by convex integration. Regularity of minimizers is in [regularity-and-computation.md](regularity-and-computation.md).
- Constraints (volume, det > 0, manifold targets) bring Lagrange multipliers only under a constraint qualification; with det ∇u > 0 the inner variation (domain variations, energy–momentum equation) is often the only usable equation.
