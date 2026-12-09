# Audit the bridge from computation to proof

| What the argument needs | Check that changes its status |
|---|---|
| An identity suggested by samples | If two univariate polynomials over a field each have degree at most d, agreement at d+1 distinct field points proves the identity. For P/Q and R/S, bound the degree of PS−RQ and use enough distinct points where both denominators are nonzero. Retain the original domain exclusions. |
| A finite counterexample | Check each hypothesis and the negated conclusion on the same object with exact arithmetic. For a graph, preserve its adjacency data and check the property independently of the generator. Minimize the witness only while the violation persists. |
| Exhaustive absence | Record, beside the claim, the finite assertion the code actually tests (domain, bounds, filters, early exits). Reject a test whose assertion re-checks the enumerator's own filter: generating only squarefree n and then asserting each n is squarefree tests nothing ([mathbox computation audit](https://github.com/nidrissi/mathbox/blob/main/skills/computation-audit/SKILL.md), MIT; idea only). Attach the coverage argument to the checked exclusions. For a partitioned or symmetry-reduced run use the [finite search protocol](finite-search.md) to reconstruct which objects the certificates cover. |
| A sign or strict numerical inequality | Compute an enclosure with justified error, including input and rounding error. An interval wholly on one side of zero determines the sign. If it straddles zero, refine it or derive a symbolic bound. Extra agreeing digits alone do not certify a sign. |
| A reduction to a solver | Check that the encoding preserves the implication required. Replay a satisfying assignment on the original instance. For unsatisfiability, validate a proof certificate when available and show the encoding covered the original domain. A bound on the encoding can limit the mathematical conclusion. |

## Discover an invariant and test what it rules out

For a recurrence or move T, choose a small space of candidate functions. Substitute an unknown linear combination F into F(Tx)−F(x), expand, and equate coefficients over the chosen field. A sign-changing quantity may instead satisfy F(Tx)+F(x)=0. Always discard the zero solution and ask which states a surviving function actually separates. For a piecewise move the identity must hold on each allowed branch.

For example, T(x,y)=(y,x+y). Starting with F=ax²+bxy+cy², the sign-changing equation yields a+c=0, 2b+2c=0 and a+b+2c=0. Taking (a,b,c)=(1,1,−1) gives F=x²+xy−y². Substitution proves the identity for every integer pair. Consequently |F| is constant along each orbit: (1,1) has |F|=1 and (1,3) has |F|=5, so the latter is unreachable from the former. Equal values are only a necessary condition for reachability. If coefficients were fitted on sample states, repeat the symbolic substitution before using the obstruction.

## If using Lean

Write the informal and formal statements side by side. Check casts, subtraction on naturals, empty types, quantifiers, and hypotheses for vacuity. Compare the negation against a simple model so a weakened translation is detectable. Reuse an existing formal statement only after checking its definitions and status. An entry in Formal Conjectures can be a statement awaiting proof. [Formal Conjectures](https://google-deepmind.github.io/formal-conjectures/)

Use the project's pinned toolchain and imports. Inspect the active goal at the first failing step. Split off a reusable lemma where you can test it in isolation. Build the actual target and run `#print axioms Namespace.theoremName`. Inspect the dependencies of that theorem, including any `sorryAx`, custom axioms, or extra trust introduced by evaluation tactics. Report the exact declaration, toolchain, command, and accepted assumptions. A successful build alone can contain an admitted proof. When formal checking is unavailable, supply the written proof and its unresolved obligations. [Lean proof validation](https://lean-lang.org/doc/reference/latest/ValidatingProofs/) · [Lean project's proof skill](https://github.com/leanprover/skills/blob/main/skills/lean-proof/SKILL.md)
