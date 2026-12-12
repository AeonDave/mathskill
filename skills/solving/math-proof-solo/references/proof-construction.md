# Construct a proof by statement shape

## Moves by shape

| Shape | Standard move | Check that it worked | Discriminating example |
|---|---|---|---|
| ∀x P(x) | Induction (strong, structural, on a well-founded measure); a generic element; contrapositive with a minimal counterexample | Run the step by hand from the base to the next case. List every earlier case the step cites | n² + n + 41 is prime for 0 ≤ n ≤ 39 and equals 41² at n = 40: forty cases are not a proof |
| ∃x P(x) | Explicit construction; pigeonhole; compactness; averaging or probabilistic method | Every constraint verified on the same witness | The first-moment bound proves R(k,k) > 2^{k/2} (k ≥ 3) with no explicit graph; if the task asks for an object, existence alone fails it |
| A ≤ B | Find the equality cases first, then a chain whose steps are all tight there; an SOS or Positivstellensatz certificate | Evaluate both sides of every link at the equality case and at two other points | AM–GM on terms equal only at a = b, followed by a step tight only at a = 2b, gives a true but non-sharp bound |
| max / min / sup | A bound plus an object attaining it; compactness or a finiteness argument for attainment | The object meets all constraints and attains the value exactly | sup over n of 1 − 1/n is 1 and is never attained: "the maximum" needs proof that it exists |
| Structural: "X has property Q", "X ≅ Y" | An invariant that Q forces; an explicit isomorphism; a structure theorem whose hypotheses you check | To prove non-isomorphism, compute an invariant that differs. Equal invariants decide nothing | C₆ and two disjoint triangles are both 2-regular on 6 vertices but not isomorphic: a degree sequence does not determine a graph |
| Asymptotic, f ~ g, f = O(g) | Isolate the main term; bound the error with explicit dependence on every parameter | Annotate each O with what its constant depends on; test uniformity at the parameter edge | (log n)² > n^{1/10} for every n between e^{1.06} and e^{89.99} ≈ 1.2·10³⁹, yet n^{1/10} wins: numerical growth data mislead (code below) |
| Existence vs construction | Decide which one the statement asks for; for a construction, also give its cost | Ask the proof for its object at the smallest instance | Strategy stealing proves the first player wins Hex on every n×n board but gives no strategy |
| Uniqueness | Take two solutions and show they are equal; contraction; strict convexity | Prove existence separately; uniqueness of a non-existent object is vacuous | y′ = √\|y\|, y(0) = 0 has the solutions y = 0 and y = t²/4 for t ≥ 0: without the Lipschitz condition, uniqueness fails |
| Classification, "find all" | A list; a proof that every object is isomorphic to one on the list; a proof that the listed objects are pairwise distinct | Compare with a database for small cases: SmallGroups (`math-group-theory`), nauty `geng` (`math-graph-theory`), OEIS counts | There are 5 groups of order 8. A list that misses Q₈ fails the database check at once |

Before any move, try to refute the statement on small and degenerate instances (`math-experimental` for guessing, `math-research` (`references/finite-search.md`) for exhaustive search with certificates).

## Turn a stuck attempt into a better lemma

- **Strengthen to make the induction close.** If the step needs more than the hypothesis gives, put the missing information into the statement. Σ_{k≤n} 1/k² < 2 does not induct, since the bound gains nothing per step. Σ_{k≤n} 1/k² ≤ 2 − 1/n does, because the step reduces to 1/(n+1)² ≤ 1/(n(n+1)). Recheck every base case after strengthening (code below).
- **Weaken to find the mechanism.** Prove the special case first: prime n, dimension 2, a bounded parameter, a generic configuration. Then ask which hypothesis the special proof actually used. A special case that needs none of the extra structure usually generalizes directly.
- **Locate the lost information.** Evaluate each link of a failing chain at the conjectured extremal object. The first link that is not tight there lost the information. Replace that step only; keep the rest.
- **Separate a failed lemma from a failed theorem.** A counterexample to an intermediate lemma often leaves the theorem intact. Weaken the lemma to exactly what the next step consumes, with the quantifiers and constant dependence written out.
- **Minimal counterexample.** Assume a counterexample minimal in a well-ordered measure and build a smaller one. The measure must be well-ordered (ℕ-valued, finite set) and the smaller object must satisfy every hypothesis.
- **Change the representation.** Generating function, matrix, graph, polynomial identity, or a group action. Then apply the matching tool: coefficient extraction, spectrum, extremal graph theory, Nullstellensatz, Burnside. `math-research` (`references/proof-strategies.md`) owns the wider catalogue of reductions.

```python
from sympy import symbols, simplify, Rational
from fractions import Fraction
n = symbols('n', positive=True, integer=True)
step = (2 - 1/n + 1/(n+1)**2) - (2 - 1/(n+1))    # strengthened step: must be <= 0
assert simplify(step + 1/(n*(n+1)**2)) == 0     # step = -1/(n(n+1)^2) < 0
s = Fraction(0)
for k in range(1, 200):
    s += Fraction(1, k*k)
    assert s <= 2 - Fraction(1, k)               # base case k = 1 holds with equality
# growth data mislead: (log n)^2 > n^(1/10) on a huge but finite range
from mpmath import mp, log, findroot, exp
mp.dps = 30
L2 = findroot(lambda L: 2*log(L) - L/10, 90)
assert 89.99 < L2 < 90.0 and exp(L2) > 10**39
```

## Hand a step to a solver or to Lean: what comes back

| Tool | Returns | What it certifies | Upgrade |
|---|---|---|---|
| CAS identity (`simplify(lhs - rhs) == 0`) | Simplified zero | Check domains on the original expressions, including missing branches | For rational functions, preserve denominator guards and prove the cleared numerator is the zero polynomial over the intended coefficient field |
| Z3 on nonlinear real arithmetic | `unsat` for the negation | A decision trusted to Z3's implementation, with no checkable certificate | An exact SOS identity; Lean `nlinarith` |
| SAT solver on a finite case split | UNSAT with a DRAT proof | Checked by `drat-trim` for that encoding only | Prove that the encoding is faithful and the case split covers everything |
| Lean 4 + mathlib | A kernel-checked proof | The formal statement, under the printed axioms | Have someone other than the prover write the statement; `math-lean-formalization` |

For a/b + b/a ≥ 2, two different modelling errors survive a naïve solver check. [SMT-LIB Reals, notes on /](https://smt-lib.org/theories-Reals.shtml) makes division total with unspecified values at zero. Excluding zero still allows opposite signs. Pin each failure explicitly so the test is independent of model choice.

```python
import z3
a,b,u,v = z3.Reals("a b u v")
def possible(*constraints):
    s = z3.Solver()
    s.add(*constraints)
    return s.check()

assert possible(a == 0, b == 0, a/b + b/a < 2) == z3.sat
assert possible(a == 1, b == -1, a/b + b/a < 2) == z3.sat
assert possible(a*b > 0, b*u == a, a*v == b, u+v < 2) == z3.unsat
```

For quantifier-free counterexample search on the ordinary domain, replace each defined quotient x/y by a fresh z with y ≠ 0 and yz = x. Guard these constraints by the branch on which the quotient is used. Here (a/b + b/a − 2) = (a−b)²/(ab), so ab > 0 discharges both obligations. The undecidability reduction of [Jovanović, Lemmas 1–2](https://arxiv.org/pdf/2605.26181) uses quantification over inputs to division by zero.

A Lean recipe for the same inequality type, run in Lean 4.37.0-rc2 with mathlib (2026-12-09). `nlinarith` succeeds once given the squares that form the SOS certificate:

```lean
import Mathlib

theorem amgm2 (a b : ℝ) : 2 * a * b ≤ a ^ 2 + b ^ 2 := by
  nlinarith [sq_nonneg (a - b)]
#print axioms amgm2
-- 'amgm2' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Formalize the critical lemma, not the whole proof, when one step carries the risk. Check that its Lean statement has the same domain (ℕ subtraction truncates, `x / 0 = 0`), quantifier order and side conditions as the informal step.

## Output contract

1. **Statement**: exact, with domains, quantifier order, conventions (0 ∈ ℕ?), and every reading kept separate where the original is ambiguous.
2. **Proof**: numbered lemmas. Each cites only lower-numbered lemmas and external results; each case split is named and closed.
3. **Dependencies**: every external theorem with a locator (paper, theorem number) and the line where its hypotheses are checked. Every computation with its script, version and output, or its certificate and checker.
4. **Claim status**: one label from the `math-research-conduct` handoff table (proved in text, formally verified, computer-verified with certificate, conditional on H, heuristic, numerical evidence up to N, conjecture, `claimed, unverified`). Give the first unproved implication if the proof is incomplete.

Run the proof-failure-mode tests (`math-research-conduct`, `references/proof-failure-modes.md`) before assigning "proved in text". A proof written up as a document goes through `math-research-paper` (LaTeX source plus built PDF).
