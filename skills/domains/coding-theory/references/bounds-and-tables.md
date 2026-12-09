# Bounds on codes and the tables that record them

Notation: A_q(n,d) = largest code (any) of length n, distance d over a q-ary alphabet; for linear codes, n_q(k,d) or d_max(n,k). Sage calls were run in SageMath 10.10 (lab, 2026-12-09); web tables fetched the same day.

## Which bound, for which question

| Bound | Applies to | Use it when | Sage call (argument order matters) |
|---|---|---|---|
| Singleton A ≤ q^{n−d+1} | any code | MDS questions; equality = MDS (RS codes) | `singleton_upper_bound(n,q,d)` |
| Hamming (sphere packing) | any code | small d, perfect-code questions | `hamming_upper_bound(n,q,d)` |
| Plotkin | any code | d > (1−1/q)n, or near it | `plotkin_upper_bound(n,q,d)` |
| Griesmer n ≥ Σ_{i<k} ⌈d/q^i⌉ | linear only | small k; often tight (Maruta's tables) | `griesmer_upper_bound(n,q,d)` returns q^k, e.g. `(10,2,3)` → 128 |
| Elias–Bassalygo | any code | asymptotic, intermediate δ | `elias_upper_bound(n,q,d)`, `elias_bound_asymp(delta,q)` |
| MRRW (LP, 1977) | any code | best known asymptotic upper bound on binary rate | `mrrw1_bound_asymp(delta,q)` |
| Delsarte LP | any code (distance distribution) | finite n, sharpest cheap bound | `delsarte_bound_hamming_space(n,d,q)` |
| SDP (Schrijver) | any code | n ≲ 28, after LP stalls | not in Sage; see below |
| Gilbert–Varshamov | existence | lower bound; random linear codes meet it with high probability | `gilbert_lower_bound(n,q,d)`, `gv_bound_asymp(delta,q)` |

Pitfall: the `codes.bounds` functions take `(n, q, d)`, not `(n, d, q)`; `griesmer_upper_bound(2,3,10)` raises `ValueError: The length or minimum distance does not make sense`. The Delsarte functions take `(n, d, q)`.

Pitfall: `codes.bounds.codesize_upper_bound(n,d,q)` defaults to the minimum of Singleton, Hamming, Plotkin and Elias. It returns 93 for (10,3,2) while A_2(10,3) = 72 ([Östergård–Baicheva–Kolev, IEEE IT 45 (1999) 1229–1231](https://doi.org/10.1109/18.761273), cited on [Brouwer's table](https://www.win.tue.nl/~aeb/codes/binary-1.html), which tabulates even d only: A_2(11,4) = 72). `algorithm='LP'` returns 85; `algorithm='gap'` reads GUAVA's tables, which are "current as of 11 May 2006" ([GUAVA manual §7.1-13](https://docs.gap-system.org/pkg/guava/doc/chap7_mj.html)). None of these is the state of the art.

## Asymptotic frontier (as of 2026-12; re-check)

- Upper: MRRW, [McEliece–Rodemich–Rumsey–Welch, IEEE IT 23 (1977) 157–166](https://doi.org/10.1109/TIT.1977.1055688), from the Delsarte inequalities, is the best known upper bound on the binary rate R(δ) over most of the range. Do not claim an exponent improvement without checking recent literature.
- Lower, binary: no improvement of the GV exponent 1 − h(δ) is known. [Jiang–Vardy (2004)](https://arxiv.org/abs/math/0404325) gain a factor c·log₂V(n,d−1) in A_2(n,d) for d/n ≤ 0.499, a polynomial factor, not a better rate. A claimed binary rate above GV is almost certainly an error.
- Lower, large q: [Tsfasman–Vlăduţ–Zink, Math. Nachr. 109 (1982) 21–28](https://doi.org/10.1002/mana.19821090103) beat GV with Goppa (AG) codes on modular and Shimura curves. Rate R ≥ 1 − δ − 1/(√q − 1) for q a square, which exceeds GV on an interval of δ exactly when q ≥ 49. For q < 49, or q not a square, check before claiming anything beyond GV.

## Delsarte's LP bound and its certificate

Primal: maximize Σ A_i over A_0 = 1, A_1 = … = A_{d−1} = 0, A_i ≥ 0, Σ_i A_i K_k(i) ≥ 0 for k = 1..n (Krawtchouk K_k). Any code's distance distribution is feasible, so the optimum bounds A_q(n,d). Dual certificate: a polynomial f = 1 + Σ_{k≥1} f_k K_k with f_k ≥ 0 and f(i) ≤ 0 for d ≤ i ≤ n gives A_q(n,d) ≤ f(0). Checking f needs only rational arithmetic, so a floating LP solver suffices if the rounded dual is then verified exactly:

```python
from fractions import Fraction
from math import comb
from scipy.optimize import linprog
n, d, q = 11, 6, 2
K = lambda k, x: sum((-1)**j*(q-1)**(k-j)*comb(x, j)*comb(n-x, k-j) for j in range(k+1))
# Dual Delsarte LP: f(x) = 1 + sum_k f_k K_k(x), f_k >= 0, f(i) <= 0 for d <= i <= n  =>  |C| <= f(0)
A_ub = [[K(k, i) for k in range(1, n+1)] for i in range(d, n+1)]
res = linprog([comb(n, k) for k in range(1, n+1)], A_ub=A_ub, b_ub=[-1]*len(A_ub), bounds=(0, None))
assert res.status == 0
f = [Fraction(x).limit_denominator(1000) for x in res.x]          # rationalize, then check exactly
assert all(fk >= 0 for fk in f)
assert all(1 + sum(fk*K(k, i) for k, fk in enumerate(f, 1)) <= 0 for i in range(d, n+1))
bound = 1 + sum(fk*comb(n, k) for k, fk in enumerate(f, 1))
assert bound == 12            # exact certificate: A_2(11,6) <= 12 (equality: Hadamard code)
```

Sage solves the LP with PPL, but `sage.coding.delsarte_bounds.krawtchouk` returns floats, so the coefficients are not exact and the value can miss the LP optimum in the last digits (lab, 2026-12-09; the LP value is 256/3, an independent float LP gives 85.33333333333334):

```sage
sage: codes.bounds.delsarte_bound_hamming_space(11, 6, 2)
12
sage: codes.bounds.delsarte_bound_hamming_space(11, 4, 2)     # A_2(11,4) = 72 is the truth
37882694818311805576240641062416/443937829902092577730336219673
sage: float(codes.bounds.delsarte_bound_hamming_space(11, 4, 2))
85.33333333333312
```

Round to the nearby simple rational and check the dual exactly before citing a value.

- Add constraints to tighten: for linear or even codes, A_i = 0 for odd i; for self-dual codes, divisibility of weights; for a known subcode, extra inequalities (Best–Brouwer–MacWilliams–Odlyzko–Sloane 1978, cited in Brouwer's table).
- `isinteger=True` requires integer A_i. A nonlinear code's A_i = (pairs at distance i)/|C| is rational, so the ILP value bounds only linear (more generally distance-invariant) codes. The Sage docstring presents 148 for (n,d) = (23,10) as "an improvement" over 150; Brouwer's table (fetched 2026-12-09) still lists 96–150 for A_2(23,10).
- Variants in Sage: `delsarte_bound_additive_hamming_space` (additive codes), `delsarte_bound_constant_weight_code`.

## Semidefinite bounds

- [Schrijver, IEEE IT 51 (2005) 2859–2866](https://doi.org/10.1109/TIT.2005.851748): block-diagonalize the Terwilliger algebra of the Hamming scheme to get a polynomial-size SDP over triples of codewords. Strictly stronger than Delsarte. Quadruples: Gijswijt–Mittelmann–Schrijver, IEEE IT 58 (2012) 2697–2705. Split Terwilliger algebra: Tseng–Lai–Yu, Des. Codes Cryptogr. 91 (2023), which gives A_2(18,4) ≤ 6551. All are recorded with exact values in [Brouwer's table](https://www.win.tue.nl/~aeb/codes/binary-1.html).
- To compute: implement the block-diagonal form from the paper, solve with an SDP solver (CVXPY with SCS or Clarabel is in the lab), then certify. A floating SDP optimum is not a proof. Round the dual to rationals, check positive semidefiniteness exactly (an exact LDLᵀ over Q), and bound the value. Without that step, report the number as numerical.
- Equality claims such as A_2(20,8) = 256 came from SDP plus a matching code.

## codetables.de: best known linear codes

[codetables.de](https://www.codetables.de) (Grassl; mirror codetables.markus-grassl.de) gives lower and upper bounds on d for linear [n,k]_q codes. Coverage: q ∈ {2,3,4,5,7,8,9} with n ≤ 256, 243, 256, 130, 100, 130, 130 respectively, plus quantum and entanglement-assisted tables. Query by URL and save the page:

```sh
curl -sL -m 30 -o e.html "https://www.codetables.de/BKLC/BKLC.php?q=2&n=128&k=64"
sed 's/<[^>]*>/ /g' e.html | tr -s ' \n' | head -c 1500
```

Real output (2026-12-09): "Bounds on linear codes [128,64] over GF(2) lower bound: 22 upper bound: 28 … Construction type: XBC … Extended BCHCode with parameters 127 21 … last modified: 2001-01-30 From Brouwer's table (as of 2007-02-13) … Ub(128,64) = 28 is found by considering shortening to: Ub(126,62) = 28 otherwise adding a parity check bit would contradict: Ub(127,62) = 29 BK".

- Read it as: a code with d = lower is constructed (the construction chain is given, built in Magma). Upper is a proof chain ending in a cited result. lower < upper means d_max(n,k) is open in that range. Cite as "codetables.de, [n,k]_q entry, accessed DATE".
- The site notes that upper bounds come from Brouwer's tables (the entry above carries a 2007 date), are "rather weak" for GF(7) with n > 50, and that improvements are reported by e-mail. Check recent arXiv work before claiming that a gap is open, and before claiming that a new code is a record.
- Nonlinear binary codes: [Brouwer's A_2(n,d) table](https://www.win.tue.nl/~aeb/codes/binary-1.html) for n ≤ 28. It is still edited: several lower bounds changed between October and December 2026. Cells as fetched 2026-12-09: A_2(18,4) ∈ [6144, 6551], A_2(22,10) ∈ [64, 84], A_2(23,10) ∈ [96, 150], A_2(24,10) ∈ [136, 268]. A cell can run ahead of its citation list: A_2(17,4) showed 3072 while the page's notes only cite 2816 (Milshtein 2015), so quote a cell together with the source it names. Even d only; A_2(n−1, 2e−1) = A_2(n, 2e).
- Other tables linked from codetables.de: MinT (nets, orthogonal arrays, linear codes), Maruta (n_q(k,d) for small k), Chen (quasi-twisted and two-weight codes), Harada–Munemasa (self-dual codes).

## Claiming a record

1. Compute d exactly, or prove d ≥ w (computation reference). A probabilistic estimate of d makes no record.
2. Compare with the codetables entry fetched today, and with the dual and puncture/shorten neighbours, because a record [n,k,d] implies others.
3. Submit the generator matrix, so that anyone can recompute d (Magma, Sage or GUAVA).
