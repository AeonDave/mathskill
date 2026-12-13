# Operator thresholds and the cost of a local rule on a tree

## A common kernel with three different tests

On the infinite d-regular tree, d ≥ 3, put b=d−1 and Kₜ(x,y)=t^dist(x,y), 0 ≤ t ≤ 1. This is both the Bernoulli bond two-point function at p=t (unique path) and the covariance of free zero-field Ising spins at tanh β=t (broadcast from a fair spin with independent edge multipliers of mean t).

- **Finite susceptibility** iff bt<1, by summing over the d b^{n−1} vertices at distance n ≥ 1. For Bernoulli bonds the forward offspring law is Binomial(b,t). Its extinction fixed point gives p_c=1/b with extinction at equality. The divergent row sum there does not detect an infinite cluster.
- **Bounded operator on ℓ² with counting measure** iff √b t<1. Necessity follows by testing one point mass. For sufficiency orient the tree towards a fixed end. If Sf(x)=f(parent(x)) then ‖S‖=√b. Set L=Σ_{j≥0} tʲ Sʲ. Summing over the common ancestors of x,y gives Kₜ=(1−t²)LL*. This end is a proof device. A rule using it as extra input need not be an equivariant factor.
- **Free spins as a measurable factor of iid vertex labels** iff √b t≤1, including equality, according to [OpenAI 2026, free-state theorem](https://github.com/openai/math/blob/0a7d702ba75d/preprints/The-sharp-factor-of-IID-threshold-for-the-free-Ising-model-on-regular-trees-September-26-2026/build/sections/01-introduction.tex#L8-L48). The [Lean target](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/FreeIsing.lean#L66-L88) asks for almost-sure equivariance separately for each fixed automorphism. It supplies no finitary coding or complexity estimate. At equality the covariance is already unbounded on ℓ².

For an arbitrary infinite connected locally finite quasi-transitive graph with positive vertex isoperimetric constant, the [2026 bond theorem](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Nonuniqueness-of-percolation-on-nonamenable-quasi-transitive-graphs-September-24-2026/build/sections/introduction.tex#L46-L75) gives p_c < p_{2→2} ≤ p_u, using the supremum of parameters with bounded two-point operator. It gives a common nondegenerate interval inside (p_c,1) with infinitely many infinite clusters simultaneously under uniform edge labels. The tree computation warns against including the operator threshold itself in a boundedness assertion.

## Lower bound on the error at radius r

When a proposed algorithm outputs a centered real field X equivariantly from iid vertex labels, compare it with **any** centered radius-r rule Y on the same labels, equivariant under tree automorphisms. Both are square integrable. The field Z=X−Y is again a factor. For n>2r write

    Sₙ = sphere of radius n about o,       Kₙ = 1+n(d−2)/d,
    Aₙ X = b^{n/2} average_{v∈Sₙ} Xᵥ,    Vₙ = E[(Aₙ X)²],
    cₙ = E[Xₒ Aₙ X],                     ε² = E[Zₒ²].

The [Backhausz–Szegedy–Virág bound, Thms 2.2, 3.1](https://arxiv.org/pdf/1305.6784v1#page=7) gives |E[Zₒ Aₙ Z]| ≤ Kₙ ε². For equivariance almost surely per automorphism, [condition on finite label balls, symmetrize and take the L² limit](https://github.com/openai/math/blob/0a7d702ba75d/preprints/The-sharp-factor-of-IID-threshold-for-the-free-Ising-model-on-regular-trees-September-26-2026/build/sections/01-introduction.tex#L89-L110). Applying this bound just to X tests existence. **Apply it to the error** to test a proposed rate.

The disjoint label balls give E[Yₒ Aₙ Y]=0. Tree symmetry exchanges the ends of each pair, so expanding Y=X−Z gives

    cₙ = 2 E[Zₒ Aₙ X] − E[Zₒ Aₙ Z],
    |cₙ| ≤ 2 ε √Vₙ + Kₙ ε².

Only two-point data are needed. For ρ(k)=E[Xₒ Xᵥ] at distance k, cₙ=b^{n/2}ρ(n), Vₙ=bⁿ E ρ(2n−2J), where J is the common initial path length of two independently uniform sphere vertices. P(J≥j)=1/(d b^{j−1}) for 1≤j≤n, **including coincident vertices at j=n**.

### Consequence at the free Ising endpoint

At t=1/√b, cₙ=1 and Vₙ=E bᴶ=1+Σ_{j=1}^n (bʲ−b^{j−1})/(d b^{j−1})=Kₙ. Take n=2r+1 and Yₒ=E[Xₒ | labels in the radius-r ball]. Solving the quadratic yields

    E Var(Xₒ | ball labels) ≥ (√2−1)² / K_{2r+1}.

If an exact finitary coding has radius R such that seeing the ball fixes the spin whenever R≤r, the conditional variance vanishes there and is at most one elsewhere. Thus P(R>r) is at least this bound and E R diverges. The error bound uses only covariance and the factor correlation bound. The radius step uses bounded spins. For |Xₒ|≤M with the same covariance divide the probability lower bound by M². It leaves open whether an almost surely finite radius is attainable. A block approximation on a different probability space with merely matching marginals evades the error comparison.

```python
from fractions import Fraction as Q
from itertools import product

for d,n in [(3,6),(4,4),(5,3)]:
    b = d-1
    paths = list(product(range(d), *([range(b)]*(n-1))))
    def shared(x,y):
        return next((j for j in range(n) if x[j]!=y[j]),n)
    mass = sum(b**shared(x,y) for x in paths for y in paths)
    assert Q(mass,len(paths)**2)==1+Q(n*(d-2),d)
    diagonal = len(paths)*b**n
    assert Q(diagonal,len(paths)**2)==Q(b,d)
```

## Why finite variance cannot replace bounded spins

The more general conclusion for a coded field of this covariance is E[R Xₒ²]=∞. The event that the conditional variance is positive is ball-measurable and contained in {R>r} up to null sets. Hence

    E Var(Xₒ | ball labels) ≤ E[Xₒ² 1_{R>r}].

Sum over r. With q>2 and E|Xₒ|^q finite, Hölder gives the necessary bound P(R>r) ≥ [(√2−1)²/(K_{2r+1} ‖Xₒ‖_q²)]^{q/(q−2)}.

Here is a counterexample to inferring E R=∞ from the kernel alone. The following device works for any covariance decomposed as a sum of squares of equivariant finite-radius filters with summable diagonal. It preserves second moments, at the price of very large rare values.

**Decompose the endpoint kernel.** Let P be adjacency divided by 2√b and Lⱼ=(I+P)Pʲ for j≥0. Entrywise,

    I + Σ_{j≥0} LⱼLⱼ* = 2 Σ_{k≥0} Pᵏ = [4b/(b−1)] K_{1/√b}.

For the first equality group the powers, all entries being nonnegative. For the second, give each step weight a=1/(2√b). The sum h over walks that first hit a specified neighbour on their last step satisfies h=a+ba h² (direct step, or a step elsewhere followed by two first passages). Iteration from zero enumerates the finite walks by decomposition depth and converges to the double root 1/√b. First returns to a vertex have total weight dah=d/(2b)<1. Sum the geometric series of returns after traversing the unique connecting path by successive first hits to obtain Σ Pᵏ(x,y)=h^dist(x,y)/(1−dah).

**Localize the noise.** At every vertex v draw independently a level Jᵥ with P(Jᵥ=j)=pⱼ>0 and two independent fair signs sᵥ,tᵥ, independent of the level. Write Bₘ(v) for the closed graph ball. Set

    ξⱼ(v) = sᵥ 1{Jᵤ=j for every u in B_{j+1}(v)} / pⱼ^{|B_{j+1}(v)|/2},
    X = √((b−1)/(4b)) (t + Σ_{j≥0} Lⱼ ξⱼ).

The noises have variance one and are pairwise orthogonal. Distinct vertices have independent signs even for overlapping balls, while distinct levels at one vertex are incompatible. Thus the series converges in L² with exactly the displayed endpoint covariance after scaling. At o only j=Jₒ can contribute, since all relevant balls contain o. Radius 2(Jₒ+1) suffices to decide that term. With pⱼ=2⁻ʲ⁻¹ the mean radius bound is four. Even a superexponentially decaying level law works. For a general filter of radius rⱼ use balls of radius rⱼ in both the indicator and normalization, and choose Σ pⱼ rⱼ finite. The output law need not resemble the original field beyond covariance.
