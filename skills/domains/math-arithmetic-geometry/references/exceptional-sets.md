# Exceptional sets, heights and optimal subvarieties

When using the December 2026 results, identify the input and output below. Confusing the three exceptional sets can turn an effective estimate into a false point list.

## Truncated heights to a radical bound

[Theorem A and conventions](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L228-L274) use a smooth proper integral X over a number field K, a reduced geometric normal crossings divisor D and a big line bundle A. Fix a counting model, excluded places, degree bound r ≥ 1 and ε > 0. For `F=K(x)` with `[F:K] ≤ r`, off a proper closed Z containing D, the input is

`h_{K_X+D}(x) ≤ (log |disc F| + Σ_w log #κ(w))/[F:Q] + ε h_A(x) + C`.

Use the [minimal field of definition](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/TruncatedVojta.lean#L162-L175). Sum over nonexcluded finite **places of F** whose reductions hit D. Distinct places over the same rational prime count separately. A crossing or a tangency contributes just once at that place.

[On base change](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L331-L347), ramification can shrink the count. At t=2 on the three-marked line the contribution of 2 drops from log 2 over Q to (log 2)/2 over Q(i), since 2 ramifies with residue field F₂. The different exponent ≥ e−1 pays for the loss, so the sum with the normalized log discriminant can only increase.

```python
from math import prod
from sympy import factorint

# On the standard (P^1)^2 model with boundary x=0 or y=0, exclude 5.
x, y = 2**5*3, 2*5**3
u, v = (set(factorint(a)) - {5} for a in (x,y))
assert prod(u | v) == 6 and prod(u)*prod(v) == 12
```

To transfer to positive coprime a+b=c, take `x=[a:c]` on P¹ over Q, D={0,1,∞}, no finite exclusions and the standard model. The contacts are primes dividing a, b and c respectively. Both K_X+D and A=O(1) admit the height log c. For a desired radical exponent 1+δ take `ε=δ/(1+δ)`. Moving the height term left gives

`c ≤ exp((1+δ)C) rad(abc)^(1+δ)`.

Include any changes of height normalization in C. On the line, recover the finitely many rational points in Z outside D and take the maximum of their ratios and this multiplier. In higher dimension Z can contain entire families. Use `math-number-theory` for the additional slack needed to find an optimal multiplier.

## When the output is allowed to move

- [EffectiveVojta, solver declarations](https://github.com/openai/math/blob/0a7d702ba75d/lean/OAI/NumberTheory/EffectiveVojta/SolverTheorems.lean#L368-L396) assert existence of partial recursive maps terminating on encoded problems. For effectivity give height presentations and rational ε. In positive dimension one can prescribe an integer C **before** computing Z. Taking C arbitrarily negative with Z fixed swaps the quantifiers. See `math-logic` for extracting a candidate by proof search.
- [Strong Bombieri–Lang and the slope bound](https://github.com/openai/math/blob/0a7d702ba75d/lean/OAI/NumberTheory/Vojta/Main.lean#L69-L118) instead use the [union of the boundary and positive-dimensional subvarieties failing log general type after geometric base change](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/TruncatedVojta.lean#L310-L329) for a projective geometrically integral pair of log general type. For the height bound require a number field, positive dimension, H ample and points off E of relative degree ≤ r. Choose `0 < c < τ` for the coefficient of h_H. The [threshold](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L382-L401) takes the infimum over positive-dimensional geometric Y meeting the complement and log resolutions f of Y of the largest t with `K_V + Δ − t f*H` pseudoeffective (Δ the reduced boundary). Testing X alone gives an **upper** bound on τ. In the empty-boundary case one obtains finiteness off the locus over each finitely generated extension of a finitely generated characteristic-zero base. Passing to nonempty boundary changes the finiteness conclusion to integral sections with model data. A genus-only count needs another argument.

## Test optimality against intermediate varieties

For [Zilber–Pink, definitions and degree budget](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/build/main.tex#L204-L229) put `δ(Z) = dim(special closure of Z) − dim Z`. Compare an irreducible relatively closed Z with **every** strictly larger irreducible relatively closed W inside the input Y. A single `δ(W) ≤ δ(Z)` rejects it. Components pass vacuously.

Test a filter in the torus (Gₘ)³ with torsion cosets as special sets. Take `Y: x+y=2`. No nontrivial monomial is constant on Y. Vary z first, then take orders of `x^a(2−x)^b` at 0 and 2. Thus Y has defect 1. The identity point has defect 0, yet fails optimality because the intermediate subtorus `x=y=1` also has defect 0. Passing only the comparison with Y would retain infinitely many torsion points of that subtorus.

For irreducible Y, to cover all Z with `δ(Z)<δ(Y)` enlarge each to a maximal such W. Dimension forces termination and W is optimal. A sum-of-degrees bound on the proper optima then pays for the union. Conversely, testing only special points misses [optimal points of positive defect](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/build/main.tex#L249-L257). Keep the following [two algorithmic interfaces](https://github.com/openai/math/blob/0a7d702ba75d/lean/OAI/AlgebraicGeometry/ZilberPink/EffectiveTheorems.lean#L938-L981) separate.

- Fixed complex mixed Shimura variety and immersion, irreducible locally closed input of degree ≤d. A computable upper bound for total degree can leave unused budget. It gives no stopping test when a partial list costs less.
- [Connected mixed Shimura variety at congruence level](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/build/main.tex#L240-L247), canonical model with immersion over the algebraic numbers and input given by Boolean combinations of equations over a number field. Listing also handles reducible locally closed inputs, returning optima, defects and special closures. Supply the [fixed presentation data](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/build/main.tex#L259-L269). Recognition from arbitrary equations is a separate problem.
