# Test a written proof for the defects it is likely to have

When auditing a model-written proof, separate mathematical validity from evidence about how often reviewers catch errors:

- Models "almost always claimed to have solved" problems they had not. The commonest first error was flawed logic: unjustified steps, and crucial steps dismissed as trivial. Models also generalised from one chosen example, and one invented references for a lemma. LLM graders inflated scores by a factor of up to 22. [Petrov et al., USAMO 2025 study, §4.2, §4.3, App. C.4–C.5](https://arxiv.org/abs/2503.21934)
- On BrokenMath, GPT-5 had the lowest measured sycophancy rate (28.5% across proof and final-answer tasks). On the proof subset it was 47.2% where GPT-5 had failed the true version versus 20.8% where it had solved it. The study used an LLM judge calibrated against human labels, not expert grading of every response. Weaker models tested became more sycophantic when the false theorem appeared as their own earlier output; in best-of-four selection the LLM judge often preferred false proofs. Selecting by self-reported confidence barely helped in the two Qwen models tested. [BrokenMath v2, §3.2, Tables 1–2, §4.3, §5.1](https://arxiv.org/abs/2510.04721v2)
- On IneqMath's test set, Grok 3 mini went from 71.5% judged correct on the final answer to 6.0% passing both the answer judge and all four step judges: a drop of 65.5 percentage points. [IneqMath, Table 4 and §5.2](https://arxiv.org/abs/2506.07927)

So: try to refute a statement before proving it, whoever supplied it, and hardest when the direct attack is failing. Accept a step only on a check that could have failed: an exact instance, a counterexample search, a checker that sees the statement and the proof but not your reasoning, or a formal proof of a statement someone else formalized.

## Defects and their discriminating tests

| Defect | Test that exposes it |
|---|---|
| **A different or weaker statement was proved.** | Write the theorem the last line actually establishes without looking at the target. Compare domain, quantifier order, strictness, "sufficiently large", parameter dependence and every side condition. Evaluate both statements on an instance where they would differ. A formal proof does not remove this: [Erdős problem 124](https://www.erdosproblems.com/124) has a Lean-checked proof of the reading with all powers allowed and no gcd condition, while the Burr–Erdős–Graham–Li conjecture on the same page restricts the exponents and assumes coprimality. |
| **Quantifier or uniformity slip.** | Annotate each constant with what it depends on, C = C(d, ε). A constant claimed uniform in a variable cannot depend on it. If an estimate is carried through a limit in that variable, check that its error bound survives the limit. Test the same quantifier order with xⁿ → 0 on [0,1), whose supremum is 1 for every n. |
| **A hypothesis is never used.** | List the hypotheses and mark the line that uses each. For an unused one, delete it and look for the standard counterexample to the stronger statement. Either the hypothesis is redundant, which is a result worth stating, or a step is wrong. |
| **The argument proves too much.** | Substitute a sibling object for which the conclusion is false or open and check which step breaks. A termination argument for 3x+1 that uses nothing specific to 3 also applies to 5x+1, where 13 → 66 → 33 → 166 → 83 → 416 → 208 → 104 → 52 → 26 → 13 never reaches 1. A superlinear time lower bound for 3SAT whose steps give the same bound for 2SAT in the same input model is wrong. For a proof by contradiction, rerun the computation without the assumption being refuted; a contradiction that survives comes from an error. [Tao, be sceptical of your own work](https://terrytao.wordpress.com/career-advice/be-sceptical-of-your-own-work/) · [Aaronson, signs 3 and 4](https://scottaaronson.blog/?p=304) |
| **A lemma or citation is invented or used outside its scope.** | Open the source before the step counts ([source check](source-check.md)). Match every hypothesis: compact, finite, abelian, Noetherian, characteristic, algebraically closed, effective or ineffective constant, one direction or both, asymptotic or for all n. A "well-known lemma" with no locator remains unproved unless you prove it; a numerical instance can refute it but cannot fill the citation gap. Never supply author, year or theorem number from memory. |
| **Circularity.** | Number the lemmas; each proof may cite only lower numbers and external results. For each external result, check that its standard proof does not pass through the target. L'Hôpital's rule for lim sin(x)/x is circular if the sine derivative was derived from that limit. |
| **Invalid "without loss of generality".** | Name the symmetry that justifies it and check it preserves every hypothesis and the conclusion. Two reductions must be achievable simultaneously. a²b + b²c + c²a is cyclic, not symmetric: it is 23 at (1,2,3) and 25 at (3,2,1), so a ≥ b ≥ c cannot be assumed, only that a is the largest. |
| **Hidden degenerate case.** | Find every division, cancellation, inverse, "choose an element", "the maximum", "the smallest prime factor", "the line through P and Q". Evaluate at 0, 1, the empty set, coincident points, the zero vector, equal eigenvalues, characteristic 2, dimension 1. A maximum needs an attainment argument, not just a finite supremum; a statement about all elements of an empty set is vacuous and may be all the proof used. |
| **Illegal interchange of limits.** | Name the theorem licensing each swap of limit, sum, integral, derivative or supremum, and exhibit its dominating function or uniform bound. Test the swap on n·1₍₀,₁⁄ₙ₎, whose integrals are 1 with pointwise limit 0, and on m/(m+n), whose iterated limits are 0 and 1. |
| **Existence passed off as construction.** | Ask the proof for its object at the smallest instance. Extract the witness or a separate construction and cost argument; an averaging proof alone may not supply one. To join an eventual theorem to a finite verification, prove that the verified range reaches the theorem's cutoff. |
| **Inequality direction or sign.** | Evaluate both sides of every displayed inequality at two admissible points and at the claimed equality case. Check each multiplication by a quantity of unknown sign, each reciprocal, each decreasing function, the convexity direction in Jensen, and denominators bounded from the wrong side. A chain A ≤ B ≥ C proves nothing. |
| **Induction base or range.** | Carry out the step from the base case to the next by hand. At the first application check that every earlier case the step cites is already established, including any off-by-one dependency. |
| **An instance used as a proof.** | Find the first sentence that fixes a specific polynomial, graph or parameter "for concreteness". Every later conclusion inherits that restriction unless generality is restored explicitly. |
| **"Clearly", "similarly", "by symmetry".** | Expand the step under the stated hypotheses; try to break it on an instance before crediting it. |

## Instantiate every lemma

For each lemma, choose the smallest instance where every hypothesis holds non-vacuously and the conclusion is not trivial; compute both sides exactly. Add one mid-sized random instance and one instance violating a single hypothesis. If the conclusion still holds on the violating instance, return to the unused-hypothesis test. A search over small instances also locates a missing hypothesis:

```python
from math import gcd
from sympy import divisor_count

bad = [(m, n) for m in range(1, 30) for n in range(1, 30)
       if divisor_count(m * n) != divisor_count(m) * divisor_count(n)]
assert bad[0] == (2, 2)
assert all(gcd(m, n) > 1 for m, n in bad)
```

The unrestricted claim d(mn) = d(m)d(n) fails at (2, 2). The computed pattern suggests the coprime version; prove it by factoring m and n and multiplying the prime-power divisor counts.

## When the result would settle a famous problem

Before accepting the claim, check whether it implies or is equivalent to a named open problem; `math-research` carries a barrier and hardness triage for this. "Suspiciously short, suspiciously elementary, proves significantly more than the problem asks for, or does not fully utilize the hypotheses" are the listed signs of a misstated or misformalized target. [Erdős problems AI wiki, what to do](https://github.com/teorth/erdosproblems/wiki/What-to-do-when-I-think-I-managed-to-get-AI-to-solve-an-Erd%C5%91s-problem%3F) Then, in order:

1. Confirm the statement is the intended one from the original source, and that it is still open ([source check](source-check.md)).
2. If a barrier applies to the apparent method, identify the exact step not covered by the barrier. If none can be named, audit where the argument first claims more than the barrier permits.
3. Run the proves-too-much test against the nearest false or open sibling, and instantiate every lemma.
4. Give a fresh checker only the statement and the proof, and ask for the first unsupported implication. Judge its objection yourself; an agreeing second model is not confirmation.
5. Where formalization is feasible, have the statement formalized by someone other than the prover, then check the proof and its axioms. [Lean community checklist](https://leanprover-community.github.io/did_you_prove_it.html)

Report an unresolved argument as "claimed, unverified" with the most vulnerable step. Passing these tests does not establish a proof; use the [handoff status labels](../SKILL.md#leave-a-usable-handoff).
