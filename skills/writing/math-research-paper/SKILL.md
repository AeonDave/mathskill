---
name: math-research-paper
description: "Write up results as a paper, preprint, technical report or written proof, mathematical or not: LaTeX source and bibliography, a PDF built and checked from them, and arXiv or journal submission and referee responses."
license: MIT
metadata:
  author: AeonDave
---

# Research Paper

## Output contract

The deliverable is always a LaTeX source (`.tex`, plus `.bib` when there are references) together with the PDF built from it. On Windows the build runs through WSL. A paper is not done until the PDF builds with no undefined reference or citation and the built PDF has been read: title, abstract, every theorem statement and the bibliography as rendered.

```sh
python script/tex_build.py paper.tex            # strict: fails, publishes no PDF, on any undefined ref/cite
python script/tex_build.py paper.tex --json --keep-build build/   # machine-readable; keeps the .bbl for arXiv
```

Start from [assets/paper.tex](assets/paper.tex) and [assets/references.bib](assets/references.bib) (amsart, shared theorem counter, hyperref then cleveref, one citation, availability statement; they build with zero warnings under pdflatex and BibTeX).

## Triage

| Task | Do | Load |
|---|---|---|
| Start a paper from results | Fix the claim status of each result first (`math-research-conduct`); write the main statement, then the dependency order of lemmas, then prose | structure-and-exposition |
| State the main theorem | Self-contained, all quantifiers, constants with their dependence, effective or not, conditional on what; in the introduction | structure-and-exposition |
| Abstract and introduction | Abstract: main result, no citations, no undefined symbols; introduction reaches the theorem on page 1 or 2 | structure-and-exposition |
| Structure proofs | Lemmas with exact hypotheses, cited only downward; mark where each hypothesis is used | structure-and-exposition |
| Computer- or AI-assisted result | Software, version, command, certificate and checker, time, code location; disclose AI use as methodology | structure-and-exposition |
| Bibliography | Fetch every entry by DOI, arXiv, zbMATH or the project's citation page; never from memory; check the rendering | bibliography |
| Figures, tables, code, macros | Engine-compatible formats, booktabs, semantic macros, arXiv-safe packages | latex-source |
| Build and check the PDF | Helper or plain passes; read the log; `pdftotext` the PDF | build-and-submit |
| arXiv or journal submission | Source plus `.bbl`, `anc/` for code, metadata fields, licence | build-and-submit |
| Referee report | Point-by-point response, diff of the source | build-and-submit |

Siblings, optional: `math-research` and `math-research-conduct` (the mathematics, claim status, source and novelty checks), `math-proof-solo` (a proof of a fixed statement), `math-lean-formalization` (a formal certificate to cite), `math-olympiad` (its own contest-submission note).

## Defects that make a paper unusable

- The main result is not stated early and exactly: a referee cannot tell what is claimed.
- A claim, in the title, abstract or introduction, is stronger than what the proof gives: a weaker range, an extra hypothesis, a conditional step.
- An undefined reference or citation (`??`, `[?]`). pdflatex exits 0 on these: they are warnings.
- A citation whose source was never opened, or cited without a theorem or page locator.
- A PDF that was never read: wrong names, lost arXiv ids, mangled capitals and empty metadata are visible only there.

## Trust flags

- Exit status 0 from pdflatex does not mean a clean build; the helper's strict mode or a log grep does ([build-and-submit](references/build-and-submit.md)).
- arXiv compiles with `tex`, `pdftex`, `latex` (dvips), `pdflatex` or `xelatex`, on TeX Live 2025 (default) or 2023; there is no LuaLaTeX option (arXiv TeX Live page, read 2026-12-09).
- cleveref on arXiv's TeX Live 2025 prints the same name for every `\cref`; select TeX Live 2023 or apply arXiv's workaround. `\autoref` names a lemma on a shared theorem counter "Theorem" (lab run).
- A DOI's Crossref BibTeX can be wrong: for Wiles 1995 it gives `pages={443}` and an unbraced title that BibTeX lowercases; zbMATH gives `443--551`.
- An arXiv BibTeX export (`eprint`, `archivePrefix`) renders under alpha, amsalpha and plain as title and year only: the arXiv id disappears.
- BibTeX has no comment syntax: an `@` inside a `%` line starts an entry.

## Load on demand

- Load [structure-and-exposition.md](references/structure-and-exposition.md) when planning, drafting or revising the content: what goes where, theorem statements, proofs, scoping, computer and AI assistance, empirical and cryptography variants.
- Load [latex-source.md](references/latex-source.md) when writing or fixing the source: class, preamble, theorem environments, references, macros, typography, figures, Unicode, HTML conversion.
- Load [bibliography.md](references/bibliography.md) when adding or checking references, software and data citations, or choosing BibTeX versus biblatex.
- Load [build-and-submit.md](references/build-and-submit.md) when building, reading the log, checking the PDF, submitting to arXiv or a journal, or answering a referee.
