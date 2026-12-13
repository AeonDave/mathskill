# Turning an abc estimate into a stopping rule

For positive a+b=c with gcd(a,b)=1 write R=rad(abc). Keep the exact imported inequality in the proof. In the December 2026 OpenAI work these are distinct inputs. Check the [independent verification log by target](https://math.mit.edu/~drew/abc/) if relying on the formal results. The deductions below only need the specified input.

## What ends a search

- [Exceptional ranges](https://github.com/openai/math/blob/0a7d702ba75d/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L250-L271) count occupied dyadic intervals in log₂ c. A useful transfer from the [counting proof](https://github.com/openai/math/blob/0a7d702ba75d/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L4910-L4934) applies whenever M bad heights h ≥ H with successive ratios ≥ Λ > 1 are impossible. Color occupied bins `[2^j,2^(j+1))` for j ≥ j₀, `2^(j₀) ≥ H`, by j mod L with `2^(L−1) ≥ Λ`. Representatives of one color would give such a sequence, hence ≤ L(M−1) bins. A single bin arbitrarily far away survives this argument.
- The [paper, Effective abc](https://github.com/openai/math/blob/0a7d702ba75d/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L116-L148) gives `c ≤ max(T(δ), R^(1+δ))`. This cuts off strict violations at T. To discard **all** maximizers of `S = c/R^(1+ε)` beyond a bound, take 0 < δ < ε. For c > T(δ) substitution gives `S ≤ c^(−(ε−δ)/(1+δ))`. Stop only where this is strictly below a witnessed score. Equality may hide a tie. A multiplier bound `c ≤ K R^(1+δ)` instead introduces the factor `K^((1+ε)/(1+δ))`.
- The [Lean definitions](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/EffectiveABC.lean#L18-L55) use a different cutoff. [`strict_cutoff`](https://github.com/openai/math/blob/0a7d702ba75d/lean/OAI/NumberTheory/ABC/Effective/Main.lean#L56-L92) compares every c **at or above** it directly with (1,1,2), whose score is `2^(−ε)`. Thus the search uses `c < cutoff ε`. Keep either tower symbolic. Primitive recursiveness gives no practical enumeration budget.

## Rank all ties without taking roots

For ε=p/q compare `S^q = c^q/R^(p+q)` exactly. Sieve radicals through a feasible inclusive bound B. Primitive triples make the three factors pairwise coprime. Scanning only a≤b would require restoring the swapped triples.

```python
from fractions import Fraction
from math import gcd

B, p, q = 90, 1, 3
rad = [1]*(B+1)
for ell in range(2, B+1):
    if rad[ell] == 1:
        for i in range(ell, B+1, ell):
            rad[i] *= ell
scores = {(a,c-a,c): Fraction(c**q, (rad[a]*rad[c-a]*rad[c])**(p+q))
          for c in range(2,B+1) for a in range(1,c) if gcd(a,c)==1}
best = max(scores.values())
assert len(scores) == 2479 and best == Fraction(6561,10000) < 1
assert {t for t in scores if scores[t]==best} == {(1,80,81),(80,1,81)}
```

Here a filter `S > 1` loses both winners. This certifies the box only. For a larger B stream the maximum and ties in O(B) sieve storage plus output. Skip a whole c if `c^q / rad(c)^(p+q)` is strictly below the incumbent power.

## Transfer across infinitely many Fermat–Catalan signatures

For coprime positive powers `a=x^p, b=y^q, c=z^r` with integer exponents ≥2 and `σ=1/p+1/q+1/r < 1`, use `R ≤ xyz ≤ c^σ`. There is a **uniform** gap. Sorting the exponents, the possible triples dominate one of (2,3,7), (2,4,5), (3,3,4) coordinatewise. Thus σ ≤ 41/42. At δ=1/42 we have `(1+δ)σ ≤ 1−1/1764`.

Under the paper's maximum bound every such c is ≤ T(δ). Under a multiplier K alone it is ≤ K^1764. This yields finitely many distinct **power triples**, even though `1^p + 2^3 = 3^2` admits every p>6. It cannot certify completeness of a list of known solutions without eliminating the remaining heights. For fixed positive coefficients `a=A x^p` etc., retain `rad(ABC)` in the radical estimate and prove primitivity of the actual summands.
