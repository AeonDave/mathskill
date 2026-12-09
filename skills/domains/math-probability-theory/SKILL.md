---
name: math-probability-theory
description: "Prove, bound or simulate a research-level probability statement: limit theorems with explicit rates, concentration and large deviations, martingales, Markov chain mixing, stochastic calculus and SDE numerics, percolation, random graphs, random matrices and KPZ, and Monte Carlo output whose error bar is a claim."
license: MIT
metadata:
  author: AeonDave
  topic-source: "https://skilldb.dev/skills/mathematics-skills/probability-theory"
---

# Probability Theory

## Triage by problem shape

| Shape | Machinery, theorem or call | What it certifies, or the barrier | Load |
|---|---|---|---|
| Normal approximation at a fixed n | Berry–Esseen with C ≤ 0.4748 (iid); Stein's method in Wasserstein/Kolmogorov | An explicit Kolmogorov error; the CLT alone gives no finite-n number | limits |
| Tail of a sum or a Lipschitz function | Chernoff/KL, Bernstein, Bennett, McDiarmid, Talagrand, Gaussian/LSI concentration | Proved non-asymptotic bound; check the variance proxy, not only boundedness | limits |
| Exponential decay rate of a rare event | Cramér, Gärtner–Ellis (needs essential smoothness), Sanov; Bahadur–Rao for the prefactor | log-asymptotics only; the prefactor needs a separate exact-asymptotics theorem | limits |
| Count of rare/weakly dependent events | Chen–Stein Poisson approximation | Total variation bound from dependency neighbourhoods | limits |
| Maximum of n samples | Fisher–Tippett–Gnedenko, domains of attraction | The limit, if any, is GEV; Poisson and geometric maxima have none | limits |
| E[M_T] for a stopping time | Optional stopping, with its hypotheses | Fails for SRW stopped at 1 although T < ∞ a.s. | processes |
| How fast does a chain mix; is there cutoff | Coupling, spectral gap with t_mix bounds, product condition | Gap gives two-sided bounds up to log(1/π_min); product condition is necessary, not sufficient | processes |
| SDE well-posedness, change of measure | Lipschitz/Yamada–Watanabe, Zvonkin–Veretennikov, Girsanov with Novikov | Strong vs weak solutions; Tanaka's SDE has no strong solution | processes |
| Numerical SDE expectation | Euler–Maruyama, Milstein, MLMC | Orders need global Lipschitz; explicit Euler moments can blow up otherwise | processes |
| Percolation, SAW, SLE, random graphs, RMT, KPZ | Exact critical values, sharp-threshold theorems, universality results | Status table with dates: exact p_c and conformal invariance only for special planar lattices; θ(p_c) = 0 on Z^d moved to 2026 preprints | structures |
| Simulation as evidence | Seeded generator, CI with ESS or batch means, Clopper–Pearson, CFTP | A probabilistic statement about the estimate, never a proof | simulation |

Siblings, optional: `math-extremal-and-probabilistic-combinatorics` (probabilistic method, Lovász Local Lemma, containers, thresholds of combinatorial properties), `math-dynamical-systems` (ergodic theorems), `math-real-analysis` (measure, convergence modes), `math-functional-analysis` (free probability), `math-modeling` (statistical inference), `math-linear-algebra` (random matrices as tools: matrix Bernstein, sketching).

## Trust flags

- `scipy.stats` CDFs and `sf` are floating-point evaluations: accurate in the bulk, unreliable far in the tail when written `1 - cdf`; use `sf`/`logsf`, or exact rational sums (`fractions`, `sympy`) when the value is a proof step.
- SymPy `sympy.stats.P` returns an exact expression for finite and some continuous laws; a returned unevaluated `Integral` or `Sum` is not an answer. `.evalf()` is numeric.
- A CLT-based confidence interval from simulation is asymptotic and probabilistic: its coverage holds only approximately and only with finite variance. Correlated (MCMC) output needs effective sample size or batch means; heavy tails (infinite variance) make the interval meaningless. Upgrade a simulated probability to a proof with an exact computation or a concentration bound with explicit constants.
- MCMC diagnostics (R̂, ESS, trace plots) can detect non-convergence, never certify convergence. Only exact sampling (coupling from the past) or a proved mixing bound certifies the sample law.
- numpy `default_rng(seed)` (PCG64) streams can change across numpy versions; only the legacy `RandomState` stream is frozen. Record numpy version and seed with any reported simulation.
- A measured strong order of an SDE scheme is evidence for the tested coefficients only; explicit Euler moments diverge for superlinear drift although small runs look convergent. Use tamed or implicit schemes there.
- Large-deviation rates are log-asymptotic: `exp(-n I(x))` is not a bound at finite n unless the theorem used is the Chernoff upper bound, which holds for every n.
- Universality, KPZ and SLE statements are proved for specific models (integrable, Gaussian-divisible, or with exact symmetries); claiming them for a new model is conjecture unless a theorem covers it. Records and status lines carry a date: re-check them.

## Load on demand

- Load [limit-theorems-and-concentration.md](references/limit-theorems-and-concentration.md) when a finite-n error, a tail bound, a large or moderate deviation rate, a Poisson/normal approximation or an extreme-value limit must be stated with exact constants and hypotheses.
- Load [stochastic-processes.md](references/stochastic-processes.md) when using martingales, mixing times and cutoff, stochastic calculus, SDE well-posedness, Lévy or point processes, or SDE discretizations and MLMC.
- Load [random-structures.md](references/random-structures.md) when citing the status of percolation, random graph thresholds, SLE, random matrix universality, interacting particle systems, KPZ or self-avoiding walk.
- Load [simulation-and-inference-checks.md](references/simulation-and-inference-checks.md) when a simulation, MCMC run or random-number setup must support a probability claim with a meaningful error bar.
