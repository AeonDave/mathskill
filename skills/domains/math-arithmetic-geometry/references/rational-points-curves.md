# Rational points on curves of genus ≥ 2

Faltings' theorem gives finiteness without any bound on the height of the points, so it can never certify a list. Lawrence–Venkatesh reprove finiteness with p-adic period maps ([arXiv 1807.02721](https://arxiv.org/abs/1807.02721)). Of the two recent p-adic approaches, only Chabauty–Kim has been turned into an effective method in some cases ([Balakrishnan et al. survey, arXiv 1910.12755](https://arxiv.org/abs/1910.12755)), so do not plan a computation around Lawrence–Venkatesh. A proof that a list is complete always has three parts: the known points, a bound on or exact value of the rank r of J(Q) with generators (often up to finite index), and a p-adic or sieve argument that excludes everything else.

## Decision map

| Situation | Method | Tool | What it gives | Where it stops |
|---|---|---|---|---|
| Any curve | Point search | PARI `hyperellratpoints(P,h)` (naive height < h); Magma `Points(C : Bound:=B)` | The known points | Never proves completeness. `hyperellratpoints(x^5-x+1,10^3)` returned 10 affine points, including (7/9, ±173/243) |
| r = 0 | Torsion of J(Q) | Magma `Chabauty0(J)` | X(Q) | Needs r = 0 proved: `RankBound(J)` = 0 |
| r < g | Chabauty–Coleman | Magma `Chabauty(P)` for genus 2 with r = 1 (a saturation step is built in); Sage `coleman_integrals_on_basis` for hyperelliptic curves at good p | X(Q) once combined with a sieve | The bound #X(F_p) + 2g − 2 (good p > 2g) is rarely sharp; see the check below |
| r < g, sharper count | Katz–Zureick-Brown | — | #X(K) ≤ #𝒳(F_𝔭) + 2r for 𝔭 over an unramified p > 2r, with 𝒳 a regular proper model; bad reduction allowed ([arXiv 1204.3335](https://arxiv.org/abs/1204.3335)) | A count, not the set |
| r ≤ g − 3, uniform in the curve | Stoll; Katz–Rabinoff–Zureick-Brown | — | Hyperelliptic over Q: #C(Q) ≤ 8rg + 33(g−1) + 1 ([Stoll](https://arxiv.org/abs/1307.1773)). Any curve over Q: ≤ 84g² − 98g + 28 ([KRZB, Thm 1.1 and §1](https://arxiv.org/abs/1504.00694), Duke 2016); both need g ≥ 3 | Bounds far above typical counts |
| Prove X(Q) = ∅, or finish a candidate list | Mordell–Weil sieve | Magma | Combines information modulo many primes with generators of J(Q) ([Bruin–Stoll](https://arxiv.org/abs/0906.1934)) | Needs generators of a subgroup of finite index whose index is coprime to the sieving data |
| r ≥ g, unramified covers available | 2-cover descent; elliptic curve Chabauty on the covers | Magma `TwoCoverDescent(C)`; Magma "Elliptic Curve Chabauty" section | An empty 2-Selmer set proves X(Q) = ∅. Elliptic Chabauty works on covers mapping to E/K with **rank E(K) < [K:Q]** ([Contemp. Math. 796](https://www.ams.org/books/conm/796/16003)) | The rank condition fails often; the covers live over number fields of large degree |
| r = g, Néron–Severi rank of J > 1 (real multiplication, modular curves, bielliptic) | Quadratic Chabauty | QCMod (Magma, [github.com/steffenmueller/QCMod](https://github.com/steffenmueller/QCMod)), which needs Magma | X(Q) for curves with r = g and ρ(J) > 1 that satisfy further conditions ([BDMTV 2019](https://arxiv.org/abs/1711.05846); [BDMTV 2023](https://arxiv.org/abs/2101.01862)) | Needs ρ > 1 and good local height data; the cost grows with the genus |
| Points over number fields K | Chabauty over K (restriction of scalars) | — | Siksek's method applies when r ≤ d(g − 1), d = [K:Q] ([arXiv 1010.2603](https://arxiv.org/abs/1010.2603)) | Needs J(K) generators |
| Points of degree d on X | Symmetric power Chabauty | Magma | Cubic points on X₀(N) for N ∈ {53, 57, 61, 65, 67, 73} and quartic points on X₀(65) ([Box–Gajović–Goodman](https://arxiv.org/abs/2102.08236)) | Rank conditions on J relative to the Abel–Jacobi image |

**The cursed curve.** X_s(13), the normalizer of the split Cartan subgroup, is Q-isomorphic to X_ns(13), the normalizer of the non-split one (Baran, [MRL 2014](https://projecteuclid.org/journals/mathematical-research-letters/volume-21/issue-5/An-exceptional-isomorphism-between-level-13-modular-curves-via-Torellis/10.4310/MRL.2014.v21.n5.a1.full)). It has genus 3 and rank 3, Jac is absolutely simple, and no suitable covers are known. Descent and elliptic Chabauty therefore fail. Quadratic Chabauty shows that its rational points are six CM points and one cusp ([BDMTV, Annals 189 (2019), Thm 1.1](https://annals.math.princeton.edu/wp-content/uploads/annals-v189-n3-p06-s.pdf)). BDMTV 2023 also determines X_ns⁺(17), of genus 6, and several Program B curves. Adžaga et al. extend the method to all X₀⁺(N) of prime level and genus 4, 5 and 6.

**Check that the Chabauty bound is not the answer.** On y² = x⁶ + x² + 2, Magma reports `RankBound(J)` = 1 and finds exactly six points with `Chabauty` ([Magma handbook, Chabauty](https://magma.maths.usyd.edu.au/magma/handbook/text/1620)). The Coleman bound at the good primes is far larger:

```python
# Coleman/McCallum-Poonen: #X(Q) <= #X(F_p) + 2g - 2 for good p > 2g (here g = 2, rank 1 < g).
from sympy import discriminant, symbols
x = symbols('x')
f = x**6 + x**2 + 2
D = int(discriminant(f, x))
def count(p):                       # smooth model: leading coefficient 1 is a square, so 2 points at infinity
    squares = {(y * y) % p for y in range(p)}
    n = 2
    for a in range(p):
        v = (a**6 + a * a + 2) % p
        n += 1 if v == 0 else (2 if v in squares else 0)
    return n
bounds = {p: count(p) + 2 for p in [5, 11, 13, 19] if D % p}
assert bounds == {5: 10, 11: 18, 13: 14, 19: 12}
assert min(bounds.values()) > 6     # 6 points exist: the bound alone proves nothing; Coleman integrals + sieve do
```

## Rank of the Jacobian

- Magma `RankBound(J)` and the 2-Selmer group of a hyperelliptic Jacobian give upper bounds (J(K)/2J(K) embeds in the 2-Selmer group; `RankBounds` adds the parity of Sha[2] from `HasSquareSha`) ([Magma handbook, Jacobians over Q](https://www.math.uzh.ch/sepp/magma-2.17_10-cr/html/text1374.htm)). The bottleneck is class groups of the fields cut out by the roots of f. Magma's class groups are unconditional by default; after `SetClassGroupBounds("GRH")` every bound becomes conditional on GRH ([Magma, class groups](https://magma.maths.usyd.edu.au/magma/handbook/text/416)). Stoll notes that GRH is common in practice and that without it a degree-18 case took under three hours ([MathOverflow 390082](https://mathoverflow.net/questions/390082)). Lower bounds come from independent points, checked with heights or by reduction.
- Sage 10.10 has no Chabauty, Mordell–Weil sieve or 2-Selmer code for Jacobians. The modules under `sage.schemes.hyperelliptic_curves` cover point counting (`hypellfrob`, `monsky_washnitzer`), Coleman integrals, genus-2 Jacobian arithmetic and endomorphism tests. PARI provides `hyperellratpoints`, `hyperellcharpoly` and `genus2red`, but no descent.
- LMFDB genus 2 ([completeness](https://www.lmfdb.org/Genus2Curve/Q/Completeness)): every curve with |Δ| ≤ 10⁶ that has a model with h_i ∈ {0,1} and |f_i| ≤ 90, plus some wider boxes. Curves outside these boxes are heuristically likely to exist. [Reliability](https://www.lmfdb.org/Genus2Curve/Q/Reliability): identifying isogeny classes is heuristic except for Richelot isogenies (Faltings–Serre has been done for a handful, such as conductor 277). Generators are conditional on BSD when the rank is marked as a lower bound. Analytic ranks above 1 are upper bounds. A live query on 249.a.249.1 returned `mw_rank 0, mw_rank_proved true, num_rat_pts 5, two_selmer_rank 1, analytic_rank 0`. Read `mw_rank_proved` before using `mw_rank`.

## Modular curves, Serre uniformity, Program B (as of 2026-12)

- **Uniformity.** For non-CM E/Q and p > 37, ρ̄_{E,p} is either surjective or has image in the normalizer of a non-split Cartan subgroup. Zywina narrowed the non-surjective case to C_ns⁺(p) itself or an index-3 subgroup G(p). Furio–Lombardo rule out G(p) for every p > 5 ([arXiv 2305.17780](https://arxiv.org/abs/2305.17780)). What remains open is exactly a rational non-CM, non-cuspidal point on X_ns⁺(p) for p > 37. Split Cartan is settled for p ≥ 11: Bilu–Parent–Rebolledo for p ≠ 13, and quadratic Chabauty for p = 13 (BDMTV 2019, above).
- **Program B.** The ℓ-adic images are classified except for the six curves listed in [modular-forms-l-functions.md](modular-forms-l-functions.md) and for X_ns⁺(ℓ), ℓ ≥ 19 (Rouse–Sutherland–Zureick-Brown). Zywina's adelic classification is conditional on uniformity.
- Before attacking a modular curve, look it up in the LMFDB modular-curve pages (genus, rank, known points) and in the papers above: many curves with r = g have been done by quadratic Chabauty, and curves with r < g by classical Chabauty.

## What runs where

| Step | PARI/GP | Sage | Magma |
|---|---|---|---|
| Point search | `hyperellratpoints` | via PARI | `Points` |
| Frobenius polynomial, reduction types | `hyperellcharpoly`, `genus2red` (conductor at 2 can be partial) | `frobenius_polynomial` | yes |
| 2-Selmer group and rank bound of J | — | — | `RankBound`, 2-Selmer group |
| Coleman integrals | — | hyperelliptic curves, good reduction (`coleman_integrals_on_basis`) | Balakrishnan–Tuitman package for plane models |
| Chabauty, Mordell–Weil sieve, 2-cover descent, elliptic Chabauty | — | — | yes |
| Quadratic Chabauty | — | — (Coleman integrals on odd-degree models only) | QCMod |
