# Information-theoretic limits: capacity, finite blocklength, entropy inequalities

## Capacity statements and their hypotheses

| Statement | Hypotheses | Fails or changes when |
|---|---|---|
| Coding theorem: rates < C = max_{P_X} I(X;Y) achievable, error → 0 | memoryless, stationary, known channel; average or maximal error | channel with memory or non-ergodic: use the Verdú–Han general formula, C = sup over inputs of the inf-information rate ([IEEE IT 40 (1994) 1147–1157](https://doi.org/10.1109/18.335960)) |
| Weak converse: rate > C ⇒ error bounded away from 0 | as above | — |
| Strong converse: rate > C ⇒ error → 1, for every ε < 1 | DMC (Wolfowitz; Theorem 9 in the PPV preprint below) | fails for non-ergodic channels with memory, where the ε-capacity depends on ε; the strong form is stated for channels that behave ergodically (PPV preprint, §I) |
| Symmetric capacity I(W) (uniform input) | what polar codes and linear codes over the natural alphabet reach | equals C only for symmetric channels: say "symmetric capacity" otherwise |

## Finite blocklength: Polyanskiy–Poor–Verdú

[Polyanskiy–Poor–Verdú, IEEE IT 56 (2010) 2307–2359](https://doi.org/10.1109/TIT.2010.2043769). Theorem numbers below follow the [authors' preprint](https://people.lids.mit.edu/yp/homepage/data/finite_block.pdf) and may differ in print. M*(n,ε) is the largest size of a code of blocklength n with error probability ε.

- DMC, 0 < ε ≤ 1/2 (Thm 49): log M*(n,ε) = nC − √(nV) Q⁻¹(ε) + O(log n), with dispersion V = V_min, the minimum variance of the information density over capacity-achieving inputs (V_max for ε > 1/2).
- BSC(δ) (Thm 52): log₂ M* = n(1−h(δ)) − √(nδ(1−δ)) log₂((1−δ)/δ) Q⁻¹(ε) + ½ log₂ n + O(1), for maximal or average error.
- BEC(δ) (Thm 53): log₂ M* = n(1−δ) − √(nδ(1−δ)) Q⁻¹(ε) + O(1).
- AWGN with SNR P (Thm 54): the same form with Gaussian C and V, plus O(log n).
- The normal approximation is an estimate: the O(·) constants are not explicit. For a provable statement at a given n, evaluate the non-asymptotic bounds themselves. Achievability: the RCU bound (Thm 16) or the DT bound. Converse: the meta-converse, i.e. the minimax Neyman–Pearson bound. For the BSC the paper reports that RCU and the converse stay within 3–4 bits of log₂ M for n ≥ 20 (δ = 0.11, ε = 10⁻³).
- Use: "is this code near-optimal at n = 1000?" Compare its rate with the normal approximation, and compare against RCU and the meta-converse before claiming a gap of under a few bits.

## Linear entropy inequalities

- Shannon-type: implied by the elemental inequalities, i.e. H(X_i | X_rest) ≥ 0 and I(X_i; X_j | X_K) ≥ 0, which number n + C(n,2)·2^{n−2}. An inequality b·h ≥ 0 is Shannon-type iff min b·h over the polymatroid cone Γ_n is 0. Since Γ_n is a cone, add h(N) ≤ 1 to bound the LP ([Yeung, "A framework for linear information inequalities", IEEE IT 43 (1997) 1924–1934](https://doi.org/10.1109/18.641556)). ITIP (Yeung–Yan) implements this; its site returned 403 on 2026-12-09.
- psitip (Python, `pip install psitip`; doc-verified only, not installed in the lab): `bool(H(X) + I(Y & Z | X) >= I(Y & Z))` checks a Shannon-type inequality, `.solve()` returns a proof or a counterexample region, `with copylem().assumed():` adds the copy lemma, and `zydfz_thm()` loads the Zhang–Yeung and Dougherty–Freiling–Zeger inequalities ([README](https://github.com/cheuktingli/psitip)).
- Non-Shannon: [Zhang–Yeung, IEEE IT 44 (1998) 1440–1452](https://doi.org/10.1109/18.681320), for 4 variables: 2I(Z;W) ≤ I(X;Y) + I(X;ZW) + 3I(Z;W|X) + I(Z;W|Y). [Matúš (ISIT 2007)](https://doi.org/10.1109/ISIT.2007.4557201) gives infinitely many independent inequalities for n = 4, so no finite LP decides validity for n ≥ 4. A negative LP minimum refutes only Shannon-provability. The standard upgrade is an LP over more variables with the copy lemma imposed.
- Certificate: a Shannon-type proof is a nonnegative combination of elemental inequalities, the LP dual, checkable in rational arithmetic. Non-Shannon-provability is certified by a rational polymatroid that violates the inequality. The example finds and checks both:

```python
from fractions import Fraction
from itertools import combinations
import numpy as np
from scipy.optimize import linprog

def elemental(n):
    """Rows r with r.h >= 0 generating all Shannon inequalities (Yeung's elemental set)."""
    N, rows = 2**n - 1, []          # entropies h_S indexed by bitmask S = 1..N, column S-1
    def v(*terms):
        r = [0]*N
        for c, S in terms:
            if S: r[S-1] += c
        return r
    for i in range(n):
        rows.append(v((1, N), (-1, N ^ (1 << i))))                       # H(X_i | rest) >= 0
    for i, j in combinations(range(n), 2):
        rest = [t for t in range(n) if t not in (i, j)]
        for m in range(len(rest)+1):
            for Kset in combinations(rest, m):
                Km = sum(1 << t for t in Kset)
                rows.append(v((1, Km | 1 << i), (1, Km | 1 << j), (-1, Km | 1 << i | 1 << j), (-1, Km)))
    return np.array(rows)

def shannon_min(n, obj):
    """min obj.h over the polymatroid cone with h(N) <= 1; 0 means obj >= 0 is Shannon-type."""
    E = elemental(n); N = 2**n - 1
    top = np.zeros(N); top[N-1] = 1
    res = linprog(obj, A_ub=np.vstack([-E, top]), b_ub=np.r_[np.zeros(len(E)), 1], bounds=(None, None))
    return res, E

def expr(n, terms):                       # terms: (coef, [variables])
    r = np.zeros(2**n - 1)
    for c, vs in terms: r[sum(1 << t for t in vs) - 1] += c
    return r
I = lambda a, b: [(1, a), (1, b), (-1, a + b)]                      # I(A;B), a,b lists
Ic = lambda a, b, c: [(1, a + c), (1, b + c), (-1, a + b + c), (-1, c)] if c else I(a, b)

han = expr(3, [(1, [0, 1]), (1, [0, 2]), (1, [1, 2]), (-2, [0, 1, 2])])   # Han: sum h(pairs) >= 2 h(all)
res, _ = shannon_min(3, han)
assert res.status == 0 and abs(res.fun) < 1e-9                     # Shannon-type

X, Y, Z, W = [0], [1], [2], [3]                                     # Zhang-Yeung (1998)
zy = expr(4, I(X, Y) + I(X, Z + W) + [(3*c, v) for c, v in Ic(Z, W, X)] + Ic(Z, W, Y)
          + [(-2*c, v) for c, v in I(Z, W)])                       # RHS - LHS >= 0
res, E = shannon_min(4, zy)
assert res.status == 0 and res.fun < -1e-6                          # LP finds a violating polymatroid
h = [Fraction(x).limit_denominator(100) for x in res.x]
assert all(sum(int(e)*hv for e, hv in zip(row, h)) >= 0 for row in E)   # exact: h is a polymatroid
assert sum(Fraction(int(round(c)))*hv for c, hv in zip(zy, h)) < 0      # exact: h violates ZY
```

The Zhang–Yeung inequality holds for all entropic vectors, so the polymatroid found is not entropic: Shannon-type LPs cannot prove it. The LP has 2^n − 1 variables and n + C(n,2)·2^{n−2} constraints (679 for n = 7). Symmetry reduction helps for larger n.

## Zero-error capacity

- Θ(G) = lim α(G^{⊠k})^{1/k} for the confusability graph G. Bounds: α(G) ≤ Θ(G) ≤ ϑ(G), with Lovász ϑ an SDP; ϑ(C₅) = √5 = Θ(C₅) ([Lovász, IEEE IT 25 (1979) 1–7](https://doi.org/10.1109/TIT.1979.1055985)). The rank-based Haemers bound can beat ϑ ([Haemers, IEEE IT 25 (1979) 231–232](https://doi.org/10.1109/TIT.1979.1056027)).
- Lower bounds come from explicit independent sets in strong powers (an independent set of size s in G^{⊠k} gives Θ ≥ s^{1/k}). For odd cycles C₇ and beyond, ϑ and the best known lower bounds do not meet: as of 2026-08, Θ(C₇) ≥ 3.2588 (Lean-verified, [Buys–Polak–Zuiddam, arXiv:2607.29681](https://arxiv.org/abs/2607.29681)) against ϑ(C₇) ≈ 3.3177 (SDP, lab), and the exact value is unknown for every odd cycle beyond C₅ ([Tandon, arXiv:2608.30273](https://arxiv.org/abs/2608.30273)). Check current records before quoting a value of Θ.
- To compute ϑ, solve the SDP (CVXPY in the lab), then certify with a primal feasible matrix and a dual feasible matrix whose objectives agree, rounded and checked exactly. A floating ϑ alone is not a proof of Θ ≤ value.

## Network coding

- Single-source multicast: capacity = min over sinks of the max-flow (min-cut) ([Ahlswede–Cai–Li–Yeung, IEEE IT 46 (2000) 1204–1216](https://doi.org/10.1109/18.850663)). Linear codes achieve it ([Li–Yeung–Cai, IEEE IT 49 (2003) 371–381](https://doi.org/10.1109/TIT.2002.807285); algebraic form: [Koetter–Médard 2003](https://doi.org/10.1109/TNET.2003.818197)). Polynomial-time construction: [Jaggi et al., IEEE IT 51 (2005) 1973–1982](https://doi.org/10.1109/TIT.2005.847712). Random linear coding works with high probability over large fields: [Ho et al., IEEE IT 52 (2006) 4413–4430](https://doi.org/10.1109/TIT.2006.881746).
- General demands (multiple unicast, non-multicast): linear codes are insufficient ([Dougherty–Freiling–Zeger, IEEE IT 51 (2005) 2745–2759](https://doi.org/10.1109/TIT.2005.851744)). Capacity regions are bounded by the entropic cone, hence by the non-Shannon inequalities above, so an LP outer bound from Γ_n alone may be loose.
