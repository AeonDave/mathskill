# Random matrices as tools, and dated open problems

Normalizations decide whether a limit law applies: state the entry distribution, the scaling and the regime (fixed ratio, fixed `n`, or edge) before invoking one.

## Limit laws (asymptotic statements)

| Result | Model and normalization | Conclusion | Use it for / trap |
|---|---|---|---|
| Wigner semicircle | Hermitian `W`, independent entries on and above the diagonal, mean 0, off-diagonal variance 1; spectrum of `W/√n` | empirical spectral distribution → semicircle on `[−2, 2]` almost surely | Bulk only: says nothing about `λ_max` or the smallest gap without more moments |
| Marchenko–Pastur | `X` `p×n`, i.i.d. mean 0, variance 1; `S = XXᵀ/n`, `p/n → γ ∈ (0, ∞)` | spectrum of `S` → MP law on `[(1−√γ)², (1+√γ)²]`, plus mass `1 − 1/γ` at 0 when `γ > 1` | Sample covariance is not close to the identity when `p` is comparable to `n`; noise eigenvalues spread over that interval |
| Spiked models (BBP transition) | `S` from data with population covariance `I + ℓvvᵀ` | the top sample eigenvalue separates from the MP edge only when `ℓ > √γ`; below that, PCA cannot detect the spike from the top eigenvalue | Detection threshold for PCA; below threshold the top sample eigenvector is asymptotically uninformative |
| Tracy–Widom | GUE/GOE (and, by universality, Wigner and sample-covariance matrices under moment conditions) | `n^{2/3}(λ_max/√n − 2)` (entries of variance 1) → `TW_β`, `β = 1` real, `2` complex | Fluctuations of order `n^{−2/3}` relative to the edge; the `TW_1` and `TW_2` laws differ: pick by symmetry class |

These are limits: for a fixed `n` in a proof, use the non-asymptotic tools below.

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
| Matrix multiplication exponent ω | Best upper bound `ω < 2.371177` (Dupont et al. with AlphaEvolve, [arXiv:2608.16884](https://arxiv.org/abs/2608.16884), Aug 2026; folded into Alman et al. [arXiv:2404.16349](https://arxiv.org/abs/2404.16349) v3), improving `2.371339`. Lower bound: `ω ≥ 2` only. A wide class of laser-method variants on the Coppersmith–Winograd tensor cannot go below `2.3078` (Ambainis–Filmus–Le Gall, [arXiv:1411.5414](https://arxiv.org/abs/1411.5414), STOC 2015) | Complexity statements written as `O(n^ω)` inherit whatever bound is current; these algorithms are galactic, so never use them to estimate running times |
| Kadison–Singer | Resolved: Marcus, Spielman and Srivastava prove Weaver's `KS_2` and Anderson's paving conjecture via interlacing families and mixed characteristic polynomials ([arXiv:1306.3969](https://arxiv.org/abs/1306.3969), 2013; Annals 182 (2015) 327–350) | Interlacing families prove existence of partitions and sparsifiers with spectral bounds; the proof is not an algorithm |
| Crouzeix's conjecture (`W(A)` is a 2-spectral set) | Best published constant `1 + √2` (Crouzeix–Palencia 2017). A proof of the constant 2 was posted by Lorist and Schwenninger ([arXiv:2608.03841](https://arxiv.org/abs/2608.03841), Aug 2026) and is already used by Crouzeix–Greenbaum ([arXiv:2609.22460](https://arxiv.org/abs/2609.22460)); the complete (matrix-valued) version is settled for order ≤ 3 ([arXiv:2608.27346](https://arxiv.org/abs/2608.27346)), and Putinar–Tsikalas ([arXiv:2611.01503](https://arxiv.org/abs/2611.01503)) build on a direct proof of the complete conjecture | Cite 2 as "proved in a 2026 preprint" and check refereeing status; cite `1 + √2` when a refereed constant is required |
