# Model theory as a tool in other fields

Each entry: the problem shape that triggers it, what must be checked for the tool to apply, what it yields, and what it does not yield.

## Compactness and uniform bounds

- **Shape**: "for each field (group, graph) K in a class there is a bound N(K, d) such that ..."; you want N depending only on d.
- **Check**: the class is elementary (axiomatized by first-order sentences: fields, algebraically closed fields of any characteristic, finite fields together with their ultraproducts, groups of exponent n), and the property for fixed d is a first-order sentence φ_{d,N} (degrees bounded, number of variables bounded, no quantification over integers or subsets).
- **Yields**: if every model satisfies ∨_N φ_{d,N}, compactness gives a single N(d). The proof is non-constructive: it shows N(d) exists, gives no value and no growth rate. For a value, redo the argument effectively or apply proof mining (`proof-theory-and-formal-systems.md`).
- **Fails**: "for all n" over the integers inside φ, Archimedean properties, connectedness, and finiteness itself are not first-order; an elementary class containing arbitrarily large finite models contains infinite ones.
- **Löwenheim–Skolem**: a first-order theory with an infinite model has models of every infinite cardinality ≥ |language|; first-order axioms never pin down R, N or an uncountable structure up to isomorphism. Downward Löwenheim–Skolem in full generality is equivalent to AC ([SEP, Axiom of Choice](https://plato.stanford.edu/entries/axiom-choice/)).

## Ultraproducts, Łoś, transfer between characteristics

- **Łoś**: a first-order sentence holds in ∏K_i/U iff it holds for U-almost all i. With a non-principal U on primes, ∏F̄_p/U ≅ C (both algebraically closed of characteristic 0 and cardinality continuum), and ∏F_p/U is pseudo-finite of characteristic 0.
- **Template (Ax–Grothendieck)**: an injective polynomial map Cⁿ → Cⁿ is surjective. Proof: for fixed n and degree bound the statement is one first-order sentence; it holds in each F̄_p because F̄_p is a union of finite fields on which injective self-maps are bijective; transfer to C. Write the sentence with the degree bound explicit, or the transfer is invalid ([Ax–Grothendieck theorem](https://en.wikipedia.org/wiki/Ax%E2%80%93Grothendieck_theorem)).
- **Lefschetz principle, exact form**: a sentence true in C is true in ACF_p for all but finitely many p; a sentence true in ACF_p for infinitely many p is true in C. Not "for all p": the finite exceptional set is real (Frobenius-type phenomena).
- **Ax–Kochen**: Artin-type statements over Q_p from F_p((t)) for almost all p; exceptional primes are not determined (see `decidability.md`).
- **Fails**: a property involving all integers or all n simultaneously (not one sentence); statements with quantification over subsets or over subfields.

## O-minimality and point counting

- **Shape**: count rational or algebraic points of height ≤ T on a set defined by analytic, exponential or period maps (uniformizations, theta functions, exponentials of tori), aiming at an unlikely-intersection or special-points statement.
- **Machinery**: R_an (restricted analytic functions), R_exp (Wilkie, *JAMS* 9, 1996), R_an,exp and Pfaffian closures are o-minimal ([o-minimal theory](https://en.wikipedia.org/wiki/O-minimal_theory)). Pila–Wilkie (Duke 2006): for X definable in an o-minimal expansion of R and ε > 0, the rational points of height ≤ T on the transcendental part of X (X minus all connected positive-dimensional semialgebraic subsets) number at most C(X,ε)T^ε. Sub-polynomial, not polylogarithmic; polylog bounds for restricted classes are Wilkie's conjecture and its variants (check current status).
- **Pila–Zannier strategy**: (i) realize special points as rational points of a fundamental domain of a definable uniformization; (ii) Galois conjugates give polynomially many such points (needs a lower bound on Galois orbits, e.g. Masser for torsion); (iii) Pila–Wilkie forces them into semialgebraic pieces; (iv) Ax–Lindemann-type functional transcendence identifies those pieces as special subvarieties. Manin–Mumford reproved this way ([Pila–Zannier, arXiv 0802.4016](https://arxiv.org/abs/0802.4016)). André–Oort in full generality: [Pila–Shankar–Tsimerman, arXiv 2109.08788](https://arxiv.org/abs/2109.08788) (2021), with the Galois lower bound from canonical heights.
- **Trust flag**: the constant C(X,ε) is ineffective in general; results obtained this way (André–Oort, Pila–Zannier style) are typically ineffective unless effective counting (Pfaffian/Noetherian bounds) and effective Galois bounds are both supplied.
- **Non-archimedean analogues**: rigid-analytic Pila–Wilkie over Q_p and F_q((t)) ([arXiv 2203.10530](https://arxiv.org/abs/2203.10530)); Hensel-minimal curves ([arXiv 2107.03643](https://arxiv.org/abs/2107.03643)).
- **Fails**: sets definable using sin on all of R or the integers (Z definable ⇒ not o-minimal); counting algebraic points of bounded degree needs the degree-d version of the theorem, not the rational one.

## Stability and NIP in combinatorics

| Hypothesis on the graph/hypergraph | Yields | Source |
|---|---|---|
| k-stable: no induced half-graph of size k | Regularity partition with *no* irregular pairs, bounds much better than Szemerédi's tower, each part indivisible | [Malliaris–Shelah, arXiv 1102.3904, Thm 5.18](https://arxiv.org/abs/1102.3904) |
| Bounded VC dimension (NIP) | Regularity in which almost all pairs are ε-homogeneous (density near 0 or 1); read the bounds from the source | [Chernikov–Starchenko, arXiv 1607.07701](https://arxiv.org/abs/1607.07701) and references there |
| Distal (e.g. semialgebraic of bounded complexity) | Regularity with homogeneous (complete or empty) pairs, improved in the paper above | Chernikov–Starchenko, *JEMS* 20 (2018), 2437–2466 |

The half-graph is the reason irregular pairs cannot be removed in Szemerédi's lemma; stability is exactly its exclusion. Before invoking general regularity for a family from geometry (point-line incidences, semialgebraic relations), test bounded VC dimension or distality: the bounds jump from tower-type to polynomial.

## Approximate groups

- **Shape**: finite A in a group with |A·A| ≤ K|A| or A² covered by K translates of A.
- **Hrushovski 2012** ([arXiv 0909.2190](https://arxiv.org/abs/0909.2190)): pseudofinite methods (stabilizer theorem) give Lie models; in simple linear groups an approximate subgroup is close to a finite subgroup or to a proper algebraic subgroup.
- **Breuillard–Green–Tao** ([arXiv 1110.5008](https://arxiv.org/abs/1110.5008)): every K-approximate group is covered by O_K(1) translates of a finite-by-nilpotent coset progression of bounded rank. The O_K(1) is ineffective (ultraproduct argument); quantitative versions exist only for special groups (abelian: Freiman–Ruzsa with polynomial bounds; route to `math-additive-combinatorics`).

## Nonstandard analysis as a proof method

- Work in an ultrapower *R; prove an internal statement using infinitesimals and hyperfinite sets; transfer gives the standard statement. Every such proof can be rewritten in ZFC; the ultrafilter needs BPI-level choice, which is eliminable for arithmetic conclusions (`independence-and-set-theory.md`).
- **Translating back to finitary form**: an infinitary statement "for every sequence of finite objects of growing size, property P holds in the ultraproduct" corresponds to "for every ε there is N(ε) such that every finite object of size ≥ N(ε) is ε-close to P", by contradiction plus Łoś. The N(ε) is again non-explicit. Correspondence principles (Furstenberg, graph limits, Hrushovski's Lie models) have this form: check that the conclusion you state is the qualitative one.
- Saturation (ℵ₁-saturated ultrapowers) is the key property: countably many internal conditions finitely satisfiable ⇒ jointly satisfiable. Overspill: an internal property holding for all finite n holds for some infinite n.
