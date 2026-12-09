---
name: math-theorem-dissection
description: "Dissect a theorem for research use: what each hypothesis does, where the proof's key lemma and main estimate sit, how the formal, quantitative and sharp versions differ from the textbook statement, and whether the argument can be reused."
license: MIT
metadata:
  author: AeonDave
---

# Dissect a theorem

Fix the exact version first: source, theorem number, edition or arXiv version, and the quantifiers with what each constant depends on, C = C(d, ε). Two books' "Banach fixed-point theorem" or "regularity lemma" are different statements; dissect the one the research step consumes.

## Triage by question

| Question | Move | Watch for |
|---|---|---|
| Is hypothesis H needed? | Keep every other hypothesis, drop H, look for an instance where the conclusion fails; start from the counterexample books below | A broken step of one proof shows only that this proof uses H. Necessity needs a counterexample to the full modified statement |
| Which weakening of H still works? | Replace H by the standard weaker forms (strict instead of uniform contraction, measurable instead of continuous, density instead of positivity) and test each | The weakened theorem often survives under an added compactness or finiteness hypothesis: Edelstein's fixed-point theorem for strict contractions needs a compact space |
| Where is the work done? | Delete each lemma in turn: the key lemma is the one whose removal leaves the theorem as hard as before. Find the main estimate, the inequality whose constant becomes the theorem's constant | The longest lemma is often bookkeeping; the key step is usually an increment, a compactness or pigeonhole step, or a single inequality |
| What does the library actually prove? | Find the name with Loogle or LeanSearch, then `#check` it in a pinned mathlib (`math-lean-formalization`; endpoints in `math-research-conduct`, `source-check.md`) and compare it line by line with the textbook | Typeclass assumptions hide hypotheses; definitions differ (equipartition, uniform partition, `ENNReal` distances); junk values for division and `sInf` |
| Is there a quantitative or effective version? | Trace each constant back through the proof; look for the a priori estimate, the explicit bound, the effective version of an ineffective step (compactness, Siegel-type arguments, ultraproducts) | A proof by contradiction or compactness gives no bound; the formal statement may expose a bound the textbook hides |
| Is the bound sharp? | Find the extremal or lower-bound construction and its source; test the conclusion on it | "Best possible" in a paper often means best possible for that method or up to constants |
| Can the argument run elsewhere? | Supply a replacement for the key inference in the new setting | Route to `math-method-transfer` |

## Counterexample sources

Search the book for the conclusion that fails, not the theorem's name.

- Analysis: Gelbaum and Olmsted, *Counterexamples in Analysis* (1964; Dover 2003, [Zbl 1085.26002](https://zbmath.org/?q=an:1085.26002)); Wise and Hall, *Counterexamples in Probability and Real Analysis* (1993, [Zbl 0827.26001](https://zbmath.org/?q=an:0827.26001)); Rajwade and Bhandari, *Surprises and Counterexamples in Real Function Theory* (2007); Schilling and Kühn, *Counterexamples in Measure and Integration* (2021, [Zbl 1480.28011](https://zbmath.org/?q=an:1480.28011)).
- Functional analysis and operators: Khaleelulla, *Counterexamples in Topological Vector Spaces* (LNM 936, 1982); Mortad, *Counterexamples in Operator Theory* (2022). Several complex variables: Fornaess and Stensønes, *Lectures on Counterexamples in Several Complex Variables* (1987).
- Topology: Steen and Seebach, *Counterexamples in Topology* (2nd ed. 1978, [Zbl 0386.54001](https://zbmath.org/?q=an:0386.54001)) and its machine-searchable successor [π-Base](https://topology.pi-base.org/) (spaces × properties, with proofs of each implication; queries owned by `math-topology`).
- Probability and statistics: Stoyanov, *Counterexamples in Probability* (3rd ed. Dover 2013, [Zbl 1287.60004](https://zbmath.org/?q=an:1287.60004)); Romano and Siegel, *Counterexamples in Probability and Statistics* (1986).
- Graphs: Capobianco and Molluzzo, *Examples and Counterexamples in Graph Theory* (1978); for small graphs run an exhaustive search instead (`geng` from nauty; `math-graph-theory`).

Titles checked in zbMATH Open, 2026-12-09. When no book has the example, search small cases exhaustively (`math-research`, finite-search reference) before concluding that H is redundant.

## Trust flags

- Loogle and LeanSearch are retrieval over their own mathlib revision; a name is real only after `#check` in your project. No hit is not evidence that mathlib lacks the theorem: Loogle on `"Sylvester"` returns 15 declarations, all about the Sylvester matrix of two polynomials, none for Sylvester–Gallai (2026-12-09).
- A formal theorem proves its own statement. Read the definitions it unfolds to before claiming that "mathlib has theorem X": mathlib's `szemeredi_regularity` uses an equipartition with no exceptional class and bounds the share of non-uniform ordered pairs by ε.
- A textbook "the hypothesis cannot be dropped" usually rests on one example; check that the example keeps every other hypothesis of the version you use.
- Tao's question list for a lemma ([Learn and relearn your field](https://terrytao.wordpress.com/career-advice/learn-and-relearn-your-field/)) adds to the table above: alternative proofs and whether they generalize differently, weaker versions that suffice for applications, model examples, and analogues in other fields.

## Deliverable

Return the version dissected (with locator), a table hypothesis → role in the proof → counterexample when dropped (or "not known to be necessary"), the key lemma and the main estimate, the formal statement and its differences, the best quantitative form, and the sharp example, each with its source.

- Load [worked-dissections.md](references/worked-dissections.md) for three complete dissections (Banach fixed point, Sylvester–Gallai, Szemerédi regularity) with runnable checks and real mathlib output; use them as templates.
