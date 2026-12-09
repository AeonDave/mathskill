---
name: mathematical-modeling
description: "Formulate, identify and validate a mathematical model. Distinguish observations that discriminate mechanisms from fits that admit incompatible explanations."
license: MIT
metadata:
  author: AeonDave
  topic-source: "https://skilldb.dev/skills/mathematics-skills/mathematical-modeling"
---

# Mathematical Modeling

## Choose the measurement that can identify the model

- Specify observable outputs, latent states, units, initial conditions, forcing and plausible regimes. Decide whether stochastic variability belongs to the dynamics, observation process or both. Write conservation laws or exclusion constraints before fitting. State which approximation would fail at the edge of the regime.
- Form the dimension matrix and compute its rank r. With n quantities there are n−r independent dimensionless groups under the usual dimensional-homogeneity assumptions. Derive which groups can control the response, then design comparisons that vary them independently. Scaling alone cannot identify the unknown dimensionless function.
- Match a mechanism to observations: saturation vs exponential growth, coupled populations vs external forcing, compartment transitions vs observation lag, diffusion vs advection or diffusion plus reaction. For network processes check direction, weights and normalization. Time-homogeneous well-mixed assumptions can erase important heterogeneity.
- Assess structural and practical identifiability separately. If data see kx with both k and the scale of x unknown, increasing sample count at the same measurement settings does not separate them. Seek an additional calibration or perturbation. Residual shape, sensitivity columns and profile likelihood can expose confounding even with a good fit.
- Choose local derivatives for questions about small boundary-respecting perturbations and global methods for parameter interactions across a distribution. For Monte Carlo distinguish sampling uncertainty from model error. Check variance reduction against an analytic or high-precision reference and compare estimators at equal computational cost.
- Validate on held-out times, experiments or regimes chosen for the proposed use. Preserve temporal or group dependence in splits. Report predictions in units, ranges of validity, uncertainty, alternative mechanisms consistent with the data, and an observation that could separate them.
- For MCMC check whether the transition preserves the target, whether the accessible states communicate and whether the chain explores relevant modes. Use multiple dispersed starts and an effective sample size for the observable of interest. For network or compartment dynamics, specify how contact and observation rates scale before interpreting a threshold. A parameter that changes prevalence cannot in general be identified from growth rate alone.

Load [worked checks](references/worked-checks.md) when checking identifiability, dimensional scaling or fit against a second regime.
