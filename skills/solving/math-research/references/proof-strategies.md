# Change the order of the proof when an estimate cannot close

## A witness for the next step determines its own required accuracy

Suppose an auxiliary coordinate C must eventually be expressed in terms of X. A lemma gives, for any δ>0, a perturbation X′ and an expression W with `d(X,X′), d(C,W(X′)) < δ`. The complexity of W may grow arbitrarily fast as δ shrinks. Trying to require `δ Lip(W) < ε` can be impossible even though the lemma suffices.

Separate **the cost of this replacement** from **the cost of keeping it valid**. Adapted from [A generating limit, especially the order of the two tolerances](https://github.com/openai/math/blob/0a7d702ba75d/preprints/An-isomorphism-of-the-free-group-factors-September-23-2026/build/sections/generation.tex#L85-L205).

1. At stage k recover the first k targets of a countable dense list to error ε=2⁻ᵏ by expressions F(X,C). Before choosing δ, bound all their Lipschitz constants by H in the max metric on a domain containing both the old pair and every allowed replacement. For a word polynomial `Σ a_w w` on the operator norm ball of radius R≥1, use `Σ |a_w|·|w| R^(|w|−1)`. Telescope one letter at a time. This also works for tracial L² distances including adjoints under the same operator norm bound.
2. With r₀=1, apply the lemma at `δ ≤ min(r_{k−1}/2, ε/(1+H))`. Evaluate each F at the pair (X′,W(X′)). The error is now <2ε. No derivative of W enters. In the source the replacement is a unitary. Without a common operator norm bound, normalized L² closeness alone fails even for squaring. In dimension 4096 take C=0 and W a rank-one projection times 10. Its L² norm is 10/64 but its square has norm 100/64. If iterating, the lemma must separately give a new auxiliary coordinate restoring the stage hypothesis.
3. **Now** bound the Lipschitz constants of the substituted expressions G(X)=F(X,W(X)) by L on the future domain. Set `r_k=min(r_{k−1}/2, ε/(1+L))`. All subsequent changes of X sum to at most r_k by the geometric series. In a complete domain the same G at the limit has error <3ε. Each fixed target recurs at arbitrarily small errors, giving density in the chosen metric.

Summable displacements alone fail. The columns of `diag(1,2^−k)` span at every step. Recovering the second unit vector costs a coefficient 2ᵏ and the remaining displacement 2⁻ᵏ destroys it exactly. For a candidate left inverse B of A with a certified remaining drift d in a subordinate norm, `‖I−BA‖ + ‖B‖d < 1` suffices by the geometric series. Equality in the example allows rank loss.

## A small coefficient multiplies a large oscillatory error

When only signed increments are bounded, the cost of a variable multiplier is variation. The [signed impulse argument](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Global-classical-solutions-of-the-three-dimensional-relativistic-Vlasov-Maxwell-system-September-23-2026/build/sections/introduction.tex#L153-L196) suggests integrating a total derivative before estimating feedback. Here is a sharp discrete test for whether that change suffices.

Write `S=max_J ‖Σ_{i∈J} f_i‖` over contiguous intervals. Suppose on each J the equation bounds the increment by `B + ‖Σ_{i∈J} a_i f_i‖` with real scalar a. The exact universal multiplier cost on the full array is

`q=(|a₁| + Σ |a_{i+1}−a_i| + |a_n|)/2`.

Restriction to an interval cannot increase q by the triangle inequality. If q<1 conclude `S ≤ B/(1−q)`. If a has isolated spikes, include both jumps of each spike. A bound on `max |a|` can miss the whole loss.

To prove sharpness, write f as differences of partial sums P₀,…,P_n. Their diameter is S. Summing by parts gives coefficients `(−a₁,a₁−a₂,…,a_n)` of total zero and positive mass q. The result is q times the difference of two convex combinations of the P_i and has norm ≤qS. To attain it, take scalar P_i equal to 1 at positive coefficients and 0 elsewhere. Translate to P₀=0.

```python
from fractions import Fraction as Q
from itertools import accumulate, pairwise

def extremizer(a):
    jump = [l-r for l,r in pairwise([0,*a,0])]
    p = [int(x>0) for x in jump]
    return sum(max(x,0) for x in jump), [r-l for l,r in pairwise(p)]

a = [Q((-1)**i,4) for i in range(8)]
q,f = extremizer(a)
P = list(accumulate(f,initial=0))
assert max(P)-min(P) == 1
assert sum(x*y for x,y in zip(a,f)) == q == 2
assert extremizer(sorted(a))[0] == Q(1,2)
```

Same coefficient histogram, opposite decisions. If q≥1 globally, partition into contiguous blocks I with q_I<1. Every interval meets each block in an interval, so `S≤B Σ_I 1/(1−q_I)` under the same local hypothesis. Minimize the factor by `D(0)=0, D(j)=min_{0≤i<j, q_{i+1:j}<1} [D(i)+1/(1−q_{i+1:j})]`. Prefix sums of absolute jumps give O(n²) time. For the alternating example four successive pairs give 8B, while sorting gives 2B directly. If the forcing term B already depends on the global S, substitute that dependence back before claiming a bound.

## Interpolation produces two divergent logarithms

For random positive finite A,B one may know only `|log(A/B)|≤M` with EM finite. A common random scale can make E log A and E log B both infinite. For instance, take `P(N=n)=1/(n(n+1))` for n≥1 and `A=exp(N+1/N), B=exp(N)`. The ratio has log ≤1.

In a linear combination of logs with coefficients summing to zero, divide every argument by the **same pointwise reference** before taking expectations. Verify an integrable bound for each log ratio you separate. With coefficients (1,−2,1) and arguments (exp(N),1,exp(−N)) the combination vanishes, but no reference can make both extreme log ratios integrable since their difference is 2N. Keep that cancellation intact. If only a series at a damped argument is available, check the exact identity from the [normalization of the interpolation increments](https://github.com/openai/math/blob/0a7d702ba75d/preprints/The-Mezard-Parisi-formula-for-diluted-spin-glasses-September-23-2026/build/sections/upper.tex#L70-L94).

`(1−λ+λA)/(1−λ+λB) = (1−w)+w A/B` with `w=λB/(1−λ+λB)`.

For 0≤λ≤1 the ratio stays in [exp(−M),exp(M)]. Thus the log has an integrable majorant independent of λ. A positive averaging operator applied to numerator and denominator preserves this sandwich if M is fixed over the averaging variable and the averages are finite and positive. This justifies taking λ↑1 **after recombining** the terms. Termwise expectation of the original series needs its own bound. Independent copies of a divergent reference cannot be canceled by matching their laws.

## A residue tree keeps opening one more branch

For a piecewise integer map, write a progression as x=r+mt with t≥0, m>0. Start r at the first unverified member. Propagate each branch condition for every t, refining the progression where needed. For an image a+bt test `a<r, b≤m` for strict descent and separately require that every image is admissible or a base case.

To certify coverage without a bitmap of size lcm(m_i), check pairwise disjointness by `gcd(m_i,m_j) ∤ (r_i−r_j)` and `Σ 1/m_i = 1` exactly. These conditions partition one common period by the Chinese remainder theorem. Check the initial omissions from shifted starts separately.

Before building a larger tree, test for an **expanding itinerary of arbitrary finite length**. For the map halving even n and taking odd n to (3n+1)/2, choose n=2ʰt−1 with t≥1. For 1≤j≤h the j-th iterate is `3ʲ 2^(h−j)t−1 > n`. Thus every finite family of fixed-length paths misses some arbitrarily large inputs as a certificate of first descent, even allowing a different length per leaf. A larger fixed modulus cannot repair this. A viable induction needs unbounded return times or a different measure. The obstruction says nothing about an infinite positive orbit.
