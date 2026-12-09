---
name: math-dependency-map
description: "Build or audit the dependency graph of a proof, paper or Lean project, extract it from LaTeX source or a Lean blueprint, and locate the weakest link, missing prerequisites and circular justifications."
license: MIT
metadata:
  author: AeonDave
---

# Trace a dependency to its use

Start at the result the reader wants. For each step ask which earlier fact it consumes and where that fact enters. A short chain in prose settles most questions; build a map when several branches must be navigated, a course order maintained, or a derivation audited.

## Triage by source

| Source | Extract with | Watch for |
|---|---|---|
| A proof you are reading or writing | One node per checkable claim; edge = the specific use (which inequality gives the sign, which construction gives the witness) | A teaching order is not a logical edge; keep it in a separate list |
| A paper (LaTeX on arXiv) | `https://arxiv.org/e-print/ID`, then the extractor in the reference: labels in theorem-like environments, `\ref`/`\cref`/`\eqref` and `\cite` inside proofs | Custom `\newtheorem` names, statements split over `\input` files, refs in comments, "Proof of Theorem 1" placed far from its statement, implicit "by the previous claim" |
| A paper with no LaTeX source (scan, journal PDF) | PDF text extraction or OCR, then the same node extraction | A transcription that renders is not a correct one: a dropped minus sign, `2^{-n}` read as `2-n`, `\varepsilon` as 8, `supp` as `sup p`, `\mathcal D` as `\mathbb D`. Mark nodes from extracted text as unverified until checked against the page image; two OCR engines that agree are not a check |
| A Lean blueprint (leanblueprint) | `\uses{...}` in `blueprint/src/content.tex`; the rendered dependency graph | `\uses` in a statement means "needed to state", in a proof "needed to prove"; `\leanok` is an author claim |
| A Lean project | `lake exe graph` (modules), a declaration-level meta command, `#print axioms` (transitive axioms) | Module imports over-approximate logical use; `#print axioms` lists axioms, not lemmas |

## Node and edge discipline

- Status per node: **premise** (accepted input), **lemma** (justified from its listed inputs), **gap** (missing). Everything downstream of a gap is conditional. Put the source locator (paper, version, theorem number) beside each statement.
- All `needs` of one node are used jointly. Keep competing proofs of one lemma in separate maps. For induction, base case and step are prerequisites of the conclusion; unrolling the step into the conclusion creates an artificial cycle.
- Record hypotheses on edges when they change in transit: a lemma proved for n ≥ 3 and used at n = 2, a bound proved for fixed q and used uniformly in q, a theorem for compact X applied to a noncompact one. Most audit failures live on edges, not nodes.

## Find the weakest link

Every ancestor of the target is used, so the weakest link is the least-trusted ancestor, not a minimum cut. Rank ancestors by trust class, then by how much of the target rests on them, then by cost to check:

1. gaps and "it is easy to see" steps with no argument;
2. computations without a certificate or replayable artifact (route to `math-research`, computation-to-proof reference);
3. citations whose hypotheses were not matched to the current object, citations to unrefereed preprints, "well known" with no locator;
4. refereed citations with matched hypotheses and locator; steps proved in the map; Lean declarations whose `#print axioms` is within `[propext, Classical.choice, Quot.sound]`.

Check the top candidate first against the source and version actually cited (`math-research-conduct`, source-check reference). If a node has two independent derivations, its trust is that of the better one; say which map you audited.

## Trust flags

- `script/check_map.py` validates structure (unknown IDs, empty reasons, duplicates, cycles) and computes the target's slice and its gaps; it trusts your statements and edge reasons.
- A LaTeX extraction finds only explicit references; implicit uses ("by the above", unnamed standard facts) must be added by reading. Treat the extracted graph as a lower bound on the edges.
- leanblueprint `\leanok` and green nodes are claims by the authors; `leanblueprint checkdecls` checks only that each `\lean{...}` name exists. Proof status comes from building the project and `#print axioms` on those names (`lean4`).
- `lake exe graph` shows module imports: a module can import another without using any of its theorems, and `--mark-sorry` marks modules containing `sorry`, not the theorems that depend on one (two-module run 2026-12-09: only the module holding the `sorry` was highlighted).

## Load on demand

- Load [graph-format.md](references/graph-format.md) for the JSON input of the checker, its commands and outputs, and the offline HTML viewer.
- Load [extracting-graphs.md](references/extracting-graphs.md) when extracting a graph from a paper's LaTeX source, a leanblueprint, a Lean project (import graph, declaration dependencies, axioms), or ranking weak links mechanically.

Siblings, optional: `lean4` (building, axiom audits), `math-lean-formalization` (blueprint planning), `math-research-conduct` (claim status, source checks), `math-theorem-dissection` (which hypothesis each step consumes).
