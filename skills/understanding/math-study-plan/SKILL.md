---
name: math-study-plan
description: "Plan how to get up to speed in a research area or in a target paper: which surveys and texts to read in what order, which prerequisites a paper actually needs, how to read a hard paper, and checkpoints with checkable answers."
license: MIT
metadata:
  author: AeonDave
---

# Plan study toward a research task

Define the task the learner must perform unaided at the end (follow the proof of Theorem 1.2 of a named paper, compute an invariant, decide whether a method applies) and the time available. Every unit of the plan must feed that task; background that no step consumes is cut.

## Triage by goal

| Goal | Method | Watch for |
|---|---|---|
| Enter an unfamiliar area in weeks | Survey-first ladder: map of the area → one survey of the current frontier → one canonical text for the toolkit → the two or three papers that set the current record | Starting with a 600-page text; a survey older than the last breakthrough |
| Understand one target paper | Reverse prerequisites: list what its proofs cite, separate black boxes from methods, recurse only on methods | Learning a cited result's proof when only its statement is used |
| Read a hard paper | Passes by purpose: statement and comparison with prior work, dependency structure, key lemma in a model case, adversarial reading | Reading linearly; checking every routine estimate before knowing which one matters |
| Choose the next prerequisite | A diagnostic exercise the learner fails exactly when that prerequisite is missing | Recommending broad background without a discriminating test |
| Design a course or worked chapter | Work backwards from the final task; place each prerequisite just before its first use; compare two methods on the same input when the difficulty is choosing between them ([Rittle-Johnson and Star](https://dash.harvard.edu/entities/publication/73120378-9609-6bd4-e053-0100007fdf3b)) | Units that produce nothing the next unit reuses |

## Survey-first ladder

1. **Map.** The relevant article of *The Princeton Companion to Mathematics* (Gowers ed., 2008, [Zbl 1242.00016](https://zbmath.org/?q=an:1242.00016)); a Notices AMS "WHAT IS…?" column on the central object.
2. **Frontier survey.** In rough order of currency: a Séminaire Bourbaki exposé on the breakthrough (titles read "… (after X)"; recent ones are on arXiv, back volumes on [Numdam](https://www.numdam.org/issues/SB_1948-1951__1_)); an ICM section or plenary lecture ([proceedings 1893–2022](https://www.mathunion.org/icm/proceedings)); Bulletin AMS survey articles; *Current Developments in Mathematics* (International Press, roughly yearly); field series such as *Surveys in Combinatorics* (LMS Lecture Notes, biennial), *Acta Numerica*, *Probability Surveys*, *EMS Surveys in Mathematical Sciences*, *Russian Mathematical Surveys*.
3. **Toolkit.** One canonical graduate text, read only in the chapters the frontier survey uses. A per-area list with the reason for each is in the reference.
4. **Record papers.** The paper holding the current best result and the one it improved; their introductions state the state of the art at their date. Check later citations before calling it current.

Find recent survey material through the arXiv comment field (tested 2026-12-09):

```text
export.arxiv.org/api/query?search_query=co:Bourbaki&sortBy=submittedDate&sortOrder=descending&max_results=2
-> totalResults 86; 2606.13313 "Sphere Packings in Higher Dimension (after Boaz Klartag)";
   2606.06024 "Recent Progress around Cohen-Lenstra Heuristics" (comment: "notes for a Seminaire Bourbaki talk #1251, delivered March 2026")
co:"lecture notes" AND cat:math.AG -> 72 hits; of the first 25, 16 call themselves notes, 9 only name a notes series or proceedings, median year 2009
co:"summer school" AND cat:math.AG -> 39 hits (5 newest: 3 are lectures at the IHES 2022 school)
```

Hits come in relevance order, not by date ([arXiv API manual](https://info.arxiv.org/help/api/user-manual.html)), so old course notes dominate. Add a topic word or `ti:` term and `sortBy=submittedDate`, or search `co:"lectures"`, `co:"minicourse"`.

## Trust flags

- A survey states the frontier at its date only. Before reporting a bound as current, search for papers citing the record paper (Semantic Scholar, zbMATH; `math-research-conduct`, `source-check.md`).
- Lecture notes and arXiv surveys are often unrefereed; when a lemma from notes carries weight, find it in a refereed source or prove it.
- A plan is checked by its checkpoints. "Read chapter 3" is not a checkpoint; "compute the maximum cap in F₃³ and get 9" is.

## Resources

- Load [entering-a-field.md](references/entering-a-field.md) for canonical texts per area with the reason for each, the reverse-prerequisite procedure, the reading passes for a hard paper with their sources, and a plan template with runnable checkpoints.
- Sibling skills, optional: `math-dependency-map` (draw the prerequisite graph), `math-theorem-dissection` (the key lemma of the target), `math-concept-reconstruction`, `math-research` (when study turns into investigation), `math-lean-formalization` (formal checkpoints), and the domain skill of the area for its machinery and current barriers.
