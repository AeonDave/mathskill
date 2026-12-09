# Proof theory and formal systems

## Completeness and incompleteness, stated exactly

| Theorem | Applies to | Gives | Does not give |
|---|---|---|---|
| Gödel completeness (1930) | First-order logic, countable or arbitrary languages | Valid ⇔ derivable; validities are recursively enumerable | A decision procedure: validity is undecidable (Church–Turing). Nothing for second-order logic with full semantics, which has no complete calculus |
| First incompleteness (Gödel 1931, Rosser 1936) | F consistent, recursively axiomatized, interpreting Robinson's Q | A Π⁰₁ sentence neither provable nor refutable in F. Gödel's form needs F 1-consistent for non-refutability; Rosser's sentence needs only consistency ([SEP, Gödel's incompleteness theorems §2, "Rosser's improvement"](https://plato.stanford.edu/entries/goedel-incompleteness/)) | Incompleteness of decidable theories (Presburger, RCF, ACF are complete) or of theories not recursively axiomatized (true arithmetic is complete) |
| Second incompleteness | F as above with a provability predicate satisfying the derivability conditions (PA, ZFC, and much weaker systems) | F ⊬ Con_F | It depends on the canonical provability predicate: nonstandard formalizations (Feferman's) can make "Con_F" provable (SEP §3.3) |
| Tarski undefinability | Arithmetic truth | No arithmetic formula defines truth for arithmetic sentences | — |
| MRDP | Every r.e. set is Diophantine | For every such F a polynomial whose unsolvability over N is true and unprovable in F (SEP §4.4) | — |

Consequences to use directly:

- **An independent Π⁰₁ sentence is true.** If ∀n ψ(n) (ψ decidable) were false, a counterexample n₀ would yield a proof of its negation in Q. So "Goldbach might be independent of PA" implies "Goldbach is true" for that sentence; a Π⁰₁ conjecture can be refuted only by a counterexample.
- A Π⁰₂ or Σ⁰₁ statement has no such guarantee: independence of ∀x∃y φ says nothing about its truth.
- Proving "φ is independent of ZFC" requires assuming at least Con(ZFC); state it.
- Independence of ZFC via an arithmetic statement is obtained by consistency statements, reflection, or functions growing faster than every provably total function, not by forcing (`independence-and-set-theory.md`).

## Consistency strength and provably total functions

| Theory | Proof-theoretic ordinal | Provably total recursive functions | Conservation facts |
|---|---|---|---|
| PRA, IΣ₁, RCA₀, WKL₀ (equiconsistent) | ω^ω | primitive recursive | IΣ₁ Π⁰₂-conservative over PRA (Parsons); RCA₀ has first-order part IΣ₁ (Friedman 1976); WKL₀ Π¹₁-conservative over RCA₀ (Harrington), hence Π⁰₂-conservative over PRA |
| PA, ACA₀ | ε₀ | those dominated by the fast-growing hierarchy below ε₀ | ACA₀ conservative over PA for arithmetic sentences (Friedman 1976) |
| ATR₀ | Γ₀ | — | Π¹₁-conservative over predicative ramified analysis |
| RCA₀ + RT²₂ | — | — | Π⁰₃-conservative over IΣ₁ ([Patey–Yokoyama, arXiv 1601.00050](https://arxiv.org/abs/1601.00050)), so it is finitistically reducible |

Source for the rows without a link: [SEP, Reverse Mathematics §4](https://plato.stanford.edu/entries/reverse-mathematics/). Most big-five systems prove the consistency of the preceding one, but RCA₀ and WKL₀ are equiconsistent: inclusion order and consistency order differ.

- **Using conservativity**: a ∀x∃y φ(x,y) theorem (φ Δ⁰₀) proved with compactness arguments that formalize in WKL₀ has a primitive recursive witness function; one proved by Bolzano–Weierstrass or arithmetic comprehension (formalizable in ACA₀) has a witness function below ε₀. This predicts the size of bounds before extraction.
- **Using provably total functions**: if the natural witness function of a Π⁰₂ combinatorial statement eventually dominates every function provably total in a theory T, the statement is unprovable in T (Paris–Harrington, Goodstein for PA).

## Cut elimination and Herbrand

- **Herbrand's theorem**: if pure first-order logic proves ∃x φ(x) with φ quantifier-free, then some finite disjunction φ(t₁) ∨ … ∨ φ(t_k) of term instances is a tautology. This turns a classical existence proof in a universal theory into a finite list of candidate witnesses.
- Cut elimination makes the witnesses explicit, but the size of the cut-free proof can be non-elementary in the original proof size; extraction is feasible only for proofs of modest logical complexity. For arithmetic, use the functional interpretation below rather than raw cut elimination.

## Proof mining: bounds from noneffective proofs

- **Shape**: an analysis theorem proved by compactness, contradiction or ineffective limits (fixed points, ergodic averages, asymptotic regularity, convex optimization), where you want explicit rates or uniform bounds.
- **Method**: Kohlenbach's monotone functional interpretation and its logical metatheorems for abstract metric, normed, hyperbolic and uniformly convex spaces: for ∀∃ conclusions, bounds can be extracted that depend only on majorants of the data (norm bounds, moduli of convexity or continuity), not on the space or the points. Reference: Kohlenbach, *Applied Proof Theory* (Springer 2008). Example: an explicit rate of asymptotic regularity for Cesàro means depending only on a norm bound and a modulus η of uniform convexity ([arXiv 2204.04100](https://arxiv.org/abs/2204.04100)). Nonstandard proofs that use saturation are covered by 2026 metatheorems for structures in positive bounded logic ([arXiv 2607.15958](https://arxiv.org/abs/2607.15958)).
- **Barrier**: convergence ∀ε∃n∀m≥n |x_m − x_n| < ε is Π⁰₃; a computable rate need not exist even for computable monotone bounded sequences (Specker sequences, SEP Reverse Mathematics §1.3). Ask for a rate of metastability, ∀ε ∀g ∃n ∀i,j ∈ [n, n+g(n)] |x_i − x_j| < ε, which is ∀∃ and extractable; do not promise a rate of convergence from a general proof.
- **Workflow**: identify the logical form of the conclusion and every ineffective principle used (WKL, sequential compactness, excluded middle on Σ⁰₁ facts); replace each by its quantitative version; carry majorants through; check the final bound on an instance.

## The type theory behind Lean, to judge a formal statement

- Lean 4's kernel implements a dependent type theory with inductive types (a variant of the calculus of inductive constructions): a universe hierarchy Sort u, with Prop = Sort 0 impredicative and proof-irrelevant; the type of a function into Prop is a Prop (level `imax`) ([Lean reference, Universes](https://lean-lang.org/doc/reference/latest/The-Type-System/Universes/)).
- Standard axioms: `propext`, `Classical.choice`, `Quot.sound`; `sorryAx` proves anything and must not appear in a finished proof; `native_decide` adds an axiom that trusts the compiler, not only the kernel ([Lean reference, Axioms](https://lean-lang.org/doc/reference/latest/Axioms/)). Run `#print axioms T`: an answer listing only the three standard axioms means the proof is classical and kernel-checked (observed in the lab: `depends on axioms: [propext, Classical.choice, Quot.sound]`).
- Strength: Lean's theory is consistent if ZFC + {there are n inaccessible cardinals : n < ω} is ([Carneiro, *The Type Theory of Lean*, Cor. 6.8](https://github.com/digama0/lean-type-theory/releases)). A Lean proof is therefore not a ZFC proof in principle; for ordinary mathematics in low universes the difference is immaterial, but say so if the result concerns consistency or large cardinals.
- A kernel-checked theorem establishes exactly its stated type. Check the definitions it unfolds to (junk values such as division by zero and truncated subtraction on Nat; coercions; which structure an instance supplies) before reporting that "the theorem is formalized". Workflow, mathlib search and build: `math-lean-formalization`.
