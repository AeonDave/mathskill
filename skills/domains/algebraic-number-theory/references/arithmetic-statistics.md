# Arithmetic statistics and conjectures used as heuristics

Status labels: **proved** (unconditional theorem), **GRH** (conditional), **conjecture** (heuristic, with known failures listed). Recheck every "as of" item before citing it.

## Class groups: Cohen–Lenstra–Martinet and its corrections

| Statement | Status | Source |
|---|---|---|
| Odd p, imaginary quadratic fields by \|D\|: Sylow-p of Cl is G with probability ∝ 1/\|Aut G\|; P(p ∤ h) = ∏_{i≥1}(1−p^{−i}) | conjecture | Cohen–Lenstra (1984) |
| Real quadratic: weight 1/(\|G\|·\|Aut G\|); P(p ∤ h) = ∏_{i≥2}(1−p^{−i}) | conjecture | Cohen–Lenstra (1984) |
| General base field / Galois module structure (Cohen–Martinet) | conjecture; **fails** for p with μ_p in the base field or an intermediate field, always for p = 2 | [Malle, *Cohen–Lenstra heuristic and roots of unity*](https://agag-malle.math.rptu.de/~malle/download/clnums.pdf) (numerical evidence) and a [corrected prediction](https://agag-malle.math.rptu.de/~malle/download/clnum2.pdf) |
| Average of \|Cl[3]\|: 2 for imaginary, 4/3 for real quadratic | proved | Davenport–Heilbronn (1971) |
| p = 2: 2-rank is ω(D)−1 or ω(D)−2 by genus theory; apply heuristics to 2Cl (Gerth) | — | genus theory |
| 4-rank distribution of quadratic fields matches Gerth | proved | Fouvry–Klüners, cited in [Smith, arXiv:1702.02325](https://arxiv.org/abs/1702.02325) |
| 2^∞-class groups of imaginary quadratic fields have the Cohen–Lenstra–Gerth distribution | proved (Smith 2017 preprint; the framework extended in [arXiv:2207.05674](https://arxiv.org/abs/2207.05674) and its sequel) | Ellenberg's [Bourbaki exposé 1250](https://www.bourbaki.fr/TEXTES/Exp1250-Ellenberg.pdf) cites Smith (2026a,b) as resolving the 2-primary problem for class groups of quadratic fields, and ℓ^∞ for cyclic degree-ℓ extensions of F when F lacks μ_{2ℓ} |
| Negative Pell solvability density (Stevenhagen's conjecture) | proved (Koymans–Pagano 2025, per the same exposé) | |
| Odd-p Cohen–Lenstra for quadratic fields | open (beyond the 3-torsion average) | |

Convergence is slow and from below. Run (PARI 2.17.4, all fundamental D):

```gp
\\ imaginary, |D| < 10^6, 303968 fields: fraction with 3 | h = 0.4002   (prediction 0.4399)
\\ real,      D < 10^6, 303957 fields: fraction with 3 | h = 0.1253   (prediction 0.1598; quadclassunit, GRH)
```

The gap is the negative secondary term of order X^{5/6} in the Davenport–Heilbronn count (below). Never reject or confirm a Cohen–Lenstra-type prediction from tables of size 10^6 without modelling that term.

```python
from mpmath import mp, nprod, inf, mpf
mp.dps = 20
p = 3
imag = 1 - nprod(lambda i: 1 - mpf(p)**(-i), [1, inf])
real = 1 - nprod(lambda i: 1 - mpf(p)**(-i), [2, inf])
assert abs(imag - mpf('0.439873922072051')) < 1e-12   # P(3 | h), imaginary quadratic
assert abs(real - mpf('0.159810883108077')) < 1e-12   # P(3 | h), real quadratic
```

## Counting number fields

| Result | Statement | Status | Source |
|---|---|---|---|
| Davenport–Heilbronn with secondary term | N₃^±(X) = C^± X + K^± X^{5/6} + O(X^{2/3+ε}), cubic fields with 0 < ±disc < X | proved | [Bhargava–Taniguchi–Thorne, Thm 1.1](https://arxiv.org/abs/2107.12819); X^{5/6} term conjectured by Datskovsky–Wright and Roberts, proved by Bhargava–Shankar–Tsimerman and Taniguchi–Thorne (2013) |
| Quartic, quintic | N₄(S₄; X) ~ c₄X, N₅(S₅; X) ~ c₅X | proved | Bhargava, Ann. of Math. 162 (2005), 172 (2010) |
| Malle's conjecture | N(G; X) ~ c X^{1/a(G)} (log X)^{b(G,k)−1} | conjecture; **the b-exponent is false in general** | Malle (2002, 2004) |
| Klüners' counterexample | G = C₃ ≀ C₂ ⊂ S₆ over Q: fields containing Q(ζ₃) already give a larger power of log X than b(G, Q) | proved | Klüners, C. R. Math. Acad. Sci. Paris 340 (2005) 411–414, as discussed in [Wang's note on Türkelli's modification](https://wangjiuya.github.io/research/MalleB.pdf) |
| Malle known cases | abelian (Wright), S₃, S₄, S₅, S₃ ⊂ S₆ (Bhargava–Wood), D₄ ⊂ S₄ (Cohen–Diaz y Diaz–Olivier), some wreath products and generalized quaternion groups (Klüners), nilpotent G in regular representation with central order-p elements, p the least prime of \|G\| (Koymans–Pagano) | proved | [Koymans, talk slides](https://webspace.science.uu.nl/~koyma001/Talks/FrobeniusEqui.pdf) |

The weak form (exponent 1/a(G) of X) survives Klüners' example; the log-power b is the part that breaks. Türkelli's modification of b has its own counterexamples (same note). Before using a Malle prediction as evidence, check whether G has an intermediate cyclotomic subfield that can boost b.

## Discriminant lower bounds (Odlyzko)

- Asymptotic root-discriminant bounds: unconditional (4πe^{γ+1})^{r₁/n}(4πe^γ)^{2r₂/n} ≈ 60.84^{r₁/n}·22.38^{2r₂/n}; under GRH (8πe^{γ+π/2})^{r₁/n}(8πe^γ)^{2r₂/n} ≈ 215.33^{r₁/n}·44.76^{2r₂/n} (Odlyzko, [JTNB 2 (1990) survey](https://www.numdam.org/item/JTNB_1990__2_1_119_0.pdf), §2).
- Finite-degree tables: [Odlyzko's tables](https://www-users.cse.umn.edu/~odlyzko/unpublished/discr.bound.tables.txt) (1976): Tables 1, 3 assume GRH, Tables 2, 4 are unconditional; entries are certified lower bounds. Use them to prove a tower is finite (rd below the bound for all degrees), to prove a list of fields of given degree and small discriminant is complete, or to bound class numbers.
- A field below the GRH bound but above the unconditional one gives a GRH-conditional conclusion only.

## Class number problems and effectivity

| Statement | Status | Source |
|---|---|---|
| Imaginary quadratic fields with h = 1: D = −3, −4, −7, −8, −11, −19, −43, −67, −163 | proved (Heegner 1952, Baker 1966, Stark 1967) | [overview](https://en.wikipedia.org/wiki/Class_number_problem) |
| h = 2 (Baker, Stark 1971), h = 3 (Oesterlé 1985), all h ≤ 100 (Watkins, Math. Comp. 2004) | proved | same |
| Infinitely many real quadratic fields with h = 1 | open | |
| Brauer–Siegel: log(h_K R_K) ~ log √\|d_K\| for families with n/log\|d_K\| → 0 | proved for Galois K/Q, or for bounded degree without normality (Brauer, Amer. J. Math. 69 (1947)); **ineffective**, like Siegel's h(−d) ≫_ε d^{1/2−ε} | [summary](https://en.wikipedia.org/wiki/Brauer%E2%80%93Siegel_theorem) |
| Effective lower bound for imaginary quadratic h | h(−d) ≫ log d times a product over p \| d (Goldfeld's criterion plus Gross–Zagier's rank-3 curve; explicit constants by Oesterlé 1985, who solved h = 3) | proved; only logarithmic |

An ineffective bound proves "finitely many exceptions" but cannot certify a finite list; for a complete list use Watkins' tables or a GRH-based computation and say which.

## Databases and their coverage

| Source | Content | Pitfall |
|---|---|---|
| [LMFDB number fields](https://www.lmfdb.org/NumberField/) | fields with class groups, units, Galois groups, local algebras; `used_grh` flag | completeness is stated per degree/signature/discriminant range on its Completeness page; absence elsewhere means nothing |
| Klüners–Malle database (LMS J. Comput. Math. 4, 2001; host galoisdb.math.upb.de unreachable on 2026-12-09) | polynomials realizing transitive groups | not complete by discriminant; use for existence/examples |
| Jones–Roberts NFDB ([hobbes.la.asu.edu/NFDB](https://hobbes.la.asu.edu/NFDB/)) | complete lists for given degree and ramified primes / rd bounds | completeness claims are per search region |
| PARI `nflist(G, N)` | enumerates fields with group G and \|disc\| ≤ N (or = N) for the groups in its manual list | `nflist` coverage list is in the PARI manual §3.13.151; A₅ needs `nflistdata` |

Before claiming a field or a class group is new or extremal (smallest discriminant with property P), query the LMFDB with the exact signature and Galois label, then the Jones–Roberts tables, and state the search region of each.
