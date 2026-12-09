# Produce a contest submission

Put each problem statement or identifier immediately before its solution. Give each symbol one meaning within a solution. For an exact answer, display the value and the short argument that the list is complete: "the answer is n = 1, 3" needs both the verification and the exclusion of all other n. A diagram may show the construction, but the text must justify every incidence and ordering read from it ("D lies between B and C", "the circles meet at two points").

Write as a marker reads:

- State the claim of each lemma before its proof. Name the case split ("Case 1: p = 2. Case 2: p odd.") and close each case.
- For a construction, give the object explicitly and verify each condition. "It is easy to check" loses points when the check is the hard part.
- Quote only results the competition accepts. Prove a lesser-known lemma (LTE, Zsigmondy for a specific exponent) inline when its proof is short.
- Recheck the final answer against small cases computed independently, after the write-up. Copying errors appear here.

For TeX or a PDF, write a standalone `article` with `amsmath` and `amssymb` and build it with the `math-research-paper` workflow: `python script/tex_build.py solution.tex`. It fails on undefined references and runs through WSL on Windows. Open the PDF and check the signs in the final answer and any displayed formula near a page break. If no TeX engine is reachable, deliver the source and state that the build was not performed. When a text answer was requested, give the proof directly.
