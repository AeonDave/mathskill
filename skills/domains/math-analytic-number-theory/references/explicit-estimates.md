# Explicit estimates and certified computation

## Prove "for every x ≥ x₀" in two pieces

1. **Tail**: cite one published explicit bound valid for x ≥ X₀, with theorem number and range. Check that its own inputs (RH height, zero-free region) are the ones you accept.
2. **Head**: verify x₀ ≤ x < X₀ by exact counting plus certified real arithmetic. π(x) is constant on [p_k, p_{k+1}). When the bound f is monotone, checking k against f(p_{k+1}) covers every real x in the interval, not only integers.
3. **Coverage**: state the real interval covered and the tail reference ("all real x ≥ 88789: computation on [88789, 10⁷], Dusart's proof beyond").

Thresholds printed in papers can be wrong, so recompute them over the head range (example below).

## Bounds to cite (recheck for newer versions)

| Function | Statement | Range | Source |
|---|---|---|---|
| π(x) | x/L·(1 + 1/L) ≤ π(x) ≤ x/L·(1 + 1.2762/L), L = log x | x ≥ 599 resp. x > 1 | [Dusart, arXiv 1002.0442, Thm 6.9](https://arxiv.org/abs/1002.0442) |
| π(x) | x/(L − 1) ≤ π(x) ≤ x/(L − 1.1) | x ≥ 5393 resp. x ≥ 60184 | same, (6.6) |
| π(x) | x/L·(1 + 1/L + 2/L²) ≤ π(x) | stated x ≥ 88783; true from 88789 | same, (6.7); see the example |
| π(x) | π(x) ≤ x/L·(1 + 1/L + 2.334/L²) | x ≥ 2 953 652 287 | same, (6.7) |
| p_k | k(log k + log log k − 1 + (log log k − 2.1)/log k) ≤ p_k ≤ k(log k + log log k − 1 + (log log k − 2)/log k) | lower k ≥ 3; upper k ≥ 688 383 | same, Props 6.7, 6.6 |
| ψ, θ, π | \|ψ(x) − x\| ≤ 0.94√x; θ(x) < x; li(x) > π(x) | 11 < x ≤ 10¹⁹; x ≤ 10¹⁹; 2 ≤ x ≤ 10¹⁹ | [Büthe, arXiv 1511.02032, Thm 2](https://arxiv.org/abs/1511.02032) |
| θ | \|θ(x) − x\| ≤ εx and ≤ c_k x/(log x)^k, k ≤ 5, from tables (e.g. ε = 6.95·10⁻⁹ for x ≥ e⁴⁶) | all x, by table | [Broadbent–Kadiri–Lumley–Ng–Wilk, arXiv 2002.11068](https://arxiv.org/abs/2002.11068) |
| ψ | \|ψ(x) − x\| ≤ 9.39x(log x)^{1.515} exp(−0.8274√log x) | x ≥ 2 | [Johnston–Yang, arXiv 2204.01980, Thm 1.1](https://arxiv.org/abs/2204.01980) |
| π | \|π(x) − li(x)\| ≤ 9.59x(log x)^{0.515} exp(−0.8274√log x) | x ≥ 2 | same, Cor. 1.3; Ramanujan's inequality for x ≥ exp(3361), Thm 1.5 |
| ψ | \|ψ(x) − x\| < 9.22022x(log x)^{3/2} exp(−0.8476836√log x) | x > 2 | Fiori–Kadiri–Swidinsky, as quoted in [Fiori–Jaskari §1](https://arxiv.org/abs/2609.23222) |
| ψ | \|ψ(x) − x\| < 0.239x exp(−0.1982767(1 + log log log x/(15 log log x))(log x)^{3/5}(log log x)^{−1/5}) | x ≥ 21 | Fiori–Jaskari, arXiv 2609.23222 (2026 preprint) |

No shape wins at every height. BKLNW report that Büthe's smoothing method gives better θ bounds for x < e^{2300} and Platt–Trudgian's method above. Evaluate the candidate bounds at your x before choosing one. Bounds that use the 7/8 half-plane are conditional (`zeta-l-functions.md`).

**Primes in short intervals, explicit.**
- There is a prime in (x, x(1 + 1/(25 log² x))] for x ≥ 396 738 (Dusart, Prop. 6.8).
- There is a prime between n¹⁵⁵ and (n+1)¹⁵⁵ for all n ≥ 1 ([Cully-Hugill, J. Number Theory 247 (2023), arXiv 2107.14468](https://arxiv.org/abs/2107.14468)). Consecutive cubes are known only beyond a huge explicit threshold.
- Legendre's problem (consecutive squares) is open even under RH: RH gives p_{n+1} − p_n ≪ √p_n log p_n, which is too weak.

Explicit Chebotarev and least-prime bounds are in `zeta-l-functions.md` (GRH toolkit). Class-number lower bounds and complete lists belong to `math-algebraic-number-theory`.

## Certified handles (versions run 2026-12-09)

| Tool | Call | Trust |
|---|---|---|
| PARI/GP 2.17.4 | `primepi(10^11)` → 4118054813 (4.1 s) | exact |
| PARI | `lfunzeros(1,40)` → 6 ordinates, the first 14.1347…; `lfunzeros(lfuncreate(-4),12)` → [6.0209…, 10.2437…] | floating point; the help says the "naive algorithm … may miss some zeros"; raise `divz` and count independently |
| PARI | `lfuncheckfeq(lfuncreate(-4))` → −161 at `\p 38` | accuracy check of the functional equation, in bits, not a proof |
| PARI | `zetahurwitz(2,1/4) - (Pi^2+8*Catalan)` → 0.E-37 | floating point |
| python-flint 0.9 | `acb.zeta_zero(n)`, `arb(T).zeta_nzeros()`, `acb.dirichlet_l(acb(s), dirichlet_char(q, l))` | proven balls: zeros isolated, counted by Turing's method ([FLINT docs](https://flintlib.org/doc/acb_dirichlet/zeta-zeros.html)) |
| LMFDB | `https://www.lmfdb.org/zeros/zeta/list?N=1&limit=3` → plain text "index ordinate" (14.1347251417346937904572519835625 …) | first 103 800 788 359 zeros, all with real part 1/2, ordinates to ±2.5·10⁻³¹ (its own page); index from 1 |
| primecount | `primecount 1e20`, `--nth-prime`, `--threads` (x ≤ 10³¹; Deléglise–Rivat, Gourdon) | [README](https://github.com/kimwalisch/primecount), doc-verified only; not installed in the lab |

`dirichlet_char(q, l)` uses Conrey labels: `dirichlet_char(4, 3)` is the character of Q(i). In python-flint 0.9.0, `acb.dirichlet_l(2, chi)` with a Python int or float s aborts the interpreter with a FLINT memory error (exit 127, no Python exception); pass `acb(2)`.

## Example: certify an explicit inequality over a range

The lower bound π(x) ≥ x/L·(1 + 1/L + 2/L²) is stated for x ≥ 88783 in the 2010 preprint, but π(88783) = 8596 < 8596.04 ≈ f(88783). It fails on [88783, 88789) and holds from the prime 88789 on, at least through 10⁷. The script certifies every real x in [88789, 10⁷] (the interval actually covered ends at the next prime after 10⁷) and refutes the printed threshold. For a range up to 10¹² or more, replace the sieve with a segmented one or with checkpoints of `primepi`/primecount; the per-interval argument is unchanged.

```python
import numpy as np
from flint import arb
N = 10**7 + 1000
s = np.ones(N + 1, dtype=bool); s[:2] = False
for i in range(2, int(N**0.5) + 1):
    if s[i]: s[i*i::i] = False
P = np.flatnonzero(s).tolist()               # P[k-1] is the k-th prime

def f(x):                                     # increasing once (log x)^3 > 6
    L = arb(x).log()
    return arb(x) / L * (1 + 1/L + 2/L**2)

# pi(x) = k on [P[k-1], P[k]) and f(x) < f(P[k]) there, so arb(k) - f(P[k]) > 0 certifies the interval.
# An arb comparison returns True only when the whole ball satisfies it.
holds = lambda k: (arb(k) - f(P[k])) > 0
k_start = P.index(88789) + 1                  # interval [88789, next prime)
k_end = next(k for k in range(k_start, len(P)) if P[k] > 10**7)
assert all(holds(k) for k in range(k_start, k_end + 1))   # covers [88789, P[k_end]) which contains 10^7
# The preprint states the bound for x >= 88783, but pi(88783) = 8596 < f(88783):
assert P[8595] == 88771 and P[8596] == 88789 and f(88783) > 8596
print("certified on [88789, %d); fails at x = 88783, f = %s" % (P[k_end], f(88783).str(10)))
```

Output: `certified on [88789, 10000019); fails at x = 88783, f = [8596.042405 +/- 4.11e-7]`.

Rigorous zeros and L-values with python-flint:

```python
from flint import acb, arb, dirichlet_char, ctx
ctx.prec = 80
z = acb.zeta_zero(10**6)                       # isolated rigorously (Turing's method)
assert z.real == arb(0.5) and z.imag.overlaps(arb("600269.6770124449555 +/- 1e-13"))
assert arb(600270).zeta_nzeros() == 10**6      # N(600270) = 10^6 exactly
chi = dirichlet_char(4, 3)                     # Conrey label 3 mod 4: the character of Q(i)
L1 = acb.dirichlet_l(acb(1), chi)              # pass an acb: a Python int s aborts in 0.9.0
assert L1.real.overlaps(arb.pi() / 4) and L1.imag.contains(0)
print(z, L1.real)
```
