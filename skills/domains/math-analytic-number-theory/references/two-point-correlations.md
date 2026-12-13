# Ordinary two-point cancellation and local masks

## Which input is available?

For fixed integer `L_i(n)=a_i n+b_i` take a_i≥1, b_i≥0, `a₁b₂≠a₂b₁`. No coprimality is required. Reindexing past a fixed initial segment permits negative offsets when considering sufficiently large positive arguments. In the September 2026 [solution declarations](https://github.com/openai/math/blob/0a7d702ba75d/lean/OAI/NumberTheory/TwoPointCorrelations/FinalMain.lean#L10-L32) the average is over n=1,…,N with **unit weights**.

- Liouville λ gives `Σ λ(L₁(n))λ(L₂(n)) ≪ N/(log N)^c`. Only c>0 is absolute. The [paper, first theorem](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/build/introduction.tex#L19-L43) permits ineffective form-dependent constants.
- For multiplicative f,g bounded by 1, the product average tends to zero if at least one factor, say f, satisfies the [uniform distance condition](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/OrdinaryTwoPointCorrelations.lean#L19-L36). For **each fixed** Dirichlet character χ the infimum over **all** real |t|≤N of `Σ_{p≤N} (1−Re(f(p)·conj(χ(p)p^(it))))/p` must tend to infinity. Testing each fixed t loses the quantifier. There is no conjugation on the second factor in the sum. Substitute the conjugated function when needed.
- Neither input covers a third arbitrary factor. Proportional forms can correlate perfectly. For positive integers a,b, `λ(an)λ(bn)=λ(a)λ(b)`.

## Transfer through a periodic weight, then a limit

Let z_n be a covered product. On `n=qm+r` for fixed q and 0≤r<q, the substituted slopes are qa_i and the determinant is multiplied by q. Omit at most one initial term in each class to start m at 1. Thus the same type of cancellation holds for any fixed periodic multiplier. For bounded w approximable by periodic w_P with

`lim_{P→∞} limsup_{N→∞} N⁻¹ Σ_{n≤N} |w(n)−w_P(n)| = 0`,

the triangle inequality and |z_n|≤1 transfer **qualitative** cancellation. Taking P to grow with N in a quantitative claim needs control of the new constants.

### Joint sign densities for Möbius on affine forms

Let w require both L_i squarefree. On this set μ(L_i)=λ(L_i). For each prime p let ν_p count residues mod p² on which **either form separately** vanishes mod p². Testing the product L₁L₂ mod p² would also reject two valuations equal to 1.

1. For fixed P require only squares of primes ≤P to be absent. The exact mean of this periodic mask is `D_P=∏_{p≤P}(1−ν_p/p²)` by CRT.
2. Include all prime divisors of the slopes in the cutoff and take P≥3. Every larger p excludes at most two classes, with at most `2(N/p²+1)` hits up to N. Only primes up to the square root of the largest form value matter, so the omitted proportion is ≤`2/P+O(N^(−1/2))`. Hence `D_P(1−2/P) ≤ D=lim D_P ≤ D_P` by the product inequality.
3. To count a specified sign pair σ,τ∈{−1,1}, average `w(1+σλ(L₁))(1+τλ(L₂))/4`. The product term vanishes by the first input and the mask transfer. Each linear term needs a separate mean-zero input. Use the second result with the other factor identically 1 and the [Liouville distance verification](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/build/qualitative/affine-corollaries.tex#L260-L332). Each pair therefore has density D/4 under these inputs.

```python
from fractions import Fraction as Q
from math import prod
from sympy import primerange

def local(forms,p):
    forms = tuple(map(tuple,forms))
    return sum(any((a*r+b)%(p*p)==0 for a,b in forms) for r in range(p*p))
def bracket(forms,P):
    forms = tuple(map(tuple,forms))
    assert isinstance(P,int) and P>=3 and forms
    assert all(0<a<=P and b>=0 for a,b in forms)
    d = prod(1-Q(local(forms,p),p*p) for p in primerange(2,P+1))
    return d*max(0,1-Q(len(forms),P)),d

# Nonzero determinant, but every n makes one form divisible by 4.
assert bracket(iter([(2,0),(2,2)]),5)==(0,0)
lo,hi = bracket([(2,0),(2,1)],5)
assert 0<lo<hi and hi==Q(1,2)*Q(7,9)*Q(23,25)
assert bracket([(2,0),(1,1)],5)==(lo/2,hi/2)  # one more residue lost mod 4
# n=2 gives 2 and 6. Both are squarefree although 4 divides their product.
assert local([(1,0),(1,4)],2)==1
# With r forms the tail uses r/P. Only the local mask generalizes this way.
many = [(1,36*j) for j in range(25)]
assert bracket(many,3)[0]==0 and local(many,5)==25
```

## Reject a change of average before estimating a sum

For bounded z, a vanishing **logarithmic** average `L(N)/log N` with `L(N)=Σ_{n≤N} z_n/n` allows the indicator of blocks `[2^(2ʲ),2·2^(2ʲ))`. Each contributes O(1) to L, but at the right endpoints the ordinary means are at least 1/2.

A sufficient substitute is `L(N)−L(⌊tN⌋)→0` for each fixed 0<t<1. Approximate n/N on [δN,N] by a step function on finitely many proportional intervals. The weighted error is bounded by the mesh times `‖z‖∞(log(1/δ)+o(1))` and the omitted ordinary prefix by `δ‖z‖∞`. First let N grow, then refine at fixed δ, then take δ down to zero. This argument supplies no saving on a window of length o(N).
