---
name: probability-theory
description: "Test probabilistic claims against the actual sampling law, conditioning event, dependence and limiting regime. Return an exact probability, justified bound or explicitly approximate estimate."
license: MIT
metadata:
  author: AeonDave
  topic-source: "https://skilldb.dev/skills/mathematics-skills/probability-theory"
---

# Probability Theory

## Match the probability to the experiment

- Specify outcomes, measured events and dependence. Condition on a positive-probability event using a normalized restriction. For conditioning on a continuous observation, identify the appropriate conditional law. Disjoint non-null events cannot be independent. Check joint independence if an argument multiplies more than two event probabilities.
- Choose the random variable and sampling law together. Binomial counts assume independent trials at fixed success probability. A uniform fixed-size sample without replacement from a finite population with a fixed number of successes gives a hypergeometric count. Exponential waiting times arise for a homogeneous Poisson process. Bayes' formula requires a prior and evidence from all hypotheses that could generate the observation.
- Use indicators and linearity for expectations even under dependence. For variances retain covariances. Verify moments exist before using inequalities, normal approximations or a moment-generating function. An MGF finite around zero can characterize the law. A Cauchy sample mean does not obey the usual finite-variance concentration argument.
- Distinguish finite-size bounds from asymptotic statements. Under iid integrability one obtains the usual law of large numbers. The standard iid CLT additionally needs finite nonzero variance and normalizes by √n. It does not promise a useful tail estimate at a particular n. Use an exact tail, justified concentration bound or a justified approximation error when that tail changes a decision.
- For a Markov chain check the state space, row/column convention, recurrence and periodicity. In a finite irreducible chain the stationary distribution is unique. Aperiodicity permits convergence of the distribution from arbitrary starts. A period-two chain has a stationary law despite alternating from a point start. For a martingale identify the filtration and conditional expectation. Optional stopping requires hypotheses on the process and stopping time.
- Separate a statement holding with probability one from one holding for every input. An exceptional set can be nonempty even with probability or density zero. Explicitly identify what turns an average-case or almost-everywhere bound into the pointwise claim under investigation.
- For a diagnostic with sensitivity s, false-positive probability α and prevalence p, positive predictive value is sp/(sp+α(1−p)). Across n trials with the same marginal false-positive rate the expected count is nα. Independence is an additional condition for P(any)=1−(1−α)^n. For sampling with replacement compare rare-event estimates using log1p/expm1. Sampling without replacement changes the model. For a uniform remainder bound, the optional `real-analysis` skill covers the estimate.

Load [worked checks](references/worked-checks.md) when comparing tail estimates, conditional probabilities or stationary distributions.
