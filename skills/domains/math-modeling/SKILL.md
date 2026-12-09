---
name: math-modeling
description: "Build, reduce, calibrate and validate a mechanistic or data-driven model of a real system: model class and scaling, structural and practical identifiability, uncertainty and sensitivity, model selection, and what a fit, a threshold quantity or a discovered equation establishes."
license: MIT
metadata:
  author: AeonDave
  topic-source: "https://skilldb.dev/skills/mathematics-skills/mathematical-modeling"
---

# Mathematical Modeling

## Triage: question -> model class -> identification and validation -> what it certifies

| Modelling question | Model class and reduction | Identification / validation | Tool | What the output certifies | Load |
|---|---|---|---|---|---|
| Which dimensionless groups control the response | Dimension matrix, Buckingham pi | Vary each group independently in data | SymPy `Matrix.rank`, `nullspace` | n − rank groups; never the unknown function of them | scaling |
| Can a fast variable be eliminated | QSSA / slow manifold | Check Tikhonov (attracting) or Fenichel (normally hyperbolic) hypotheses, then the small parameter | asymptotics by hand; simulate full vs reduced | O(ε) error on finite time, only while hypotheses hold | scaling |
| Outbreak / invasion threshold | Compartmental ODE, network model | Next-generation matrix at the disease-free equilibrium | SymPy `F*V.inv()` eigenvalues | Sign of R0 − 1 decides local stability; the number depends on the F/V split | scaling |
| Agents or ODE; stochastic or deterministic | ABM vs mean field; CTMC vs ODE | Propagation of chaos; Kurtz LLN hypotheses | Gillespie vs ODE at several N | Finite-horizon agreement as N → ∞, not long-time behaviour | scaling |
| Can these parameters be learned from these outputs at all | Any ODE with observation map | Structural identifiability | StructuralIdentifiability.jl, SIAN, DAISY, Taylor series in SymPy | Generic local/global identifiability, usually with a stated success probability | ident |
| How well are they determined by this data | Same | Profile likelihood, FIM spectrum | `scipy.optimize.least_squares`, finite-difference sensitivities | Likelihood-based intervals; flat profile = non-identifiable | ident |
| Fit the model | LSQ, likelihood, Bayes | Multistart, MCMC diagnostics | SciPy; Stan/PyMC | R-hat < 1.01 and ESS > 400 certify the sampler, not the model | ident |
| Which inputs drive output variance | Forward UQ, PCE | Sobol indices | SALib `sobol.analyze`, or the NumPy estimator | Variance shares under independent inputs and the stated input law | valid |
| Which of several models | Nested/non-nested candidates | AIC/BIC, blocked or rolling-origin CV | log-likelihoods by hand; scikit-learn `TimeSeriesSplit(gap=h)` | Ranking within the candidate set only | valid |
| Find the equations from data | SINDy, symbolic regression | Out-of-regime prediction, stability of support | PySINDy, PySR | A sparse model consistent with data in that library; not mechanism | valid |

Siblings, optional: `math-differential-equations` (well-posedness, solution methods), `math-partial-differential-equations`, `math-dynamical-systems` (bifurcation, slow manifolds as geometry), `math-probability-theory` (Markov processes, limit theorems), `math-numerical-methods` (stiff integrators, sensitivities, adjoints), `math-optimization` (nonconvex fitting, global solvers), `math-statistics` (likelihood theory, intervals, tests in depth).

## Trust flags

- **Structural identifiability tools are probabilistic by default.** StructuralIdentifiability.jl `assess_identifiability(ode)` and SIAN `identifiability_ode(ode, get_parameters(ode))` use `prob_threshold`/`p = 0.99`: the answer is correct with probability at least 0.99 (bound documented as conservative). Answers are generic: they can fail on a measure-zero set of parameters or initial conditions (for example x(0) = 0). Single-experiment is the default; `type = :ME` asks multi-experiment.
- **Taylor-series rank in SymPy.** Full rank of the Jacobian of finitely many output derivatives proves local identifiability at generic points. Rank deficiency of a finite truncation is only evidence; exhibit the symmetry (a scaling such as c → λc, x0 → x0/λ) to prove non-identifiability.
- **FIM at the estimate is local.** Wald intervals from the inverse FIM are symmetric and can be finite for a practically non-identifiable parameter; profile likelihood is the check ([Raue et al. 2009](https://pubmed.ncbi.nlm.nih.gov/19505944)).
- **A good fit is not identification.** A flat profile, a FIM condition number near 1/machine-epsilon, or posterior marginal = prior marginal: the data do not constrain that direction.
- **MCMC diagnostics** (rank-normalized R-hat < 1.01, bulk and tail ESS > 400 over at least four chains; [Vehtari et al. 2021](https://arxiv.org/abs/1903.08008)) certify convergence of the sampler to its target. They say nothing about identifiability or model adequacy.
- **R0 values from different papers are not comparable** unless the same F/V split and the same infected compartments were used: only the threshold R0 = 1 is invariant.
- **Sobol indices** assume independent inputs; with correlated inputs the variance decomposition is not unique. Report the bootstrap interval (`S1_conf`); negative estimates are zero within error.
- **SINDy and symbolic regression** return a model sparse in the chosen library. A wrong library yields a confident, accurate-in-sample, wrong model; only out-of-regime prediction and perturbation tests discriminate.
- **AIC/BIC** rank candidates under regular likelihoods (identifiable, interior optimum, n large). Both break for singular models (mixtures, non-identifiable parameters, boundary parameters).

## Load on demand

- Load [identifiability-and-calibration.md](references/identifiability-and-calibration.md) when deciding whether parameters can be estimated, fitting an ODE or stochastic model to data, reading a profile likelihood or FIM spectrum, diagnosing MCMC, or facing sloppy parameters.
- Load [model-classes-and-scaling.md](references/model-classes-and-scaling.md) when nondimensionalizing, reducing by time-scale separation, computing R0 or another threshold, or choosing between agent-based, mean-field, stochastic and deterministic descriptions.
- Load [validation-and-uncertainty.md](references/validation-and-uncertainty.md) when designing a validation that can fail, propagating uncertainty, computing Sobol indices or polynomial chaos, selecting among models, or judging an equation-discovery output.
