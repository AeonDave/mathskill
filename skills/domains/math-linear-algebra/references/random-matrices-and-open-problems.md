# Random matrices as tools, and dated open problems

Normalizations decide whether a limit law applies: state the entry distribution, the scaling and the regime (fixed ratio, fixed `n`, or edge) before invoking one.

## Limit laws (asymptotic statements)

| Result | Model and normalization | Conclusion | Use it for / trap |
|---|---|---|---|
| Wigner semicircle | Hermitian `W`, independent entries on and above the diagonal, mean 0, off-diagonal variance 1; spectrum of `W/√n` | empirical spectral distribution → semicircle on `[−2, 2]` almost surely | Bulk only: says nothing about `λ_max` or the smallest gap without more moments |
| Marchenko–Pastur | `X` `p×n`, i.i.d. mean 0, variance 1; `S = XXᵀ/n`, `p/n → γ ∈ (0, ∞)` | spectrum of `S` → MP law on `[(1−√γ)², (1+√γ)²]`, plus mass `1 − 1/γ` at 0 when `γ > 1` | Sample covariance is not close to the identity when `p` is comparable to `n`; noise eigenvalues spread over that interval |
| Spiked model | Gaussian data with covariance I+ℓvvᵀ, ‖v‖=1 and excess ℓ>0, 0<γ<1 | Supercritical iff ℓ>√γ | [BBP, Cor. 1.1](https://arxiv.org/pdf/math/0403022#page=9) parameterizes by the **population eigenvalue** 1+ℓ and uses √(n/p). See `math-statistics` for eigenvector overlap. |
| Wigner edge | GOE/GUE with off-diagonal variance one | n^{2/3}(λ_max/√n − 2) → TW₁ / TW₂ in law | See `math-probability-theory` for the tail test before transferring to non-Gaussian Wigner entries. |
| White Wishart edge | S=X Xᵀ/n with p×n iid standard real Gaussian X and p/n→γ∈(0,∞) | (n λ_max(S)−a²)/[a (1/√(n−1)+1/√p)^{1/3}] → TW₁ in law, a=√(n−1)+√p | [Johnstone scaling in Ma, (1)–(3)](https://arxiv.org/pdf/0810.1329#page=2). Use the actual p,n. A drift p/n−γ of n^{−1/2} moves the edge more than its n^{−2/3} fluctuation. |

### A sparse model with a GOE bulk comparison

For uniform simple labelled d-regular graphs of fixed d ≥ 3 and admissible n, [the September 2026 manuscript](https://github.com/openai/math/blob/0a7d702ba75d/preprints/GOE-bulk-universality-for-fixed-degree-random-regular-graphs-September-23-2026/build/sections/01-introduction.tex#L10-L53) compares the **unscaled** adjacency eigenvalues at a fixed −2√(d−1)<E<2√(d−1) with GOE at zero. Use points xᵢ=nρ(E)(λᵢ−E) with ρ(E)=d√(4(d−1)−E²)/(2π(d²−E²)). For normalized GOE with variance 1/n off diagonal use nλᵢ/π at zero. Normalizing adjacency by √(d−1) requires multiplying the density by that factor at the corresponding energy. For [added iid uniform diagonal disorder](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Fixed-energy-universality-for-weak-Anderson-disorder-on-random-regular-graphs-October-5-2026/build/sections/01-introduction.tex#L87-L143) on [−w,w] the October claim uses **the disordered infinite-tree density**, with E a fixed positive distance from the edges and w fixed sufficiently small depending on that margin and d.

The comparison tests E exp(−Σ h(xᵢ)) for continuous compactly supported h≥0. For an exact per-matrix check take h(x)=c(1−|x|/T)₊, c,T>0. Write N(u)=#{i: |xᵢ|≤u}. Then Σ h = (c/T)∫₀ᵀ N(u) du. On m uniform subintervals the left and right sums after scaling bracket this with gap c[N(T)−N(0)]/m. Count closed spectral windows [a,b] by n₋(A−bI)+n₀(A−bI)−n₋(A−aI), using [exact inertia](matrix-analysis-and-perturbation.md) including both signs of 2×2 pivots. For uncertain endpoints count inner and outer windows separately. As a multiplicity check K_{3,3} has spectrum −3,0,0,0,0,3. At E=0 and T=1 the sum is exactly 4c. A distinct-root counter loses three terms.

For a finite-n probability bound use the non-asymptotic tools below.

## Non-asymptotic invertibility

- **Singularity of ±1 matrices.** `P(M_n singular) = (1/2 + o(1))^n` for i.i.d. ±1 entries (Tikhomirov, [arXiv:1812.09016](https://arxiv.org/abs/1812.09016); Annals 191 (2020) 593–634). The sharper conjecture `P = (1 + o(1)) n² 2^{1−n}` (the probability that two rows or columns are equal up to sign) is not implied; check its status before using it. For 0/1 Bernoulli(`p`) entries with fixed `p ∈ (0, 1/2)`, Jain–Sah–Sawhney ([arXiv:2010.06553](https://arxiv.org/abs/2010.06553), 2020): `P(s_n(B_n(p)) ≤ t n^{−1/2}) ≤ C_p t + 2n(1−p)^n + C_p(1−p−ε_p)^n`, so the singularity probability is `2n(1−p)^n + C_p(1−p−ε_p)^n`: dominated by a zero row or column. The case `p = 1/2` is excluded from their statement.
- **Smallest singular value.** Rudelson–Vershynin ([arXiv:math/0703503](https://arxiv.org/abs/math/0703503), Adv. Math. 218 (2008) 600–633): for i.i.d. centered entries of unit variance under a moment condition (their abstract: "minimal moment assumptions"; subgaussian tails are not the hypothesis), `P(s_n(A) ≤ ε n^{−1/2}) ≤ Cε + c^n` with `C > 0`, `c ∈ (0, 1)` depending on the entry law. Order `n^{−1/2}` is optimal (Gaussian case). Use this, not a condition-number heuristic, when a proof needs a random square matrix to be well conditioned.

## Matrix concentration (non-asymptotic)

Matrix Bernstein (Tropp, [arXiv:1501.01571](https://arxiv.org/abs/1501.01571), Theorem 1.6.2): `S_1, …, S_n` independent `d_1×d_2` random matrices with `E S_k = 0` and `‖S_k‖ ≤ L`; `Z = Σ S_k`; `v(Z) = max(‖Σ E S_k S_k*‖, ‖Σ E S_k* S_k‖)`. Then for all `t ≥ 0`

`P(‖Z‖ ≥ t) ≤ (d_1 + d_2) exp(−(t²/2)/(v(Z) + Lt/3))`, and `E‖Z‖ ≤ √(2v(Z) log(d_1 + d_2)) + (1/3) L log(d_1 + d_2)`.

- The `log(d_1 + d_2)` factor is real for some models (diagonal matrices) and removable for others; the intrinsic-dimension version (same monograph, §7.3) replaces `d_1 + d_2` by an effective rank of the variance.
- Uniform boundedness is a hypothesis: for heavy-tailed summands truncate first. Use matrix Chernoff (same monograph) for sums of PSD matrices, where the lower tail of `λ_min` is the goal (sparsification, sampling).

## Exact self-checking examples

Cauchy interlacing and the rank-one Weyl bound, verified exactly on a rational matrix by isolating the real roots of the two characteristic polynomials with rational intervals (no floating point):

```python
from sympy import Matrix, Rational, Poly, symbols, gcd
x = symbols('x')
A = Matrix([[4, 1, -2, Rational(1, 2)], [1, 2, 0, 1], [-2, 0, 3, -2], [Rational(1, 2), 1, -2, -1]])
v = Matrix([1, -1, 2, 1])

def order(P, Q):
    """Exact merged order of the real roots of coprime squarefree P, Q as labels 'P'/'Q'."""
    assert gcd(P, Q) == 1 and gcd(P, P.diff(x)) == 1 and gcd(Q, Q.diff(x)) == 1
    labels = []
    for (a, b), _ in Poly(P * Q, x).intervals():     # disjoint rational isolating intervals
        if a == b:
            labels.append('P' if P.eval(a) == 0 else 'Q')
        else:                                         # exactly one root of P*Q in the interval
            labels.append('P' if P.eval(a) * P.eval(b) < 0 else 'Q')
    return labels

pA = Poly(A.charpoly(x).as_expr(), x)
pB = Poly(A[:3, :3].charpoly(x).as_expr(), x)           # principal 3x3 submatrix
pC = Poly((A + v * v.T).charpoly(x).as_expr(), x)       # PSD rank-one update
assert order(pA, pB) == ['P', 'Q', 'P', 'Q', 'P', 'Q', 'P']        # strict Cauchy interlacing
assert order(pA, pC) == ['P', 'Q', 'P', 'Q', 'P', 'Q', 'P', 'Q']   # λ_i(A) < λ_i(A+vvᵀ) < λ_{i-1}(A)
```

Smith form certificate through unimodular multipliers, cross-checked by determinantal divisors (`d_1⋯d_k` = gcd of the `k×k` minors):

```python
from itertools import combinations
from math import gcd
from sympy import Matrix
from sympy.matrices.normalforms import smith_normal_decomp
A = Matrix([[2, 4, 4], [-6, 6, 12], [10, -4, -16]])
D, U, V = smith_normal_decomp(A)
d = [D[i, i] for i in range(3)]
assert U * A * V == D and D.is_diagonal()
assert abs(U.det()) == 1 and abs(V.det()) == 1          # unimodular multipliers
assert all(d[i + 1] % d[i] == 0 for i in range(2)) and d == [2, 6, 12]
for k in (1, 2, 3):
    g = 0
    for r in combinations(range(3), k):
        for c in combinations(range(3), k):
            g = gcd(g, int(A.extract(list(r), list(c)).det()))
    prod = 1
    for t in d[:k]:
        prod *= t
    assert g == abs(prod)
```

## Open problems and recent resolutions (status as of 2026-12-09; recheck)

| Problem | Status and source | What it changes for you |
|---|---|---|
| Hadamard conjecture (a Hadamard matrix of every order `4m`) | Open. Order 668 was the smallest open case for about twenty years; in August 2026 Alpöge, Voinov and Reynolds-Haertle announced matrices at the twelve open orders below 2000. Egan, Kotsireas, London and Ó Catháin ([arXiv:2610.27175](https://arxiv.org/abs/2610.27175), Oct 2026) verify and analyse them, construct sixteen more orders open in the literature, and list 85 orders up to 10 000 with no known Hadamard matrix | Do not call 668 open; take the current open list from that survey. A Hadamard matrix of order `4m` is equivalent to a symmetric 2-`(4m−1, 2m−1, m−1)` design, so existence questions for these designs reduce to it. Check a claimed matrix with `H Hᵀ = 4m·I` (python-flint `fmpz_mat.is_hadamard()`) |
| Matrix multiplication exponent ω | [Formal arithmetic model, definitions and targets](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/MatrixExponent.lean#L84-L132) | Budget `O_ε(n^(ω+ε))` for fixed ε > 0. An infimum need not be attained. Use `math-computational-complexity` for rectangular weights and which bounds to assume. A tested finite-size algorithm needs its own cost. |
| Kadison–Singer | Resolved: Marcus, Spielman and Srivastava prove Weaver's `KS_2` and Anderson's paving conjecture via interlacing families and mixed characteristic polynomials ([arXiv:1306.3969](https://arxiv.org/abs/1306.3969), 2013; Annals 182 (2015) 327–350) | Interlacing families prove existence of partitions and sparsifiers with spectral bounds; the proof is not an algorithm |
| Complete Crouzeix constant | [Matrix polynomial and bounded-operator targets, 2026](https://github.com/openai/math/blob/0a7d702ba75d/lean/docs/325.md) | [Apply 2 or the 2017 constant with a certified boundary](complete-spectral-bounds.md) |
