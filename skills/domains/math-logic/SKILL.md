---
name: math-logic
description: "Decide whether a mathematical statement is provable, decidable or independent, and apply logical tools (decision procedures, absoluteness, forcing, compactness, o-minimality, reverse mathematics, proof mining) to settle questions in other fields."
license: MIT
metadata:
  author: AeonDave
  topic-source: "https://skilldb.dev/skills/mathematics-skills/mathematical-logic"
---

# Mathematical Logic

## Triage by problem shape

| Shape | Machinery | Call or theorem | Certifies / barrier | Load |
|---|---|---|---|---|
| Sentence over (Z,+,<) or about automatic sequences | Presburger, Büchi arithmetic | Z3 with timeout; Walnut `eval` | Decision; Presburger needs 2^2^(cn) time in the worst case | decidability |
| Sentence over (R,+,·,<) | Tarski QE, CAD | QEPCAD, Z3 NLSAT (QF only): `math-algebraic-geometry` | Decision; doubly exponential in variables | decidability |
| Statement over C, Q_p, F_q for all large q | Lefschetz, Ax–Kochen–Ershov, Ax | Ultraproducts, Łoś | Holds for almost all p only; AKE needs residue char 0 | decidability, model-theory |
| Solvability of a Diophantine family | MRDP; J. Robinson for Th(Q) | Reduce from halting | Undecidable over Z; over Q see `math-number-theory` | decidability |
| Linear recurrence: zero term, negative term | Baker, Skolem–Mahler–Lech | Skolem order ≤ 4, Positivity order ≤ 5 | General Skolem open (2026) | decidability |
| Question about sets of reals, ω₁, uncountable structures | Forcing, CH/MA, cardinal characteristics | Compute the logical form first | Shoenfield: Σ¹₂ facts cannot be forced | independence |
| Which axioms theorem T needs | Reverse mathematics; AC hierarchy | T ⇔ WKL₀/ACA₀/... over RCA₀; BPI, DC | Exceptions (RT²₂) outside the big five | independence |
| Fast-growing combinatorial statement | Provably total functions, ordinals | Goodstein, Paris–Harrington (PA), Kruskal (ATR₀), graph minor (Π¹₁-CA₀) | True, unprovable in the named theory | independence, proof-theory |
| Rational points on analytic or exponential sets | o-minimality, Pila–Wilkie | Definable in R_an,exp | C(ε)T^ε off the semialgebraic part; ineffective C | model-theory |
| Regularity, approximate groups | Stability, NIP, pseudofinite groups | Malliaris–Shelah; Hrushovski; Breuillard–Green–Tao | Better regularity under stability; BGT bounds ineffective | model-theory |
| Explicit bound from a noneffective proof | Proof mining, conservativity | Kohlenbach metatheorems | ∀∃ bounds; for convergence only metastability | proof-theory |
| Does this Lean theorem say what I mean | CIC, universes, axioms | `#print axioms` | Only the encoded statement; `math-lean-formalization` | proof-theory |

Siblings, optional: `math-computational-complexity` (complexity classes, proof complexity), `math-lean-formalization`, `math-homological-algebra` (size issues in categories), `math-algebraic-geometry` (real QE, CAD), `math-group-theory` (word problems), `math-number-theory` (Hilbert's tenth over number rings and Q), `math-research-conduct`.

## Trust flags

- Z3 `unsat` in a decided theory is a proof modulo Z3's correctness; `set_param(proof=True)` then `s.proof()` exports a proof term (Z3-specific rules, no standard checker). `unknown` establishes nothing either way: it is the expected answer on nonlinear integer arithmetic (undecidable; x³+y³=z³ gives `unknown`, reason `timeout`) and on quantifiers outside a decided fragment, and nonlinear real problems may loop. Set `s.set("timeout", ms)` on every solver and read `s.reason_unknown()`.
- `sat` with a model is a certificate only after you evaluate the hypotheses on the model yourself (`m.eval(..., model_completion=True)`).
- A finite-model search that finds nothing up to size n proves nothing about size n+1 or infinite models; a theory with only infinite models (dense order) shows every size fails.
- A forcing argument shows independence from ZFC only given Con(ZFC); a large-cardinal hypothesis raises the needed consistency assumption and must be named.
- An arithmetic statement (Collatz, Goldbach, RH in its Π⁰₁ form, twin primes) cannot be made independent by forcing, and AC or CH used in its proof is eliminable (Shoenfield). An independent Π⁰₁ sentence is true. Independence of such a statement needs a Gödel-type argument; SEP (2013) knows no Σ¹₂ statement in the interpretability degree of ZFC proved independent of ZFC.
- Transfer results come with exceptional sets: Lefschetz and Ax–Kochen give "all but finitely many p", the compactness proof bounds no exceptional prime, and exceptions occur (Terjanian over Q_2). Bounds from compactness, ultraproducts, Pila–Wilkie or Breuillard–Green–Tao are ineffective unless redone.
- Status lines (Skolem, Positivity, Hilbert 10 over Q, Cichoń hypotheses) change: quote year and source, recheck.

## Load on demand

- Load [decidability.md](references/decidability.md) when a theory, problem or tool must be classified as decidable or undecidable, or a decision procedure chosen and run.
- Load [independence-and-set-theory.md](references/independence-and-set-theory.md) when a statement may be independent of ZFC or PA, when choice or large cardinals are at stake, or when placing a theorem in reverse mathematics.
- Load [model-theory-as-a-tool.md](references/model-theory-as-a-tool.md) when compactness, ultraproducts, o-minimality, stability/NIP or nonstandard analysis could settle a question in algebra, geometry, number theory or combinatorics.
- Load [proof-theory-and-formal-systems.md](references/proof-theory-and-formal-systems.md) when incompleteness, consistency strength, conservativity, bound extraction or the logic behind Lean is at stake.
