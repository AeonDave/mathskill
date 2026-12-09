# Sumsets, small doubling and structure

Notation: σ[A] = |A+A|/|A|, E(A) = #{a+b = c+d}. Statuses as of 2026-12-09; re-check the dated rows.

## Which tool for which hypothesis

| Hypothesis | Tool | Output and its dependence on K | Source or formal name |
|---|---|---|---|
| \|A+B\| ≤ K\|A\| | Plünnecke–Ruzsa | \|nB − mB\| ≤ K^{n+m}\|A\| | mathlib `Finset.pluennecke_ruzsa_inequality_pow_div` (multiplicative form: \|B^n\| ≤ (\|A/B\|/\|A\|)^n \|A\|); Petridis' proof: `pluennecke_petridis_inequality_mul` |
| \|A+B\| ≤ K\|B\| | Ruzsa covering | A ⊂ X + B − B with \|X\| ≤ K | mathlib `Finset.ruzsa_covering_mul` |
| Three-set comparisons | Ruzsa triangle inequality | \|A\|\|B−C\| ≤ \|A−B\|\|A−C\| | mathlib `ruzsa_triangle_inequality_*` (several variants) |
| E(A) ≥ \|A\|³/K | Balog–Szemerédi–Gowers | A′ ⊂ A, \|A′\| ≫ K^{-100/81-ε}\|A\|, \|A′−A′\| ≪ K^{100/27+ε}\|A′\| | [Bloom 2025, Thm 8](https://arxiv.org/abs/2501.09470); before: Schoen K^4; optimal density K^{-1/2} with weaker doubling: Reiher–Schoen (as cited there) |
| \|A+A\| ≤ K\|A\|, any abelian group | Bogolyubov–Ruzsa (Sanders) | 2A−2A ⊃ coset progression of dimension O(log^{O(1)} K) and size exp(−O(log^{O(1)} K))\|A\| | [Sanders 2012, Anal. PDE 5](https://arxiv.org/abs/1011.0107) |
| \|A+A\| ≤ K\|A\|, torsion m | PFR (Marton), polynomial | A covered by (2K)^{O(m³)} translates of a subgroup H, \|H\| ≤ \|A\| | [Gowers–Green–Manners–Tao 2024](https://arxiv.org/abs/2404.02244); F_2^n case [GGMT 2023](https://arxiv.org/abs/2311.05762) |
| \|A+A\| ≤ K\|A\|, A ⊂ Z^D | weak PFR | follows from PFR over F_2 | [Green–Manners–Tao 2023, item (3)](https://arxiv.org/abs/2306.13403) |
| Prime-order group, lower bound on \|A+B\| | Cauchy–Davenport | min(p, \|A\|+\|B\|−1) | mathlib `ZMod.cauchy_davenport` |

- Choose the energy route (BSG) when the hypothesis is many additive quadruples, the doubling route when it is a sumset bound. BSG cannot output structure for all of A; the example below shows why.
- Freiman's theorem in Z with polynomial dependence (polynomially many translates of a generalized arithmetic progression of dimension O(log K)) is the integer PFR. Proved forms: Sanders' quasi-polynomial bounds and weak PFR. A 2025 arXiv preprint ([2512.04433](https://arxiv.org/abs/2512.04433), single author, spectral method) claims PFR for Z and Z/NZ; it is unrefereed and its abstract states the conclusion with subgroups of Z of bounded index, which is not the standard formulation. Treat integer PFR as open until a refereed proof or expert endorsement appears.
- PFR constants in F_2^n: the Lean project [teorth/pfr](https://github.com/teorth/pfr) formalizes covering by 2K^{12} cosets of a subspace of size ≤ |A|, then Liao's exponent 11; the README (checked 2026-12-09) lists the exponent-9 refinement and bounded torsion as in progress. Cite exponent 9 as a paper result, not a formal one, until the README says otherwise.

## Entropy methods

Entropic doubling σ_ent[X] (= exp(H(X1+X2) − H(X)) for independent copies) contracts under homomorphisms, which the combinatorial doubling does not ([Green–Manners–Tao 2023](https://arxiv.org/abs/2306.13403)). The PFR proofs run an entropy-decrement on pairs of random variables; switch to entropy when an argument needs quotient maps or fibring. The Lean project formalizes the Shannon-entropy inequalities needed (Ruzsa distance, fibring lemma) and is a source of checked statements.

## Sum-product

| Setting | Best exponent: max(\|A+A\|, \|AA\|) ≥ \|A\|^{e−o(1)} | Source |
|---|---|---|
| R | e = 4/3 + 2/951 = 1270/951 ≈ 1.33543 | [Bloom 2025, Thm 4](https://arxiv.org/abs/2501.09470) (preprint at reading); max(\|A−A\|,\|A+A\|,\|AA\|): 144511/108174 |
| R, previous | 4/3 + 2/1167 | [Rudnev–Stevens 2021, MPCPS](https://arxiv.org/abs/2005.11145) |
| R, convex f | max(\|A+A\|, \|f(A)+f(A)\|) ≫ \|A\|^{49/38−ε} | Bloom 2025, Thm 3 |
| R, \|AA+AA\| | \|A\|^{127/80 − o(1)} | Rudnev–Stevens |
| F_p, \|A\| ≪ p^{1/2} | e = 5/4 (also with A−A, A/A) | [Mohammadi–Stevens 2023](https://arxiv.org/abs/2103.08252) |

- Conjecture (Erdős–Szemerédi): e = 2 − o(1) over R. Over F_p the restriction |A| ≪ p^{1/2} is part of the statement; large sets need other (Fourier/Weil) arguments.
- Over R the arguments rest on incidence bounds of Szemerédi–Trotter type (owner `math-discrete-geometry`); finite-field incidence bounds hold only for small sets, hence the size condition.

## Kakeya

| Setting | Result | Source |
|---|---|---|
| F_q^n | every Kakeya set has ≥ C_n q^n points | [Dvir 2008](https://arxiv.org/abs/0803.2336): polynomial method, a few lines |
| R^3 | every Kakeya set has Minkowski and Hausdorff dimension 3 | [Wang–Zahl 2025](https://arxiv.org/abs/2502.17655), arXiv v1 Feb 2025; check publication status |
| R^n, n ≥ 4 | open; owner `math-harmonic-analysis` | — |

Dvir's proof does not transfer to R: the finite-field polynomial method has no Euclidean analogue at the level of dimension estimates (Wang–Zahl bound unions of δ-tubes under a convex-set non-concentration condition).

## Discriminating example: energy without doubling

A = [0, n) ∪ {2^20, …, 2^{20+n−1}} has E(A) ≥ |A|³/12 but |A+A| ≈ |A|²/8; only the interval half has small doubling. A claim "large energy ⇒ |A+A| ≪ K^{O(1)}|A|" fails; BSG is the correct statement.

```python
from collections import Counter
n = 150
A = set(range(n)) | {2**i for i in range(20, 20 + n)}   # interval plus a dissociated geometric progression
r = Counter(a + b for a in A for b in A)                 # r(x) = #{(a,b): a+b=x}
E = sum(v * v for v in r.values())                        # additive energy E(A)
K_energy = len(A)**3 / E
K_doubling = len(r) / len(A)
assert K_energy < 12          # energy within a constant factor of |A|^3 ...
assert K_doubling > n / 4     # ... yet |A+A| is about |A|^2/8
I = set(range(n))             # the BSG output: the interval, half of A, doubling < 2
assert len({a + b for a in I for b in I}) < 2 * len(I)
print(len(A), E, round(K_energy, 2), round(K_doubling, 1))   # 300 2385496 11.32 113.2
```
