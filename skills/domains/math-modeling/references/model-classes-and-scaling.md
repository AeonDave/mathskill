# Model classes and scaling

## Nondimensionalization as a computation

Form the dimension matrix D (rows: base dimensions, columns: the n quantities, entries: exponents). The number of independent dimensionless groups is n − rank D, and a basis is the integer nullspace of D. Count rank, not base dimensions: quantities that share one dimension combination lower the rank.

```python
import sympy as sp
# Columns F, rho, U, L, mu; rows M, L, T.
D = sp.Matrix([[1, 1, 0, 0, 1], [1, -3, 1, 1, -1], [-2, 0, -1, 0, -1]])
groups = D.nullspace()
assert D.rank() == 3 and len(groups) == 2
CD, Re = sp.Matrix([1, -1, -2, -2, 0]), sp.Matrix([0, 1, 1, 1, -1])   # F/(rho U^2 L^2), rho U L/mu
assert D*CD == sp.zeros(3, 1) and D*Re == sp.zeros(3, 1)
assert sp.Matrix.hstack(*groups, CD, Re).rank() == 2                   # F = rho U^2 L^2 Phi(Re)
assert sp.Matrix([[1, 1, 1], [-1, -1, -1], [-2, -2, -2]]).rank() == 1 # stress, modulus, pressure: 2 groups, not 0
```

- The pi theorem fixes the arguments of Φ, never Φ. Choosing which group to solve for is a modelling choice; pick the group containing the response alone.
- A forgotten dimensional constant (g, k_B, a rate set by a clock) changes the count. If data collapse fails on the predicted groups, a quantity is missing.
- Dropping a group because it is small or large assumes Φ has a finite nonzero limit there (complete similarity). If the limit is 0 or ∞, the group survives as a power with an exponent not fixed by dimensions (incomplete similarity, Barenblatt); fit the exponent, do not assume it.
- Scale so that the retained parameters are O(1) and a single small parameter ε appears. Different scalings of the same model expose different regimes (outer vs boundary layer): the right ε comes from the scaling, not from inspecting raw parameter values.

## Asymptotic reduction

| Shape | Method | Hypotheses to check | What you get | Where it fails |
|---|---|---|---|---|
| Weakly nonlinear oscillation, slow drift of amplitude/phase | Multiple scales or averaging | ε-small perturbation of a known periodic or integrable system | Amplitude equations valid on t = O(1/ε) | Secular terms beyond O(1/ε); resonances need separate treatment |
| Fast variable y relaxes, slow x drifts: ẋ = f(x,y), εẏ = g(x,y) | Quasi-steady state: solve g(x,y) = 0 for y = h(x) | Tikhonov: the root h(x) is isolated and uniformly asymptotically stable for the fast system (eigenvalues of ∂g/∂y with negative real part), initial data in its basin | Reduced solution within o(1) of the full one on a finite interval [t0, T] after an initial layer | Unbounded time; points where ∂g/∂y becomes singular |
| Same, need invariant geometry, long-time statements | Geometric singular perturbation | [Fenichel 1979, J. Differential Equations 31:53-98](https://doi.org/10.1016/0022-0396(79)90152-9): compact, normally hyperbolic critical manifold | A locally invariant slow manifold O(ε) close, with stable/unstable fibres | Folds (loss of normal hyperbolicity): relaxation oscillations, canards; see `math-dynamical-systems` |

Michaelis–Menten: the standard QSSA is accurate when e0/(s0 + K_M) ≪ 1 ([Segel–Slemrod 1989, SIAM Rev. 31:446-477](https://doi.org/10.1137/1031091)), not merely when e0/s0 ≪ 1 or e0 ≪ K_M separately. Identifiability consequence: when s0 ≪ K_M the reduced law is ṡ ≈ −(V_max/K_M)s, so progress curves determine only V_max/K_M; design experiments with s0 comparable to or above K_M.

## Compartmental and network threshold quantities

Next-generation matrix ([van den Driessche & Watmough 2002, Math. Biosci. 180:29-48](https://doi.org/10.1016/S0025-5564(02)00108-6)): linearize the infected subsystem at the disease-free equilibrium as ẋ = (F − V)x with F the new-infection terms and V the transitions; their Lemma 1 gives F ≥ 0 and V a nonsingular M-matrix; K = FV⁻¹, R0 = ρ(K). Their Theorem 2: DFE locally asymptotically stable if R0 < 1, unstable if R0 > 1, under the hypotheses (A1) F, V⁺, V⁻ nonnegative, (A2) no outflow from an empty compartment, (A3) F = 0 for uninfected compartments, (A4) no immigration of infectives, (A5) DFE stable with F set to zero. (A1)–(A5) admit other splits, which give other numbers with the same threshold (their Table 1); only the new-infection split is epidemiologically correct.

```python
import sympy as sp, numpy as np
bhv, bvh, g, mu = sp.symbols('beta_hv beta_vh gamma mu_v', positive=True)
F = sp.Matrix([[0, bhv], [bvh, 0]]); V = sp.diag(g, mu)               # infected (I_h, I_v)
R0 = sp.sqrt(bhv*bvh/(g*mu))
assert all(sp.simplify(e - R0) == 0 or sp.simplify(e + R0) == 0 for e in (F*V.inv()).eigenvals())
F2 = sp.Matrix([[0, bhv], [0, 0]]); V2 = sp.Matrix([[g, 0], [-bvh, mu]])   # vector infection as a transition
R0b = [e for e in (F2*V2.inv()).eigenvals() if sp.simplify(e) != 0][0]
assert sp.simplify(R0b - R0**2) == 0                                   # different number, same threshold
rng = np.random.default_rng(1)
for _ in range(200):                                                   # Theorem 2 on random parameters
    p = dict(zip((bhv, bvh, g, mu), rng.uniform(0.05, 2, 4)))
    s = max(np.linalg.eigvals(np.array((F - V).subs(p), dtype=float)).real)
    assert np.sign(s) == np.sign(float(R0.subs(p)) - 1)
```

- R0 < 1 is a local statement. The 2002 paper's title result: models with backward bifurcation have stable endemic equilibria for R0 < 1, so "R0 < 1 eradicates" needs a global argument (Lyapunov function) or a check that the bifurcation at R0 = 1 is forward.
- R0 from the growth rate r depends on the generation-interval distribution through R = 1/M(−r), M its moment-generating function ([Wallinga & Lipsitch 2007, Proc. R. Soc. B, doi:10.1098/rspb.2006.3754](https://doi.org/10.1098/rspb.2006.3754)): r alone does not identify R0.
- Networks: the homogeneous-mixing R0 with mean degree ⟨k⟩ is wrong for heterogeneous contacts. SIR on a configuration-model network is bond percolation with threshold transmissibility T_c = ⟨k⟩/⟨k² − k⟩ ([Newman 2002, Phys. Rev. E 66:016128](https://arxiv.org/abs/cond-mat/0205009)); for SIS on scale-free networks with diverging ⟨k²⟩ the heterogeneous mean-field threshold vanishes ([Pastor-Satorras & Vespignani 2001](https://arxiv.org/abs/cond-mat/0010317)). Finite networks have finite ⟨k²⟩: report the threshold for the actual degree sequence.

## Agent-based versus mean-field

The mean-field (McKean–Vlasov) limit of N interacting agents is justified by propagation of chaos ([Chaintron & Diez 2022 review, Part I](https://arxiv.org/abs/2203.00446)). Classical sufficient conditions: exchangeable agents, each interacting with all others with weight 1/N, Lipschitz interaction and drift, chaotic (i.i.d.) initial law; then k-agent marginals converge to the product of the limit law on finite horizons, typically at rate N^(−1/2).

Mean field is not justified when interactions are sparse or local (bounded-degree networks: use pair approximations or graph-limit models), when agents are heterogeneous in a way that breaks exchangeability, when the kernel is singular, or for long-time questions (metastability, which equilibrium is selected) unless a uniform-in-time result applies (it needs contractivity or convexity). Then simulate the ABM, with replicates, and compare its ensemble mean and variance against the mean-field ODE/PDE at several N.

## Stochastic versus deterministic

Density-dependent Markov chains (Kurtz 1970, J. Appl. Probab. 7:49-58; Ethier & Kurtz 1986, Ch. 11): jumps l at rate N·β_l(X/N). If F(x) = Σ_l l β_l(x) is Lipschitz and Σ_l |l| sup_K β_l < ∞ on compacts, then sup over t ≤ T of |X_N(t)/N − x(t)| → 0 almost surely, x the ODE solution; fluctuations are O(N^(−1/2)) and Gaussian (linear noise approximation).

Use the stochastic model when: copy numbers are small (tens of molecules, early outbreak, small populations); an absorbing state exists (stochastic SIS goes extinct with probability 1 at finite N even with R0 > 1; the ODE predicts persistence; extinction times grow exponentially in N); the system is near a bifurcation; or the question is about long times or rare events. Early-outbreak extinction probability comes from the branching-process approximation, not the ODE. Simulate with Gillespie's SSA (exact) or tau-leaping (approximate; check the leap condition).
