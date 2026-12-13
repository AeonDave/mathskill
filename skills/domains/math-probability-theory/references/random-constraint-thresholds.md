# Random SAT and extinction under random constraints

## Which limit is actually available?

Use n ≥ k, W = 2^k binom(n,k) clause types, k **distinct** variables per clause, independent uniform signs, iid whole clauses. H is the first UNSAT prefix length. At m clauses the SAT probability is P(H > m). In a deletion argument keep the original clock and let the deleted position do nothing, even when it would have caused failure.

- For fixed k ≥ 3 the 2026 proofs give a finite positive limiting density αₖ with SAT probability tending to 1 below and 0 above at m = ⌊cn⌋ for fixed c ≥ 0. See [Carenini, Cor. 1.2](https://eccc.weizmann.ac.il/report/2026/229/download/#page=2) and the [OpenAI target](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/FixedClauseThreshold.lean#L23-L51). This goes beyond a sharp window with moving centre. It leaves equality and the value for k = 3 undecided by that statement. For identification with the one-step replica symmetry breaking prediction [Ding–Sly–Sun](https://arxiv.org/abs/1411.0650) require sufficiently large k.
- For k = 3, [the computability target](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/SATComputability.lean#L34-L45) asks for one program returning rationals with error ≤ 2⁻ʳ. To reuse the trick, compute a convergent sequence of certified rational lower bounds (no rate needed) and effectively enumerate **all** pairs of proposed positive rational upper bounds a and valid finite witnesses. Require a uniformly computable test G with G < 0 implying α ≤ a and a negative witness for each rational a > α. Dovetail interval refinement until some upper endpoint is negative, keep intersecting bounds and stop on interval width. Waiting on a single equality case can freeze the search. No efficient runtime or finite-n convergence modulus follows. [Finite-certificate lemma](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Computing-the-Random-3-SAT-Threshold-September-27-2026/build/sections/certificates.tex#L9-L47).
- [Variance target](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/SATVariance.lean#L39-L65) gives order n for k ≥ 4, Ω(n) to O(n log n) for k = 3. Upper bounds survive clipping at ⌊Bn⌋ for fixed B > 0. The stated clipped lower bounds require B > U = log 2 / (−log(1−2⁻ᵏ)). The [October 2026 manuscript](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Linear-Variance-of-the-Random-3-SAT-Hitting-Time-October-5-2026/build/source/main.tex#L51-L73) gives the stronger O(n) at k = 3. Linear variance alone locates neither the centre to √n accuracy nor a Gaussian limit.

## Transfer across repeated clauses, even for second moments

Draw the W types in uniform permutation order. Let D be the first failing index. For iid sampling insert repeats. After j discoveries the independent waits Gⱼ to the next discovery have geometric law on 1,2,… with success probability (W−j)/W. The new type is uniform on the unseen types regardless of the wait. Since repeats leave the solution set unchanged, H = Σ_{j<D} Gⱼ. This time change also works for other idempotent constraints with uniform types. Conditional on D = d,

- E(H−D | D) = f(d) = Σ_{j<d} j/(W−j),
- Var(H | D) = v(d) = Σ_{j<d} jW/(W−j)².

For m = O(n) the probability of a collision is ≤ binom(m,2)/W. That estimate on its own can lose order n in a second moment at k = 3. Instead, for fixed k ≥ 3 and B > U, up to d = ⌊Bn⌋ both sums are Oₖ,ᴮ(n²/W) and f has Lipschitz constant L = Oₖ,ᴮ(n/W). Larger D have exponentially small probability by P(D > m) ≤ P(H > m) ≤ 2ⁿ(1−2⁻ᵏ)ᵐ, summing over assignments. Even f(W), v(W) grow only polynomially in W. Hence E[(H−D)²] = Oₖ(n²/W) on choosing B = U+1.

For a sharper variance transfer take an independent copy D′. In 2 Cov(D,f(D)) = E[(D−D′)(f(D)−f(D′))] the integrand is nonnegative and at most L(D−D′)² below the cap, with exponentially small tail contribution. Similarly Var f(D) ≤ L² Var D up to that tail. Total variance therefore gives

    0 ≤ Var H − Var D ≤ Oₖ(n²/W + (n/W) Var D).

Even the weaker target above gives an **absolute** o(1) difference. This calculation requires the waiting-time law. Repetition of variables *inside* a clause or forbidding all future signs on a used support changes the process.

## Which part of the window was introduced by the clock?

If each type is present independently with probability p, take a unit-rate Poisson stream of iid marks and stop it at time t = −W log(1−p). Splitting gives independent Poisson(t/W) counts (the joint generating function factors). The SAT curve as a function of t is exactly the survival function of the failure time τ. Conditional on H=h this is a sum of h independent unit exponentials, hence

    E τ = E H,        Var τ = Var H + E H.

Thus to recover a discrete-clock variance from the entire Bernoulli curve s(t), compute 2∫ t s(t) dt − (∫ s(t) dt)² − ∫ s(t) dt on [0,∞). The last subtraction can be of leading order. If every type must arrive, E H = W Σ_{i=1}^W 1/i and Var τ = W² Σ_{i=1}^W 1/i².

## A finite oracle for a generator or a proposed recurrence

For each nonempty subset S of the 2ⁿ assignments let a(S) count types satisfied by every member. Inclusion–exclusion over surviving assignments gives P(H > m) as a signed sum of (a(S)/W)ᵐ with signs (−1)^{|S|+1}. For D use binom(a(S),m)/binom(W,m) through m=W. A superset zeta transform computes all a in O(2ⁿ·2^(2ⁿ)) additions. Sum the geometric tails with weights 1 and 2m+1 for the first two moments. The cancellation calls for exact arithmetic.

```python
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import comb, factorial

def law(n,k):
    M = 1 << (1 << n)
    a = [0]*M
    for J in combinations(range(n),k):
        mask = sum(1 << i for i in J)
        for t in range(1 << n):
            if t & ~mask == 0:
                a[sum(1 << x for x in range(1 << n) if x & mask != t)] += 1
    for x in range(1 << n):
        b = 1 << x
        for s in range(M):
            if not s & b:
                a[s] += a[s | b]
    c = Counter()
    for s in range(1,M):
        c[a[s]] += 1 if s.bit_count() % 2 else -1
    W = a[0]
    assert W == comb(n,k)*2**k and sum(c.values()) == 1
    def tail(m, iid=True):
        return sum(t*(F(j,W)**m if iid else F(comb(j,m),comb(W,m)))
                   for j,t in c.items())
    mu = sum(F(t*W,W-j) for j,t in c.items())
    m2 = sum(F(t*W*(W+j),(W-j)**2) for j,t in c.items())
    return tail, mu, m2 - mu**2

p, mean, var = law(3,3)
assert 1-p(8) == F(factorial(8),8**8) and p(8,False) == 0
assert mean == sum(F(8,i) for i in range(1,9))
assert var == sum(F(64,i*i) for i in range(1,9)) - mean
p, mean, var = law(4,3)
assert (1-p(8,False))*comb(32,8) == 272
assert 1-p(8) == F(272*factorial(8),32**8)
assert mean == F(118269363354293,4512611027925) and 83 < var < 84
```

At n=k this is coupon collection. At n=4,k=3 each forbidden set is a cube edge. Failure in eight clauses requires a perfect matching of the 4-cube, accounting for the 272 unordered covers. As a second check, recurse on the remaining vertex mask by matching its first vertex to each still available neighbour.

## From a one-step comparison to a bound along the entire run

Transfer the [potential argument, §2](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Linear-Variance-of-the-Random-3-SAT-Hitting-Time-October-5-2026/build/source/main.tex#L163-L269) to a finite set of candidates. Tests are independent intersections with random allowed sets of laws A and B. Let h_A(S), h_B(S) be their single-test kill probabilities on **nonempty** S. Seek r ≥ 1 and C,δ ≥ 0 with

    h_A(S)^r ≤ C h_B(S) + δ

on every relevant S, including survivors of auxiliary A tests. Let qⱼ(S) be the chance j fresh A tests empty S and P_d = Σ_{0≤j<d} qⱼ, d ≥ 1. Starting nonempty, q₀=0. If Y is the set remaining after j A tests, the increment q_{j+1}−qⱼ equals E[1_{Y≠∅} h_A(Y)] with zero contribution at ∅. Replacing A by B in this expectation gives E[qⱼ(S∩B)−qⱼ(S)] because intersections commute. Jensen followed by the power-sum inequality gives

    1_{S≠∅} q_d(S)^r ≤ d^{r−1}(C E[P_d(S∩B)−P_d(S)] + dδ).

Thus along N fresh B steps the expected sum of the left sides before each step is ≤ d^r(C+Nδ) since 0 ≤ P_d ≤ d. Extra deletions only increase the potential. Choose d and δ against **Nδ**, even when a single bad state looks negligible. Adaptive choice of B must still satisfy the comparison conditionally, with the same auxiliary A law. This controls occupation. Charging squared deletion delays additionally needs the pivotality and collision estimates in [§§3–4](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Linear-Variance-of-the-Random-3-SAT-Hitting-Time-October-5-2026/build/source/main.tex#L126-L153).

For proper clauses on u ≥ k ≥ 2 variables take A of width k−1 and B of width k. If b coordinates are constant across S then h_a = binom(b,a)/(2ᵃ binom(u,a)). All selected literals must be forced false. A uniform choice is

    r = k/(k−1),   C = (k!)^{1/(k−1)},   δ = [2^{k−1} binom(u,k−1)]^{−r}.

For b ≥ k the ratio h_{k−1}^r/h_k is the geometric mean over i=0,…,k−2 of [(b−i)/(b−k+1)]·[(u−k+1)/(u−i)]. Bound the first factor at b=k and the second by 1. At b=k−1 the additive term is necessary, attained by fixing exactly those coordinates. Smaller b gives zero. With δ=Oₖ(u⁻ᵏ) a smaller exponent already fails at b=k−1. For blocks, b alone loses the geometry. On three variables the pair {000,111} and the full cube both have b=0. Two random proper 2-clauses kill the pair with probability 1/8 and can never kill the cube.
