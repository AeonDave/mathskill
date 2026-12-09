# What large proof efforts have shown

Each entry gives a documented observation and the design rule it supports. Recheck dated figures before quoting them.

## Human crowd projects

- **Polymath1 (2009).** Online collaboration on blogs and a wiki produced the first elementary proof of density Hales–Jewett, with a quantitative bound ([arXiv 0910.3926](https://arxiv.org/abs/0910.3926)). A study of the first months counted 39 contributors and 1228 numbered comments on 14 posts. A small number of people wrote most of the content. Leaders' summary posts drove new discussion. Threads were capped at about 100 comments, and parallel threads worked poorly except for a background "reading group" thread. The authors recommend explicit task assignment, which the wiki alone did not provide ([Cranshaw–Kittur, CHI 2011](https://www.cs.cmu.edu/~jcransh/papers/cranshaw_kittur.pdf)). *Rule*: one coordinator writes a periodic state summary (proved nodes, open nodes, dead routes). Assign nodes explicitly. Keep one active thread per node.
- **Polymath8 (2013–14).** Zhang's bound H₁ ≤ 7·10⁷ went to 4680 (Polymath8a). After Maynard's 600, Polymath8b reached H₁ ≤ 246 unconditionally by generalizing the Selberg sieve and running extensive numerical optimization ([arXiv 1407.4897](https://arxiv.org/abs/1407.4897)). *Rule*: a numerical record is a separate node. Its certificate (exact rational optimizer, interval bounds) is reviewed apart from the sieve argument.
- **Equational Theories Project (Sept 2024 – Apr 2025).** All 22,028,942 implications between 4694 equational laws on magmas were settled on 14 April 2025. Every proof or refutation was formalized in Lean, and many came from automated provers and SAT and model finders: Vampire, Mace4, Kissat ([arXiv 2512.07087](https://arxiv.org/abs/2512.07087), §1, §4, §7). Tasks were claimed and released through an automated GitHub workflow, after the PFR formalization had shown manual claim tracking to be costly. The authors say a maintainer structure should exist before launch. They warn that the kernel checks proofs against the given specification, so only human review catches a flawed formal statement. LLMs played a limited role: code, autocompletion, one guessed rewriting system (§11). *Rule*: when the target splits into many small decidable claims, make Lean the integration layer and let any tool supply proofs. Put human review on statements, not on kernel-checked proofs.

## AI-produced proofs of open problems

- **Erdős problems AI wiki** ([data as of 30 June 2026, no longer updated](https://github.com/teorth/erdosproblems/wiki/AI-contributions-to-Erd%C5%91s-problems)). Of 61 entries listed as AI standalone work (no significant human involvement, no comparable literature known), 19 are full solutions, 11 are incorrect and 9 are unverified; the rest are partial. Another 25 entries are AI solutions for which comparable literature was found *afterwards*. Its disclaimers include: the page is not a benchmark; many problems lacked a thorough literature review; selection bias; some problems were stated incorrectly by Erdős or by the site ([disclaimers](https://github.com/teorth/erdosproblems/wiki/Disclaimers-and-caveats)). Problem 728 is listed as a full Lean-checked solution by Aristotle and GPT-5.2 Pro (January 2026), in the group where similar literature (Pomerance 2014) was found afterwards. Problem 124's Lean-checked proof addressed a reading other than the intended conjecture, and `math-research-conduct` uses it as its weaker-statement example. *Rule*: an AI claim of an open problem goes through the source check first ("is it already known, is this the intended statement"), then fresh review, then formalization of the statement by someone other than the prover.
- **FirstProof (February 2026).** Eleven mathematicians released ten research questions from their own unpublished work, with the answers encrypted for a short period ([arXiv 2602.05192](https://arxiv.org/abs/2602.05192)). Google DeepMind's Aletheia agent (Gemini 3 Deep Think) solved 6 of the 10 by majority expert assessment, and the experts were not unanimous on one of the six ([arXiv 2602.21201](https://arxiv.org/abs/2602.21201)). *Rule*: even on fresh problems, expert graders disagree on whether a proof is complete. Give reviewers explicit criteria (failure-mode list, required reconstruction) and record dissent rather than averaging it away.
- **Measured failure modes of model proofs**: claiming success on unsolved problems, steps dismissed as trivial, invented references, sycophancy toward a false statement given as the user's or the model's own, LLM judges inflating scores. These are documented with sources in `math-research-conduct` (`references/proof-failure-modes.md`). For LLM-driven search for constructions (AlphaEvolve-type loops), see `math-research` (`references/ai-search-loops.md`).

## Design a multi-agent proof effort

| Role | Receives | Returns | Must not see |
|---|---|---|---|
| Coordinator | Everything | Dependency graph, node contracts, state summary each round | — |
| Prover (per node) | Node contract, the parent's "consumes" | Candidate proof as an archive submission | Other provers' drafts of the same node, on the first pass |
| Adversary (per node) | Node statement only | Counterexample search: small cases, degenerate cases, proves-too-much sibling | The proof |
| Reviewer | Node contract plus candidate text by ID | First invalid step with a witness, or a reconstruction; verdict `supported`, `defect` or `open` | Prover's reasoning trace, other verdicts |
| Statement formalizer | Informal node | Lean statement with `sorry` | The proof |
| Formal prover | Lean statement | Proof, `#print axioms` output | — |

Rules that prevent the usual failures:

- **Independence is a property of evidence, not of agent count.** Two models given the same flawed sketch agree on its flaw. Vary the input (statement only versus proof), not just the model.
- **Version every candidate.** Store reviews against an immutable ID ([proof-archive.md](proof-archive.md)). An edit after review creates a new candidate with no reviews.
- **Interfaces before proofs.** Have the reviewer check the contracts (supplies equals consumes) before any node is proved. This is cheaper than finding the mismatch at assembly.
- **Formalize where the risk concentrates.** Choose the node with the most delicate quantifiers or limits and a feasible mathlib footprint. Review the formal statement against the informal node line by line: ℕ subtraction, `x / 0 = 0`, coercions, implicit nonemptiness. Leave the rest to informal review. `lean-formalization` covers blueprint mechanics (`\uses`, `\leanok`, `checkdecls`) and the misformalization record of benchmarks.
- **Count rounds.** Record new defects and new proved nodes per round. Two rounds with neither is the stop signal in the entry point.
- **Literature check is a node.** Assign it before the proof effort. Several entries in the Erdős wiki were AI rediscoveries of published results.

Report the outcome with claim-status labels, the dependency graph with each node's status, and the reviewer dissent on record.
