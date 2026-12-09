# Entering a field: texts, prerequisites, reading, checkpoints

## Canonical graduate texts by area

Each title checked in zbMATH Open on 2026-12-09 (identifier given). The reason says what the text is the standard source for; read the chapters the target uses, not the book.

| Area | Text | Why this one |
|---|---|---|
| Algebraic geometry | Hartshorne, *Algebraic Geometry*, GTM 52 (1977, [Zbl 0367.14001](https://zbmath.org/?q=an:0367.14001)) | Standard reference numbering for schemes and sheaf cohomology; its exercises are cited in papers |
| Algebraic geometry | Vakil, *The Rising Sea* (Princeton UP 2025; long circulated as free notes) | Builds schemes with exercises that check understanding; gentler entry than Hartshorne |
| Algebraic number theory | Neukirch, *Algebraic Number Theory*, Grundlehren 322 (1999, [Zbl 0956.11021](https://zbmath.org/?q=an:0956.11021)) | Local fields, class field theory and zeta functions in one place |
| Analytic number theory | Iwaniec–Kowalski, *Analytic Number Theory*, AMS Colloq. 53 (2004, [Zbl 1059.11001](https://zbmath.org/?q=an:1059.11001)) | Research-level toolkit: sieves, exponential sums, large sieve, L-functions; the standard citation for these estimates |
| Elliptic curves | Silverman, *The Arithmetic of Elliptic Curves*, GTM 106 (2nd ed. 2009, [Zbl 1194.11005](https://zbmath.org/?q=an:1194.11005)) | Mordell–Weil, heights, local theory; universal reference numbering |
| Modular forms | Diamond–Shurman, *A First Course in Modular Forms*, GTM 228 (2005, [Zbl 1062.11022](https://zbmath.org/?q=an:1062.11022)) | Leads from modular curves to Eichler–Shimura and the modularity statement |
| Algebraic topology | Hatcher, *Algebraic Topology* (2002, [Zbl 1044.55001](https://zbmath.org/?q=an:1044.55001); free online) | Geometric viewpoint and many examples; standard first reference |
| Higher categories | Lurie, *Higher Topos Theory*, Ann. Math. Stud. 170 (2009, [Zbl 1175.18001](https://zbmath.org/?q=an:1175.18001)) | Foundations used by current homotopy theory; read selectively |
| Homological algebra | Weibel, *An Introduction to Homological Algebra* (1994, [Zbl 0797.18001](https://zbmath.org/?q=an:0797.18001)) | Derived functors, spectral sequences, group cohomology with explicit computations |
| Smooth manifolds | Lee, *Introduction to Smooth Manifolds*, GTM 218 (2nd ed. 2013, [Zbl 1258.53002](https://zbmath.org/?q=an:1258.53002)) | Complete and careful; the default reference for foundational differential topology |
| Representation theory | Fulton–Harris, *Representation Theory: A First Course*, GTM 129 (1991, [Zbl 0744.22001](https://zbmath.org/?q=an:0744.22001)) | Learning by worked examples of Lie groups and algebras |
| Additive combinatorics | Tao–Vu, *Additive Combinatorics* (2006, [Zbl 1127.11002](https://zbmath.org/?q=an:1127.11002)) | Fourier, sum-set and structure tools in one book; predates the 2016 polynomial-method and 2023 Kelley–Meka advances |
| Probabilistic combinatorics | Alon–Spencer, *The Probabilistic Method* (4th ed. 2016, [Zbl 1333.05001](https://zbmath.org/?q=an:1333.05001)) | The standard method catalogue with short proofs |
| Graph theory | Diestel, *Graph Theory*, GTM 173 (editions to 2025, [Zbl 1555.05001](https://zbmath.org/?q=an:1555.05001)) | Structural graph theory including graph minors; free electronic edition |
| Boolean functions | O'Donnell, *Analysis of Boolean Functions* (2014, [Zbl 1336.94096](https://zbmath.org/?q=an:1336.94096)) | Fourier analysis on the cube for combinatorics and complexity; free online |
| Complexity | Arora–Barak, *Computational Complexity: A Modern Approach* (2009, [Zbl 1193.68112](https://zbmath.org/?q=an:1193.68112)) | Standard graduate text covering PCP, derandomization and circuit lower bounds |
| Probability | Durrett, *Probability: Theory and Examples* (5th ed. 2019, [Zbl 1440.60001](https://zbmath.org/?q=an:1440.60001)) | Measure-theoretic probability through martingales and Brownian motion |
| Harmonic analysis | Grafakos, *Classical Fourier Analysis*, GTM 249 (3rd ed. 2014, [Zbl 1304.42001](https://zbmath.org/?q=an:1304.42001)); Stein, *Harmonic Analysis* (1993, [Zbl 0821.42001](https://zbmath.org/?q=an:0821.42001)) | Grafakos for complete proofs; Stein for the real-variable research toolkit |
| PDE | Evans, *Partial Differential Equations*, GSM 19 (2nd ed. 2010, [Zbl 1194.35001](https://zbmath.org/?q=an:1194.35001)) | Sobolev spaces, regularity, nonlinear methods; the common reference |
| Ergodic theory | Einsiedler–Ward, *Ergodic Theory with a View towards Number Theory*, GTM 259 (2011, [Zbl 1206.37001](https://zbmath.org/?q=an:1206.37001)) | Leads to Furstenberg's multiple recurrence and homogeneous dynamics |
| Model theory | Marker, *Model Theory: An Introduction*, GTM 217 (2002, [Zbl 1003.03034](https://zbmath.org/?q=an:1003.03034)) | Gets to o-minimality and stability, the parts used in arithmetic geometry |

For any other area, the domain skill names its references; the counterexample books are listed in `math-theorem-dissection`.

## Reverse prerequisites from a target paper

1. List every citation that occurs **inside a proof** ("by [12, Thm 3.4]"), with its locator. Citations in the introduction are context, not prerequisites.
2. Mark each as a **black box** (only the statement is used: learn the statement and its hypotheses, and check them in the application) or a **method** (the paper adapts its proof: learn the proof).
3. Recurse one level on methods only. Stop at material that a standard first-year graduate course covers or that a survey from step 2 of the ladder explains.
4. Add the paper's own new definitions and its key lemma, located with `math-theorem-dissection`.
5. Order the nodes so each comes before its first use; `math-dependency-map` draws the graph. Each node gets one checkpoint (below).

Fetch the reference list by API rather than from the PDF when available (Semantic Scholar or zbMATH, endpoints in `math-research-conduct`, `source-check.md`), then read the citing sentences in the paper.

## Reading a hard paper

- **Pass 1, statement.** Main theorem, its quantifiers, and the comparison with the previous best result stated in the introduction. Write the theorem in the simplest special case.
- **Pass 2, structure.** Diagram which lemma feeds which; find the step the authors call new (the "main new ingredient" paragraph or the section titled after it). Most of the remaining length is routine.
- **Pass 3, model case.** Rerun the key argument where it is simplest: finite field instead of integers, n = 1, three-term instead of k-term progressions, a single prime.
- **Pass 4, adversarial.** Halmos's questions as quoted by Tao: "Is the hypothesis necessary? Is the converse true? What happens in the classical special case? What about the degenerate cases? Where does the proof use the hypothesis?" ([Tao, Ask yourself dumb questions](https://terrytao.wordpress.com/career-advice/ask-yourself-dumb-questions-and-answer-them/)). Try to disprove the theorem first, as in Kendig's account of Whitney and Bézout's theorem quoted on [MathOverflow 423323](https://mathoverflow.net/q/423323).
- **Pass 5, line by line**, only for the key lemma and for any step pass 4 made suspicious.
- Afterwards, Tao's list for internalizing a lemma: alternative proofs, why each hypothesis is needed, weaker versions that suffice, model examples, when not to use it ([Learn and relearn your field](https://terrytao.wordpress.com/career-advice/learn-and-relearn-your-field/)).

## Plan template

```text
Target task: <what the learner does unaided at the end>   Time: <weeks>   Entry diagnostic: <one exercise>
Unit k: <topic>  Source: <text, chapter; survey section>  Consumed by: <unit or target step>
  Checkpoint: <exercise>  Answer check: <exact value | table entry | code assertion | Lean #check | counterexample verified by code>
Stop rule: <what is deliberately not learned, and the signal that would make it necessary>
```

Checkpoint kinds whose answers check themselves: an exact computation against a database (OEIS term, LMFDB label, a class number); a small case of the target theorem by exhaustive search; the model case of the key lemma written out; a counterexample when one hypothesis is dropped, verified by code; a statement located in mathlib and checked with `#check`.

Example: for the target "follow Ellenberg–Gijswijt's cap-set bound", one early checkpoint is the exact maxima for small n, compared with [OEIS A090245](https://oeis.org/A090245):

```python
# Checkpoint with a checkable answer: maximum caps in F_3^n for n <= 3 (OEIS A090245: 2, 4, 9).
from itertools import product
def max_cap(n):
    pts = list(product(range(3), repeat=n))
    third = lambda a, b: tuple((-x - y) % 3 for x, y in zip(a, b))   # a, b, c collinear iff a+b+c = 0
    best = 0
    def extend(chosen, banned, start):
        nonlocal best
        best = max(best, len(chosen))
        for i in range(start, len(pts)):
            p = pts[i]
            if p in banned or len(chosen) + len(pts) - i <= best:
                continue
            extend(chosen + [p], banned | {third(p, q) for q in chosen}, i + 1)
    extend([], set(), 0)
    return best
assert [max_cap(n) for n in (1, 2, 3)] == [2, 4, 9]
print("max caps n=1..3:", [max_cap(n) for n in (1, 2, 3)])
```

The next checkpoint computes the bound 3m_n of the paper's Theorem 4 and compares it with these values (`math-method-transfer`, reference `transfer-cases.md`). This backtracking already exceeds 60 s at n = 4 (answer 20); exact values up to n = 6 (112) are in A090245 with their sources, and larger n needs symmetry reduction or a SAT/ILP model (`math-research`, finite-search reference).
