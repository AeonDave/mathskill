# Bibliography

No entry is written from memory. Fetch it, compare it with the source you opened for the cited statement, fix it, and read it in the built PDF. Every requested export below was run on 2026-12-09; every rendering was built in the lab with TeX Live 2023 and BibTeX 0.99d.

## BibTeX or biblatex

| | BibTeX + `.bst` | biblatex + biber |
|---|---|---|
| Mathematics default | `amsalpha` (labels like [Wil95]) or `amsplain` (numeric) | Possible, less common |
| arXiv | Runs `bibtex` when no `.bbl` is uploaded | Runs the backend set in the biblatex configuration (biber, bibtex or bibtex8) |
| Uploaded `.bbl` | Always works; name it after the main `.tex` | Must come from the same backend as the document, and in a supported bbl format: TeX Live 2025 (default) takes only format 3.3 (biblatex 3.20); TeX Live 2023 takes 3.2 or 3.3 |
| This lab | Works | biber and biblatex are not installed |

Source: [arXiv TeX submissions, "Include .bib or .bbl files" and "Potential problems with biblatex .bbl files"](https://info.arxiv.org/help/submit_tex.html), read 2026-12-09; arXiv has run the bibliography tool itself since the April 2025 change to Submission 1.5. A `.bbl` is still the robust choice: it freezes the bibliography you checked. Get it with `python script/tex_build.py paper.tex --keep-build build/`.

Styles observed in recent arXiv sources: `alpha` and `amsalpha` in pure mathematics and theory, `splncs04` with `llncs`, hand-written `thebibliography` in short notes. `alpha`, `plain` and `amsalpha` all lowercase unbraced title words; the `ams*` styles print fields differently (no "In" before proceedings, "no. 3" for issue numbers).

## Where to get an entry, and what to fix

| Source | Request | What came back | Fix |
|---|---|---|---|
| Crossref DOI | `curl -sL -H 'Accept: application/x-bibtex' https://doi.org/10.2307/2118559` | `@article{Wiles_1995, title={Modular Elliptic Curves and Fermat’s Last Theorem}, ..., journal={The Annals of Mathematics}, publisher={JSTOR}, ..., pages={443} }` | Page range truncated; typographic apostrophe; unbraced capitals |
| zbMATH Open | Document page `https://zbmath.org/?q=an:0823.11029`, then its BibTeX link `https://zbmath.org/bibtex/00783777.bib` | `title = {Modular elliptic curves and {Fermat}'s {Last} {Theorem}}`, `journal = {Ann. Math. (2)}`, `pages = {443--551}`, `Zbl = {0823.11029}` | Usually ready; check the journal abbreviation style |
| DataCite DOI of an arXiv paper | `curl -sL -H 'Accept: application/x-bibtex' https://doi.org/10.48550/arXiv.2302.05537` | `@misc{..., doi = {10.48550/ARXIV.2302.05537}, ..., year = {2023}, ...}` (year of the first version) | Add the arXiv id and version to `note` |
| arXiv export | `curl -sL https://arxiv.org/bibtex/2302.05537` | `@misc{kelley2024..., year={2024}, eprint={2302.05537}, archivePrefix={arXiv}, primaryClass={math.NT}, ...}` (year of the latest version) | `eprint` is dropped by standard styles (below) |
| Project citation pages | PARI/GP [FAQ](https://pari.math.u-bordeaux.fr/faq.html), [GAP](https://www.gap-system.org/cite/), [LMFDB](https://www.lmfdb.org/citation) | `@manual` / `@misc` entries with a version or access date | Put the version you ran, not the version on the page |
| Lean/mathlib | Paper DOI `10.1145/3372885.3373824` | `author={The mathlib Community}`, `series={POPL ’20}`, `pages={367–381}` | Brace the corporate author; the venue in `booktitle` is CPP 2020; ASCII `--` in pages |

MathSciNet also exports BibTeX but needs a subscription; it was not exercised here. The OEIS URL `https://oeis.org/wiki/Citing_the_OEIS` returned an empty wiki page on 2026-12-09: take the OEIS citation form from the OEIS site itself and cite the sequence by its A-number.

## Renderings that reveal a bad entry

The four fetched entries above, unedited, under `\nocite{*}` (lab run, `pdftotext` of the result, rewrapped):

```text
[KM24] Zander Kelley and Raghu Meka. Strong bounds for 3-progressions, 2024.
[mC20] The mathlib Community. The lean mathematical library. In Proceedings of the 9th ACM SIGPLAN
       International Conference on Certified Programs and Proofs, POPL ’20, page 367–381. ACM, January 2020.
[Wil95a] Andrew Wiles. Modular elliptic curves and Fermat’s Last Theorem. Ann. Math. (2), 141(3):443–551, 1995.
[Wil95b] Andrew Wiles. Modular elliptic curves and fermat’s last theorem. The Annals of Mathematics, 141(3):443, May 1995.
```

That is `alpha`; `amsalpha` and `plain` lose the same information. Read off:

- **Lost arXiv id.** `alpha`, `amsalpha` and `plain` ignore `eprint`, `archivePrefix` and `primaryClass`: the preprint shows title and year only. Write `note = {arXiv:2302.05537v3}` (or use a style that prints eprints), in the plain form arXiv's reference harvesting expects: no braces, tildes or font commands inside the identifier ([arXiv TeX submissions, "Prepare the references carefully"](https://info.arxiv.org/help/submit_tex.html)).
- **Lowercased names.** `alpha`, `amsalpha` and `plain` lowercase unbraced title words: "fermat’s last theorem". Brace proper nouns and acronyms: `{Fermat}`, `{L}-functions`, `{GRH}`.
- **Corporate author parsed as a person.** "The mathlib Community" became first name "The mathlib", last name "Community", label [mC20]. Write `author = {{The mathlib Community}}`. Separate persons with ` and `, never commas; `Last, First` per person.
- **Unicode range.** `pages={367–381}` with an en dash renders as "page 367–381" under `alpha` and "p. 367–381" under `amsalpha`: the styles see one page. Use `367--381`.
- **Duplicate work.** The same paper fetched twice gives [Wil95a] and [Wil95b]; deduplicate keys before submission.

## Preprint or published version

- Cite the published version when it exists, unless the statement you use is only in the preprint ([Poonen, item 10](https://math.mit.edu/~poonen/papers/writing.pdf)).
- Cite an arXiv preprint with its version number or date (Poonen, item 11). arXiv's own export carries the latest version's year, the DataCite DOI the first version's: state which version you read.
- A paper that has both: journal fields plus `note = {arXiv:YYMM.NNNNN}`.
- Locate the claim: `\cite[Theorem~4.2]{key}` (Poonen, item 9). Without a locator the referee must search the cited work.
- Cite "forthcoming work" only when a public preprint exists (Poonen, item 12).

## Software and data

- Cite each system that produced a result in the paper, with the version actually run: the PARI/GP FAQ asks for the precise version for reproducibility, and its sample entry names version 2.15.4, older than what you run. GAP's page gives an entry for the current release (4.16.1, 2026), which is not the release you ran if your lab has 4.15.1.
- The PARI/GP FAQ entry starts with `@preamble("\usepackage{url}")`. BibTeX copies it into the `.bbl`, which LaTeX reads after `\begin{document}`; the build stops with `./paper.bbl:1: LaTeX Error: Can be used only in preamble.` (lab run). Delete that line and load `url` or `hyperref` in the preamble.
- BibTeX has no comment syntax: a `%` line containing `@preamble(...)` is still parsed as a preamble command (it broke the template build until removed). Keep `@` out of commentary in `.bib` files.
- Databases: cite the database once and the object by its label in the citation locator, as LMFDB suggests: `\cite[\href{https://www.lmfdb.org/EllipticCurve/Q/11.a2}{Elliptic Curve 11.a2}]{lmfdb}`, with an access date in `note`.
- Data and code archives: cite the archived, versioned record (a DOI or an arXiv `anc/` file of a given version), not a moving repository branch.

## Pre-submission bibliography check

1. Every `\cite` key resolves: no `Citation ... undefined` in the log, no `[?]` in the PDF.
2. Every entry was opened at the cited locator (`math-research-conduct`, source check).
3. Read the rendered list: author names, capitals, page ranges, arXiv ids, versions.
4. Mark entries generated by a tool or an AI system and recheck each against the source: fabricated or mangled references are the author's responsibility (arXiv generative-AI policy).
