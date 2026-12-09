---
name: math-lattice-cryptanalysis
description: "Assess whether lattice reduction supports a cryptanalytic claim about bounded unknowns or a concrete security estimate for lattice parameters."
license: MIT
metadata:
  author: AeonDave
---

# Lattice cryptanalysis

Choose the mathematical claim before the reducer. “There is a short vector,” “the intended vector is distinguished,” and “this algorithm will return it within budget” require different evidence.

| What is given? | Model to examine | First distinction |
|---|---|---|
| A small root or a partially known RSA quantity | Weighted polynomial coefficient lattice | An integer zero, a root modulo the whole modulus, and a root modulo a large unknown divisor have different bounds. Record the signed box and the divisor-size guarantee. |
| Partial or biased nonces, truncated states, a linear relation with small unknowns | Hidden-number or bounded-error congruences; closest vector to a target coset | Exact intervals justify a box; bias only gives a likelihood. Separate a membership witness from uniqueness. |
| Noisy linear samples | LWE: primal embedding/decoding or dual distinguishing | Record the sample cap, error and secret laws. A distinguisher is not a recovered secret. |
| Noisy multiples of a common divisor | Approximate GCD | Is even one multiple exact? Do not take a gcd of noisy observations and interpret 1 as absence. |
| A binary selection with known sum | Low-density subset sum | An almost-all result with a shortest-vector oracle is not an LLL success threshold. |
| A short polynomial pair or short homogeneous modular relation | NTRU or SIS | Retain ring, norm, length bound and nonzero requirement. Rotations of a short vector may be equally short. |

**Trust flags.** The Gaussian heuristic predicts a length scale from volume, not a lower bound. The geometric series assumption (GSA) models a reduced basis profile, not a measured profile. In multivariate Coppersmith, independent coefficient rows need not give independent polynomial equations isolating the root. No short vector found within a reduction budget is not a proof of absence. Report the exact witness, the theorem with its hypotheses, or the model with its assumptions; do not substitute one for another.

- Load [Reduction in practice](references/reduction-in-practice.md) when choosing a reducer, auditing an embedding or predicting the block size.
- Load [Small roots and RSA](references/coppersmith-and-rsa.md) when the inference turns on a root bound, its modulus or elimination, or a univariate recovery must be checked end to end.
- Load [Hidden numbers and knapsacks](references/hidden-number-and-knapsack.md) when deciding what leakage identifies, how many samples a result needs, or whether an oracle threshold applies.
- Load [Concrete lattice security](references/lwe-concrete-security.md) when comparing estimator outputs, structured instances or standards categories.
- Load [Simulators, dimensions for free, and LWE with hints](references/simulators-and-hints.md) when predicting a BKZ profile without running reduction, accounting for side information or leaked coordinates, or understanding the sieve dimension actually costed in an estimate.

Use `math-public-key-cryptanalysis` for RSA/DH triage before a bounded-unknown model exists; `math-elliptic-curve-cryptography` for group or curve properties; `math-post-quantum-cryptography` for scheme selection; `math-number-theory` for ordinary factorization; `sagemath` for writing the attack in Sage (`small_roots` defaults, lattice assembly, the 10.10 API renames).
