# Model theory as a tool in other fields

## Compactness and uniform bounds

- **Shape**: "for each field (group, graph) K in a class there is a bound N(K, d) such that ..."; you want N depending only on d.
- Fix d. Write a first-order success sentence for each external numeral N in a **fixed** language. Prove coverage in all models of the chosen theory, including ultraproducts. Arbitrarily large finite fields force infinite models by compactness.

## Extract a candidate and its proof

First distinguish a **finite menu** from a **uniform bound**. If each model of T satisfies some standard sentence φ_n, compactness applied to `T ∪ {¬φ_n : n∈ℕ}` gives a finite disjunction. To take the largest index, prove monotonicity in n. Otherwise the two tests “characteristic 2” and “characteristic different from 2” already cover all fields, and neither works universally. A bound that exists only internally in each model can be nonstandard.

A stronger version finds a candidate even when the proof of existence works by contradiction. Adapt [Vojta, proof-search lemma and soundness argument](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L795-L866). Use an effectively axiomatized first-order T, nonempty candidate sets **uniformly** computably enumerable in the promised input u and a fixed failure formula R(u,e,w). Form sentences using the numerals for u and e. Suppress u below. Pointwise enumerability fails to suffice even for singletons containing the halting bit of u.

1. Combine any finite list into a legal candidate whose failure implies **one common witness** against the entire list in that model. For height estimates take the union of closed exceptions and maximum of constants. Check that the union is still proper (irreducibility suffices).
2. Rule out one w defeating every standard code in any model of T. It suffices to do this in countably saturated elementary extensions. Ruling it out only in the intended structure fails for `R(n,w) ≡ w > n` over arithmetic. Every finite list has a common witness and compactness supplies a nonstandard one.
3. Dovetail candidate enumeration and proof enumeration, keeping earlier outputs of both streams. Return e and a proof of `¬∃w R(e,w)` on a match. Without a match, completeness supplies a failure model for each combined candidate. Compactness with one new constant then contradicts step 2.

This proves termination on promised inputs. To use the answer in the intended structure justify soundness for these success sentences, including any extra obstruction axiom. Neither a runtime estimate nor the least candidate follows.

### Make the exceptional primes inspectable

For a fixed first-order ring sentence proved in ACF₀, a finite proof uses only finitely many characteristic exclusions. Preserve them as candidate exceptions. For a polynomial infeasibility claim a faster certificate is a combination with integer polynomial coefficients giving a nonzero constant. Only its prime divisors need checking.

```python
from sympy import symbols, expand, factorint
x = symbols('x')
f, g = x*x-2, 3*x-6
assert expand(5*((3*f)-(x+2)*g)) == 30
assert set(factorint(30)) == {2,3,5}
# 5 is spurious. In characteristic 3 g vanishes and f splits only after extension.
assert expand(3*f-(x+2)*g) == 6
assert all(f.subs(x,i) % 3 for i in range(3)) and all(c % 3 == 0 for c in (3,-6))
assert f.subs(x,0) % 2 == g.subs(x,0) % 2 == 0
```

Testing F₃ alone would wrongly remove 3 from the exceptions over algebraically closed fields.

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
- **Pila–Zannier strategy.** Torsion lifts to rational Betti coordinates. Modular CM points lift to imaginary quadratic τ, e.g. i√2. Counting rational coordinates misses this example. Use the [bounded-degree form, Pila pp. 7–8 and Thm 3.2](https://annals.math.princeton.edu/wp-content/uploads/annals-v173-n3-p11-p.pdf#page=15). Bound the heights of lifts and prove an orbit lower bound beating the transcendental count. That forces a lift on the semialgebraic part. Identify its image by functional transcendence and justify specialness separately. Manin–Mumford reproved this way ([Pila–Zannier, arXiv 0802.4016](https://arxiv.org/abs/0802.4016)). André–Oort in full generality: [Pila–Shankar–Tsimerman, arXiv 2109.08788](https://arxiv.org/abs/2109.08788) (2021), with the Galois lower bound from canonical heights.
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
