# LaTeX source conventions

Conventions here prevent a build failure, a wrong rendering, or a source that arXiv, a journal or a co-author cannot use. Versions and arXiv facts were read on 2026-12-09; re-check them for a submission.

## Class

| Situation | Class | Watch for |
|---|---|---|
| Mathematics preprint or journal without a house class | `amsart` | `\begin{abstract}...\end{abstract}` goes after `\begin{document}` and before `\maketitle`; in the preamble it fails with `Missing \begin{document}` (lab run, TeX Live 2023). Front matter: `\address`, `\email`, `\subjclass[2020]{...}`, `\keywords{...}`, all printed on page 1 |
| General technical report, CS or physics preprint | `article` with `amsmath`, `amssymb`, `amsthm` | Load `amsthm` yourself; `amsart` loads it |
| Springer LNCS proceedings (most IACR and many CS conferences) | `llncs` with `splncs04.bst` | Its own theorem environments exist: do not redefine `theorem`, `lemma` |
| ACM venues | `acmart` | Format option and CCS concepts required by the venue |
| IEEE venues | `IEEEtran` | Venue-specific options |
| IACR Transactions (ToSC, TCHES) | `iacrtrans` | Not in arXiv's TeX Live 2023 package list: ship the `.cls` with the source |

arXiv's TeX Live 2023 package list includes `llncs` 2.22, `acmart` 1.90, `ieeetran` 1.8b, `amscls` 2.20.6, `cleveref` 0.21.4, `zref-clever` 0.3.6, but not `iacrtrans` or LIPIcs ([arXiv package list](https://info.arxiv.org/help/texlive_package_list.html)). Ship any class or style not on that list. Use the venue class only when the venue requires it; an `amsart` preprint is easier to reuse.

## An arXiv-safe preamble

- Only packages from TeX Live, or files shipped in the upload; no absolute paths; no file names with spaces ([arXiv common mistakes](https://info.arxiv.org/help/faq/mistakes.html)).
- No `\today` in `\date`: arXiv rebuilds PDFs and the date changes ([arXiv TeX submissions](https://info.arxiv.org/help/submit_tex.html)).
- No package that needs `-shell-escape` at build time. `minted` works only if the `_minted` cache directory is uploaded; hidden files and directories (names starting with `.`) are deleted at announcement (arXiv TeX Live page for minted; [TeX submissions, "Hidden files"](https://info.arxiv.org/help/submit_tex.html#hidden-files-will-be-deleted-upon-announcement)).
- Do not force drivers (`[pdftex]`) for `graphicx` or `hyperref`; do not set `\pdfoutput` (arXiv TeX submissions).
- `hyperxmp` must come after `hyperref`, with options moved to `\hypersetup`; `\usepackage` inside a group fails on TeX Live 2025, so use `\doublespacing`, not a bare `\doublespace` (arXiv TeX Live page, TeX Live 2025 notes).
- Set PDF metadata with `\hypersetup{pdftitle={...},pdfauthor={...}}`: `amsart` with plain `hyperref` leaves Title and Author empty in `pdfinfo` (lab run).
- `microtype` reduces bad line breaks (Poonen, item 41).

## Theorem environments

Use one counter for all numbered statements, numbered within sections ([Poonen, item 36](https://math.mit.edu/~poonen/papers/writing.pdf)):

```latex
\newtheorem{theorem}{Theorem}[section]
\newtheorem{lemma}[theorem]{Lemma}
\newtheorem{corollary}[theorem]{Corollary}
\theoremstyle{definition}
\newtheorem{definition}[theorem]{Definition}
\theoremstyle{remark}
\newtheorem{remark}[theorem]{Remark}
\numberwithin{equation}{section}
```

Use `\newtheorem*{theorem*}{Theorem}` or a restated environment for an unnumbered restatement in the introduction, and give the numbered version a `\label`.

## Cross-references

- Label by kind: `sec:`, `thm:`, `lem:`, `eq:`, `fig:`, `tab:`. A duplicated label is a multiply-defined warning and a wrong reference.
- `\eqref{eq:x}` for equations; `~` before `\ref` and `\cite` (`Theorem~\ref{thm:main}`).
- `cleveref` is loaded after `hyperref`. Use `\cref`/`\Cref` (capitalised at sentence start).
- `\autoref` takes its name from the counter: a lemma that shares the `theorem` counter prints as "Theorem 1.1" (lab run, TeX Live 2023). Use `cleveref`, or write `Lemma~\ref{...}` by hand.
- **arXiv and TeX Live 2025:** cleveref 0.21.4 has not been updated for TeX Live 2025, and on arXiv every `\cref` then shows the same name. arXiv's fixes: select TeX Live 2023 for the submission; switch to `zref-clever`; or add per environment `\AddToHook{env/theorem/begin}{\crefalias{section}{theorem}}` (arXiv TeX Live page). The hook line builds without change under TeX Live 2023 (lab run); its effect under 2025 was not tested here. Always read the arXiv-built PDF's references.

## Macros

- Few and semantic: `\newcommand{\Z}{\mathbb{Z}}`, `\DeclareMathOperator{\Gal}{Gal}` for upright operator names with correct spacing (Poonen, item 37).
- `\newcommand`, not `\def`: `\newcommand{\H}{...}` stops with `Command \H already defined` (lab run), while `\def\H` silently replaces the accent command a bibliography may need (Erd\H{o}s).
- No macros in the title or abstract: arXiv metadata needs them expanded, and HTML conversion handles them poorly.

## Typography that changes meaning or looks wrong

| Write | Not | Why |
|---|---|---|
| `f\colon X\to Y` | `f:X\to Y` | `:` gets relation spacing (Poonen, item 39) |
| `\{x : x \mid n\}` or `\{x \mid x>0\}` | `|` for divides or set-builder | `\mid` has relation spacing; `|` is an ordinary symbol |
| `a_1,\dots,a_n` / `a_1+\dots+a_n` | `...` | `\dots` chooses low or centred dots from the context; `\ldots`, `\cdots` force them |
| `\bigl(` ... `\bigr)` or plain brackets | `\left(` ... `\right)` everywhere | `\left`/`\right` cannot break across lines and add space; reserve them for tall content |
| `\text{for all } n` | `for all n` in math mode | Math-mode words are italic letters with no spaces |
| `x^{3/2}` | stacked fraction in an exponent | Poonen, item 58 |
| `align`, `gather`, `multline` | `eqnarray` | `eqnarray` leaves uneven space around the relation |
| Display ends with `.` or `,` as the sentence requires | Unpunctuated displays | The display is part of the sentence |
| `\qedhere` inside the final display or list | A tombstone alone on the next line | amsthm places the QED mark on the display line |

## Figures

| Engine | Include | arXiv |
|---|---|---|
| pdflatex | `.pdf`, `.png`, `.jpg` via `\includegraphics` | Recommended processor; no on-the-fly conversion, so no `-eps-converted-to.pdf` dependency |
| latex (dvips) | `.eps`, `.ps` only | Selected when the source uses EPS |
| xelatex | Both kinds | Offered since November 2025 |

Facts from [arXiv TeX submissions](https://info.arxiv.org/help/submit_tex.html) and the TeX Live page. Convert EPS to PDF yourself (`ps2pdf -DEPSCrop` per arXiv's sizes page) and inspect the result. TikZ and pgfplots compile on arXiv's TeX Live; for heavy plots, externalise to PDF and include that. Add alt text: `\includegraphics[alt={description}]{fig}` (the `alt` key is accepted by TeX Live 2023's graphicx, lab run; recommended by [arXiv's HTML guide](https://info.arxiv.org/help/submit_latex_best_practices.html)). Movies and animations go to `anc/`; a PDF with embedded JavaScript is rejected.

## Tables, algorithms, code

- Tables: `booktabs` (`\toprule`, `\midrule`, `\bottomrule`), numbers aligned on the decimal point or units in the header.
- Algorithms: `algorithm2e` or `algorithmicx` (both on arXiv's list). Put the algorithm the theorem is about in pseudocode, and the implementation in `anc/` or a repository.
- Listings: `listings` needs no shell escape; `minted` needs the uploaded `_minted` cache (minted 3 in TeX Live 2025 changed its options).

## Unicode and fonts by engine

- pdflatex reads UTF-8 text, but `$a ≤ b$` stops with `Unicode character ≤ (U+2264)` (lab run): write `\le` in math, and ASCII or `\'e`-style accents in the `.bib`.
- xelatex and lualatex take Unicode with `fontspec`/`unicode-math`. arXiv offers xelatex but no LuaLaTeX processor; on arXiv load fonts by file name (`\setmainfont{texgyrepagella-regular.otf}`), not by font name (arXiv TeX Live page).
- Check `pdffonts` for Type 3 (bitmap) fonts in the output (`build-and-submit`).

## Source hygiene

- One sentence per line: a referee's comment and a diff then point to one sentence.
- One main `.tex` plus `\input` files from relative paths; compilation on arXiv runs from the upload root.
- Keep comments free of private remarks: arXiv distributes the source.

## HTML conversion on arXiv

arXiv converts LaTeX to HTML with LaTeXML. Use packages from LaTeXML's supported list; use a standard front matter (`\title`, `\author`, `abstract`); write `\emph`, not `{\it ...}`, and `\section`, not hand-formatted headings; give figures alt text ([arXiv HTML best practices](https://info.arxiv.org/help/submit_latex_best_practices.html)). Preview the HTML during submission; a failed conversion leaves only the PDF.
