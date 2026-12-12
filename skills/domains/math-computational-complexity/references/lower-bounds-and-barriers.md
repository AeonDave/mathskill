# Lower bounds, barriers and records

## What is proved (Boolean)

| Model | Strongest known lower bound | Method | Source |
|---|---|---|---|
| General circuits, full binary basis | 3.1n − o(n) for an explicit function | gate elimination | Li–Yang, [STOC 2022](https://doi.org/10.1145/3519935.3519976) |
| AC0 (depth d, unbounded fan-in) | Parity needs size exp(Ω(n^{1/(d−1)})) | switching lemma (Håstad 1986) | classical; tight |
| AC0[p], p prime | MOD_q for primes q ≠ p needs exponential size | polynomial approximation (Razborov–Smolensky) | classical |
| ACC0 (any modulus, constant depth, poly size) | NEXP ⊄ ACC0 (Williams, [JACM 2014](https://doi.org/10.1145/2559903)); NQP ⊄ ACC0 (Murray–Williams, [STOC 2018](https://doi.org/10.1145/3188745.3188910)); some f ∈ E^NP is not (1/2 + exp(−n^ε))-approximable by exp(n^ε)-size ACC0 on all large n (Chen–Lyu–Williams, [FOCS 2020](https://doi.org/10.1109/FOCS46700.2020.00009)) | algorithmic method: a nontrivial SAT/#SAT algorithm for C plus a nondeterministic time hierarchy | |
| De Morgan formulas | Andreev's function (in P) needs Ω(n³/(log²n · log log n)) | shrinkage exponent 2 | Tal, [ECCC TR14-048](https://eccc.weizmann.ac.il/report/2014/048/) (FOCS 2014) |
| Monotone circuits | Clique needs exponential size (Razborov 1985; Alon–Boppana) | approximation method | classical |

- No superlinear lower bound is known for general circuits computing a function in NP, and NEXP ⊄ TC0 (or even NEXP ⊄ depth-2 threshold circuits of polynomial size) is open. A claimed superpolynomial bound for P/poly or for TC0 is a famous-problem claim (`math-research-conduct`).
- Monotone lower bounds do not transfer: Tardos' function is computable in P yet needs exponential monotone circuits, so monotone hardness says nothing about general circuits.
- **The n³ formula barrier.** Shrinkage exponent 2 is tight (Tal's bound is tight for Andreev's function up to the log log n factor), so random-restriction arguments cannot exceed about n³. Beyond it: the Karchmer–Raz–Wigderson (KRW) conjecture on composition of communication games would give P ⊄ NC1; partial progress is on restricted compositions. Do not push the Andreev template harder.
- Williams' method converts algorithms into lower bounds: to prove NEXP (or NQP) ⊄ C, give a satisfiability or #SAT algorithm for C-circuits of size poly running in 2^n/n^{ω(1)} time. This is the live route; it targets a uniform exponential class, so it is not a natural property against C (see below).

## Algebraic complexity

- VP vs VNP (Valiant) is open and is a separate conjecture from P vs NP: neither is known to imply the other. Permanent vs determinant: if dc(perm_n) is superpolynomial then VP_ws ≠ VNP.
- Best general bound: dc(perm_n) ≥ n²/2 over characteristic 0 (Mignon–Ressayre 2004), extended to every characteristic ≠ 2 (Cai–Chen–Li, [STOC 2008](https://doi.org/10.1145/1374376.1374446)). Exact small value: dc(perm_3) = 7 ([Alper–Bogart–Velasco, arXiv:1505.02205](https://arxiv.org/abs/1505.02205)). Quadratic is all anyone has; a superquadratic dc bound for any explicit polynomial would be new. A 2026 preprint claims a Lean-verified Θ(n²) bound for the border determinantal complexity of x₁ⁿ + … + xₙⁿ ([arXiv:2606.13628](https://arxiv.org/abs/2606.13628), v3 2026-10-10): unrefereed as listed; still quadratic.
- Constant depth: superpolynomial lower bounds for general algebraic circuits of every constant depth over characteristic 0 (or large), for iterated matrix multiplication IMM_{n,d} with d = o(log n) (Limaye–Srinivasan–Tavenas, [FOCS 2021](https://doi.org/10.1109/FOCS52979.2021.00083); [JACM 72 (2025)](https://doi.org/10.1145/3734215)). The bound is n^{d^{exp(−O(Δ))}} for depth Δ, so it degrades fast with depth; depth reduction (size-s, degree-d circuits become depth-4 circuits of size s^{O(√d)}) means a strong enough bound at depth 4 would separate VP and VNP — check the exponent before claiming consequences.
- GCT: occurrence obstructions cannot separate the orbit closures of det_n and the padded permanent (Bürgisser–Ikenmeyer–Panova, [arXiv:1604.06431](https://arxiv.org/abs/1604.06431), JAMS 2019). Multiplicity obstructions are not ruled out. Do not propose "find a representation that occurs in one coordinate ring but not the other".

## Barriers: exact scope and how to test an argument

| Barrier | Hypothesis | Blocks | Test on your proof |
|---|---|---|---|
| Relativization (Baker–Gill–Solovay 1975) | none | Any argument that holds relative to every oracle cannot resolve P vs NP | Does every step survive giving all machines the same oracle? Simulation and diagonalization alone do. Arithmetization (IP = PSPACE) does not relativize. |
| Natural proofs (Razborov–Rudich 1997, Thm 4.1) | pseudorandom functions computable in C, secure against 2^{n^ε}-size circuits | Properties that are constructive (decidable in poly(2^n) time from the truth table) and large (hold for a 1/2^{O(n)} fraction of functions) cannot prove lower bounds against C | Is your property computable from the full truth table in poly(2^n)? Does a random function satisfy it? If both, you need C to lack PRFs. AC0 and AC0[p] lower bounds are natural and fine; TC0 contains candidate PRFs (Naor–Reingold under DDH/factoring), so natural TC0 lower bounds are blocked under those assumptions. |
| Algebrization (Aaronson–Wigderson 2009) | none | Arguments that hold when one side gets an oracle A and the other its low-degree extension Ã; covers IP = PSPACE, MIP = NEXP techniques. P vs NP, NEXP vs P/poly need non-algebrizing techniques | See `math-research` (barriers-and-triage) for the formal test. Aaronson–Wigderson show the known arithmetization-based results algebrize, so arithmetization alone is no evidence of escape. |

How to check a claimed lower bound quickly:
1. Does it prove too much? Run it against a function known to be easy (parity for AC0-style claims against TC0, the determinant for permanent claims, a PRF candidate for natural claims).
2. Which barrier would it violate, and which step is the non-relativizing, non-natural, non-algebrizing one? Williams' ACC0 proof answers this with the ACC0-SAT algorithm plus a hierarchy theorem; a new claim must name its step.
3. For algebraic claims: evaluate the measure (rank of partial derivatives, shifted partials) on the determinant or on IMM. If it is as large there as on the permanent, the argument cannot separate them.

## Dated records (as of 2026-12; re-check before citing)

| Quantity | Record | Source |
|---|---|---|
| Matrix multiplication exponent ω | ω < 2.371177 (2026-08) | Dupont et al., [arXiv:2608.16884](https://arxiv.org/abs/2608.16884) (optimization of the combination-loss laser method, with AlphaEvolve); also stated in [Alman–Duan–Vassilevska Williams–Xu–Xu–Zhou arXiv:2404.16349 v3](https://arxiv.org/abs/2404.16349) (2026-08-19) |
| previous ω bounds | 2.371339 (ADVWXXZ, SODA 2025); 2.371552 (Vassilevska Williams–Xu–Xu–Zhou, SODA 2024, [arXiv:2307.07970](https://arxiv.org/abs/2307.07970)) | same |
| Laser-method limit | For CW₅, 2.3725 limits the canonical recursive analysis through the 16th power and higher recursive powers. The broader laser-with-merging bound at the base partition is 2.3078. Neither is a lower bound on ω | [Ambainis–Filmus–Le Gall, Thm. 5.3 and Table 3, q=5, r=4 vs r=0](https://arxiv.org/pdf/1411.5414#page=34). Compare [Alman et al. on combination loss](https://arxiv.org/pdf/2404.16349#page=5) before ruling out a new analysis |
| Time vs space | TIME[t] ⊆ SPACE[O(√(t log t))] (2025) | Williams, [arXiv:2502.17779](https://arxiv.org/abs/2502.17779) |
| Tree evaluation | in O(log n · log log n) space (Cook–Mertz, STOC 2024); a 2026 claim of poly-time almost-log-space was withdrawn for an error ([arXiv:2604.02606](https://arxiv.org/abs/2604.02606)) | as cited |

- A rank-r decomposition of the ⟨n,n,n⟩ tensor for n > 1 gives ω ≤ log_n r. Check it by exact coefficient comparison over the claimed field. For a numerical laser optimization, request the rational feasible point, entropy certificates and directed logarithm bounds. [Dupont et al. §4](https://arxiv.org/pdf/2608.16884#page=10) describe that verification against (11). The optimizer's printed objective alone cannot replay it.

```python
import itertools
import numpy as np
# T[(i,j),(j,k),(i,k)] = 1 encodes C = A B for 2x2 matrices; index a = 2*row + col
T = np.zeros((4, 4, 4), dtype=int)
for i, j, k in itertools.product(range(2), repeat=3):
    T[2*i + j, 2*j + k, 2*i + k] = 1
# Strassen: M_r = (u_r . vec A)(v_r . vec B), vec C = sum_r M_r w_r
U = [[1,0,0,1],[0,0,1,1],[1,0,0,0],[0,0,0,1],[1,1,0,0],[-1,0,1,0],[0,1,0,-1]]
V = [[1,0,0,1],[1,0,0,0],[0,1,0,-1],[-1,0,1,0],[0,0,0,1],[1,1,0,0],[0,0,1,1]]
W = [[1,0,0,1],[0,0,1,-1],[0,1,0,1],[1,0,1,0],[-1,1,0,0],[0,0,0,1],[1,0,0,0]]
S = sum(np.einsum('a,b,c->abc', np.array(u), np.array(v), np.array(w)) for u, v, w in zip(U, V, W))
assert (S == T).all()                 # rank(<2,2,2>) <= 7 certified exactly
assert np.log(7) / np.log(2) < 2.8074  # recursion gives omega <= log2 7
```

The same check scales to any claimed decomposition (flip-graph or AlphaEvolve searches over small tensors): build the tensor, sum the rank-one terms in exact integer or modular arithmetic, compare. A decomposition valid only mod 2 does not give a bound over C.
