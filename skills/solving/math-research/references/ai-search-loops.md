# Run a learned or LLM-driven search for a construction

These loops produce witnesses: an object, or a program that generates objects, scored by code. They yield one-sided bounds and counterexamples. They do not prove optimality or impossibility, and a score is not a certificate.

## Decide whether the method fits

Use a loop when all of these hold; otherwise use the classical route in [finite search](finite-search.md).

- The claim is "there exists an object with value at least v" and the object can be saved and re-checked independently of the search.
- A cheap, reproducible scorer gives partial credit, so small improvements are visible. The AlphaEvolve mathematics study reports this as a favourable regime, not a requirement for every construction. [Georgiev, Gómez-Serrano, Tao, Wagner 2025, §1.6](https://arxiv.org/abs/2511.02864)
- The answer is plausibly "within reach of current mathematics" but tedious to find. The same authors: for problems needing "genuinely new, deep insights" the tool "is likely not the right tool" (§4).
- A family of related instances (several n, d) is available; running them in one experiment improved results (§4).

Expect rediscovery more often than improvement. On 50+ problems the first AlphaEvolve report matched the best known construction in about 75% and improved it in about 20% [Novikov et al. 2025, §3.2](https://arxiv.org/abs/2506.13131); the later 67-problem study lists the failures as well.

## Choose what is searched

| Searched | Use when | Documented behaviour |
|---|---|---|
| The object, by a policy network (deep cross-entropy) | Small discrete objects built as a word, such as graphs on about 20 vertices; reward only at the end | Refuted several spectral graph conjectures, one at n = 19 after hours on a PC. For another the network's best graph was a near miss whose structure, scaled up by hand, gave the 203-vertex counterexample. The same paper found two counterexamples with LP solvers. [Wagner 2021](https://arxiv.org/abs/2104.14516) |
| The object, by local search seeded from a small transformer (PatternBoost) | A good local search exists and good objects share global structure | Alternates local search with training on the best results. Local search alone was worse; the transformer loop without local search was "disastrously bad" (48 edges against about 66 on the triangle-free example). Tokenization changed results. Produced an 81-edge diameter-6 spanning subgraph of the 6-cube against a conjectured minimum of 82. [Charton, Ellenberg, Wagner, Williamson 2024](https://arxiv.org/abs/2411.00566) |
| One priority function inside a fixed skeleton (FunSearch) | The optimum has a short description; a greedy skeleton is known | Typical usage: millions of samples from a small LLM; evaluation on one CPU takes about 20 minutes or less [Novikov et al., Table 1](https://arxiv.org/abs/2506.13131). The output can itself explain the construction: a program yielded a cap set of size 512 in dimension 8 [Romera-Paredes et al., Fig. 3](https://doi.org/10.1038/s41586-023-06924-6). |
| A whole program that directly builds the object (AlphaEvolve-style) | Structured optimum; interpretability wanted | Thousands of samples, stronger LLMs help, evaluation cascade from cheap to expensive tests. [Novikov et al. §2.4, Table 1](https://arxiv.org/abs/2506.13131) |
| A search heuristic with a fixed time budget ("search mode") | The optimum has no short description; scoring is cheap | Each LLM call buys a large cheap computation, and each heuristic is scored on how far it improves the current best object. Asking for the construction directly did much worse than search mode. [Georgiev et al. §1.3, §4](https://arxiv.org/abs/2511.02864) |
| A program valid for every n ("generalizer mode") | A formula or family is the goal | Score across a range of n. Showing only small-n solutions generalised better than showing more data (§1.4, §4). The output is a conjecture until proved for all n. |

Open implementations, checked on GitHub in December 2026: [OpenEvolve](https://github.com/algorithmicsuperintelligence/openevolve) and [ShinkaEvolve](https://github.com/SakanaAI/ShinkaEvolve) (both Apache-2.0, commits that month); [CodeEvolve](https://github.com/inter-science/codeevolve) and [LLM4AD](https://github.com/Optima-CityU/LLM4AD) (active in late 2026). AlphaEvolve itself is not released; [alphaevolve_results](https://github.com/google-deepmind/alphaevolve_results) holds the improved objects with verification code, and the [repository of problems](https://github.com/google-deepmind/alphaevolve_repository_of_problems) holds the 2025 study's constructions. The [FunSearch repository](https://github.com/google-deepmind/funsearch) (last commit February 2024) omits the LLM, sandbox and distributed runner. PatternBoost code is [transformers_math_experiments](https://github.com/zawagner22/transformers_math_experiments) (last default-branch commit October 2024); the [cross-entropy implementation](https://github.com/zawagner22/cross-entropy-for-combinatorics) last had a default-branch commit in October 2021.

## Design the evaluator as the adversary's target

The search optimises the scorer, not the mathematics. Documented exploits from the AlphaEvolve study:

| Exploit | What happened | Repair |
|---|---|---|
| Discretised global constraint | A global constraint such as positivity was approximated by discrete tests ("leaky verifier", §4) | Exact or interval check of the continuous constraint on the final object |
| Quadrature inside the score | Free-form functions exploited the numerical integration and "got impossibly high scores" (autocorrelation section) | Restrict to a class with exact integrals, such as step functions with fixed breakpoints |
| Ill-conditioned geometry | Near-parallel cylinders exploited rounding (Problem 6.54) | Require the closest-approach points to lie in the prescribed cube; verify distances with enclosures |
| Degenerate optimum | Points pushed very close or very far apart to game a ratio; near-constant graphons give trivial equality in Sidorenko | Normalize the polygon diameter and score the worst vertex relative to the minimum side length; penalize near-constant graphons |
| Unreliable judge | A cheap LLM used inside the scorer gave exploitable answers (§4, and the closing section on evolved code that calls LLMs) | Keep LLM judgement out of the acceptance path |

Rules that follow:

1. Keep two tiers. A fast floating-point scorer guides the search; a slow exact verifier (rational or interval arithmetic) decides acceptance. The study ran both for an uncertainty-principle constant (Problem 6.11).
2. A score beyond a proved bound for the same problem and conventions falsifies the evaluator's score or feasibility check. Encode those bounds as assertions.
3. Prefer a continuous violation measure to a count. For touching cylinders a distance-based loss beat counting contacts (§4).
4. Save the object, not the score. Re-verify it in a fresh process with code that shares nothing with the generator.
5. Fix seeds and time budgets, and log failed and timed-out candidates; a score that depends on machine load is not reproducible.

Freeze the evaluator for the length of a comparison. When a candidate fails, log the rejection; editing the checker until a candidate passes restarts the comparison and voids earlier scores. For an object small enough to write down, have the model emit it as data (JSON, a list of integers) and parse it with a fixed verifier, instead of evolving code that computes and scores its own output.

## Beat the baselines at equal compute

Compare against the loop's own seed program with random restarts and the strongest relevant baseline: an exact method (SAT, ILP or CP-SAT) on sizes where it certifies optimality; simulated annealing or tabu search for discrete search; gradient or basin-hopping for continuous search. Use the same verifier and compare verified value at stated wall time, CPU budget and API cost; a classical baseline need not buy LLM calls.

- For an autoconvolution constant, a quick AlphaEvolve run gave 0.8962; Boyer and Li then reached 0.901564 with gradient methods; a longer AlphaEvolve run that itself adopted gradient steps reached 0.961 (Georgiev et al., Problem 6.3). Start the loop from the strongest classical method, not from scratch.
- On the first autocorrelation problem the cheapest model over many runs was the most cost-effective; on Nikodym sets it failed to find the elaborate constructions (§3.2). Budget by problem, not by habit.

## Convert a float-found object into a certified one

1. **Snap to structure.** Round to integers, half-integers or small rationals when the problem is exact; AlphaEvolve's tensor decompositions were rounded "to the nearest integer or the nearest half-integer" and then checked (Novikov et al. §3.1). For algebraic coordinates use the integer-relation tools in [discovery from data](discovery-from-data.md).
2. **Recompute exactly.** Evaluate every constraint and the objective on the snapped object with rational arithmetic. Claim the exact value, which may be below the float score.
3. **If nothing snaps and there is slack,** move to a nearby rational point strictly inside the feasible region and recompute.
4. **If the object is isolated and irrational,** prove existence near the float solution with interval Newton or Krawczyk. For seven touching cylinders, a loss of order 10⁻²³ was described as "a stage at which one could apply similar techniques" for a rigorous proof, not as a proof (Georgiev et al., Problem 6.54).

```python
from fractions import Fraction as F
from itertools import combinations

pts = [(0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (1.0, 1.0), (0.5000001, 0.4999999)]  # search output
P = [tuple(F(c).limit_denominator(10**6) for c in p) for p in pts]
assert all(0 <= c <= 1 for p in P for c in p)                 # exact feasibility
d2 = min((a[0] - b[0])**2 + (a[1] - b[1])**2 for a, b in combinations(P, 2))
assert len(P) == 5 and len(set(P)) == 5
assert d2 == F(1, 2)
```

The certified statement is about `P`: five points in the unit square with minimum squared distance exactly 1/2.

## What did not work

- Counterexample hunts for Sendov-type conjectures, Sidorenko's conjecture and a matrix-norm conjecture found none; that is weak evidence for the conjectures and no proof (Georgiev et al., §6, problem families 9, 11 and 28).
- No record improved for Heilbronn in the unit square; about 60 volume-maximising point sets were matched, none improved.
- Difference bases improved only after the correct Singer difference-set code was supplied by hand. For a sum–difference constant the run reached about 1.21 where a simplex construction gives 1.2715.
- Imposing a hand-written transformation set on the loop restricted it and did poorly.
- Deep Q-learning trained too slowly under end-of-episode reward, which is why the 2021 work used the cross-entropy method.

## Claim a result

State the object, the exact verified value, the verifier, the compute and model used, the baselines, and the date. Check the current record first: the [optimization constants table](https://teorth.github.io/optimizationproblems/) lists best bounds and marks minimally verified ones with an asterisk; then run the novelty protocol in `math-research-conduct`. For generalizer mode, label the unproved formula "conjecture" and report the exact tested set of n separately; use "numerical evidence up to N" only for tests covering the stated range.
