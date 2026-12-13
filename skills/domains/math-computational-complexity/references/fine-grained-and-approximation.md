# Fine-grained, approximation and parameterized hardness

## Read a conditional reduction

[Check the 2026 SAT input first](counting-transfers.md). The ETH and SETH rows describe antecedents of reductions. Under the released subexponential counting result these antecedents fail.

| Hypothesis | Statement (word-RAM, O(log n)-bit words) | Excludes | Typical consequence |
|---|---|---|---|
| ETH | 3-SAT has no 2^{o(n)} algorithm | subexponential algorithms | no 2^{o(n)} for 3-Colouring, Vertex Cover, Hamiltonicity on n-vertex sparse instances (via sparsification) |
| SETH | for every ε > 0 there is k with k-SAT not in O(2^{(1−ε)n}) (Impagliazzo–Paturi, [CCC 1999](https://doi.org/10.1109/CCC.1999.766282)) | 2^{(1−ε)n} for CNF-SAT | OV, edit distance, LCS, diameter approximations |
| OV | for d = c log n and every ε > 0 some c makes OV need n^{2−ε} | n^{2−ε} for OV in log dimension | implied by SETH; edit distance n^{2−ε} ([Backurs–Indyk, arXiv:1412.0348](https://arxiv.org/abs/1412.0348), STOC 2015) |
| 3SUM | 3SUM on n integers in [−n³, n³] needs n^{2−o(1)} | n^{2−ε} | geometric degeneracy problems, triangle listing |
| APSP | APSP with integer weights in [−n^c, n^c] needs n^{3−o(1)} | n^{3−ε} | equivalent problems below |

- The OV, 3SUM and APSP hypotheses concern fixed polynomial savings. Log-factor savings exist and are not counterexamples: APSP in n³/2^{Ω(√log n)} randomized ([Williams, arXiv:1312.6680](https://arxiv.org/abs/1312.6680), STOC 2014); 3SUM in n²·(log log n)^{O(1)}/log² n (Chan 2018). A "faster than n³" APSP algorithm by a polylog factor is not news; by n^ε it refutes the APSP hypothesis.
- Subcubic equivalences (Vassilevska Williams–Williams, [FOCS 2010](https://doi.org/10.1109/FOCS.2010.67); JACM 2018): APSP, min-plus product, negative-weight triangle detection, metricity checking and replacement paths are equivalent under subcubic reductions: an n^{3−ε} algorithm for one gives n^{3−ε′} for all. Reduce to negative triangle when proving APSP-hardness; it is the easiest source.
- "Combinatorial algorithm" lower bounds (e.g. Boolean matrix multiplication) have no formal definition; algebraic methods routinely beat them. Say so if your bound is of that type.

## SAT to Orthogonal Vectors

Track the direction. An algorithm saving a fixed power for **all** fixed multiples of log N in the dimension would speed up SAT via sparsification. A saving that deteriorates with that multiple can be insufficient. Here an orthogonal pair encodes one satisfying assignment of the original formula.

```python
import itertools, random
def sat(n, cnf):
    return any(all(any((l > 0) == a[abs(l) - 1] for l in c) for c in cnf)
               for a in itertools.product([False, True], repeat=n))
def sat_to_ov(n, cnf):
    h = n // 2
    def vecs(vars_):
        out = []
        for bits in itertools.product([False, True], repeat=len(vars_)):
            a = dict(zip(vars_, bits))
            # coordinate j is 0 iff this half-assignment already satisfies clause j
            out.append(tuple(0 if any(abs(l) in a and (l > 0) == a[abs(l)] for l in c) else 1 for c in cnf))
        return out
    return vecs(list(range(1, h + 1))), vecs(list(range(h + 1, n + 1)))
def has_orthogonal(A, B):
    return any(all(x * y == 0 for x, y in zip(a, b)) for a in A for b in B)
random.seed(2)
for _ in range(200):
    n = 6
    cnf = [tuple(random.choice([-1, 1]) * v for v in random.sample(range(1, n + 1), 3)) for _ in range(random.randint(10, 40))]
    A, B = sat_to_ov(n, cnf)
    assert len(A) == len(B) == 2 ** (n // 2) and len(A[0]) == len(cnf)
    assert sat(n, cnf) == has_orthogonal(A, B)
```

Each side has at most N=2^⌈n/2⌉ vectors in dimension m. For fixed k and δ>0, [sparsification, Theorem 1 and the 2n-literal encoding](https://cseweb.ucsd.edu/~paturi/myPapers/pubs/ImpagliazzoPaturiZane_1998_focs.pdf#page=4) costs up to 2^(δn) sparse instances with dimension ≤c(k,δ) log N. An OV algorithm saving 0<ε<1 in the exponent costs `2^((1−ε/2+δ)n) poly(n)` in total after duplicate removal. Uniform ε permits δ=ε/4. If the saving depends on c, check `ε(c(k,δ))>2δ`. A separate saving for each c need never pass this test. For counting, preserve duplicate half assignments and require disjoint sparsification or correct overlaps.

## PCP and hardness of approximation

- PCP theorem: NP = PCP(O(log n), O(1)) (Arora–Safra; Arora–Lund–Motwani–Sudan–Szegedy; combinatorial proof by Dinur 2007). Gives a constant gap for Max-3SAT.
- Tight NP-hardness (Håstad, [JACM 48 (2001)](https://doi.org/10.1145/502090.502098)): Max-E3-LIN-2 within 1/2 + ε, Max-E3-SAT within 7/8 + ε for every ε > 0; both match trivial random assignment. Max-E3-SAT stays 7/8-hard on satisfiable instances; E3-LIN-2 does not (Gaussian elimination), which is why linear equations need imperfect completeness.

## Transport an approximation gap through the actual encoding

For a UG-hardness reduction check the source promise against the [September 2026 translation-game declaration](https://github.com/openai/math/blob/0a7d702ba75d/lean/OAI/Computability/UniqueGames/Theorem.lean#L22-L33) and its [machine contract](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/UniqueGamesTheorem.lean#L190-L236). It reduces binary 3SAT to nonempty unweighted simple bipartite games with translation constraints over F₂^s. For **fixed** 0<ε,δ<1/2, YES has value ≥1−ε and NO has value ≤δ. The alphabet and polynomial can depend on both errors. This source suffices for a reduction accepting unrestricted permutation games with those promises. It gives neither perfect completeness, hardness on a prescribed small alphabet, nor a uniform polynomial by setting δ=1/n. A reduction that also requires regularity must supply it.

### Remove weights and parallel occurrences without hiding a baseline

Adapt [rounding and subdivision](https://github.com/openai/math/blob/0a7d702ba75d/preprints/The-Unique-Games-Theorem-September-23-2026/build/sections/06-finish.tex#L11-L76) as follows. For h positive rational weights summing to one and integer Q≥1, floor Qw_i and allocate the missing copies by decreasing fractional part. Each count is within one of Qw_i. The **same** labeling changes score by at most `η=Σ |w_i−n_i/Q|/2 ≤ h/(2Q)`, so the optimum obeys this too. Taking a common denominator can require exponentially many copies. For fixed error choose Q from this bound.

Replace each occurrence by a path with fresh internal vertices. Put the original permutation on the last edge in path direction and identity elsewhere. Invert the permutation on reversal. To make a simple bipartite graph put all originals on one side, using length 2 for distinct endpoints and length 4 for loops. A two-edge loop would give parallel edges. A satisfied occurrence permits every edge to pass. For a failed one exactly one violation is necessary and sufficient. If the rounded optimum is v and total length is L, the new value is exactly

`1−Q(1−v)/L`.

For an original maximization gap (YES≥c, NO≤s) and fixed average length ℓ=L/Q, a sufficient test for an α approximation to distinguish is `α(ℓ−1+c−η)>ℓ−1+s+η`. If ℓ varies with the input, use that input's threshold for decoding or pad paths to common length for a uniform promise. Even zero soundness before subdivision gives baseline 3/4 with length four. Further amplification is a real step.

```python
from fractions import Fraction as Q
from itertools import product

# Bits at vertices 0,1. Equality, inequality and an impossible self-loop.
H = [(0,1,0),(0,1,1),(0,0,1)]
weights = [Q(5,12),Q(1,3),Q(1,4)]
copies = [2,2,1]              # Q=5
assert sum(abs(w-Q(n,5)) for w,n in zip(weights,copies))/2==Q(1,15)
E = []
N = 2
for (u,v,b),n in zip(H,copies):
    for _ in range(n):
        k = 3 if u==v else 1
        path = [u,*range(N,N+k),v]
        N += k
        E.extend((x,y,b if y==v else 0) for x,y in zip(path,path[1:]))
assert len({tuple(sorted((u,v))) for u,v,b in E})==len(E)==12
def ok(x,e): return (x[e[0]]^x[e[1]])==e[2]
for a in product(range(2),repeat=2):
    bad = sum(n for e,n in zip(H,copies) if not ok(a,e))
    best = max(sum(ok(a+t,e) for e in E) for t in product(range(2),repeat=N-2))
    assert best==len(E)-bad==9
```

The binary test cannot catch an inversion bug. On alphabet {0,1,2}, put loop permutations (1 2) at u and (0 2) at v. The two loops force u=0,v=1. Add the cycle (0 1 2) from u to v. All ten subdivided edges can pass. On the final edge, reading that cycle in reverse without inverting it forces v=2 when u=0, reducing the optimum to nine.

### Read the inequalities before picking constants

- [Vertex Cover](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/VertexCover.lean#L114-L150) uses YES density **below** 1/2+1/m and NO **above** 1−1/m. For a fixed minimization factor 1≤α<2 take integer `m≥max(4,(2α+2)/(2−α))`. Then `α(1/2+1/m)≤1−1/m`. At α=19/10, m=58 suffices even with equality in that comparison because both promises are strict. Larger m is harmless. See the [direct reduction and decision corollary](https://github.com/openai/math/blob/0a7d702ba75d/lean/OAI/Computability/VertexCover/Main.lean#L113-L128).
- The [Max-Cut reduction](https://github.com/openai/math/blob/0a7d702ba75d/lean/OAI/Computability/MaxCut/Main.lean#L53-L82) targets [rational bounds and a positive integer scale](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/OptimalMaxCut.lean#L123-L152). For each fixed α above the Goemans–Williamson constant through 1, the bounds satisfy `no < α·yes`. A feasible α-approximate cut distinguishes by testing `cut > scale·no` exactly. Substituting edge count for scale can invalidate decoding.
- Changing Max-Cut to Min-UnCut preserves exact optimizers but loses multiplicative ratios. With m edges and uncut optimum u, an α-approximate cut allows up to `(1−α)m+αu` uncut edges, even when u=0. Use the [separate threshold promise](https://github.com/openai/math/blob/0a7d702ba75d/lean/ComparatorChallenges/MinUncut.lean#L102-L127). Its polynomial time bound depends on the fixed gap parameter K.

- Integrality gaps exclude the claimed guarantee from that relaxation alone. A gap at degree d does not exclude every algorithm running in the time needed to solve the degree-d relaxation.
- Inapproximability transfers only through approximation-preserving reductions (`classes-and-reductions.md`). APX-hardness excludes a PTAS unless P = NP; it gives no explicit constant until a gap-preserving chain is written out.

## Parameterized complexity

- FPT: f(k)·n^{O(1)}. W[1]-hardness (k-Clique is W[1]-complete) excludes FPT unless FPT = W[1]; W[2] for Dominating Set and Set Cover. Use parameterized reductions: new parameter bounded by a function of the old one, time f(k)·poly(n). A Karp reduction with k′ = n is not one.
- The historical ETH implication excludes f(k)·n^{o(k)} for k-Clique or k-Independent Set (Chen–Huang–Kanj–Xia, [JCSS 72 (2006)](https://doi.org/10.1016/j.jcss.2006.04.007)); this is stronger than W[1]-hardness and gives tight lower bounds by parameter-preserving reductions. Planar and bounded-genus problems typically get 2^{Θ(√k)}·n^{O(1)} (bidimensionality), tight under ETH.
- Kernels: a decidable problem is FPT iff it has a kernel, possibly of exponential size. Polynomial-kernel lower bounds rest on NP ⊄ coNP/poly via OR-/cross-composition (Bodlaender–Downey–Fellows–Hermelin 2009; Fortnow–Santhanam, [STOC 2008](https://doi.org/10.1145/1374376.1374398)). Vertex Cover has a 2k-vertex kernel; k-Path has no polynomial kernel unless NP ⊆ coNP/poly.
- Reference text with all standard reductions: Cygan et al., *Parameterized Algorithms* (Springer 2015, free PDF from the authors).
