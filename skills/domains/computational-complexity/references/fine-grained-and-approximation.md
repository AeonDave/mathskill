# Fine-grained, approximation and parameterized hardness

## Hypotheses and what they exclude

| Hypothesis | Statement (word-RAM, O(log n)-bit words) | Excludes | Typical consequence |
|---|---|---|---|
| ETH | 3-SAT has no 2^{o(n)} algorithm | subexponential algorithms | no 2^{o(n)} for 3-Colouring, Vertex Cover, Hamiltonicity on n-vertex sparse instances (via sparsification) |
| SETH | for every ε > 0 there is k with k-SAT not in O(2^{(1−ε)n}) (Impagliazzo–Paturi, [CCC 1999](https://doi.org/10.1109/CCC.1999.766282)) | 2^{(1−ε)n} for CNF-SAT | OV, edit distance, LCS, diameter approximations |
| OV | for d = c log n and every ε > 0 some c makes OV need n^{2−ε} | n^{2−ε} for OV in log dimension | implied by SETH; edit distance n^{2−ε} ([Backurs–Indyk, arXiv:1412.0348](https://arxiv.org/abs/1412.0348), STOC 2015) |
| 3SUM | 3SUM on n integers in [−n³, n³] needs n^{2−o(1)} | n^{2−ε} | geometric degeneracy problems, triangle listing |
| APSP | APSP with integer weights in [−n^c, n^c] needs n^{3−o(1)} | n^{3−ε} | equivalent problems below |

- The hypotheses exclude polynomial savings only. Log-factor savings exist and are not counterexamples: APSP in n³/2^{Ω(√log n)} randomized ([Williams, arXiv:1312.6680](https://arxiv.org/abs/1312.6680), STOC 2014); 3SUM in n²·(log log n)^{O(1)}/log² n (Chan 2018). A "faster than n³" APSP algorithm by a polylog factor is not news; by n^ε it refutes the APSP hypothesis.
- Subcubic equivalences (Vassilevska Williams–Williams, [FOCS 2010](https://doi.org/10.1109/FOCS.2010.67); JACM 2018): APSP, min-plus product, negative-weight triangle detection, metricity checking and replacement paths are equivalent under subcubic reductions: an n^{3−ε} algorithm for one gives n^{3−ε′} for all. Reduce to negative triangle when proving APSP-hardness; it is the easiest source.
- The hypotheses are not known to imply one another (SETH ⇒ OV is the main exception); a result conditional on 3SUM is not conditional on SETH. NSETH, the k-Clique hypothesis (no n^{(ω/3−ε)k}, or n^{(1−ε)k} for combinatorial algorithms) and Hitting Set hypotheses are further, weaker-trusted assumptions; name the one you use.
- "Combinatorial algorithm" lower bounds (e.g. Boolean matrix multiplication) have no formal definition; algebraic methods routinely beat them. Say so if your bound is of that type.

## Stating a conditional lower bound

Write: "For every ε > 0, problem X on inputs of size n has no O(n^{2−ε})-time algorithm unless SETH fails", and state (a) the model (word-RAM, real RAM for geometry), (b) the parameter regime (OV-hardness needs dimension d = ω(log n); for d = c log n with fixed c, OV has an n^{2−1/O(log c)} algorithm, Abboud–Williams–Yu), (c) whether it holds for randomized algorithms, (d) the reduction's own time, which must be n^{2−δ}. A SAT-to-OV reduction splits variables in halves; an orthogonal pair is a satisfying assignment:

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

N = 2^{n/2} vectors in dimension m (number of clauses); an N^{2−ε} OV algorithm gives 2^{(1−ε/2)n}·poly(m) SAT, and sparsification makes m = O(n) for k-CNF so d = O(log N).

## Reporting an algorithmic improvement

1. Identify the hypothesis your problem is tight against. Beating it polynomially is a refutation claim (`math-research-conduct` escalation); beating a known algorithm by log factors is a modest improvement and must be compared with existing log-shaving.
2. If no conditional lower bound exists, say so; do not call the old bound "optimal".
3. Compare in the same model (word size, real RAM, randomized vs deterministic, combinatorial vs fast matrix multiplication), and express ω-dependent bounds as functions of ω (records: `lower-bounds-and-barriers.md`).

## PCP and hardness of approximation

- PCP theorem: NP = PCP(O(log n), O(1)) (Arora–Safra; Arora–Lund–Motwani–Sudan–Szegedy; combinatorial proof by Dinur 2007). Gives a constant gap for Max-3SAT.
- Tight NP-hardness (Håstad, [JACM 48 (2001)](https://doi.org/10.1145/502090.502098)): Max-E3-LIN-2 within 1/2 + ε, Max-E3-SAT within 7/8 + ε for every ε > 0; both match trivial random assignment. Max-E3-SAT stays 7/8-hard on satisfiable instances; E3-LIN-2 does not (Gaussian elimination), which is why linear equations need imperfect completeness.
- Vertex Cover: NP-hard within 1.3606 (Dinur–Safra, [Annals 162 (2005)](https://doi.org/10.4007/annals.2005.162.439)); NP-hard within √2 − ε as a consequence of the 2-to-2 theorem; 2 − ε only under UGC (Khot–Regev).
- 2-to-2 Games theorem with imperfect completeness: Khot–Minzer–Safra, [ECCC TR18-006](https://eccc.weizmann.ac.il/report/2018/006/), FOCS 2018, [Annals 198 (2023)](https://doi.org/10.4007/annals.2023.198.1.1), completing Dinur–Khot–Kindler–Minzer–Safra. It is evidence for, not a proof of, the Unique Games Conjecture.
- UGC (Khot 2002) is open: 2026 papers still state results "under the UGC" (e.g. [arXiv:2605.27098](https://arxiv.org/abs/2605.27098), EC 2026). UG-hardness implies optimality of the Goemans–Williamson constant for Max-Cut (Khot–Kindler–Mossel–O'Donnell) and of the basic SDP for every CSP (Raghavendra). Write "UG-hard", never "NP-hard", for these.
- Integrality gaps (LP, SDP, Sherali–Adams, SOS rounds) rule out an algorithm family, not all algorithms. Lasserre/SOS lower bounds for degree d exclude n^{O(d)}-time SOS algorithms only.
- Inapproximability transfers only through approximation-preserving reductions (`classes-and-reductions.md`). APX-hardness excludes a PTAS unless P = NP; it gives no explicit constant until a gap-preserving chain is written out.

## Parameterized complexity

- FPT: f(k)·n^{O(1)}. W[1]-hardness (k-Clique is W[1]-complete) excludes FPT unless FPT = W[1]; W[2] for Dominating Set and Set Cover. Use parameterized reductions: new parameter bounded by a function of the old one, time f(k)·poly(n). A Karp reduction with k′ = n is not one.
- Under ETH: no f(k)·n^{o(k)} for k-Clique or k-Independent Set (Chen–Huang–Kanj–Xia, [JCSS 72 (2006)](https://doi.org/10.1016/j.jcss.2006.04.007)); this is stronger than W[1]-hardness and gives tight lower bounds by parameter-preserving reductions. Planar and bounded-genus problems typically get 2^{Θ(√k)}·n^{O(1)} (bidimensionality), tight under ETH.
- Kernels: a decidable problem is FPT iff it has a kernel, possibly of exponential size. Polynomial-kernel lower bounds rest on NP ⊄ coNP/poly via OR-/cross-composition (Bodlaender–Downey–Fellows–Hermelin 2009; Fortnow–Santhanam, [STOC 2008](https://doi.org/10.1145/1374376.1374398)). Vertex Cover has a 2k-vertex kernel; k-Path has no polynomial kernel unless NP ⊆ coNP/poly.
- Reference text with all standard reductions: Cygan et al., *Parameterized Algorithms* (Springer 2015, free PDF from the authors).
