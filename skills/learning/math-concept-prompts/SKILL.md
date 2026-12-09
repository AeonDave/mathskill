---
name: math-concept-prompts
description: "Generate research questions from a known result, or a short set of questions that separates rival explanations, tests understanding of a concept or decides which experiment to run next."
license: MIT
metadata:
  author: AeonDave
---

# Questions that change a decision

A question earns its place when its possible answers lead to different actions: a new lemma, a dropped line, a computation, a paper to read. Write, next to each question, what each answer would change. Drop questions whose every answer leaves the plan unchanged.

## Triage by what the questions are for

| Goal | Move | Watch for |
|---|---|---|
| New research question from a theorem | Apply one operator from the [move table](references/question-bank.md): change one hypothesis, dualize, quantify, make effective, go to the extremal case, pass to a limit | The variant is often a known theorem or known-false: run the novelty check below before investing |
| Two explanations fit the data | Ask for an object where the explanations predict different outcomes; compute it | Check that the test object really has the distinguishing feature before scoring |
| A pattern holds on every computed case | Ask where the cases are biased (small, smooth, abelian, low-dimensional) and test outside that family | Late failures are common: `math-research` (discovery-from-data reference) lists patterns that first failed at 2.7·10⁴, at 9·10⁸, and only past 10¹⁶ |
| A learner or reviewer must show understanding | Ask for the smallest object satisfying one reading of a definition but not the other; ask which hypothesis a step consumes | Recall questions ("state the theorem") test nothing that matters |
| Choose the next experiment | Multiply, for each candidate, the payoff gap between the actions its outcomes would trigger by the probability of the outcome that would overturn the current plan; run the largest first | A computation whose outcome you can already predict confidently is not an experiment |
| Supplied question bank | Keep the requested wording and identifiers; tailor objects; mark your additions if provenance matters | Respect the requested count and whether answers are shown |

## Make a generated question worth asking

1. **State it as a decidable claim with quantifiers**: object class, parameter regime, the conclusion and its strength (exists / for all sufficiently large / with explicit constant). "Does X generalize?" is not a question until X's variant is written.
2. **Locate the boundary**: find one instance where the answer is known yes and one where it is known no or open. A question with no known instances on either side is usually mis-posed.
3. **Kill it cheaply first**: try the smallest case by computation (`math-experimental`, `math-research` finite-search reference). A counterexample at n = 5 is a result too, but a short one.
4. **Check it is not already answered** before claiming it is open or new: follow `math-research-conduct` (source-check reference) for the arXiv/zbMATH/OEIS/LMFDB protocol. Question-specific extras:
   - MathOverflow through the Stack Exchange API (no key needed; the response reported a daily `quota_max: 300` on 2026-12-09): `https://api.stackexchange.com/2.3/search/advanced?site=mathoverflow&q=TERMS&sort=votes&order=desc&pagesize=20` (send `--compressed`; titles come HTML-escaped). Search by the *object* and by the *conclusion*, in both the original and dualized vocabulary.
   - Problem lists: [erdosproblems.com](https://www.erdosproblems.com) (status per problem; the page is client-rendered, so read `status.state`/`status.last_update` from `data/problems.yaml` in GitHub `teorth/erdosproblems`), [Open Problem Garden](http://www.openproblemgarden.org), and the open-problem references only some domain skills carry (`math-graph-theory`, `math-additive-combinatorics`, `math-extremal-and-probabilistic-combinatorics`, `math-group-theory`).
   - Search for the *strengthening* you would prove next: a paper answering a stronger question answers yours without mentioning it.
   - "No hit" is evidence about the searched corpus and terms only; record both.
5. **Price it**: name the barrier the obvious approach meets (`math-research`, barriers-and-triage reference). A question whose natural attack is a known barrier needs a reason to expect a new idea.

## Questions that separate explanations

Design the question so the rival explanations disagree on it. Templates, each with a known instance:

- **Isolate the feature**: is the behaviour due to property A or to property B that co-occurs with it in your examples? Find an object with B but not A. Example: "primes behave randomly" (Cramér model) versus "primes are equidistributed in residue classes"; the Cramér model's prediction for primes in intervals (x, x + (log x)^λ] fails for every fixed λ > 1: (π(x + (log x)^λ) − π(x))/(log x)^λ⁻¹ has limsup > 1 and liminf < 1 ([Maier 1985](https://doi.org/10.1307/mmj/1029003189); exposition: [Soundararajan, Lect. 3](https://arxiv.org/abs/math/0606408)), because the model ignores divisibility by small primes. A model that sieves out small primes first is the one to test against.
- **Change the scale**: an explanation that predicts the right order of magnitude can predict the wrong constant or the wrong second term; ask for the constant.
- **Perturb the hypothesis minimally**: if the proof "uses only" property P, find an impostor object with P where the conclusion is false (barrier test; see `math-research`).
- **Count obligations**: ask which earlier fact each step consumes; an unused hypothesis signals either a misread statement or a stronger theorem. Map it with `math-dependency-map`.

## Load on demand

- Load [question-bank.md](references/question-bank.md) when generating research questions from a theorem (the six operators with worked examples and their failure modes) or building a teaching or audit question set by obstruction type.

Siblings, optional: `math-generalization-ladder` (testing the generalized statement once asked), `math-concept-reconstruction` (when the question is "why this definition"), `math-research` (running the investigation), `math-research-conduct` (novelty and source checks).
