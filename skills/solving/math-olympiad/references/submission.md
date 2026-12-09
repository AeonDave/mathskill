# Produce a contest submission

Put each problem statement or identifier immediately before its solution. Give each symbol a single meaning within that solution. For an exact answer, display the value and the short derivation establishing completeness. A diagram should expose the construction; the proof must justify any incidence or ordering it uses.

For a PDF request, prepare a standalone `.tex` source. Standard `article` with `amsmath` and `amssymb` suffices for most submissions. Build in an output directory separate from the source. With TeX Live, create the output directory first, then run:

```sh
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode -output-directory=build solution.tex
```

Repeat the build if labels or cross-references changed. Read the log for undefined references, missing characters, and significant overfull boxes. Open the resulting PDF and check the first and last lines of each solution, the math signs in the final answer, and any diagram near a page break. If TeX is unavailable, supply the source and identify the unperformed build. When a text answer was requested, deliver the proof directly.
