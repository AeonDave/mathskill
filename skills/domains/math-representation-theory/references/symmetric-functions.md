# Symmetric functions: bases, positivity, LR, Kronecker, plethysm, Macdonald

Run versions: SageMath 10.10 with lrcalc (lab, 2026-12-09). The Python check below runs with the standard library.

## Computing in Sage

```sage
sage: s = SymmetricFunctions(QQ).schur()
sage: s[2,1]*s[2,1]
s[2, 2, 1, 1] + s[2, 2, 2] + s[3, 1, 1, 1] + 2*s[3, 2, 1] + s[3, 3] + s[4, 1, 1] + s[4, 2]
sage: s[2,1].kronecker_product(s[2,1])
s[1, 1, 1] + s[2, 1] + s[3]
sage: s[2].plethysm(s[2]), s[2](s[3])
(s[2, 2] + s[4], s[4, 2] + s[6])
sage: import sage.libs.lrcalc.lrcalc as lr
sage: lr.lrcoef([3,2,1],[2,1],[2,1]), lr.mult([2,1],[2,1])[Partition([3,2,1])]
(2, 2)
```
- Bases: `Sym = SymmetricFunctions(R)`; `Sym.schur()`, `.monomial()`, `.elementary()`, `.homogeneous()`, `.powersum()`, `.forgotten()`; over a base ring containing the parameters: Hall–Littlewood `Sym.hall_littlewood(t=t).P()`, Jack `Sym.jack(t=t).J()`, Macdonald `Sym.macdonald()` (q, t from the base field `FractionField(QQ['q','t'])`) with `.P()`, `.Q()`, `.J()`, `.H()`, `.Ht()`, LLT `Sym.llt(k)`. Over QQ these constructors fail with `TypeError: unable to convert 't' to a rational`. Change basis by coercion: `s(p[2,1])`. Transition matrices between s, m, h, e, p are integral except those involving p, which need Q.
- `f(g)` and `f.plethysm(g)` are plethysm f[g]; `f.kronecker_product(g)` (alias `itensor`) is the internal product: for f = s_λ, g = s_μ it gives Σ g_{λμν} s_ν. `f.scalar(g)` is the Hall inner product, so a coefficient is `s[nu].scalar(F)`.
- `lrcalc` (Buch) is the fast route for LR coefficients and skew/products at scale: `lrcoef(outer, inner1, inner2)`, `mult`, `skew`, `coprod`. Sage's Schur basis multiplication and coproduct call `lrcalc.mult` and `lrcalc.coprod` (source of `SymmetricFunctionAlgebra_schur`). `lrcalc.mult` returns a dict keyed by Sage `Partition` objects (lab, Sage 10.10): index it with `Partition([3,2,1])`; a tuple key raises `KeyError` and a list key raises `TypeError` (unhashable).
- Check plethysm conventions on a known case before trusting a pipeline: s2[s2] = s4 + s22 while s2·s2 = s4 + s31 + s22. The pure-Python check below expands both in four variables against Kostka numbers:

```python
from collections import Counter
from itertools import combinations_with_replacement as cwr
n = 4                                                   # 4 variables see every partition of 4
def expo(ms): return tuple(sum(m.count(i) for m in ms) for i in range(n))
deg2 = list(cwr(range(n), 2))                           # monomials of h2 = s2
pleth = Counter(expo(pair) for pair in cwr(deg2, 2))    # h2[h2]: products of two monomials of h2
square = Counter(expo((a, b)) for a in deg2 for b in deg2)   # h2*h2
def coeff(c, mu): return c[tuple(mu) + (0,) * (n - len(mu))]
parts = [(4,), (3,1), (2,2), (2,1,1), (1,1,1,1)]
K = {(4,): [1,1,1,1,1], (3,1): [0,1,1,2,3], (2,2): [0,0,1,1,2]}   # Kostka K_{lambda,mu}
assert [coeff(pleth, m) for m in parts] == [a + b for a, b in zip(K[(4,)], K[(2,2)])]   # s2[s2] = s4 + s22
assert [coeff(square, m) for m in parts] == [a + b + c for a, b, c in zip(K[(4,)], K[(3,1)], K[(2,2)])]  # s2*s2 = s4+s31+s22
```

## Schur positivity questions
- To prove F Schur-positive: exhibit a representation (F is a Frobenius characteristic or a GL character), a crystal or a positive combinatorial rule (LR tableaux, puzzles, hives). Sage expansion proves positivity only for the degrees computed.
- To refute: one negative coefficient `s[nu].scalar(F) < 0`. Products of Schur-positive functions are Schur-positive; differences like s_λ s_μ − s_ν s_ρ need a combinatorial injection or log-concavity results, case by case.
- Variables matter: in N variables s_λ vanishes for ℓ(λ) > N. Expanding in too few variables loses terms; choose N ≥ degree, as the check above does.

## Complexity of the coefficients
| Problem | Status | Source |
|---|---|---|
| Positivity of an LR coefficient | In P, strongly polynomial (LP plus Knutson–Tao saturation) | [Mulmuley–Sohoni, arXiv:cs/0501076](https://arxiv.org/abs/cs/0501076) |
| Computing LR coefficients, Kostka numbers | #P-complete | [Narayanan, arXiv:math/0501176](https://arxiv.org/abs/math/0501176) |
| Positivity of a Kronecker coefficient | NP-hard; a #P formula exists for a subclass whose positivity is already NP-hard | [Ikenmeyer–Mulmuley–Walter, arXiv:1507.02955](https://arxiv.org/abs/1507.02955) (2015) |
| Kronecker coefficients in #P (positive combinatorial formula) | Open (Stanley's problem); re-check | IMW abstract; Pak–Panova surveys |
| Squared S_n character values χ^λ(μ)² | Not in #P unless PH collapses to the second level; vanishing of χ^λ(μ) is C₌P-complete | [Ikenmeyer–Pak–Panova, arXiv:2207.05423](https://arxiv.org/abs/2207.05423) (IMRN 2024) |

- Use: "decide g_{λμν} > 0 in polynomial time" is a dead end unless P = NP; "is there a positive formula for χ²" is ruled out conditionally. Positivity of LR coefficients from saturation does not extend to Kronecker coefficients: saturation fails there: g_{(n,n),(n,n),(n,n)} is 0, 1, 0, 1 for n = 1..4 (Sage, `s[n,n].kronecker_product(s[n,n]).scalar(s[n,n])`).
- Geometric complexity theory: vanishing of rectangular Kronecker coefficients cannot give superpolynomial determinantal-complexity lower bounds for the permanent ([Ikenmeyer–Panova, arXiv:1512.03798](https://arxiv.org/abs/1512.03798)), and occurrence obstructions cannot separate the padded permanent from the determinant orbit closures ([Bürgisser–Ikenmeyer–Panova, arXiv:1604.06431](https://arxiv.org/abs/1604.06431)). Multiplicity obstructions remain open.

## Macdonald polynomials
```sage
sage: Sym = SymmetricFunctions(FractionField(QQ['q','t'])); H = Sym.macdonald().Ht(); s = Sym.schur()
sage: s(H[2,1])
q*t*s[1, 1, 1] + (q+t)*s[2, 1] + s[3]
```
- `Ht()` is the modified H̃_μ (Garsia–Haiman); `H()` is the unmodified H_μ, and `P`, `Q`, `J` the classical ones. q,t conventions vary between papers (q ↔ t swaps, μ ↔ μ'); test H̃_μ(x; 1, 1) = h₁^n and the case μ = (2,1) above before importing a formula.
- Positivity: K̃_{λμ}(q,t) ∈ N[q,t], via the n! theorem and the isospectral Hilbert scheme ([Haiman, arXiv:math/0010246](https://arxiv.org/abs/math/0010246), JAMS 2001). Monomial expansion: Haglund–Haiman–Loehr formula ([arXiv:math/0409538](https://arxiv.org/abs/math/0409538)), with a combinatorial Schur rule only for μ with parts ≤ 2. A general positive combinatorial formula for K̃_{λμ}(q,t) is open: re-check before claiming one.
- Diagonal coinvariants: the (compositional) shuffle theorem is proved ([Carlsson–Mellit, arXiv:1508.06239](https://arxiv.org/abs/1508.06239)).

## Schubert calculus pointers
- Sage `SchubertPolynomialRing(ZZ)`: `X([1,3,2])*X([2,1,3])` returns `X[2, 3, 1] + X[3, 1, 2]` (Monk's rule). Grassmannian structure constants are LR coefficients (use lrcalc); for flag varieties no positive combinatorial rule for all Schubert structure constants is established in general. Geometry and equivariant/K-theoretic versions belong to `math-algebraic-geometry`; tableau counting to `math-combinatorics`.
