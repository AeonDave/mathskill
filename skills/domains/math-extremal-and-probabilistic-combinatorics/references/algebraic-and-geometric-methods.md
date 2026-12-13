# Algebraic, linear-algebraic and topological methods

## Decision map

| Shape | Method | Exact hypothesis to check | Yields / where it stops |
|---|---|---|---|
| Find a point avoiding a polynomial's zeros on a grid S_1×…×S_n | Combinatorial Nullstellensatz (Alon 1999) | the coefficient of Π x_i^{t_i} in f is nonzero, Σ t_i = deg f, \|S_i\| > t_i; over a field | Cauchy–Davenport, Erdős–Ginzburg–Ziv, Alon–Füredi hyperplane covers. The coefficient is the hard part; compute it (SymPy `Poly.coeff_monomial`) rather than argue it is nonzero |
| Set in F_q^n free of a 3-variable linear pattern (x+y+z = 0, 3-APs) | Croot–Lev–Pach / slice rank | pattern with three variables; ambient group of bounded exponent | \|A\| ≤ c^n with c < q: Z_4^n with c ≈ 4^{0.926} ([CLP](https://arxiv.org/abs/1605.01506)), F_q^n ([Ellenberg–Gijswijt](https://arxiv.org/abs/1605.09223)); also k = 3 Erdős–Szemerédi sunflowers through Alon–Shpilka–Umans |
| Same question in Z_N or [N] | none from slice rank | — | Behrend: r_3(N) ≥ N e^{−c√log N}, so no N^{1−δ} bound exists; use `math-additive-combinatorics` (Kelley–Meka type density increments) |
| Family with restricted intersection sizes | Frankl–Wilson | Separate a prime modulus from the prime-power case below | Uniformity and degree control the binomial bound |
| Lower bound for ex(n,K_{s,t}), ex(n,C_{2k}) | algebraic constructions: polarity graph (C_4), Brown (K_{3,3}), norm and projective norm graphs, Benson/Wenger (C_6, C_10) | field size and the (s,t) range: projective norm graphs need t > (s−1)! | exponent 2 − 1/s; Bukh's random algebraic graphs need only t ≥ t_0(s) ([arXiv:1409.3856](https://arxiv.org/abs/1409.3856)), via very non-smooth distributions of zero-set sizes |
| Off-diagonal Ramsey lower bound R(s,t) | [Ordered incident flags](ordered-ramsey-flags.md) | Preserve the order. Charge for the selection of an independent tuple | See [log exponents](turan-ramsey-frontier.md) |
| Chromatic number lower bound that counting misses | topological method: Borsuk–Ulam, Lovász's Kneser theorem, box/Hom complexes, Z_2-index | a free Z_2-action and a connectivity estimate | χ(KG(n,k)) = n − 2k + 2 (n ≥ 2k); Schrijver graphs are vertex-critical; necklace splitting (Alon). Only lower bounds on χ, never on α |
| α, Shannon capacity, code size, eigenvalue bounds | Hoffman ratio bound, Lovász theta, Delsarte LP, Schrijver SDP | regular graph for Hoffman; association scheme for Delsarte | route: `math-graph-theory` (spectra), `math-coding-theory` (Delsarte LP), `math-optimization` (SDP solve and duality) |

- Slice-rank bounds are weak at small n. The Ellenberg–Gijswijt bound beats 3^n only from n = 4 and is 4.5 times the true maximum cap at n = 6:

```python
from math import log, exp
def eg_bound(n):
    """Ellenberg-Gijswijt: a cap set in F_3^n has size <= 3 * #{a in {0,1,2}^n : sum(a) <= 2n/3}."""
    c = [1]
    for _ in range(n):                      # coefficients of (1 + x + x^2)^n
        c = [sum(c[j] for j in (i, i - 1, i - 2) if 0 <= j < len(c)) for i in range(len(c) + 2)]
    return 3 * sum(c[: 2 * n // 3 + 1])
caps = {1: 2, 2: 4, 3: 9, 4: 20, 5: 45, 6: 112}   # exact maximum cap sizes, n <= 6
for n, r in caps.items():
    assert eg_bound(n) >= r
first_useful = next(n for n in range(1, 200) if eg_bound(n) < 3 ** n)
base = exp(log(eg_bound(1500)) / 1500)
print([eg_bound(n) for n in caps], first_useful, round(base, 4))   # [3, 9, 30, 45, 153, 504] 4 2.7509
assert first_useful == 4 and eg_bound(6) > 4 * caps[6]   # beats 3^n from n = 4, yet 4.5x the truth at n = 6
assert 2.74 < base < 2.7552                              # numerical check at n = 1500 only
```

For a small-n cap or code question, use exhaustive search, SAT or the Delsarte/Schrijver programs, not slice rank.

## Choose the actual intersection separator

On a k-uniform family, any separator of degree h ≤ k, multilinear on 0/1 inputs and nonzero only on the diagonal of the family, gives size ≤ C(n,h). Its evaluation factors through the inclusion matrix of all subsets of sizes ≤ h. Over Q each smaller column is a sum of h-columns divided by C(k−j,h−j) for a j-column. Reduce the **integer matrix rank** modulo p, which can only drop. Dividing by those coefficients directly in the field can fail.

- For allowed off-diagonal residues L modulo a prime p, with k mod p outside L, use Π_{r∈L} (x−r) on x = |A∩B|. Here h = min(k,|L|), dropping monomials of degree > k on the slice.
- For q = pᵃ, assuming all off-diagonal intersections avoid k mod q, set r = k mod q. Evaluate C(x+q−1−r,q−1) modulo p. This is the indicator of x ≡ r mod q by the low a base-p digits. Vandermonde expands it in C(x,j) for j ≤ q−1, each a sum of squarefree monomials. Use h = min(k,q−1). At k = 2, q = 4, n = 4 all six pairs qualify while C(4,3) = 4. Compute binomials **before** reducing, since (q−1)! can vanish. See [Babai–Frankl, §5.9 and Theorem 7.18](https://people.cs.uchicago.edu/~laci/babai-frankl-book2024.pdf#page=141).

At q = 6, r = 0 this replacement fails over both prime divisors. C(7,5) = 21 is odd at x = 2 and C(8,5) = 56 survives modulo 3 at x = 3. A list of s residues modulo pᵃ does not give the degree-s prime argument.

## Topological lower bounds: the discriminating case

Clique number and fractional chromatic number both undershoot Kneser graphs. For KG(7,2): ω = 3, α = 6, so n/α = 7/2 and the fractional bound gives χ ≥ 4, but χ = 5. No LP or counting argument on KG(n,k) reaches n − 2k + 2, since its fractional chromatic number is n/k.

```python
import networkx as nx
from fractions import Fraction as F
G = nx.kneser_graph(7, 2)                   # 21 vertices: 2-subsets of [7], adjacent iff disjoint
order = sorted(G, key=G.degree, reverse=True)
def colourable(k, c):
    if len(c) == len(order): return True
    v = next(u for u in order if u not in c)
    for col in range(min(k, max(c.values(), default=-1) + 2)):   # symmetry breaking
        if all(c.get(u) != col for u in G[v]):
            c[v] = col
            if colourable(k, c): return True
            del c[v]
    return False
omega = max(len(q) for q in nx.find_cliques(G))
alpha = max(len(q) for q in nx.find_cliques(nx.complement(G)))
assert omega == 3 and alpha == 6 and F(21, alpha) == F(7, 2)   # clique and fractional bounds give chi >= 4
assert not colourable(4, {}) and colourable(5, {})              # Lovasz: chi = n - 2k + 2 = 5
print(omega, alpha, "chi = 5")
```

Exhaustive colouring confirms only this instance; for general n, k the lower bound needs Borsuk–Ulam (Lovász 1978; Bárány's and Greene's short proofs) and does not come from any finite check.

## Extract a strict majority inside a generating function

The [symbol slots and degree reduction](https://github.com/openai/math/blob/0a7d702ba75d/preprints/An-exponential-bound-for-sunflowers-November-24-2026/build/vote.tex#L73-L125) suggest a small exact filter. Suppose the assignments of n≥1 votes are already encoded by a product of local polynomials. Give each symbol s a variable t_s, and let one vote for s contribute `t_s²`. Reduce in each slot by `t_s^(n+1) = z_s t_s`. A monomial with h votes in this slot has exponent 2h≤2n. It picks up exactly one marker z_s iff 2h>n. No two slots can do this. Substitute t_s=1 **after** reduction, then extract the coefficient of z_s for the weighted sum of assignments with winner s. Other variables can retain further statistics.

```python
from sympy import rem, symbols
t,z = symbols("t z")
def winner(poly, n):
    return rem(poly, t**(n+1)-z*t, t).subs(t,1).expand().coeff(z)

# Four binary votes. The other symbol can be ignored to count only first-symbol wins.
assert winner((1+t**2)**4,4) == 5
assert winner(t**4,4) == 0                 # tie
assert winner(t**8,4) == 1                 # unanimity
assert winner((1+t**2)**3,3) == 4          # disappears mod 2
```

Over a finite field, zero can be cancellation even for unweighted assignments. This coefficient filter requires no characteristic restriction. It gives no tensor-rank estimate and the unreduced slot product can be exponential in the alphabet size.

## Spectral and SDP bounds: what to expect
- Lovász theta is an upper bound on α and on Shannon capacity; ϑ(C_5) = √5 equals the capacity, but ϑ can be far from α for other graphs (Haemers' rank bound beats it on some). A floating SDP value is not a certificate (see `regularity-and-flag-algebras.md`); the exact value needs a rational or algebraic feasible pair for the primal and the dual.
- Delsarte's LP bound for codes and its SDP strengthening by Schrijver are owned by `math-coding-theory`; the solver mechanics by `math-optimization`.
