---
name: math-olympiad
description: "Solve or review a contest mathematics problem under its stated restrictions, including exact answers, extremal constructions, and submission-ready proofs."
license: MIT
metadata:
  author: AeonDave
---

# Contest solutions

Find out what earns full marks: an exact value with proof of completeness, every solution of an equation, a sharp bound together with an object attaining it, or a construction satisfying every condition at once. Respect restrictions on calculators and external theorems; check whether citing Zsigmondy, Muirhead or another heavy result without proof is accepted.

## Before solving: fix the reading

Write two or three grammatical readings of the statement (scope of "for all", whether variables may coincide, ℕ with or without 0, "at most" vs "exactly") and flag any reading under which the problem becomes a one-liner. Solve the reading that makes it a real problem and note the easy one as a remark. The [math-olympiad plugin](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/math-olympiad/skills/math-olympiad/SKILL.md) (Apache-2.0; ideas here in our words) reports 50 of 63 "technically correct" solutions in one evaluation solved an unintended easy reading.

## Triage by problem shape

| Shape | First move | Watch for |
|---|---|---|
| Find all n / all f | Small cases by hand or by brute force, then guess the answer set | Checking a candidate is not completeness. Every division, squaring or substitution in the derivation needs its exception case |
| Extremum, "least k such that" | Bound plus a construction attaining it | A supremum may not be attained. The construction must meet every constraint together |
| Symmetric or cyclic inequality | Equality cases first, then SOS, uvw/pqr or the tangent line trick | Cyclic is not symmetric: only "a is the maximum" may be assumed. Degree-6 uvw needs the sign of the w⁶ coefficient |
| Functional equation | Substitute x = y, x = 0 and swaps; prove injectivity or surjectivity; then the candidate | Cauchy over ℝ without a regularity hypothesis has wild solutions |
| Process, game, coloring | Invariant or monovariant; extremal object | An invariant excludes states. Reaching a state needs a construction. An extremal element needs finiteness or well-ordering |
| Divisibility, exponent equations | Orders, LTE, Zsigmondy, a modulus that kills the residues | LTE at p = 2 has its own formula |
| Geometry | Synthetic first; bash (complex, barycentric) when the configuration hangs on one circle or one triangle | Degenerate and order cases. Groebner/Wu certifies only over ℂ and generically |

## Checking a solution

- Look for the first unjustified step, not the final answer. Answer-correct proofs fail step checks at high rates (`math-research-conduct`, `references/proof-failure-modes.md`).
- Brute force over small cases to test the answer set and the extremal construction. Exact arithmetic, a SymPy identity, or an exact SOS Gram matrix can certify an algebraic step. A float search is a lead.
- **One-line step test.** State the key step as a lemma in full generality and try to break it on the smallest case. "A symmetric matrix with positive entries is positive definite" dies on [[1,2],[2,1]] (determinant −3). If the general lemma is false but the instance survives, the proof must name the extra structure the instance has (here, diagonal dominance would do).
- **Numeric-answer contests (AIME style).** Run several independent attempts with different methods, take the majority answer, and when the vote is split or narrow substitute the top two candidates back into every condition of the statement before answering.
- **Huge recurrences.** Never evaluate a doubly exponential sequence exactly; reduce mod 2^m (or p^m), or track a valuation, and prove the periodicity or the valuation pattern you observe. For a₀ = 1, aₙ₊₁ = aₙ² + 1, the parity alternates, so v₂(aₙ) = 1 for every odd n:

  ```python
  a, M, exact = 1, 2**64, [1]
  for _ in range(6):
      exact.append(exact[-1] ** 2 + 1)
  for n in range(1, 10**5):
      a = (a * a + 1) % M
      assert (a % 4 == 2) == (n % 2 == 1) and (a % 2 == 1) == (n % 2 == 0)
      if n < 7:
          assert a == exact[n] % M
  ```

- A Lean-checked solution certifies its formal statement. Compare that statement with the official wording: answer set, domain, ℕ including 0. `math-lean-formalization` owns the workflow. `nlinarith` with the right squares closes many olympiad inequalities.
- When marking, separate an error in an auxiliary claim from its effect on the final answer. On an unfinished problem, state the exact point reached; do not assign an unofficial score.

## Load on demand

- Load [tactical-choices.md](references/tactical-choices.md) when the first approach stalls: a bound that is loose, an invariant to find, a construction family, an induction that almost closes, an analytic shortcut to check.
- Load [resources-and-benchmarks.md](references/resources-and-benchmarks.md) to locate a problem in an archive (IMO, shortlists, AoPS, Kalva copy), to get the exact hypotheses of SOS, uvw, pqr, the tangent line trick, LTE, Zsigmondy and the bashing systems with discriminating examples, or to judge an AI-produced or benchmark solution (IMO 2025 and 2026 results, miniF2F statement errors).
- Load [submission.md](references/submission.md) when the solution must be written up for submission as text, TeX or PDF.

Siblings, optional: `math-euclidean-geometry` (synthetic, coordinate and automated proofs), `math-number-theory`, `math-combinatorics`, `math-real-analysis` (inequality machinery), `math-proof-solo` (a lemma that outgrows contest scope), `math-research` (an open-ended variant).
