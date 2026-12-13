# Decidability: theories, problems, tools

Classify the question first: a *theory* (all first-order sentences true in a structure), a *problem* (a class of finite inputs such as recurrences or tile sets), or a *program property*. A decidable theory gives an algorithm for every sentence in its language; adding one symbol (multiplication to Presburger, a predicate for Z to the reals) can destroy it.

## Decidable theories

| Theory | Status and cost | What it settles in practice | Source |
|---|---|---|---|
| Presburger, Th(Z,+,<) | Decidable (Presburger 1929). Any decision procedure needs 2^(2^(cn)) time on some inputs (Fischer–Rabin 1974); Oppen's bound is triply exponential; exact class: alternating time 2^(2^(n^O(1))) with n alternations (Berman 1980). The Σ_{i+1} fragment is Σ_i^EXP-complete (Haase 2014). One existential block can be eliminated in singly exponential time (2024) | Frobenius numbers, periodicity, any statement about linear inequalities, congruences and quantifiers over Z | [Wikipedia summary with citations](https://en.wikipedia.org/wiki/Presburger_arithmetic); [Haase, arXiv 1401.5266](https://arxiv.org/abs/1401.5266); [arXiv 2405.01183](https://arxiv.org/abs/2405.01183) |
| Real closed fields, Th(R,+,·,<) | Decidable with QE (Tarski). CAD is doubly exponential in the number of variables and this is unavoidable for QE in general (Davenport–Heintz 1988) | Polynomial inequalities with quantifiers over R; machinery and tools in `math-algebraic-geometry` | `math-algebraic-geometry` real reference |
| (R, exp) | Given **real Schanuel**, use [Berarducci–Gallinaro, Def. 4.5 and Thm 14.4](https://arxiv.org/pdf/2603.08365v3#page=31). Enumerate proofs of a sentence and its negation from ordered fields, definable completeness with parameters, exp′=exp and exp(0)=1 | Completeness makes one search terminate. This supplies no practical complexity bound or decision procedure with arbitrary named real parameters | [December 2026 deduction from complex Schanuel](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Schanuels-conjecture-December-11-2026/build/main.tex#L344-L376). Decidability itself is [outside the Comparator targets](https://github.com/openai/math/blob/0a7d702ba75d/lean/docs/382.md#L24) |
| ACF_p for fixed p (incl. C) | Complete, decidable, QE (Chevalley–Tarski) | Lefschetz principle: a sentence holds in C iff it holds in ACF_p for all sufficiently large p (and iff for infinitely many p) | template: [Ax–Grothendieck](https://en.wikipedia.org/wiki/Ax%E2%80%93Grothendieck_theorem) |
| Th of all finite fields; pseudo-finite fields | Decidable (Ax 1968, *Ann. Math.* 88, 239–271); pseudo-finite = infinite model of that theory; non-principal ultraproducts of F_p are pseudo-finite | Statements "for all sufficiently large q, every F_q satisfies φ" are decidable; transfer from F_p to characteristic 0 | [Pseudo-finite field](https://en.wikipedia.org/wiki/Pseudo-finite_field) |
| Q_p, henselian valued fields | Ax–Kochen–Ershov (1965–66): in residue characteristic 0 the theory is determined by residue field and value group; Th(Q_p) decidable for each p | Ax–Kochen: for fixed degree d, forms in > d² variables have nontrivial Q_p-zeros for all but finitely many p; the exceptional set is genuinely nonempty in general (Terjanian's quartic over Q_2). Finitely ramified mixed characteristic needs enriched residue structure (2023) | [AKE lecture notes, arXiv 2309.14469](https://arxiv.org/abs/2309.14469); [arXiv 2305.12145](https://arxiv.org/abs/2305.12145) |
| Skolem arithmetic, Th(N,·) | Decidable (Mostowski 1952, via Feferman–Vaught); triply exponential space upper bound (Ferrante–Rackoff 1979); quantifier-free satisfiability in NP (Grädel 1989) | Multiplicative statements without addition | [Skolem arithmetic](https://en.wikipedia.org/wiki/Skolem_arithmetic) |
| S1S, S2S (MSO of ω and of the binary tree) | Decidable (Büchi; Rabin 1969), non-elementary | Properties of automatic sequences, regular tree properties; MSO of the grid Z² is undecidable (tilings) | Rabin, *Trans. AMS* 141 (1969) |
| Abelian groups | Decidable (Szmielew 1955) | Contrast with groups below | [list of decidable theories](https://en.wikipedia.org/wiki/Decidability_(logic)) |

## Undecidable theories and problems

- Double proof search needs two separate properties. **Th(ℕ,+,·)** is complete by truth in the standard model, but its sentences are not computably enumerable. Any consistent computably axiomatized extension of Robinson’s Q is incomplete and undecidable ([Theorems 17–23](https://www.columbia.edu/~jc4345/Overview%20of%20Incompleteness%20Undecidability%20and%20Undefinability.pdf#page=9)).
- **Th(Q, +, ·)**: undecidable, because Z is first-order definable in Q (J. Robinson 1949). This does *not* settle Hilbert's tenth problem over Q (existential sentences only): the classical question is open; for its status, including an October 2026 preprint claiming undecidability, and the rings-of-integers theorems, use `math-number-theory` (Diophantine reference).
- **Hilbert's tenth over Z**: undecidable (MRDP 1970). Every recursively enumerable set is Diophantine, so "is this Diophantine family solvable" is as hard as halting; restrict the family before searching for an algorithm.
- **Theory of groups**: undecidable (Tarski 1953); word, conjugacy and isomorphism problems of finite presentations: `math-group-theory` (infinite groups reference).
- **Rice's theorem**: every nontrivial property of the partial function computed by a program is undecidable. Any question "does this algorithm/program always ... " about *arbitrary* programs is undecidable; get decidability only by restricting the program class (loops with linear updates reduce to linear-recurrence problems below; finite-state systems to automata).

## Linear recurrences (status as of 2026-12; recheck)

| Problem | Decided for | Conditional / open | Source |
|---|---|---|---|
| Skolem (does u_n = 0 for some n?) | Order ≤ 4 (Mignotte–Shorey–Tijdeman 1984, Vereshchagin 1985), via Baker; constants are too large to run. Order ≤ 4 is in coRP (2025). Reversible LRS of order ≤ 7 unconditional (2022) | Order 5 uses the Skolem Conjecture. For the simple case separate the two termination assumptions below. The large-zeros approach is conditional | [Bilu–Luca–Nieuwveld–Ouaknine–Purser–Worrell, arXiv 2204.13417, Thm 3, Thm 13, §1](https://arxiv.org/abs/2204.13417); [arXiv 2507.11234](https://arxiv.org/abs/2507.11234); [arXiv 2501.16290](https://arxiv.org/abs/2501.16290); [arXiv 2607.15510](https://arxiv.org/abs/2607.15510) |
| [Positivity](https://arxiv.org/pdf/1307.2779#page=5) (all u_n ≥ 0) and ultimate positivity (eventually ≥ 0) | Order ≤ 5 (Ouaknine–Worrell 2014); simple LRS of order ≤ 9 | Order 6 would entail breakthroughs on Diophantine approximation of transcendental numbers (Lagrange constants): a hardness barrier, not an undecidability proof | [arXiv 1307.2779](https://arxiv.org/abs/1307.2779); [arXiv 1309.1550](https://arxiv.org/abs/1309.1550) |

### Which obstruction remains after a logarithm theorem

For a rational linear recurrence, split off any finite transient and separate root-of-unity quotients into progressions before invoking [Bilu et al., Props. 7–8, Eq. (7), Remark 9](https://arxiv.org/pdf/2204.13417#page=9). Detect identically zero subsequences first. For `u_n=1−(−1)^n` no step M isolates the zero at 0 since `u_{2M}=0` for every M.

- On a nonzero nondegenerate two-sided subsequence translated to put a known zero at 0, the local step seeks M with `u_{Mn} ≠ 0` for n ≠ 0. The first formally nonzero coefficient polynomial in independent p-adic logs of characteristic roots must evaluate nontrivially for its valuation search to stop. The [December 2026 logarithm result](https://github.com/openai/math/blob/0a7d702ba75d/preprints/The-conjectures-of-Leopoldt-and-Gross-Kuzmin-December-11-2026/build/main.tex#L205-L219) supplies exactly this implication for **algebraic** inputs with Q-linearly independent logs. Dropping algebraicity fails for `α=exp_p(p)` at odd p, since its log is p.
- Excluding zeros on the other progressions still needs the two-sided local-global principle for guaranteed termination of this simple-recurrence algorithm ([Thm 13](https://arxiv.org/pdf/2204.13417#page=11)). On a completed run check the progression partition, the isolated zeros and their valuation bounds, and the zero-free modular orbits (denominators invertible). This verifies that instance independently of the termination conjectures.

## Tilings

- **Domino problem** (does a finite Wang tile set tile the plane?) is undecidable (Berger 1966), because aperiodic sets exist. The minimum aperiodic Wang set has 11 tiles and 4 colours, and no smaller set is aperiodic (Jeandel–Rao, [arXiv 1506.06492](https://arxiv.org/abs/1506.06492)).
- **Monotiles by translation**: decidable in Z² (Bhattacharya); undecidable in Z^d for d ≥ 3 and in Z² × G₀ (Greenfeld–Tao, [arXiv 2309.09504](https://arxiv.org/abs/2309.09504)). The periodic tiling conjecture is false in high dimension ([arXiv 2211.15847](https://arxiv.org/abs/2211.15847)). An aperiodic monotile in the plane, allowing rotations and reflections: [arXiv 2303.10798](https://arxiv.org/abs/2303.10798) (2023).
- To prove a new problem undecidable, reduce from the domino problem, Post correspondence, Hilbert's tenth or halting; give a total computable map and both directions.

## Tools that decide

| Tool | Decides | Default trust |
|---|---|---|
| Z3 (5.0, Python `z3-solver`) | QF linear integer/real arithmetic; quantified linear arithmetic (observed on alternating Presburger sentences); QF nonlinear real (NLSAT); bit-vectors, arrays, datatypes in their QF fragments | Nonlinear integer arithmetic is undecidable and the [Z3 guide](https://microsoft.github.io/z3guide/docs/theories/Arithmetic) states nonlinear real problems may return `unknown` or loop: always set a timeout. Quantifiers with uninterpreted functions use incomplete instantiation (MBQI/E-matching) |
| Walnut 6 | First-order sentences over (N,+) with k-automatic (and Fibonacci/Ostrowski-automatic) sequences: Büchi arithmetic | Answer TRUE/FALSE comes with the computed automaton; it is a decision procedure, not a heuristic. Commands `def`/`eval` ([README](https://github.com/firetto/Walnut), [Mousavi, arXiv 1603.06017](https://arxiv.org/abs/1603.06017)); doc-verified only |
| Lean / Rocq `omega` | Presburger goals over Int and Nat | Kernel-checked proof term |
| QEPCAD B, Mathematica `Reduce`, Redlog | Real QE | See `math-algebraic-geometry` |

Discriminating check: the same syntax is decided differently in different theories, and Presburger handles alternation that a bounded search cannot.

```python
from z3 import Int, Real, Ints, ForAll, Exists, Implies, And, Not, Solver, sat, unsat
def check(f):
    s = Solver(); s.set("timeout", 5000); s.add(f); return s.check(), s
n, a, b = Ints("n a b")
rep = lambda t: Exists([a, b], And(a >= 0, b >= 0, t == 3*a + 7*b))
r1, _ = check(Not(ForAll([n], Implies(n >= 12, rep(n)))))   # every n >= 12 is 3a+7b
r2, _ = check(rep(11))                                        # 11 is not
assert (r1, r2) == (unsat, unsat), (r1, r2)                   # Frobenius number of {3,7} is 11, proved
x, y = Int("x"), Real("y")
r3, _ = check(Not(Implies(x > 0, x >= 1)))                    # valid over Z
r4, s4 = check(Not(Implies(y > 0, y >= 1)))                   # refuted over R
assert r3 == unsat and r4 == sat
print(r1, r2, r3, r4, s4.model())                             # unsat unsat unsat sat [y = 1/2]
```

On x³ + y³ = z³ with positive integer variables, Z3 5.0 returned `unknown` with `reason_unknown() == "timeout"` after 3 s: nonlinear integer arithmetic gives no verdict either way.
