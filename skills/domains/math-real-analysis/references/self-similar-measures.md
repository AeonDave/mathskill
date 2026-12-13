# Exact overlaps, dimension and measure type on the line

For a finite family Sᵢ(x) = rᵢ x + dᵢ with 0 < |rᵢ| < 1 keep the **signed slope and translation** of every composition. Compare Sᵢ ∘ Sⱼ by (rᵢ rⱼ, dᵢ + rᵢ dⱼ). Meeting convex hulls, equal values at zero and equal affine maps are three different tests.

- **Attractor.** With no two distinct words giving the same map, solve Σ |rᵢ|ˢ = 1 and cap s at 1. For algebraic data use [Hochman, Theorem 1.5](https://arxiv.org/pdf/1212.1873#page=6). For general real data see the [2026 target `cor_set`](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/SelfSimilarCorollaries.lean#L66-L86).
- **Probability measure.** For positive weights pᵢ let Gₙ be the random composition of n independent draws and χ = −Σ pᵢ log |rᵢ|. The [2026 entropy-rate target](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/SelfSimilar.lean#L27-L72) identifies the infimum of Hausdorff dimensions of positive-mass Borel sets with min(1, h/χ), where h = infₙ H(Gₙ)/n and H is Shannon entropy. No collisions gives h = H(p). With collisions, one block gives an **upper** bound. A plateau across several block sizes supplies no lower bound.
- The [manuscript, §1](https://github.com/openai/math/blob/0a7d702ba75d/preprints/The-entropy-rate-dimension-formula-for-self-similar-measures-on-the-line-September-24-2026/build/sections/introduction.tex#L21-L44) compares words of equal length. An unequal-length equality Sᵤ = Sᵥ gives the equal-length collision uv, vu. They differ because the shorter word cannot prefix the longer one by strict contraction.

## Decide injectivity at every depth for commensurable rational powers

Suppose rᵢ = (a/b)^kᵢ with coprime integers 0 < |a| < b, kᵢ ≥ 1 integral. Clear translation denominators by one dilation. Expand symbol i to a digit dᵢ followed by kᵢ−1 zeroes. Equal slopes mean equal expanded lengths. Match **two streams of symbols**, including the boundaries between runs. Comparing digit strings alone would conflate a two-step map with the corresponding pair of one-step maps.

For digit differences δ in forward order start at carry c = 0 and update c ← (bc + δ)/a. On a collision the final carry is zero. At every intermediate step its denominator divides a power of |a| by forward iteration and a power of b by backward iteration. Thus it is integral. Iterating backwards from zero also gives |c| ≤ Δ/(b−|a|) where Δ is the diameter of the digits including padding. Conversely a final zero is equivalent to zero translation difference by expanding the recurrence.

The search below retains both padding counters and whether the streams ever chose different symbol indices. It visits at most 2(2⌊Δ/(b−|a|)⌋+1)(max kᵢ)² states. Exhaustion certifies injectivity. A returned pair minimizes expanded length. A resource cutoff cannot substitute for exhaustion.

```python
from collections import deque
from fractions import Fraction as Q
from math import gcd

def collision(a,b,D,K):
    # S_i(x) = (a/b)^K[i] x + D[i], integer arguments
    assert 0 < abs(a) < b and gcd(a,b)==1 and len(D)==len(K)>0 and min(K)>0
    assert all(type(x) is int for x in (a,b,*D,*K))
    digits = [0,*D]
    cap = (max(digits)-min(digits))//(b-abs(a))
    starts = [(i,d,k-1) for i,(d,k) in enumerate(zip(D,K))]
    def step(left):
        return [(None,0,left-1)] if left else starts
    root = (0,0,0,False)
    prev, todo = {root:None}, deque([root])
    while todo:
        q = todo.popleft()
        c,l,r,changed = q
        if changed and c==l==r==0:
            u,v = [],[]
            while q != root:
                q,i,j = prev[q]
                if i is not None: u.append(i)
                if j is not None: v.append(j)
            return tuple(reversed(u)), tuple(reversed(v))
        for i,d,L in step(l):
            for j,e,R in step(r):
                h,rem = divmod(b*c+d-e,a)
                t = (h,L,R,changed or i!=j)
                if not rem and abs(h)<=cap and t not in prev:
                    prev[t] = q,i,j
                    todo.append(t)
    return None

def affine(word,a,b,D,K):
    r,t = Q(1),Q(0)
    for i in word:
        t += r*D[i]
        r *= Q(a,b)**K[i]
    return r,t

for args in [(1,3,[0,1,3],[1,1,1]),(1,3,[0,1,1],[1,1,2]),(-2,3,[0,2,3],[1,1,1])]:
    u,v = collision(*args)
    assert u!=v and affine(u,*args)==affine(v,*args)
assert collision(-2,3,[0,1,2],[1,1,1]) is None
assert collision(1,3,[0,1,5],[1,1,1]) is None
assert collision(2,3,[0,1],[1,1]) is None
```

At ratio 1/3, digits (0,1,3) give 02 = 10 in **index** notation. At most eight maps survive at depth two, giving dim ≤ log 8/log 9. Digits (0,1,5) also give overlapping first-level interval hulls, yet have no exact overlaps. With digits (0,1,1) and lengths (1,1,2), the equality 10 = 2 would be missed by insisting that both symbol counters advance together.

## Certify singularity with one short block

If H(Gₙ) < nχ, the measure is singular independently of the 2026 equality. Group into independent n-blocks. Almost every coding eventually has k-block probability ≥ exp(−k(H(Gₙ)+ε)) and cylinder diameter ≤ C exp(−k(nχ−ε)) by the strong law, using natural logs. There are at most exp(k(H(Gₙ)+ε)) such cylinders. For 2ε smaller than the gap, the limsup of the covers is Lebesgue null and has full mass.

For pᵢ = wᵢ/K put W = Kⁿ and m_g = W Pr(Gₙ=g). Exponentiate W times the strict inequality to compare integers or rationals. Reduce weights by their gcd and use small n, since the powers can cost order W log W bits even when few maps survive.

```python
from collections import Counter
from fractions import Fraction as Q
from math import prod

def below_one(maps, weights, n):
    # Rational (signed slope, translation) pairs. Integer weights.
    assert n>0 and len(maps)==len(weights)>0
    assert all(type(w) is int and w>0 for w in weights)
    assert all(type(x) in (int,Q) for p in maps for x in p)
    assert all(0<abs(a)<1 for a,_ in maps)
    mass = Counter({(Q(1),Q(0)):1})
    for _ in range(n):
        nxt = Counter()
        for (r,t),m in mass.items():
            for (a,d),w in zip(maps,weights):
                nxt[r*a,t+r*d] += m*w
        mass = nxt
    K = sum(weights)
    W = K**n
    assert sum(mass.values()) == W
    contraction = prod(abs(a)**(n*w*(W//K)) for (a,_),w in zip(maps,weights))
    return W**W * contraction < prod(m**m for m in mass.values())

S = [(Q(1,2),i) for i in range(3)]
assert not below_one(S,[1,1,6],1)
assert below_one(S,[1,1,6],2)
assert not below_one(S[:2],[1,1],3)  # threshold equality
assert not below_one([(Q(1,2),0),(Q(-1,2),0)],[1,1],1)
assert below_one([(Q(1,2),0),(Q(-1,2),0)],[1,1],2)
```

For the three maps the support is [0,4], covered by the three half-size copies. H(p) > χ, yet the two-step masses have numerators 1,1,7,1,12,6,36 over 64. Coalescing just those maps certifies singularity. For the last pair, equal offsets at step one would give a spurious entropy loss a step early.

## When Fourier decay hides singularity

The [2026 arithmetic criterion](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Arithmetic-classification-and-non-Pisot-singularity-for-Bernoulli-convolutions-October-3-2026/build/classification.tex#L11-L69) concerns the law of Σₖ≥₀ ±λᵏ with independent fair signs. For 1/2 < λ < 1 it claims singularity iff there is **one** degree multiplier d ≥ 2 for **all** integer crowding levels j ≥ 1 and infinitely many n for each j. At each such n some retained root r must satisfy 0 < r−λ ≤ 4⁻ⁿ. Finite root searches do not decide that predicate.

To test retention take algebraic units in (1/2,1) of degree dn with ternary (−1,0,1) minimal polynomial irreducible modulo 2. For a candidate r in this set take **all** members within 4⁻ⁿ of r, normalize constant terms to −1 and deduplicate their coefficient prefixes of degrees 0,…,n−1. At least M = ⌈2ⁿ/d⌉ closed orthants must each contain ≥ T = ⌈j(2r)ⁿ⌉ such prefixes. Use algebraic comparisons near integers. **Reject cheaply** if Σᵥ 2^(number of zero coordinates of v) < MT. Each prefix v contributes to exactly that many orthants. The fixed first sign already rules out half the orthants, so d = 2 requires every remaining one.

Transfer the [concentration step in the Salem argument](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Arithmetic-classification-and-non-Pisot-singularity-for-Bernoulli-convolutions-October-3-2026/build/salem.tex#L370-L411). Seek statistics Tₙ with mean separation Dₙ between two laws and variance o(Dₙ²) under **both**. Threshold at the midpoint and choose a subsequence with summable errors. Its limsup separates the measures even when Dₙ tends to zero.

**A countertest with full dimension and vanishing Fourier transform.** Give the independent binary digits Xⱼ of x ∈ [0,1] probabilities Pr(Xⱼ=1) = 1/2 + εⱼ with εⱼ = 1/(4√j), j ≥ 1. Compared with Lebesgue measure the statistic Σ_{j≤n} εⱼ(Xⱼ−1/2) has mean gap Dₙ = Σ εⱼ² → ∞ and both variances ≤ Dₙ/4. Hence singularity. Every dyadic n-cylinder has mass ≤ 2⁻ⁿ exp(2Σ_{j≤n} εⱼ) = 2^(−n+o(n)). Covering intervals by comparable dyadic cells gives dimension one.

In the exp(2πitx) convention replace the fair digits by biased ones in increasing order. After fixing the first j factors the untouched fair tail has uniform law on [0,2⁻ʲ]. With a = |t|2⁻ʲ the jth change in the product is therefore at most

    εⱼ min(2, 2πa) min(1, 1/(πa)).

The second factor in the product of minima comes from the Fourier transform of the fair tail. The all-fair term is O(1/|t|). For n = ⌊log₂ |t|⌋ ≥ 2 the sum over j < n/2 is O(2^(−n/2)). Above that cut use εⱼ = O(1/√n) and sum the two geometric tails around n. Hence the transform vanishes at rate O(1/√n).

This rate is sharp. At t = 2ⁿ the first n factors are 1 and the next has modulus 1/(2√(n+1)). Every remaining modulus dominates the fair modulus. Their product is at least ∏_{k≥2} cos(π/2ᵏ) = 2/π by iterated doubling. Thus there is no power decay in |t|. This example uses changing weights and does not assert anything about a fixed Bernoulli parameter.
