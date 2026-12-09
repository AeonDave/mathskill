# Stochastic processes: martingales, mixing, stochastic calculus, SDE numerics

## Martingales

- Optional stopping E[M_T] = E[M_0] holds under any one of: T bounded; M_{T∧n} uniformly integrable; E[T] < ∞ and bounded increments E[|M_{n+1} − M_n| | F_n] ≤ c; M bounded up to T. "T < ∞ a.s." is **not** enough: simple random walk stopped at the first hit of 1 has E[S_T] = 1 ≠ 0, with T finite a.s. and E[T] = ∞ (check below). Continuous time: same list with right-continuous paths; local martingales need a localizing sequence and can be strict (the inverse 3-dimensional Bessel process is a positive strict local martingale, E decreasing).
- Doob's maximal inequality: P(max_{k≤n} M_k ≥ λ) ≤ E[M_n⁺]/λ for submartingales; L^p: ‖max_{k≤n}|M_k|‖_p ≤ (p/(p−1))‖M_n‖_p for p > 1, constant sharp. At p = 1 it fails: the maximal function is in L¹ under E[|M| log⁺|M|] < ∞ only.
- Convergence: L¹-bounded martingales converge a.s. but not necessarily in L¹ (a critical Galton–Watson population Z_n and the double-or-nothing martingale converge to 0 a.s. with mean 1); L¹ convergence iff uniform integrability; L^p (p > 1) bounded gives L^p convergence. Reverse martingales always converge a.s. and in L¹.
- Concentration via martingales (Azuma, Freedman) and the Doob decomposition: `limit-theorems-and-concentration.md`.

```python
from fractions import Fraction
# SRW from 0, T_N = first hit of {-N, 1}. Optional stopping holds for each bounded-range time,
# but T_1 = first hit of 1 is a.s. finite with S_{T_1} = 1: the limit N -> oo cannot be exchanged.
for N in (1, 10, 1000):
    p_up = Fraction(N, N + 1)                       # gambler's ruin
    assert p_up * 1 + (1 - p_up) * (-N) == 0         # E[S_{T_N}] = 0
    assert 1 - p_up == Fraction(1, N + 1)            # P(hit -N first) -> 0, so T_1 < oo a.s.
    e = lambda x: (x + N) * (1 - x)                  # expected exit time from x in (-N, 1)
    assert all(e(x) == 1 + Fraction(e(x - 1) + e(x + 1), 2) for x in range(-N + 1, 1))
    assert e(-N) == e(1) == 0 and e(0) == N          # E[T_N] = N -> oo, so E[T_1] = oo
```

## Markov chain mixing

Levin–Peres–Wilmer, *Markov Chains and Mixing Times*, 2nd ed., AMS 2017 (LPW): Ch. 5 coupling, Ch. 12 spectral gap, Ch. 13 Dirichlet forms, Ch. 18 cutoff.

| Tool | Statement (finite, irreducible, aperiodic) | Watch for |
|---|---|---|
| Coupling | d(t) ≤ max_{x,y} P(τ_couple > t) | A coupling must be Markovian in pairs for path coupling; path coupling (Bubley–Dyer) needs contraction in a path metric |
| Spectral gap, reversible | (t_rel − 1) log(1/(2ε)) ≤ t_mix(ε) ≤ t_rel log(1/(ε π_min)), t_rel = 1/gap with absolute spectral gap (LPW Ch. 12) | The upper bound loses log(1/π_min), which is n log n for spin systems on n sites; non-reversible chains need the multiplicative reversibilization or pseudo-spectral gap |
| Canonical paths, comparison | gap ≥ 1/(congestion) (Diaconis–Saloff-Coste, Sinclair) | Bounds are typically off by polynomial factors |
| Log-Sobolev / modified LS constant | t_mix ≤ O(t_LS · log log(1/π_min)) | Removes the log(1/π_min) loss; estimating the constant is the work |
| Cutoff | Sharp drop of d(t) in a window o(t_mix) | Necessary: product condition gap · t_mix → ∞. Not sufficient in general (Aldous's counterexample, LPW Ch. 18). Sufficient for birth-and-death chains (Ding–Lubetzky–Peres 2010) and, under a refined product condition, for non-negatively curved chains ([Salez, arXiv:2102.05597](https://arxiv.org/abs/2102.05597), including almost all abelian Cayley graphs) |

Reference values (LPW): riffle shuffle cutoff at (3/2) log₂ n (Bayer–Diaconis: 7 shuffles for 52 cards), random transpositions at (1/2) n log n, lazy walk on the hypercube {0,1}^n at (1/2) n log n. Curie–Weiss Glauber dynamics for β < 1 has cutoff at n log n/(2(1 − β)) with window n ([Levin–Luczak–Peres, arXiv:0712.0790](https://arxiv.org/abs/0712.0790)). Mixing in total variation from a fixed start is not mixing of a time average; MCMC error bars use the asymptotic variance, see `simulation-and-inference-checks.md`.

## Brownian motion and stochastic calculus

- Itô vs Stratonovich: X_t = ∫σ(X)∘dW equals the Itô integral plus drift ½σσ'(X) dt (scalar; in d dimensions ½Σ_k (∂σ_{·k})σ_{·k}). Wong–Zakai: smooth approximations of W converge to the **Stratonovich** solution; physical noise models with correlation time → 0 are Stratonovich, discrete-time stochastic gradient and finance models are Itô. A drift mismatch of ½σσ' is the usual error.
- Girsanov: with dQ/dP = E(∫θ dW)_T, W − ∫θ dt is Q-Brownian if the stochastic exponential is a true martingale. Novikov E exp(½∫₀ᵀ θ²dt) < ∞ suffices; Kazamaki is weaker. Without either, E(·) can be a strict local martingale and Q is not a probability. Infinite horizon: Q and P are typically singular on F_∞ (constant drift).
- SDE dX = b(X)dt + σ(X)dW:

| Condition | Gives | Source / example |
|---|---|---|
| b, σ globally Lipschitz (or locally Lipschitz plus linear growth) | Strong existence, pathwise uniqueness | Itô; Karatzas–Shreve Thm 5.2.9 |
| d = 1, b Lipschitz, \|σ(x) − σ(y)\| ≤ h(\|x−y\|) with ∫₀ h⁻²= ∞ (e.g. ½-Hölder) | Pathwise uniqueness | Yamada–Watanabe 1971: covers CIR/Feller √x diffusion |
| Weak existence + pathwise uniqueness | Strong existence and uniqueness in law | Yamada–Watanabe theorem |
| b bounded measurable, σ = I (or nondegenerate, Lipschitz) | Strong existence and pathwise uniqueness | Zvonkin 1974 (d = 1), Veretennikov 1981; Krylov–Röckner 2005 for b ∈ L^q_t L^p_x with d/p + 2/q < 1 |
| dX = sgn(X) dW (Tanaka) | Weak solution unique in law, **no** strong solution, no pathwise uniqueness | Discriminating example: Lévy characterization alone does not give a strong solution |
| σ(x) = \|x\|^α, α < ½, b = 0 | Pathwise uniqueness fails (Girsanov's example) | Below the Yamada–Watanabe threshold |

## Lévy processes and point processes

- Lévy–Khintchine triplet (b, Σ, ν) with ∫ min(1, \|x\|²) ν(dx) < ∞; Lévy–Itô splits jumps > 1 (compound Poisson) from compensated small jumps. Finite variation iff Σ = 0 and ∫ min(1, \|x\|) ν < ∞. Simulation of infinite-activity processes: truncate jumps below ε and replace them by a Brownian term with variance ∫_{\|x\|<ε} x² ν(dx); valid when that variance divided by ε² → ∞ (Asmussen–Rosiński 2001), which fails for the gamma process (ratio tends to 1/2).
- Poisson point processes: Campbell E Σ f(x) = ∫ f dΛ; Mecke formula E Σ_x f(x, Φ) = ∫ E f(x, Φ + δ_x) Λ(dx) characterizes the Poisson process; Slivnyak: the Palm law is Φ + δ_x. A Cox (doubly stochastic) or cluster process has overdispersion, Var N(A) > E N(A): use this as the first test before fitting Poisson. Determinantal processes (eigenvalues, uniform spanning trees) are negatively correlated and simulated exactly by the HKPV spectral algorithm.

## Numerical SDE schemes

| Scheme | Strong order | Weak order | Hypotheses and pitfalls |
|---|---|---|---|
| Euler–Maruyama | 1/2 | 1 | Global Lipschitz (Kloeden–Platen). Additive noise: strong order 1 |
| Milstein | 1 | 1 | Needs σσ'; in d > 1 with non-commuting noise it needs Lévy areas ∫W^i dW^j, otherwise strong order drops to 1/2 |
| Explicit Euler, superlinear drift (e.g. −X³) | diverges | diverges | E\|X^N_T\|^p → ∞ as N → ∞ for every p ≥ 1 ([Hutzenthaler–Jentzen–Kloeden 2011, arXiv:0905.0273](https://arxiv.org/abs/0905.0273)); use tamed Euler, strong order 1/2 under one-sided Lipschitz drift ([HJK 2012, arXiv:1010.3756](https://arxiv.org/abs/1010.3756)), or implicit schemes |
| Multilevel Monte Carlo | — | — | Giles 2008 (Oper. Res. 56): with weak order α, level-variance decay β, cost growth γ, RMSE ε costs O(ε⁻²) if β > γ, O(ε⁻²(log ε)²) if β = γ (Euler, Lipschitz payoff), O(ε^{−2−(γ−β)/α}) if β < γ. Discontinuous payoffs reduce β; review [Giles 2015, arXiv:1304.5472](https://arxiv.org/abs/1304.5472) |

Strong order controls pathwise error (needed for MLMC coupling and path functionals); weak order controls E f(X_T). Measured order on geometric Brownian motion, seeded:

```python
import numpy as np

rng = np.random.default_rng(20261209)      # dX = mu X dt + s X dW, exact X_T known
mu, s, X0, T, M = 0.05, 0.8, 1.0, 1.0, 4000
hs, em_err, mil_err = [], [], []
for L in range(3, 9):
    N = 2**L; h = T / N
    dW = rng.standard_normal((M, N)) * np.sqrt(h)
    xe = np.full(M, X0); xm = np.full(M, X0)
    for i in range(N):
        w = dW[:, i]
        xe = xe + mu * xe * h + s * xe * w
        xm = xm + mu * xm * h + s * xm * w + 0.5 * s * s * xm * (w * w - h)   # Milstein term
    exact = X0 * np.exp((mu - 0.5 * s * s) * T + s * dW.sum(axis=1))
    hs.append(h); em_err.append(np.mean(np.abs(xe - exact))); mil_err.append(np.mean(np.abs(xm - exact)))
em_order = np.polyfit(np.log(hs), np.log(em_err), 1)[0]
mil_order = np.polyfit(np.log(hs), np.log(mil_err), 1)[0]
assert 0.35 < em_order < 0.65 and 0.85 < mil_order < 1.15     # run: 0.50 and 0.95
```

An observed slope is evidence for the regime tested, not a convergence proof; it hides the divergence above until the step is small enough for a rare large excursion to appear.
