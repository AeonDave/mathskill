# Structure and exposition

Write for a referee who checks every step and a reader who reads only the title, abstract and first theorem. The title, abstract, introduction and body should each describe the whole paper, each less abbreviated than the last ([Poonen, §2, items 13–19](https://math.mit.edu/~poonen/papers/writing.pdf)). Decide the claim status of every result before drafting (`math-research-conduct`): the paper inherits it, and prose cannot upgrade it.

## What goes where

| Part | Content | Failure it prevents |
|---|---|---|
| Title | The object and the result, specific enough to tell this paper from its neighbours; no "A note on" (Poonen, items 14–15) | A title that matches a hundred papers |
| Abstract | The main result in words and standard symbols; the hypotheses that change its meaning; no citations, no references to the body, no symbol defined only inside (Poonen, items 16–17). On arXiv it becomes a plain-text field: see `build-and-submit` | An abstract that claims more than Theorem 1.1, or is unreadable in the listing |
| Introduction | The main theorem, stated exactly, on page 1 or 2; then its relation to prior work; then the method in a paragraph; then the plan. Postponed definitions go to a notation section that the introduction points to (Poonen, item 18) | A referee who reaches page 9 without knowing the claim |
| Prior work | Who proved what, with theorem numbers, and the precise sense in which the new result differs: a better exponent, fewer hypotheses, effective instead of ineffective, unconditional instead of conditional | An attribution or novelty claim that a reader disproves in one search (`math-research-conduct` owns the novelty check) |
| Proof strategy | The two or three ideas and where the difficulty sits, before the details | Lemmas whose purpose is visible only at the end |
| Notation | Conventions that differ between communities: logarithm base, ℕ with or without 0, normalisation of Fourier transforms and measures, implied constants in ≪ and O | Silent factors of 2π and off-by-one ranges |
| Body | Lemmas in dependency order, then the main proof; one numbering sequence for theorems, lemmas and corollaries (Poonen, item 36) | Circular or forward citations |
| Appendices | Long computations, tables, verification details, code listings | Main argument buried under bookkeeping |
| Availability | Where code, data and certificates live and how to rerun them | A computational claim nobody can check |
| Acknowledgements | Funding, people, tools whose use must be reported, including generative AI | A policy breach found after publication |

Mathematics papers usually end with the last proof, not a conclusions section (Poonen, item 19). Draft the whole paper roughly, then rewrite it in passes ([Halmos, §7 "Write in spirals"](https://entropiesschool.sciencesconf.org/data/How_to_Write_Mathematics.pdf); [Tao, "write a rapid prototype first"](https://terrytao.wordpress.com/advice-on-writing-papers/)).

## State a theorem so it can be cited

A theorem is cited out of context. Its statement alone must carry:

- **Every object and quantifier.** "Let K be a number field of degree d. For every ε > 0 there is c = c(d, ε) > 0 such that ..." Put "for all", "for some" and their order in words (Poonen, item 7; [Knuth–Larrabee–Roberts, §1 rule 3](https://jmlr.csail.mit.edu/reviewing-papers/knuth_mathematical_writing.pdf): words, not ∀ and ∃, outside logic).
- **Constants and their dependence.** Absolute, or depending on named parameters only. "Sufficiently large" needs "effectively computable" or "ineffective" attached, and an explicit threshold when you have one.
- **Conditions.** A result that uses GRH, a conjecture, or an unverified computation says so in the statement ("Assume GRH. Then ...") and in the abstract, not only in a later remark.
- **The proved range, not the believed one.** If the proof gives n ≥ 5 or p odd, so does the theorem. A stronger expected form goes in a conjecture or remark.
- **Defined terms.** Definitions precede the theorem that uses them; keep statements short (Poonen, item 20). A corollary that a reader will cite gets its own numbered statement.

Test before submitting: give the theorem alone to a reader who has not seen the paper; if they need page 12 to know what is claimed, rewrite it. Name results by number in the text, "Theorem 3.2", capitalised, not "the previous theorem" (Poonen, items 35 and 49; Knuth–Larrabee–Roberts, §1 rule 19).

## Write a proof for a referee

- **Dependency order.** Number the lemmas; each proof cites lower numbers and external results only. Draw the dependency graph for a long paper and check that the main theorem is reachable without cycles.
- **Exact hypotheses.** Each lemma lists what it assumes, and the application checks them at the point of use. The proof should show where each hypothesis is used (Poonen, item 8); an unused hypothesis means a weaker theorem was proved or a step is wrong (`math-research-conduct`, proof failure modes).
- **External results.** Cite with theorem or page number (Poonen, item 9), check that their hypotheses hold in your setting, and never supply author, year or numbering from memory (`bibliography`).
- **"Clearly", "obviously", "similarly".** Halmos allows "obvious" only after checking it is still obvious months later and to someone else, and above all that it is true; he asks the author to say of each statement where it stands: proved, not proved, to be proved later ([Halmos, §10 "Honesty is the best policy"](https://entropiesschool.sciencesconf.org/data/How_to_Write_Mathematics.pdf)). "Clear" often marks a step the author could not explain, sometimes because it is false (Poonen, item 26). Replace "similarly" by the changed lines, or by the parameter substitution that makes the second case literally the first.
- **Sentences, not formula chains.** Separate formulas by words; do not start a sentence with a symbol (Knuth–Larrabee–Roberts, §1 rules 1–2, 10). Define variables before use rather than in a trailing "where ..." (Poonen, item 27).
- **Lemmas for reuse.** Factor long arguments into lemmas, even single-use ones, so the reader holds less at once (Poonen, item 5; [Tao, "create lemmas"](https://terrytao.wordpress.com/advice-on-writing-papers/)).

## Scope partial results honestly

Scope belongs to the title, abstract and main theorem, not only the body. Write "for all primes p < 10^6", "for n ≥ 5", "conditionally on GRH", "for a positive proportion" in those three places. Report a failed or open case as open, with what was tried, instead of omitting it; if p does not obviously imply q, say whether a counterexample is coming or the question is open (Halmos, §10). Cite forthcoming work only when a public preprint exists (Poonen, item 12). Use the claim-status vocabulary of `math-research-conduct` in internal notes; in the paper it becomes theorem, proposition, conjecture, or "we verified ... by computation".

## Report a computer-assisted step

Write the computation so a referee can rerun or check it without asking:

| Record | Example of the level of detail |
|---|---|
| Exact claim carried by the computation | "No solutions with max(|x|, |y|) ≤ 10^12", not "no small solutions" |
| Software and version | PARI/GP 2.17.4, SageMath 10.x, CaDiCaL 3.1.0; cite each (`bibliography`) |
| Command or script | The literal call, in the paper or an appendix, and its file in `anc/` or an archived repository |
| Certificate and checker | DRAT proof checked by drat-trim; primality certificate checked by an independent verifier; interval enclosure; Lean proof with its `#print axioms` |
| Trusted part | What is not certified: the encoding into SAT, the reduction to a finite search, symmetry breaking |
| Resources | Running time, hardware, memory; whether a partition into subproblems was used |
| Probabilistic or conditional output | Name it in the statement: a probable prime, a GRH-conditional class group |

The minimal template in [assets/paper.tex](../assets/paper.tex) shows the short form: the command, the software version, the range, and the sentence "is not used in the proof" when the check is only corroboration. Which outputs are proved by default is a question for the domain and computation skills (for example `math-number-theory`, `math-rigorous-numerics`); the paper must state the upgraded call actually used.

## Report AI assistance

Policies change; fetch them before submitting and cite the date read.

- arXiv, read 2026-12-09 ([moderation page, "Policy for authors' use of generative AI language tools"](https://info.arxiv.org/help/moderation/index.html)): significant use of text-to-text generative AI must be reported in the work, as other sophisticated tools are, consistent with the field's methodology standards; every author takes full responsibility for all content, including errors and incorrect references that a tool produced; AI tools are not listed as authors.
- Springer Nature, read 2026-12-09 ([AI editorial policy](https://www.nature.com/nature-portfolio/editorial-policies/ai)): a risk framework. Language polishing is permitted with disclosure encouraged; drafting, extensive writing support and literature comparison are permitted with oversight, verification and disclosure; undisclosed AI-generated core reasoning, fabricated citations or results, and AI authorship are not permitted. Manuscripts and reports must not go into public AI systems.
- Other journals: read the journal's own instructions for authors; do not infer from the publisher's general page.

Disclose concretely: which steps used which system (literature search, proof search, code, text), and how each AI-produced claim was verified (a proof the authors checked line by line, a computation rerun, a formal proof, a source opened). A disclosure that says only "AI was used for editing" when it produced a lemma misstates the methodology.

## Variants

- **Empirical and systems papers.** Use the IMRaD order (introduction, methods, results, discussion). State the hypothesis tested, the dataset or benchmark with version, the baseline, the metric and its variance over runs, and the threats to validity. Put code, data, seeds and the exact environment in an archived artifact.
- **Cryptography.** State the security model and threat model first: adversary capabilities, oracles, corruption model, what counts as a break, and the computational assumption with its parameters. Give concrete parameter sets with the estimated cost of the best known attacks and the cost model used (`math-provable-security`, `math-lattice-cryptanalysis` and the other cryptography skills own the estimates). A reduction states its tightness loss; a proof in the random-oracle or generic-group model says so in the theorem.
- **Computer science theory.** The computational model and input encoding belong in the theorem statement: a lower bound for one model or encoding says nothing about another.
