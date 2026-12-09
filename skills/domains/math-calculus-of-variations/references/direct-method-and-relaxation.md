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

- Quasiconvexity has no local characterization (Kristensen 1999, as reported in the Mingione survey §4). A numerical Legendre–Hadamard check (rank-one convexity on samples) therefore never certifies quasiconvexity.
- Certify instead: polyconvexity of a polynomial integrand by an SOS certificate, and the polyconvex envelope pointwise by the moment–SOS hierarchy ([Fantuzzi–Henrion–Kružík–Murali–Weis, arXiv:2604.11124](https://arxiv.org/abs/2604.11124), 2026).
- Bracket an unknown quasiconvex envelope: Pf ≤ Qf ≤ Rf (polyconvex ≤ quasiconvex ≤ rank-one convex envelope). Pf is a linear program over measures on matrices (Dacorogna's formula, see [arXiv:2606.21391](https://arxiv.org/abs/2606.21391)); Rf is reached from above by laminates. Where the two bounds meet, Qf is known.

## Lavrentiev phenomenon: when discretization finds the wrong infimum
Manià (1934): I(u) = ∫_0^1 (u³ − x)² (u′)⁶ dx, u(0) = 0, u(1) = 1. The minimizer over W^{1,1} is u* = x^{1/3} with I(u*) = 0, but inf over W^{1,∞} is strictly positive ([Ball–Knowles, Numer. Math. 1987, eq. (1.1)–(1.4)](https://people.maths.ox.ac.uk/ball/Papers/Ball%20&%20Knowles%20Num.%20Math%201986.pdf)). By the technique of Ball–Mizel (1985, Thm 5.5), for p > 3/2 every sequence in W^{1,p} converging a.e. to u* has I → ∞.

- P1 finite elements on a uniform mesh converge to a smooth Euler–Lagrange solution that minimizes in W^{1,p}, p ∈ [3/2, 2), "with nothing in the numerical results to alert the unwary" (Ball–Knowles §1). The trapezoidal rule hides the gap for Manià (nodal values on x^{1/3} give I_h = 0), but not for their integral (3.11), where lim I_h > 0.
- The phenomenon also occurs for regular integrands satisfying Tonelli's conditions (Ball–Mizel 1985), and for 1D autonomous Lagrangians with one end-point condition ([Cerf–Mariconda, arXiv:2209.03820](https://arxiv.org/abs/2209.03820)).
- It cannot occur under two-sided p-growth c₁ + d₁\|v\|^p ≤ f ≤ c₂ + a\|u\|^p + d₂\|v\|^p (Ball–Knowles, (2.50)), and for (p,q)-growth integrands it needs x-dependence: never when p = q or F = F(z) (Mingione survey §6.5). Double-phase and p(x) integrands (Zhikov) are the standard gap examples.
- Test before trusting a discrete minimum: compute inf with a scheme that decouples u and u′ (Ball–Knowles), compare quadratures, or bound from below by a convex dual.

```python
# Mania: the P1 interpolant of the true minimizer x^(1/3) has exact energy growing linearly in N,
# while the trapezoidal rule reports 0: discrete energies say nothing about the W^{1,1} infimum.
import numpy as np
gx, gw = np.polynomial.legendre.leggauss(12)      # exact for the degree-20 integrand on each cell
def energy_exact(N):
    t = np.linspace(0, 1, N + 1); a = t**(1/3); total = 0.0
    for i in range(N):
        h = t[i+1] - t[i]; s = (a[i+1] - a[i]) / h
        x = t[i] + h * (gx + 1) / 2; u = a[i] + s * (x - t[i])
        total += h / 2 * np.sum(gw * (u**3 - x)**2 * s**6)
    return total
def energy_trapezoid(N):
    t = np.linspace(0, 1, N + 1); a = t**(1/3); s = np.diff(a) / np.diff(t)
    f = (a**3 - t)**2                              # vanishes at every node
    return float(np.sum((f[:-1] + f[1:]) / 2 * s**6 * np.diff(t)))
Ns = (10, 100, 1000); E = [energy_exact(N) for N in Ns]
assert all(e >= 8 / 105 * N for e, N in zip(E, Ns))   # the first cell alone gives (8/105) N
assert 9.9 < E[2] / E[1] < 10.1                         # linear growth: about 0.762 N
assert max(abs(energy_trapezoid(N)) for N in Ns) < 1e-20
```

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
