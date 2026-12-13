# Check a chromatic quasisymmetric expansion in all alphabets

For ordered vertices 0,…,n−1 put edges in increasing endpoint order. Weight a proper colouring f by q to the number of edges i < j with f(i) < f(j), times the product of its colour variables. For the [2026 elementary-positivity target](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/ElementaryPositivity.lean#L5-L69), require that i < k and ik an edge force both ij and jk for **every** i < j < k. Equivalently the right neighbours of i are i+1,…,h(i) with h nondecreasing. Relabelling an abstract unit interval graph can change the polynomial. Positivity of each elementary coefficient in ℕ[q] alone does not imply unimodality.

## Remove the infinite alphabet without a witness

The [finite-search proof](https://github.com/openai/math/blob/0a7d702ba75d/lean/OAI/Combinatorics/Chromatic/Witness/ElementaryAlphabetRigidity.lean#L121-L134) compares the selected table with a pre-existing witness. A direct instance checker can bypass that input.

1. For a composition α of n, compute the coefficient of **one** monomial x₁^α₁ ⋯ xₖ^αₖ. Strictly increasing renaming of its colours preserves all comparisons. Every monomial uses at most n distinct colours. Thus all compositions decide the identity for every finite alphabet at once. If permuting α changes the coefficient, reject a symmetric expansion. Include zeros.
2. Peel off the vertices B of the least colour. They form a nonempty independent set. Charge exactly those edges going from B to the remaining vertices in increasing label order, then recurse on the induced remainder. Cache by vertex set. This reuses the same suffix for different ordered partitions.
3. For symmetric output, [x^α] e_λ counts binary matrices with **labelled** row sums λ and column sums α. Each row picks the variables in one elementary factor. For α decreasing, its first k entries sum to at most Σᵢ min(k,λᵢ), the first k entries of the conjugate partition λ′ summed. Thus λ′ dominates α. At α = λ′ every row is left justified, giving diagonal 1. Descending lexicographic order of α therefore gives an integral triangular solve, with no division by repeated-part factorials.

```python
from collections import Counter
from functools import cache
from itertools import combinations

def coefficients(n,E):
    E = set(E)
    assert n>0 and all(0<=i<j<n for i,j in E)
    @cache
    def blocks(V):
        if not V:
            return Counter({((),0):1})
        C = Counter()
        for k in range(1,len(V)+1):
            for A in combinations(V,k):
                B = frozenset(A)
                if any(i in B and j in B for i,j in E):
                    continue
                W = V-B
                shift = sum(i in B and j in W for i,j in E)
                for (tail,d),v in blocks(W).items():
                    C[((k,)+tail,d+shift)] += v
        return C
    return blocks(frozenset(range(n)))

def compositions(n):
    if n==0:
        yield ()
    for k in range(1,n+1):
        for t in compositions(n-k):
            yield (k,)+t

@cache
def matrices(lam,beta):
    if not lam:
        return int(not beta)
    total = 0
    for J in combinations(range(len(beta)),lam[0]):
        col = list(beta)
        for j in J:
            col[j] -= 1
        tail = tuple(sorted(filter(bool,col),reverse=True))
        total += matrices(lam[1:],tail)
    return total

def expand(n,E,forget_q=False):
    C = coefficients(n,E)
    m = {a:Counter() for a in compositions(n)}
    for (a,d),v in C.items():
        m[a][0 if forget_q else d] += v
    for a in m:
        if m[a]!=m[tuple(sorted(a,reverse=True))]:
            raise ValueError(f"asymmetric at {a}")
    out = {}
    for a in sorted(m,reverse=True):
        if a!=tuple(sorted(a,reverse=True)):
            continue
        p = m[a].copy()
        for lam,f in out.items():
            c = matrices(lam,a)
            p.subtract({d:c*v for d,v in f.items()})
        lam = tuple(sum(x>=i for x in a) for i in range(1,a[0]+1))
        assert matrices(lam,a)==1
        if any(p.values()):
            out[lam] = {d:v for d,v in p.items() if v}
    return out

assert expand(3,{(0,1),(1,2)}) == {(2,1):{1:1}, (3,):{0:1,1:1,2:1}}
star = {(0,1),(0,2)}
C = coefficients(3,star)
assert C[(1,2),2] == C[(2,1),0] == 1 and C[(1,2),0]==0
try:
    expand(3,star)
except ValueError as exc:
    assert "asymmetric" in str(exc)
else:
    raise AssertionError
assert expand(4,star|{(0,3)},True)[(2,2)] == {0:-2}
from itertools import permutations
assert expand(3,{(0,2)}) == {(2,1):{0:1,1:1}}
grades = Counter(int(s.index(2)<s.index(0)) for s in permutations(range(3))
                 if all(i<j or (j,i)==(0,2) for i,j in zip(s,s[1:])))
assert grades == {0:1,1:2}
```

Read `out[lam][d]` as the coefficient of qᵈ e_λ. Use zero for omitted entries. At q = 1 the claw is symmetric yet has a negative e₂² coefficient. For the relabelled three-vertex path centred at 0, the compositions (1,2) and (2,1) already disagree before specialization. `Counter.subtract` retains negative entries. Binary subtraction of Python counters would silently discard the counterexample.

Do not infer a 3ⁿ time bound from the number of pairs (V,B). Even on the empty graph the innermost update runs (4ⁿ−3ⁿ+2ⁿ−1)/2 times. Each nonempty remainder W of size w has 2^(w−1) compositions and 2^(n−w)−1 possible first blocks. Up to polynomial factors the subset phase takes 4ⁿ time and 3ⁿ memory, before the matrix counts. For a single disputed coefficient, enforce the desired block sizes during recursion and test just those column sums in the proposed expansion.

## Which certificate did a computation supply?

- **All specializations at ones can agree.** At X = 1ʳ substitute eⱼ = C(r,j). Then e₂ e₁² + 3e₃ e₁ and 4e₂² agree for every r. At X = (1,2) they give 18 and 16. Even a polynomial identity on n−1 colours cannot see an added eₙ.
- **An assignment to permutations.** Keep permutations whose every adjacent descent is an edge. Grade each by all inversions supported on edges. Require one row per eligible permutation, including checks for duplicate and missing keys. Recompute the grades and compare the histogram of (assigned partition, grade) with `out` exactly. If just seeking some table, each grade's nonnegative quotas must sum to the number of eligible permutations of that grade. This condition is sufficient by arbitrary allocation within grades. The graph on 0,1,2 with sole edge 02 gives (1+q)e₂e₁. Yet 012,120,201 have grades 0,1,1 and only two slots exist. Symmetry and positivity survive this non-natural ordering while the witness fails.
- **A rule for individual permutations.** On the [three-vertex path](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Elementary-Positivity-of-Chromatic-Quasisymmetric-Functions-September-24-2026/build/sections/01-introduction.tex#L39-L77), either degree-one permutation can take (2,1) if the other takes (3). The histogram cannot verify the specific choice or prove that a proposed rule avoids precomputing the coefficients.
