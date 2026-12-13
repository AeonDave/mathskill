# Infinite groups: decidability, Burnside, growth, amenability, open problems

## Decision problems by class
In general a finite presentation decides nothing. Novikov (1954) built a finitely presented group with unsolvable conjugacy problem; Novikov (1955) and Boone (1959) one with unsolvable word problem. Adian (1957) and Rabin (1958) showed triviality of a finite presentation undecidable, hence the isomorphism problem; their theorem covers every Markov property (finite, abelian, free, torsion-free, ...). Source for these attributions: [Aschenbrenner–Friedl–Wilton, *Decision problems for 3-manifolds and their fundamental groups*, §1](https://arxiv.org/abs/1405.6274) (AFW).

Before trying to decide a property of a presentation, place the group in a class where it is decidable:

| Class | Word | Conjugacy | Isomorphism | Source |
|---|---|---|---|---|
| Finitely presented, residually finite | Solvable: enumerate consequences of relators and finite quotients in parallel (McKinsey, Dyson, Mostowski) | Not implied | Not implied | AFW, proof of Thm 4.1 |
| Hyperbolic | Linear time (Dehn's algorithm) | Solvable | Solvable, torsion allowed | [Dahmani–Guirardel 2011](https://arxiv.org/abs/1002.2590); Sela for torsion-free |
| Automatic | Quadratic time; kbmag finds the structure | Unknown in general; solvable for biautomatic | — | AFW §4.2 (citing Epstein et al. 1992, Open Question 2.5.8) |
| One-relator | Solvable (Magnus) | Open in general | Open in general | [Linton et al. survey 2025, §1](https://arxiv.org/abs/2501.18306) |
| Polycyclic-by-finite | Solvable | Solvable | Solvable (Segal 1990); f.g. nilpotent earlier (Grunewald–Segal) | as cited in [this isomorphism-problem paper, introduction](https://web.stevens.edu/algebraic/alexeim/Publications/All_files_temp/isomorphism_revised_73.pdf) |
| Compact 3-manifold groups | Uniformly solvable (Thm 4.1) | Uniformly solvable (Thm 4.10, Préaux) | Solvable for closed orientable (Thm 4.20); membership solvable (Thm 4.11) | AFW |

- Solvability is uniform only where stated: a solution for each group in a class is weaker than one algorithm taking the presentation as input. Conjugacy solvability does not automatically pass to finite extensions, unlike the word problem (AFW §4.2).
- Decidability of residual finiteness for one-relator groups is open (survey above). Do not infer residual finiteness from a solvable word problem.
- Practical route for a given presentation: try kbmag for an automatic structure (certifies the word problem), check small cancellation C'(1/6) by hand or code (gives hyperbolicity), or recognise a 3-manifold group (`math-low-dimensional-topology`, SnapPy `fundamental_group()`).

## Burnside problems
B(m, n) is the free m-generator group of exponent n.

| Exponent n | Status of B(m, n), m ≥ 2 | Source |
|---|---|---|
| 1, 2, 3, 4, 6 | Finite (Burnside for 2, 3; Sanov for 4; M. Hall for 6) | classical |
| 5 | B(2,5) finite or infinite: open | check the Kourovka notebook |
| odd n ≥ 4381 | Infinite (Novikov–Adian 1968); Adian's 1975 monograph lowered this to odd n ≥ 665 | [Adian 2015 abstract](https://link.springer.com/article/10.1134/S0081543815040045); 665 is secondary ([Wikipedia: Burnside problem](https://en.wikipedia.org/wiki/Burnside_problem)), monograph not opened |
| odd n ≥ 101 | Infinite, announced by Adian 2015 with the full proof to appear separately; Wikipedia (read 2026-12-09) says it was never published | same; check again before citing |
| even n ≥ 2^48 with 2^9 dividing n (Ivanov 1994); even n ≥ 8000 (Lysënok 1996); with Novikov–Adian this covers all n ≥ 2^48 | Infinite | secondary summary only ([Wikipedia: Burnside problem](https://en.wikipedia.org/wiki/Burnside_problem)); read the papers before citing |

- Restricted Burnside problem (Zelmanov): for each m, n there are finitely many finite m-generator groups of exponent n, so a largest finite quotient R(m,n) exists. This does not decide whether B(m,n) is finite.
- Compute in finite p-quotients rather than with coset enumeration on B(m,n), which cannot terminate when B(m,n) is infinite. ANUPQ imposes the exponent law during the p-quotient: `Pq(F : Prime := 5, ClassBound := c, Exponent := 5)` ([ANUPQ ch. 4](https://docs.gap-system.org/pkg/anupq/doc/chap4.html); doc-verified, not in the lab).

## Growth, amenability, Tits alternative
- Polynomial growth implies virtually nilpotent (Gromov); a finitely generated linear group over a field contains F₂ or is virtually solvable (Tits). Use these to reduce: polynomial growth → nilpotent machinery (polycyclic tools); linear without F₂ → solvable machinery.
- Groups without F₂ need not be amenable: Ol'shanskii's Tarski monsters and Adian's free Burnside groups of large odd exponent refute von Neumann–Day; Ol'shanskii–Sapir gave finitely presented examples.
- Thompson's F. The [Lean solution](https://github.com/openai/math/blob/0a7d702ba75d/lean/OAI/GroupTheory/Thompson/Main.lean#L15-L69) rules out a normalized positive left-invariant mean. Multiplication is pinned to composition on the dyadic PL homeomorphisms, so the existential group instance does not change the question. The intermediate boundary theorem gives a finite set and a formula depending on a Lipschitz parameter. It does not give a numerical constant for x₀,x₁. To convert a lower bound b for max |hA △ A|/|A| over h in a finite set to one for specified generators, exhibit words of length ≤L for those h. Telescoping gives b/L. Divide again by two for the one-way exit fraction. For an extension via invariant means on finite subsets see [Juschenko, §§1–2](https://arxiv.org/abs/2612.04474). Check that the mean gives full mass to the finite containment events used by the recursion. An invariant mean on points alone does not supply this.

**Test a recursive action.** The [finite-average proof, §2](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Thompsons-group-F-is-nonamenable-September-23-2026/build/sections/finite-proof.tex#L172-L313) compares scalar correlations of colors on pairs of intervals. For a transfer, exhibit fixed maps carrying the pairs to a common reference pair and preserving the normalized restrictions used by the color recursion. The refinement level may depend on the finite sample A and must work on A and every hA. The maps must be fixed before A. Positive gaps and internal endpoints matter. An increasing homeomorphism cannot take adjacent intervals to a separated pair. For D parents with D children each, comparing one sibling mean to the parent mean leaves D nested pairs out of D². Pay for those by the norm bound. Treating them as separated can erase the entire error term.

## Open problems: how to cite
- The Kourovka notebook is the standard list ([arXiv:1401.0300](https://arxiv.org/abs/1401.0300)). As of v51 (30 Nov 2026) it is the 21st edition with 150 new problems. Problems marked ♯ have AI-proposed solutions not yet confirmed and count as unsolved; an "Archive of Solved Problems" holds the rest. Updates also appear on the [editors' site](https://kourovkanotebookorg.wordpress.com/).
- Cite as "Kourovka Notebook, Problem N.k (21st ed., arXiv:1401.0300v51)". N is the edition in which the problem first appeared, so the number is stable across editions while the comments change: quote the version you read.

## Residual finiteness and profinite rigidity
- Residual finiteness gives the word-problem algorithm above and makes finite quotients a complete invariant of elements, not of groups.
- Profinite rigidity: Bridson–McReynolds–Reid–Spitler constructed arithmetic Kleinian groups determined up to isomorphism among finitely generated residually finite groups by their finite quotients ([Annals 192 (2020), arXiv:1811.04394](https://arxiv.org/abs/1811.04394)). Rigidity "relative to a class" (e.g. among lattices or 3-manifold groups) is a different, weaker statement; name the class.

## Random and generic groups
- Gromov density model: m ≥ 2 generators, (2m−1)^{dℓ} random relators of length ℓ. For d < 1/2 the group is infinite hyperbolic with probability → 1 as ℓ → ∞; for d > 1/2 it collapses (trivial, up to the parity effect of the exact model); for d < 1/12 it is C'(1/6) small cancellation ([Ollivier, CMH, Thm 5 and §1](https://ems.press/content/serial-article-files/43093)).
- "Generic" or "random" statements are limits of proportions over presentations as relator length grows, in a stated model. They say nothing about a specific group, and they change with the model (density vs few-relator vs random quotient of a hyperbolic group). State the model and the parameter that goes to infinity.
