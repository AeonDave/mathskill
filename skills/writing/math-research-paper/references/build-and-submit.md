# Build, check and submit

A build is finished when the log has no error, undefined reference, undefined citation or multiply defined label, and the PDF has been read. arXiv facts below were read from info.arxiv.org on 2026-12-09; they change, so re-read the linked pages before submitting.

## Build with the helper

`script/tex_build.py` (repository root; Python 3.9+, standard library) builds in a temporary directory and writes back only the PDF and `PAPER.build.log`.

```sh
python script/tex_build.py paper.tex                         # strict: exit 1 and no PDF on any error,
                                                             # undefined ref/cite or duplicate label
python script/tex_build.py paper.tex --draft                 # publish anyway, still list the problems
python script/tex_build.py paper.tex --json                  # one JSON object, for scripts
python script/tex_build.py paper.tex --keep-build build/     # keep .aux, .bbl, .log (the .bbl is for arXiv)
python script/tex_build.py paper.tex --engine lualatex --bib none --wsl never --overfull 5 --timeout 180
```

- Engine flags are always `-no-shell-escape -halt-on-error -interaction=nonstopmode -file-line-error`. It uses `latexmk` when present; otherwise it runs the passes itself, with `bibtex` when the `.aux` has `\bibdata` and `biber` when a `.bcf` appears.
- On Windows with no TeX on PATH, `--wsl auto` reruns the build inside WSL with translated paths (`D:\x\paper.tex` becomes `/mnt/d/x/paper.tex`); `"host": "wsl"` in the JSON says it happened.
- Exit status: 0 PDF published; 1 build or strict check failed, nothing published (an older PDF is left untouched); 2 usage error or no TeX engine reachable.

Real run on the skill's template from Windows (2026-12-09, TeX Live 2023 in WSL):

```text
{"ok": true, "pdf": "...\\paper.pdf", "log": "...\\paper.build.log", "host": "wsl", "engine": "pdflatex",
 "bib": "bibtex", "passes": 3, "pages": 2, "errors": [], "undefined_references": [],
 "undefined_citations": [], "duplicate_labels": [], "overfull": {"count": 0, "worst_pt": 0.0},
 "missing_characters": [], "bib_warnings": []}
```

The same source with one `\cref` to a missing label: `FAILED: no PDF published (2 pages, pdflatex+bibtex, 3 passes, wsl)`, `undefined references: lem:typo`, exit 1; an older `paper.pdf` is left untouched. When the summary notes that auxiliary files were still changing at the pass limit, grep the log for `Rerun to get` before trusting the cross-references.

## Build without the helper

```sh
pdflatex -interaction=nonstopmode -halt-on-error -file-line-error paper.tex
bibtex paper            # biblatex documents: biber paper
pdflatex -interaction=nonstopmode -halt-on-error -file-line-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error -file-line-error paper.tex
# or, where installed:
latexmk -pdf -interaction=nonstopmode -halt-on-error paper.tex
```

pdflatex exits 0 with undefined references and citations; on the template's first pass it printed seven `Reference ... undefined` warnings and one `Citation ... undefined` and still exited 0 (lab run). Never use the exit code alone. On Windows without native TeX, run the same commands inside WSL from the paper's directory under `/mnt/<drive>/`.

## Read the log

```sh
grep -nE 'LaTeX Error|^\./.*:[0-9]+:|undefined|multiply defined|Rerun to get|Overfull|Missing character|Font Warning' paper.log
```

| Message (as printed) | Meaning | Action |
|---|---|---|
| `./paper.tex:33: LaTeX Error: Missing \begin{document}.` | file:line error; here an `amsart` abstract in the preamble | Fix at the line |
| `LaTeX Warning: Reference `sec:proof' on page 1 undefined` | Missing label or pass not yet rerun | Rerun; if it stays, fix the label |
| `LaTeX Warning: Citation `PARI2' on page 1 undefined` | Key absent from `.bib`, or BibTeX not run | Check `.blg` and the key |
| `Label ... multiply defined` | Two `\label`s with one name | Rename one |
| `Overfull \hbox (59.6542pt too wide) in paragraph at lines 72--72` | Text in the margin (here a verbatim line) | Fix anything over a few points |
| `Missing character: There is no ... in font ...` | Glyph silently dropped | Change the font or the input |
| `LaTeX Font Warning: Font shape ... undefined` | Substituted font | Check that the substitute is acceptable |
| `./paper.bbl:1: LaTeX Error: Can be used only in preamble.` | A `@preamble` in the `.bib` (`bibliography`) | Remove it |

## Check the PDF itself

```sh
pdfinfo paper.pdf                 # pages, page size, Title/Author metadata
pdffonts paper.pdf                # every font: emb = yes; type 3 means bitmap fonts
pdftotext -layout paper.pdf - | grep -nE '\?\?|\[\?\]'    # unresolved references that survived
pdftotext -layout paper.pdf - | head -60                   # read title, abstract, Theorem 1.1
```

Template output (lab): `pdfinfo` gives `Title: Integers that are not sums of two squares`, `Pages: 2`, `Page size: 612 x 792 pts (letter)` (use the `a4paper` class option for A4); `pdffonts` lists 14 fonts, all `Type 1` and embedded; the `??` grep finds nothing. Read the rendered abstract and every theorem statement against the source: a missing hypothesis or a wrong reference name is visible only there.

## arXiv submission

- **Processor and TeX Live.** `pdflatex` (PDF/PNG/JPG figures), `latex` (EPS), `xelatex`, `tex`, `pdftex`; TeX Live 2025 by default, 2023 selectable ([TeX Live at arXiv](https://info.arxiv.org/help/faq/texlive.html)). arXiv builds the PDF; you must view it before the submission completes ([TeX submissions](https://info.arxiv.org/help/submit_tex.html)).
- **Upload.** One `.tex` or a `.tar.gz`/`.zip` with the main file, `\input` files, figures, shipped `.cls`/`.sty`, and the `.bbl` named after the main file. Exclude `.aux`, `.log`, `.pdf` of the paper, unused figures, backups, journal templates and referee letters. Include `.ind` (makeindex is not run) and `.gls`/`.nls` files. Compilation runs from the upload root. Spaces and characters like `&` in file names are converted to `_`, which breaks your `\includegraphics` lines ([common mistakes](https://info.arxiv.org/help/faq/mistakes.html)).
- **00README.** In Submission 1.5 a JSON `00README` is generated during upload (compiler, `texlive_version`, `sources` with `usage: toplevel|include|ignore`, `stamp`); writing one yourself is neither required nor recommended ([00README](https://info.arxiv.org/help/00README.html)).
- **Ancillary files.** Code, data, large figures and movies go in `anc/` at the root of the archive; no TeX files there; they are fixed per version ([ancillary files](https://info.arxiv.org/help/ancillary_files.html)).
- **Size.** arXiv's [sizes page](https://info.arxiv.org/help/sizes.html) asks for efficient figures (JPEG for photos; PDF or PNG for line art), warns since February 2026 on images over 34 megapixels, and does not accept submissions with figures omitted.
- **Metadata** ([preparing metadata](https://info.arxiv.org/help/prep.html)). ASCII only. Abstract: at most 1920 characters, no word "Abstract", macros expanded, no `~` or `\,`, arXiv ids as `arXiv:YYMM.NNNNN`. Comments: pages and figures, "to appear in" (frozen with the version). MSC-class (math): `14J60 (Primary) 14F05, 14J26 (Secondary)`; ACM-class (cs): `F.2.2; I.2.7`. Journal-ref and DOI only for the published version; they can be added later without a new version.
- **Category.** One primary category plus cross-lists; moderators may reclassify or remove cross-lists ([moderation](https://info.arxiv.org/help/moderation/index.html)). New submitters or new categories may need endorsement ([submission overview](https://info.arxiv.org/help/submit/index.html)).
- **Licence.** Chosen per version and irrevocable: CC BY 4.0, CC BY-SA 4.0, CC BY-NC-SA 4.0, CC BY-NC-ND 4.0, arXiv perpetual non-exclusive licence 1.0, or CC0; CC0 conflicts with a later copyright transfer ([licences](https://info.arxiv.org/help/license/index.html)). Check the target journal's preprint policy before choosing.
- **Rate and timing.** Two new submissions per author per calendar month (UTC), three active at a time; replacements limited to one per week after version 5 (moderation page). Submissions received by 14:00 US Eastern are usually announced at 20:00 Eastern.
- **Replacements.** Every change after announcement is a new version; older versions stay public; say in Comments what changed ([replacements](https://info.arxiv.org/help/replace.html)).

## Pre-submission checklist

1. Strict build passes; log grep is empty; `pdftotext` shows no `??`.
2. Title, abstract and Theorem 1.1 make the same claim, with the same hypotheses and range, as the proof delivers.
3. Every citation opened at its locator; bibliography read in the PDF.
4. Computations: version, command, certificate, running time, code in `anc/` or an archive.
5. AI use disclosed as required by arXiv and the journal (`structure-and-exposition`).
6. Fixed `\date`, metadata set, fonts embedded, figures in the processor's formats, no private comments in the source.
7. Archive rebuilt from a clean directory containing only the files to upload.

## Journal submission

Follow the journal's instructions for authors (class, anonymity, length, source at acceptance). Keep the arXiv version and the journal version mathematically identical, or say what differs. Before transferring copyright, check that it is compatible with the arXiv licence already granted.

## Answering a referee

- Quote each comment, then state what changed and where (theorem, page and line in the new version), or why not, with the mathematical reason.
- Treat a reported gap as real until a written argument closes it; if the fix changes a statement, change the title, abstract and introduction too.
- Send a diff of the source (for example `latexdiff old.tex new.tex > diff.tex`, when installed) and the new PDF; rebuild strictly.
- Do not post the referee's text on arXiv: arXiv does not accept work containing verbatim referee comments (moderation page). Replace the arXiv version with a Comments line such as "v2: corrected proof of Lemma 3.4".
