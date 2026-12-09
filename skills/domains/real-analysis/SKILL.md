---
name: real-analysis
description: "Justify a limiting argument, exchange of operations, integrability or compactness claim, or exhibit a counterexample to its necessary hypotheses."
license: MIT
metadata:
  author: AeonDave
  topic-source: "https://skilldb.dev/skills/mathematics-skills/real-analysis"
---

# Real Analysis

## Identify which quantifiers a limit controls

- Write the order of quantifiers and dependence of constants. Pointwise convergence can assign a different starting index to each x. Uniform convergence requires one for the entire domain. Seek a moving witness x_n where an error stays large. For x^n on [0,1), each fixed x gives x^n→0 while the supremum stays one. [Lebl, pointwise and uniform convergence](https://www.jirka.org/ra/html/sec_puconv.html)
- Choose absolute convergence before rearranging an infinite sum. Comparison, ratio, root, alternating, Dirichlet and Abel tests have different hypotheses and inconclusive boundaries. In a complete metric space a Cauchy sequence converges. Monotonicity plus a finite bound yields a real limit but not its proposed value.
- For compactness in a metric space, sequential compactness suffices. Completeness plus total boundedness is another criterion. Closed and bounded implies compact in finite-dimensional Euclidean space and can fail in infinite-dimensional normed spaces. A continuous function on a compact metric domain is uniformly continuous. Connectedness is preserved by continuous maps, while selecting one point per component requires knowledge of the actual component structure.
- To exchange a limit and an integral, specify the measure and measurable representatives. Nonnegative increasing sequences admit monotone convergence. An integrable common majorant supports dominated convergence under almost-everywhere convergence. Fatou supplies an inequality for nonnegative sequences. On a bounded interval Riemann integrability of a bounded function is equivalent to its discontinuity set having measure zero. A narrow spike can converge pointwise to zero and keep integral one.
- To differentiate a series or a sequence of functions, check adequate control of derivatives in addition to pointwise anchoring. Uniform convergence of the functions alone does not ensure convergence of derivatives. For equality in Lp the objects are equivalence classes modulo null sets. Use Hölder or Minkowski with valid exponents before claiming norm convergence. Neither a fine sample grid nor an Lp bound by itself is a supremum bound.
- For n independent uniform draws from N labels (1≤n≤N), let P₀ be the chance of no repeat, and write log P₀=−n(n−1)/(2N)−R. Integrating x/(1−x) between 0 and each i/N bounds R between B and B/(1−(n−1)/N), with B=n(n−1)(2n−1)/(12N²). This gives a two-sided certificate for a collision threshold. Computing a difference of large log-gamma values can lose its sign. Use the bound or sum log1p(−i/N) with a justified roundoff bound.

Load [worked checks](references/worked-checks.md) when testing a moving witness, an interchange of limits or a uniform remainder.
