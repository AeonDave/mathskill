# Polynomials: irreducibility, factorization, resultants, cyclotomics

## Irreducibility over Q: which argument for which input

| Input | Argument | Exact hypothesis | Fails when |
|---|---|---|---|
| One explicit polynomial, any degree in reach | Complete factorization (`factor`, `polisirreducible`, FLINT `fmpz_poly.factor`) | none: the factor list is the proof; multiply back to check | coefficient explosion, not degree: python-flint 0.9 factors the degree-256 Swinnerton-Dyer polynomial in about 1 s |
| Irreducible mod one prime | Reduction | p does not divide the leading coefficient | the Galois group has no n-cycle: x^4+1 is reducible mod every prime |
| Factor degrees mod several primes | Degree-set intersection | each p good (squarefree mod p, p ∤ lc) | some factor degree d is a subset sum for every p |
| Family f(x+a) | Eisenstein at p after a shift | p ∣ all non-leading coefficients, p ∤ lc, p² ∤ constant | many irreducible families have no Eisenstein shift |
| p-adic shape | Newton polygon (Dumas) | a single segment whose slope has reduced denominator n proves irreducibility over Q_p, hence over Q | several segments only constrain factor degrees |
| Monic, dominant coefficient | Perron: \|a_{n−1}\| > 1 + \|a_{n−2}\| + … + \|a_0\|, a_0 ≠ 0 (or equality and f(±1) ≠ 0) ([statement](https://en.wikipedia.org/wiki/Perron%27s_irreducibility_criterion)) | monic only | non-dominant middle coefficients |
| Digits | Cohn, generalized (Brillhart–Filaseta–Odlyzko): 0 ≤ a_i ≤ b−1, b ≥ 2, p(b) prime ⇒ irreducible ([statement](https://en.wikipedia.org/wiki/Cohn%27s_irreducibility_criterion)) | digit bounds; Filaseta–Gross allow larger coefficients | converse is Bunyakovsky's open conjecture |

- Reducible modulo every prime not dividing the discriminant, yet irreducible over Q, happens exactly when no element of the Galois group is an n-cycle (Dedekind + Chebotarev). Witnesses: x^4+1 (group V4), and the Swinnerton-Dyer polynomials ∏(x ± √2 ± √3 ± … ± √p_k) of degree 2^k, whose group is elementary abelian, so every good reduction splits into factors of degree ≤ 2.
- For a parametric family, prove irreducibility symbolically (Eisenstein, Newton polygon, Capelli for x^n − a) and check the small parameters by factoring; a factorization at sample parameters is not a family proof.

## Factoring over finite fields

- Pipeline: squarefree → distinct-degree → equal-degree. Berlekamp loops over the ground field, so it suits small p; Cantor–Zassenhaus and its variants are Las Vegas: the factors are always correct, the running time is random. Kaltofen–Shoup make the cost subquadratic in the degree for a fixed field ([paper](https://www.shoup.net/papers/subquadratic.pdf), Math. Comp. 1998). A deterministic polynomial-time algorithm is open; Shoup's deterministic algorithm carries a √p factor ([survey with references](https://en.wikipedia.org/wiki/Factorization_of_polynomials_over_finite_fields), sections "Factoring algorithms" and "Time complexity").
- Calls: PARI `factormod(f, p)`; `factormod(f, p, 1)` returns degrees only (`factormod(x^4+1,2,1)` gives `Mat([1, 4])`, one degree-1 factor with multiplicity 4); `polisirreducible(Mod(1,p)*f)`. FLINT: `nmod_poly(coeffs, p).factor()`, `fq_default_poly` over F_{p^k}. Coefficient lists in FLINT and in the LMFDB start with the constant term.
- SymPy 1.14 with python-flint installed: `factor_list(f, modulus=p)` raises `TypeError: nmods cannot be ordered` for some p (x^5−x−1 at p = 17, 41, 43, 47, 53); `Poly(f, x, modulus=p).factor_list()` works. SymPy's `modulus=` uses the symmetric residue system (coefficients in (−p/2, p/2]).

## Factoring over Z, number fields, several variables

- **Zassenhaus**: factor mod p, Hensel-lift, try products of the r modular factors. Exponential in r; Swinnerton-Dyer polynomials force r = 2^{k−1}, making this the documented worst case ([summary](https://en.wikipedia.org/wiki/Swinnerton-Dyer_polynomial)). **van Hoeij** (2002) solves recombination as a knapsack with LLL; In the lab, python-flint 0.9 factored the Swinnerton-Dyer polynomials of degree 64, 128 and 256 in 0.01 s, 0.05 s and 0.96 s, and Sage the degree-16 one instantly: with lattice recombination a slow factorization over Z points to coefficient size, not to r.
- **Number fields**: PARI `nffactor(nfinit(y^2-2), x^4+1)` and `factor((x^4+1)*Mod(1,y^2-2))` both return `x^2 ± y*x + 1` (lab run). Keep the field variable (y) of higher priority than x in PARI. A factorization over K proves irreducibility over K only if K is the field you mean: Q(√2) ≠ Q(√−2) although x^4+1 splits over both into quadratics.
- **Multivariate**: python-flint `fmpz_mpoly_ctx.get(('x','y'),'lex')` then `(x**4-y**4).factor()` gives `(x-y)(x+y)(x^2+y^2)`; Singular `factorize`, Sage `.factor()`. Absolute irreducibility (over Q̄) differs from irreducibility over Q: x²+y² is irreducible over Q, not over Q(i).

## Resultants and discriminants: convention pitfalls

- `poldisc` (PARI) and `discriminant` (SymPy) use disc(f) = (−1)^{n(n−1)/2} Res(f, f′)/lc(f); disc(x^5−x−1) = 2869 in both. The field discriminant differs by the square of the index [O_K : Z[α]]: use `nfdisc`, owned by `math-algebraic-number-theory`.
- Reduction commutes with the resultant only when both leading coefficients survive mod p. If deg f drops by k, Res(f, g) ≡ ±lc(g)^k · Res(f mod p, g mod p); if both degrees drop, the first Sylvester column vanishes and Res(f, g) ≡ 0 mod p whether or not the reductions share a root. Check degrees before reading a mod-p resultant.
- Eliminating a variable by resultants yields a polynomial whose zero set contains the projection plus the points where both leading coefficients vanish; for an exact elimination ideal use Gröbner bases (`math-algebraic-geometry`).
- A discriminant divisible by p does not mean p ramifies in Q[x]/(f): p may divide only the index. Decide with `nfdisc` or `idealprimedec`.

## Cyclotomic polynomials: facts used in research

- Φ_105 is the first cyclotomic polynomial with a coefficient outside {−1, 0, 1} (its x^41 coefficient is −2). If n has at most two distinct odd prime factors, all coefficients lie in {−1, 0, 1} (Migotti); the converse fails: Φ_231 = Φ_{3·7·11} is flat ([summary with sources](https://en.wikipedia.org/wiki/Cyclotomic_polynomial)).
- For p ∤ n, Φ_n mod p is a product of φ(n)/d irreducible factors of degree d = ord_n(p). Over Q, Φ_n is irreducible.
- Recognition: PARI `poliscyclo(x^4+1)` returns 8 (the n with f = Φ_n, else 0); FLINT `fmpz_poly.is_cyclotomic()` does the same. PARI `polcyclofactors(x^6-1)` returned `[x - 1, x + 1, x^4 + x^2 + 1]`: the entries group cyclotomic factors (x^4+x^2+1 = Φ3Φ6) and are not irreducible. Use `factor` when individual Φ_n are needed.

```python
from flint import fmpz_poly, nmod_poly
from sympy import primerange
f = fmpz_poly([1, 0, 0, 0, 1])                      # x^4 + 1
assert len(f.factor()[1]) == 1                      # irreducible over Z
for p in primerange(2, 2000):                       # but reducible modulo every prime
    assert sum(e for _, e in nmod_poly([1, 0, 0, 0, 1], p).factor()[1]) >= 2
assert min(fmpz_poly.cyclotomic(105).coeffs()) == -2
assert all(set(fmpz_poly.cyclotomic(n).coeffs()) <= {-1, 0, 1} for n in range(1, 105))
S = fmpz_poly.swinnerton_dyer(5)                    # degree 32, irreducible over Z
assert S.degree() == 32 and len(S.factor()[1]) == 1
for p in primerange(13, 400):                       # every good reduction: factors of degree <= 2
    assert max(g.degree() for g, _ in nmod_poly(S.coeffs(), p).factor()[1]) <= 2
```
