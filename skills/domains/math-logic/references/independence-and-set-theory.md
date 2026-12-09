# Independence, absoluteness, consistency strength, reverse mathematics, choice

## First test: can the statement be independent by forcing at all?

Compute the logical form before suspecting independence.

- **Shoenfield absoluteness**: for a Σ¹₂ sentence φ and any complete Boolean algebra B, V ⊨ φ iff V^B ⊨ φ ([SEP, Large Cardinals and Determinacy, Thm 4.9](https://plato.stanford.edu/entries/large-cardinals-determinacy/)). Arithmetic sentences (Π⁰_n, Σ⁰_n) are Σ¹₂, so forcing never changes Goldbach, twin primes, the Riemann hypothesis (Π⁰₁ form), Collatz, or any statement about finite objects or computable sequences. SEP notes there are no known Σ¹₂ statements in the interpretability degree of ZFC that are known to be independent of ZFC.
- **Choice and CH are free for such statements**: Shoenfield also holds between V and L, and L ⊨ ZFC + GCH. Hence if ZFC + GCH proves a Σ¹₂ or Π¹₂ sentence, ZF proves it. Using Zorn's lemma, an ultrafilter or CH in a proof of a number-theoretic statement is eliminable in principle; say so rather than listing AC as a hypothesis of the result.
- Independence of an arithmetic statement can only come from Gödel-type phenomena (consistency statements, fast-growing functions; see the table below). An observed failure to prove a conjecture is never evidence of independence.
- **With large cardinals the absolute zone widens**: assuming a proper class of Woodin cardinals, the whole theory of L(R) cannot be changed by forcing (Woodin; SEP Thm 4.10). Statements about projective sets are then settled modulo that hypothesis; name it.
- **Shape of a genuinely independent statement**: it quantifies over arbitrary subsets of R or of ω₁, over uncountable structures (abelian groups of size ℵ₁, C(X) for large compact X, Banach spaces of density > ℵ₀), or compares uncountable cardinals.

## Known independent statements outside set theory

| Statement | Status | Source |
|---|---|---|
| CH; values of cardinal characteristics (b, d, add/cov/non/cof of null and meager) | Independent; all ten entries of Cichoń's diagram can be pairwise distinct, proved assuming four strongly compact cardinals (Goldstern–Kellner–Shelah); check later work for weaker hypotheses | [arXiv 1708.03691](https://arxiv.org/abs/1708.03691) |
| Whitehead problem (Ext(A,Z)=0 ⇒ A free?) | V=L: every Whitehead group is free; MA + ¬CH: a non-free Whitehead group exists (Shelah 1974, *Israel J. Math.* 18). Remains undecidable under CH, even GCH (Shelah 1977, 1980) | [Whitehead problem](https://en.wikipedia.org/wiki/Whitehead_problem) |
| Kaplansky: every homomorphism from C(X) into a Banach algebra is continuous | CH ⇒ counterexamples (Dales, Esterle, mid-1970s); consistent with ZFC that it holds (Solovay, Woodin 1976). Book: Dales–Woodin, *An Introduction to Independence for Analysts* (CUP 1987) | [Kaplansky's conjectures](https://en.wikipedia.org/wiki/Kaplansky%27s_conjectures) |
| Suslin hypothesis | Consistent (Solovay–Tennenbaum 1971); Suslin lines exist in forcing models (Jech 1967, Tennenbaum 1968) and under ◇ (Jensen) | [Suslin's problem](https://en.wikipedia.org/wiki/Suslin%27s_problem) |
| Borel conjecture (strong measure zero ⇒ countable) | CH refutes it (Sierpiński 1928); consistent (Laver 1976, *Acta Math.* 137). Dual Borel conjecture also independent (Carlson 1993) | [Strong measure zero set](https://en.wikipedia.org/wiki/Strong_measure_zero_set) |
| All projective sets Lebesgue measurable | Consistent relative to an inaccessible (Solovay); the inaccessible is necessary for measurability (Shelah) and for the perfect set property of Π¹₁ sets; not for the Baire property. "All Σ¹₂ sets measurable and Baire" is independent relative to Con(ZFC) alone (Martin–Solovay) | SEP Large Cardinals, Thm 2.5 and following paragraph |

Working rule: when a proof attempt in analysis or algebra needs a choice of ℵ₁ objects meeting ℵ₁ constraints or a diagonalization of length continuum, test whether CH (or MA) proves the statement and its negation is consistent before spending more effort; cite Dales–Woodin for analytic examples.

## Consistency strength and large cardinals

- Independence from ZFC is always relative: "Con(ZFC) ⇒ Con(ZFC + φ) and Con(ZFC + ¬φ)". If one side needs a large cardinal, state the exact one (inaccessible, measurable, n Woodin cardinals, supercompact). "ZFC + there is an inaccessible" is not provably consistent from ZFC (SEP Large Cardinals §1).
- Calibrations to know: projective determinacy follows from infinitely many Woodin cardinals; Π¹_{n+1}-determinacy from n Woodin cardinals with a measurable above (Martin–Steel 1985); AD^{L(R)} from ω Woodin cardinals with a measurable above (Martin–Steel–Woodin; SEP Thm 3.12, 3.13).
- A proof assistant fixes its strength: Lean's kernel theory is consistent relative to ZFC + {there are n inaccessibles : n < ω}; see `proof-theory-and-formal-systems.md`.

## Reverse mathematics: placing a theorem

Base theory RCA₀ (Δ⁰₁ comprehension, Σ⁰₁ induction). Big five, strictly increasing in provable theorems ([SEP, Reverse Mathematics §4](https://plato.stanford.edu/entries/reverse-mathematics/)):

| System | Equivalent over RCA₀ (examples from SEP §4) | First-order strength / ordinal |
|---|---|---|
| RCA₀ | Computable mathematics; intermediate value theorem | Π⁰₂-conservative over PRA; ω^ω |
| WKL₀ | Heine–Borel, Brouwer fixed point, separable Hahn–Banach, Peano existence for ODEs, completeness and compactness theorems, prime ideals in countable commutative rings | Π¹₁-conservative over RCA₀ (Harrington); equiconsistent with PRA |
| ACA₀ | Bolzano–Weierstrass, monotone convergence, König's lemma, RTⁿ_k for n ≥ 3, bases of countable vector spaces, maximal ideals of countable rings, algebraic closure (strong form) | Conservative over PA for arithmetic sentences (Friedman 1976); ε₀ |
| ATR₀ | Comparability of countable well-orders, perfect set theorem, Luzin separation | Γ₀; Π¹₁-conservative over predicative ramified analysis |
| Π¹₁-CA₀ | Cantor–Bendixson theorem | impredicative |

- **Upper bound**: prove T in the system. **Reversal**: derive the system's comprehension axiom from T over RCA₀.
- Computability heuristics that predict the level: a computable instance with no computable solution ⇒ T is not provable in RCA₀ (REC is an ω-model); a computable instance all of whose solutions compute the halting set ⇒ T implies ACA₀; solutions of low degree for every instance (low basis theorem) ⇒ T does not imply ACA₀.
- Exceptions exist: RT²₂ is not in the big five: it is unprovable in WKL₀, does not imply ACA₀ (Seetapun–Slaman 1995) nor WKL₀ (Liu 2012) (SEP §4.2), and is Π⁰₃-conservative over IΣ₁ ([Patey–Yokoyama, arXiv 1601.00050](https://arxiv.org/abs/1601.00050)). For combinatorial principles consult the Reverse Mathematics Zoo before claiming a new separation.
- The countable coding matters: "every field has an algebraic closure" for countable fields is a theorem about codes; uncountable versions are outside second-order arithmetic.

## Natural statements independent of a named theory

All are true (provable in ZFC, indeed in modest second-order systems); "independent" means unprovable in the named theory.

| Statement | Unprovable in | Source |
|---|---|---|
| Transfinite induction up to ε₀ | PA (Gentzen 1936: it proves Con(PA)) | [SEP, Gödel's incompleteness theorems](https://plato.stanford.edu/entries/goedel-incompleteness/) §4.5 |
| Paris–Harrington finite Ramsey | PA (1977) | same |
| Goodstein's theorem | PA (Kirby–Paris 1982) | same |
| Kruskal's tree theorem | ATR₀ and every predicatively justified theory (Friedman); ordinal: small Veblen ordinal (Rathjen–Weiermann 1993) | SEP same §; [Kruskal's tree theorem](https://en.wikipedia.org/wiki/Kruskal%27s_tree_theorem) |
| Graph minor theorem, and its finite form for graphs of size ≤ n+i | Π¹₁-CA₀ (Friedman–Robertson–Seymour 1987) | [Robertson–Seymour theorem](https://en.wikipedia.org/wiki/Robertson%E2%80%93Seymour_theorem) |

Use: a combinatorial Π⁰₂ statement whose witness function would dominate the provably total functions of PA (Hardy hierarchy below ε₀) cannot have a PA proof; check the growth rate before trying elementary induction.

## Choice: what needs it

From [SEP, The Axiom of Choice §§4–5](https://plato.stanford.edu/entries/axiom-choice/):

- **Equivalent to AC**: every vector space has a basis (Blass 1984); Tychonoff (Kelley 1950); every commutative ring with 1 has a maximal ideal (Hodges 1979); Krein–Milman for dual unit balls (Bell–Fremlin 1972); downward Löwenheim–Skolem–Tarski; κ² = κ for infinite κ (Tarski 1924).
- **Boolean prime ideal theorem (BPI) suffices, strictly weaker than AC** (Halpern–Lévy 1971): compactness and completeness of first-order logic, Stone representation, Tychonoff for compact Hausdorff spaces, existence of a non-measurable set of reals. Algebraic closures exist from compactness.
- **Dependent choice (DC)** suffices for most separable analysis and is not provable in ZF. ZF + DC + "every set of reals is Lebesgue measurable" is consistent relative to an inaccessible (Solovay 1970), so a construction of a non-measurable set, a Hamel basis of R over Q, or a non-principal ultrafilter on N needs more than DC.
- For theorems about countable or separable objects, reverse mathematics gives a sharper answer than the AC hierarchy; for arithmetic statements choice is eliminable (first section).
