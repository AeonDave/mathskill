# Gluing connections through a set of possible contacts

## Preserve the law after exploration

Let Cᵢ be the open cluster of i and Rᵢ(S) = P(Cᵢ meets S), allowing paths of length zero. For independent bonds of arbitrary probabilities on a countable undirected graph, nonempty A and any target T,

    P(Cₒ meets both A and T) ≥ Rₒ(A) inf_{a∈A} Rₐ(T).

See [OpenAI 2026, Joint gluing](https://github.com/openai/math/blob/0a7d702ba75d/preprints/No-percolation-at-criticality-on-quasi-transitive-graphs-September-24-2026/build/sections/gluing.tex#L18-L50). A first hit chosen by exploration may have a much worse onward probability. On the two-edge path a–o–b with fair bonds, inspect ob first. If b was missed and then a hit, the conditional chance of reaching b is zero even though Rₐ({b})=1/4.

For an increasing cluster statistic F on a finite Bernoulli graph one can keep the event I = {Cₒ meets A} on **both** sides. Choose a ∈ A minimizing E F(Cₐ). Then E[1_I F(Cₒ)] ≥ E[1_I F(Cₐ)] by [Jorritsma 2026, Thm 1](https://arxiv.org/pdf/2612.12949#page=1). Minimize the unconditional expectation and retain the correlation if it can be estimated. The first-hit vertex need not be that minimizer.

## Replace the minimum by an optimal weighted bound

Suppose only gᵢ ≤ E F(Cᵢ) is known at i ∈ A, F nonnegative increasing. Work with a finite graph, independent edges, o outside A. Contract sure edges and merge duplicate contacts first (use the largest valid lower bound). If o itself becomes a contact use the special case below.

**Goal.** From hit probabilities alone, maximize Σᵢ wᵢgᵢ over the polytope

    w ≥ 0,     Σᵢ wᵢ Rᵢ(B) ≤ Rₒ(B)     for every B ⊆ A.                (1)

These inequalities are necessary for weights to lower bound E[1_I F(Cₒ)] by Σ wᵢ E F(Cᵢ) simultaneously for every such F. Test F(C)=1_{C meets B}. They are also sufficient in this model. For increasing F of either sign, [Jorritsma §4, Prop. 2 and Lemma 4](https://arxiv.org/pdf/2612.12949#page=8) characterize the normalized polytope with **equality** of total mass to Rₒ(A) and give the prefix decomposition. Here F ≥ 0 lets us drop that equality and truncate the order when g is loose. To recover the signed case run the whole order, allowing the last coefficient on Rᵢ(A) to be negative because mass is fixed. Shift F by a constant to make it nonnegative before applying the argument. Its contribution cancels exactly at full mass.

Use the [conditional cluster columns and inverse](https://github.com/openai/math/blob/0a7d702ba75d/preprints/No-percolation-at-criticality-on-quasi-transitive-graphs-September-24-2026/build/sections/gluing.tex#L66-L90) in the 2026 argument. The optimization below uses only O(|A|²) oracle calls and arithmetic, excluding the cost of computing each R.

### A feasible solution from any ordered subset

For an ordered subset x₁,…,xₘ of A write Pⱼ for its first j contacts, P₀ empty, Δᵢⱼ=Rᵢ(Pⱼ)−Rᵢ(Pⱼ₋₁), dⱼ=1−R_{xⱼ}(Pⱼ₋₁)>0. Solve backwards for weights supported there by making every prefix constraint tight,

    w_{xⱼ} = (Δₒⱼ − Σ_{k>j} w_{xₖ} Δ_{xₖ,j}) / dⱼ.

Why are these nonnegative and valid for arbitrary increasing F? Append o to the ordered subset. Hᵢⱼ=Δᵢⱼ/dⱼ is the probability that xⱼ connects to i given it misses the earlier contacts. This follows by partitioning according to the first distinguished vertex in a cluster. H is unit lower triangular. By the [cluster-column lemma and proof of Joint gluing](https://github.com/openai/math/blob/0a7d702ba75d/preprints/No-percolation-at-criticality-on-quasi-transitive-graphs-September-24-2026/build/sections/gluing.tex#L236-L287), H⁻¹ has nonpositive off-diagonals and H⁻¹ y ≥ 0 when yᵢ = E f(Cᵢ) for any nonnegative increasing f. Indeed partitioning y by first vertex expresses it as a positive sum of the lemma's columns. Our w is the negated last row off the diagonal. Set f(C)=1_{C meets Pₘ} F(C) and enlarge the event at o to I. In particular w satisfies (1), even for B using omitted contacts. Its mass is Rₒ(Pₘ).

### Choose the order and certify the optimum

Maintain residuals rᵢ initially gᵢ. At step j choose a remaining x maximizing zⱼ=rₓ/(1−Rₓ(Pⱼ₋₁)). Stop before a nonpositive maximum. Append x and subtract zⱼ Δᵢⱼ from every remaining rᵢ. This zeros the chosen residual and preserves rᵢ ≤ zⱼ(1−Rᵢ(Pⱼ)), so the selected scores decrease weakly. Write zₘ₊₁=0.

For **all** i ∈ A, gᵢ ≤ Σⱼ zⱼΔᵢⱼ = Σⱼ (zⱼ−zⱼ₊₁) Rᵢ(Pⱼ), with equality for the selected contacts. The residual inequality at stopping handles omitted contacts. Multiplying the prefix constraints by these nonnegative differences bounds every feasible objective by Σⱼ zⱼΔₒⱼ. Back substitution attains it. This proves sufficiency too, by applying the optimization with the actual expectation vector of any one F. Optimality is within (1). The joint probability can still be higher.

If o is also a contact and F ≥ 0, take the larger of gₒ and the optimum on A∖{o} (zero for the empty set). Indeed (1) gives total mass at most one. For wₒ<1, dividing the remaining weights by 1−wₒ gives feasible weights on A∖{o}. Conversely, these weights extended by zero or the unit mass at o are feasible. With gₒ=0, g_b=1 and a single fair bond ob, the optimum is 1/2. With signed F and fixed mass one, (1) on B=A∖{o} forces 1−wₒ ≤ (1−wₒ)Rₒ(B), hence wₒ=1 after sure edges have been contracted.

```python
from fractions import Fraction as Q
from itertools import product, permutations

def relay(A,o,hit,g,order=None):
    S, P, z, deltas = set(A), set(), [], []
    old, r = {i: Q(0) for i in S|{o}}, dict(g)
    while S:
        score = {i:r[i]/(1-old[i]) for i in S}
        x = max(S,key=score.get) if order is None else order[len(z)]
        if order is None and score[x]<=0: break
        z.append(score[x])
        S.remove(x)
        P.add(x)
        new = {i:hit(i,P) for i in S|{o,x}}
        d = {i:new[i]-old[i] for i in new}
        deltas.append((x,d))
        for i in S: r[i] -= z[-1]*d[i]
        old = new
    w = {}
    for x,d in reversed(deltas):
        w[x] = (d[o]-sum(w[i]*d[i] for i in w))/d[x]
    lb = sum(g[i]*w[i] for i in w)
    assert lb==sum(t*d[o] for t,(_,d) in zip(z,deltas))
    return list(reversed(w)),w,lb

A = {1,2,3}
rows = []
edges = [(0,1,1,2),(0,2,1,2),(1,3,2,3),(2,4,1,3),(3,4,2,3)]
for u in product(*(range(d) for *_,d in edges)):
    c = [{i} for i in range(5)]
    for val,(i,j,b,d) in zip(u,edges):
        if val<b:
            merged = c[i]|c[j]
            for h in merged: c[h] = merged
    rows.append(c)
def hit(i,S):
    return Q(sum(bool(c[i]&S) for c in rows),len(rows))
g = {x:hit(x,{4}) for x in A}
order,w,L = relay(A,0,hit,g)
assert order==[3,2,1] and w=={1:Q(1,3),2:Q(11,30),3:Q(1,20)}
for bits in product((0,1), repeat=3):
    B = {i for i in A if bits[i-1]}
    assert sum(w[i]*hit(i,B) for i in w)<=hit(0,B)
assert hit(0,A)*min(g.values())==Q(11,36)
assert relay(A,0,hit,g,sorted(A,key=g.get,reverse=True))[2]==Q(35,102)
assert L==Q(25,72)==max(relay(A,0,hit,g,p)[2] for p in permutations(A))
joint = Q(sum(bool(c[0]&A and 4 in c[0]) for c in rows),len(rows))
assert L < joint == Q(19,54)

from math import floor, ceil

def rounded(order,lam,g,hit,scale=100):
    def enclosure(i,upper):
        S, bound = set(), Q(0)
        for a,t in zip(order,lam,strict=True):
            S.add(a)
            rnd = ceil if (t>=0)==upper else floor
            bound += t*Q(rnd(scale*hit(i,S)),scale)
        return bound
    e = max([0]+[enclosure(i,True)-g[i] for i in order])
    return enclosure(0,False)-e*Q(ceil(scale*hit(0,set(order))),scale)
lam = [Q(3,7),Q(5,21),Q(1,54)]
assert rounded(order,lam,g,hit)==Q(2141,6300)
```

On this five-cycle the minimum gives 11/36. Sorting once by contact probability gives 35/102. Residual selection yields 25/72, just 1/216 below the true joint probability. The script's default order search stops early for loose bounds. Its optional `order` argument evaluates any specified full order. Stopping can help strictly. On a–o–b with fair bonds, F(C)=1_{a∈C}, take gₐ=1 and a loose g_b=1/8. The residual at b after a is −1/8. Stopping gives the true 1/2. Using the full order a,b gives weights 5/12, 1/3 and only 11/24.

### Certify an approximate solution without division

Near dⱼ=0 back substitution can amplify tiny errors. Keep just a proposed chain and rational λⱼ approximating zⱼ−zⱼ₊₁. For bᵢ=Σⱼ λⱼ Rᵢ(Pⱼ), enclose bₒ from below, and each bᵢ on Pₘ from above by outward rounding, respecting the signs. Put e=max(0, max_{i∈Pₘ}(upper(bᵢ)−gᵢ)). Then a valid bound is

    lower(bₒ) − e upper(Rₒ(Pₘ)).

Indeed there **exist** nonnegative weights tight on these prefixes with mass Rₒ(Pₘ), so Σ wᵢ bᵢ=bₒ and Σ wᵢ gᵢ ≥ bₒ−e Rₒ(Pₘ). This even allows an arbitrary choice of λ. In the example outward rounding of hit probabilities to hundredths still certifies 2141/6300 > 11/36. For sampled hits the interval guarantees must cover all these quantities jointly, including the selection of the chain. One option is independent validation data after fixing the chain.

**Dependence test.** If the bonds oa and at are mutually exclusive with probability 1/2 each, A={a}, then wₐ=1/2 passes (1), yet the chance of hitting both a and t is zero. For other laws prove the cluster-column property again or certify the particular inequality directly.
