# Formalization landscape: what exists, what AI claims certify, where to look

Every status below was read on 2026-12-09 from the linked page and moves fast: re-open the page before quoting it, and confirm any library content by `#check` in a pinned project.

## Is it already in mathlib?

| Check | Where | Pitfall |
|---|---|---|
| Name or statement shape | Loogle, LeanSearch, `exact?` (`lean4`, proving workflow) | Index revision differs from your pin |
| Named theorems | [1000+ theorems](https://leanprover-community.github.io/1000.html): 244 formalized in Lean, 1 statement-only (page read 2026-12-09); a companion page lists those not yet in Lean; also Wiedijk's 100 | Lists lag the library and record one prover's declaration per entry, possibly in a project rather than mathlib |
| Undergraduate coverage | Library overview and the [missing undergraduate topics](https://mathlib.org/undergrad_todo.html) list (moved from the community site to mathlib.org) | Absence from the overview is not absence from mathlib |
| Research-level results | Project repositories below; mathlib's `Archive`/`Counterexamples` folders | A project result is not in mathlib until upstreamed; build the project at its own pin |

## Major projects and their state

| Project | State and date | Source |
|---|---|---|
| Liquid Tensor Experiment (Clausen–Scholze main theorem of liquid vector spaces) | Completed 14 July 2022 (Lean 3) | [community blog](https://leanprover-community.github.io/blog/posts/lte-final/) |
| Sphere eversion (full h-principle for open ample first-order relations, Smale's corollary) | Formalized; main statements in `main.lean` | [project page](https://leanprover-community.github.io/sphere-eversion/) |
| PFR (Polynomial Freiman–Ruzsa over F₂ⁿ) | Main proof and second stage done; extension to bounded torsion and exponent 9 in progress; upstreaming to mathlib; ships a Palomar challenge/solution pair for comparator | [teorth/pfr README](https://github.com/teorth/pfr) |
| Carleson (generalized Carleson theorem on doubling metric measure spaces, implying a.e. convergence of Fourier series) | Complete; README gives the `#print axioms linearized_metric_carleson` check; paper "Formalizing Carleson's Theorem in Lean" (arXiv 2609.31334, Sept 2026) | [fpvandoorn/carleson](https://github.com/fpvandoorn/carleson) |
| FLT (Fermat's Last Theorem via a Taylor-planned modern route) | Ongoing; blueprint WIP; EPSRC-funded to September 2029 | [ImperialCollegeLondon/FLT](https://github.com/ImperialCollegeLondon/FLT) |
| PrimeNumberTheoremAnd (PNT with classical error term, PNT in APs; Chebotarev as stretch) | Ongoing; IEANTN material moving to `teorth/IEANTN` (notice 2026-08). Math Inc reports completing the strong PNT challenge with Gauss in three weeks, about 25,000 lines | [repo](https://github.com/AlexKontorovich/PrimeNumberTheoremAnd), [Math Inc, Gauss](https://www.math.inc/gauss) |
| Sphere packing in dimension 8 (Viazovska) | Sorry-free proof announced 23 Feb 2026, remaining goals formalized by Gauss; the Gauss PR still needs refactoring before merge; Gauss also produced a dimension-24 autoformalization | [project page](https://thefundamentaltheor3m.github.io/Sphere-Packing-Lean/) |

"Sorry-free" in an announcement is not the three exit gates: check the repository's pin, build and axiom line yourself (`lean4`, trust and verification).

## Planning a formalization with a blueprint

[leanblueprint](https://github.com/PatrickMassot/leanblueprint) (`pip install leanblueprint`, then `leanblueprint new`) builds a LaTeX/plasTeX document whose nodes carry `\lean{decl_name}`, `\leanok` (formalized), `\uses{labels}` (dependencies), `\notready` and `\mathlibok`; `leanblueprint web`/`pdf` render it with a dependency graph and `leanblueprint checkdecls` checks that every named declaration exists. Plan: write the informal proof to lemma granularity, mark which nodes mathlib already has (`\mathlibok`), state every node in Lean with `sorry` first, review the statements (they are the contract), then fill proofs leaves-up or hardest-first. Missing foundational definitions (a notion absent from mathlib) dominate cost: count them before estimating.

## AI provers and autoformalization: what a result certifies

A prover result certifies a kernel-checked proof of a given formal statement. It certifies nothing about the informal problem unless the statement was checked, and benchmark numbers depend on sampling budget (pass@k).

| System | Claim (source, date) | What to check |
|---|---|---|
| AlphaProof (DeepMind) | IMO 2024: 3 of 5 non-geometry problems with multi-day computation; with AlphaGeometry 2, silver-medal score. RL on millions of autoformalized problems plus test-time RL ([Nature, 2025](https://doi.org/10.1038/s41586-025-09833-y)) | Statements were formalized by humans for the competition; compute is far beyond contest time |
| DeepSeek-Prover-V2-671B | 88.9% miniF2F-test, 49/658 PutnamBench ([arXiv 2504.21801](https://arxiv.org/abs/2504.21801), Apr 2025) | miniF2F statement errors (below) |
| Kimina-Prover Preview | 80.7% miniF2F at pass@8192 ([arXiv 2504.11354](https://arxiv.org/abs/2504.11354), Apr 2025) | Budget 8192 samples per problem |
| Seed-Prover (ByteDance) | 78.1% of formalized past IMO problems, saturates miniF2F, over 50% PutnamBench; 5 of 6 IMO 2025 problems fully proved ([arXiv 2507.23726](https://arxiv.org/abs/2507.23726), Jul 2025) | Seed-Geometry is a separate engine |
| Aristotle (Harmonic) | Gold-medal-equivalent on IMO 2025: Lean proof search, informal lemma generation and formalization, geometry solver ([arXiv 2510.01346](https://arxiv.org/abs/2510.01346), Oct 2025) | Which parts are Lean-verified |
| Gauss (Math Inc) | Autoformalization agent: strong PNT, announced 2025 (the math.inc/gauss page is undated; it cites July 2025 progress and says three weeks of effort), sphere packing dim 8 (Feb 2026) | Output is a large unreviewed PR; run comparator against a trusted statement |
| Rethlas + Archon (Peking University and others) | Rethlas writes a natural-language proof with an LLM verifier; Archon formalizes it in Lean 4. Claimed: an open problem of D. D. Anderson (2014) in commutative algebra resolved and verified in Lean "with essentially no human involvement" ([arXiv 2604.03789](https://arxiv.org/abs/2604.03789), Apr 2026, v2 May 2026; [Archon](https://github.com/frenzymath/Archon), Apache-2.0) | A Rethlas "verified" proof is an LLM verdict: claimed, unchecked. An Archon success is a build: audit axioms and compare the statement with Anderson's, as for any agent output |
| Danus (same group) | Orchestrates parallel proving agents around a fact graph; a stateless LLM verifier admits each fact ([arXiv 2607.06447](https://arxiv.org/abs/2607.06447), Jul 2026) | Facts in the graph are LLM-verified, not proved: re-check the ones the result depends on |

Leaderboards move monthly: quote a number with its pass@k, benchmark version and date, and re-check before claiming a record.

## Benchmarks and their statement errors

- **miniF2F** (2021): 488 statements from AIME, AMC, IMO and coursework, in Lean, Metamath, partly Isabelle and HOL Light ([arXiv 2109.00110](https://arxiv.org/abs/2109.00110)). A 2025 audit found discrepancies between formal and informal statements in more than half the problems and released **miniF2F-v2** with corrected statements; an end-to-end autoformalize-then-prove pipeline went from about 40% on the original to 70% on v2 ([arXiv 2511.03108](https://arxiv.org/abs/2511.03108)). A proof of a mis-stated miniF2F problem may be a proof of an easier or vacuous statement.
- **PutnamBench** (2024): 1692 formalizations of 640 Putnam problems in Lean 4 and Isabelle, a subset in Coq ([arXiv 2407.11214](https://arxiv.org/abs/2407.11214)); the Lean set was 658 problems in April 2025 (DeepSeek-Prover-V2); the README listed 672 Lean 4 and 640 Isabelle problems on 2026-12-09. Answer problems come with the answer factored out: a score may come from the easier task with the answer written into the statement, or from producing the answer too ([README](https://github.com/trishullab/PutnamBench)); ask which. Leaderboard: trishullab.github.io/PutnamBench/leaderboard.html.
- **ProofNet** (2023): 371 undergraduate textbook statements with informal statement and proof, originally in Lean 3 ([arXiv 2302.12433](https://arxiv.org/abs/2302.12433)); no Lean 4 port is named by the project page, so any Lean 4 evaluation is a third-party port: name it and audit its statements as for miniF2F.

## Formal Conjectures and misformalization risk

[google-deepmind/formal-conjectures](https://github.com/google-deepmind/formal-conjectures) holds Lean statements of open and solved conjectures (Erdős problems, Wikipedia, books, papers), tagged with `@[category research open]`, `@[category research solved]`, `textbook`, `test` or `API`, plus `@[AMS n]` and `@[formal_proof ...]`. The README states that subtle misformalizations can arise, relies on human review, and plans to use AlphaProof to detect them; fixes are made in new tags, never patched into an existing one. Consequences: an entry is a statement awaiting proof, not a vetted theorem; a proof of an entry may expose a misformalization (trivially true or false variant) rather than settle the problem. Compare the entry with the original source before claiming progress (`math-research-conduct`).

## Other proof assistants

Use their libraries as the source when the result already lives there. Isabelle/HOL's [Archive of Formal Proofs](https://www.isa-afp.org/statistics/) lists 1065 entries and about 336,700 lemmas (statistics page, 2026-12-09), its most-used entries include matrices and Jordan normal forms, polynomial factorization and interpolation. Rocq (formerly Coq) with [Mathematical Components](https://math-comp.github.io/) grew from the Four Colour Theorem proof and hosts the Odd Order (Feit–Thompson) formalization. HOL Light carries [Flyspeck](https://github.com/flyspeck/flyspeck), the formal proof of the Kepler conjecture completed 10 August 2014. A result there is not usable in Lean without porting; cite it as formalized in that system, under that system's logic.
