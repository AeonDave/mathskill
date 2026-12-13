# Ordered flags and the price of selecting a bad subsequence

## Separate the logarithmic exponent from a constant factor

For each fixed s ≥ 4, every ε > 0 and sufficiently large t, compare a graph construction to

    t^(s−1) / (log t)^(s−2+ε) ≤ R(s,t) ≤ C_s t^(s−1) / (log t)^(s−2).

The 2026 targets split [s = 5](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/RamseyFive.lean#L13-L26) from [s ≥ 6](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/SharpLogRamsey.lean#L15-L33). For s = 4 see [Lin–Zhang, Theorem 1.1 and Proposition 3.1](https://arxiv.org/html/2610.17891#S3). The threshold can depend on ε. Losing another log log t factor in the lower bound is consistent with all these statements. A positive constant at ε = 0 would be stronger.

- **Change the clique size.** In an extremal K_{k+1}-free graph on R(k+1,t)−1 vertices with α < t, every degree is < R(k,t) by looking inside a neighbourhood. Apply Shearer's K_{k+1}-free independence bound with this degree cap D = R(k,t)−1. For fixed k ≥ 3 the factor log D/(D log log D) gives R(k,t) ≳_k R(k+1,t) log t/(t log log t). This suffices to descend the sharp log exponent. For Proposition 3.1(ii) assume R(k,t) = t^(k−1+o(1)). Every neighbourhood has maximum internal degree ≤ a = R(k−1,t)−1 by applying the same argument twice. The elementary upper bound a+1 = O_k(t^(k−2)) now gives D/(a+1) ≥ √t eventually. The local estimate (Theorem 2.2, decreasing in the degree argument) replaces the factor by (log(D/(a+1))−1)/D, avoiding the log log loss.
- **Change the indexing parameter.** For d = s−1 ≥ 5 the [prime construction](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Sharp-Logarithmic-Exponents-for-Fixed-Off-Diagonal-Ramsey-Numbers-September-24-2026/build/sections/00-introduction.tex#L111-L138) uses N ≍ qᵈ log q, α < q(log q)^(1+η), 0 < η < 1/10. Pick a prime between X/2 and X for X = t/(log t)^(1+η). This gives a loss of d−1+dη powers of log t. Keep η < ε/d to absorb the constant. Taking q of order t would lose control of α.

## An exact test at finite size

Use **positions** in a stream of incident flags (a,b), a projective point and b a nonzero covector up to scaling, b(a) = 0 in a vector space of dimension d+1. For i < j join i to j exactly if bⱼ(aᵢ) = 0 and bᵢ(aⱼ) ≠ 0. In an ordered clique each new a escapes the preceding span by the previous b. The final b kills the entire span. Thus at most d positions form a clique, [even with replacement](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Sharp-Logarithmic-Exponents-for-Fixed-Off-Diagonal-Ramsey-Numbers-September-24-2026/build/sections/01-foundations.tex#L81-L116). Sorting the flags can change the graph.

For independent uniform draws on m symbols, suppose a search inspects all N positions and outputs a length-k subsequence. Its entries can be heavily biased. The [selected-tuple argument](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Sharp-Logarithmic-Exponents-for-Fixed-Off-Diagonal-Ramsey-Numbers-September-24-2026/build/sections/01-foundations.tex#L171-L201) prices the choice by C(N,k)m^(−k) per word. At finite size replace this by the **exact occurrence probability**

    T = P(Binomial(N,1/m) ≥ k).

Match the prescribed word greedily from left to right. At each draw the next required symbol, even a repeat, is fixed by the past, so the probability of advancing stays 1/m. Continue with dummy symbols after completion. Greedy completion is equivalent to occurrence. This prices a *given word anywhere*, without assuming the selected positions are independent.

Consequences for a proposed encoding of all bad witnesses:

- Under conditioning on an event of probability ρ > 0, any one output word has probability at most T/ρ. For a selector allowed also to reverse and dualize, charge both possible originals. Take minus the log of the resulting atom bound for a min-entropy lower bound.
- If C distinct bad words cover every failure, CT < 1 proves existence of a successful stream. Count words, including repeated letters, once each. Auxiliary advice depending on the stream must be counted among the messages. With unequal iid symbol probabilities the waiting times are still independent geometric variables with the respective parameters, so convolve them instead.

Here d = 2 over F₂ gives 21 flags. A memoized state A holds all symbols still compatible with the **entire** prefix. The test deliberately separates the two counting bounds on a small triangle-free instance.

```python
from functools import cache
from math import comb

def dot(a,b):
    return (a & b).bit_count() % 2

F = [(a,b) for a in range(1,8) for b in range(1,8) if not dot(a,b)]
m = len(F)
# Bit j means that F[j] can come after (a,b) in an independent tuple.
ok = [sum(1<<j for j,(c,d) in enumerate(F) if dot(a,d) or not dot(c,b))
      for a,b in F]

@cache
def words(A,k):
    if k == 0:
        return 1
    return sum(words(A & mask,k-1) for i,mask in enumerate(ok) if A>>i & 1)

N, k = 20, 13
C = words((1<<m)-1,k)
T = sum(comb(N,j)*(m-1)**(N-j) for j in range(k,N+1))
assert m == 21 and C == 2052791798925
assert C*comb(N,k) >= m**k             # union over position sets is inconclusive
assert C*T < m**N                      # union over distinct words succeeds
```

This proves existence on 20 vertices with α < 13. At N = 21 the same test is inconclusive. The allowed-mask recursion costs up to 2ᵐ states per length, so for large fields replace exact enumeration by a description-length bound. The clique exclusion itself survives unchanged.
