# Local-global principles, counting, heights, abelian varieties, zeta functions

Label every statement as a theorem or a conjecture, and attach it to the class of varieties it covers. Results here are usually proved for one class and expected for a larger one. The basic Hasse-principle counterexamples (Selmer's cubic, Lind–Reichardt) are kept in `math-number-theory`.

## Hasse principle, weak approximation, Brauer–Manin

| Class | Is Brauer–Manin the only obstruction? | Status and source |
|---|---|---|
| Curves of genus ≥ 2 | Expected: Stoll conjectures that finite abelian descent cuts out exactly X(k). On curves he proves that the Brauer set equals the finite abelian descent set, so the conjecture implies that BM is the only obstruction | Conjecture ([Stoll](https://arxiv.org/abs/math/0606465)). Proved when C maps nontrivially to an abelian variety A with A(k) finite and Sha(k, A) without nontrivial divisible elements |
| Rationally connected varieties | Expected: for the Hasse principle (Colliot-Thélène) | Conjecture ([Poonen, *Rational points on varieties*, Conj. 9.2.27](https://math.mit.edu/~poonen/papers/Qpoints.pdf)) |
| Smooth complete intersections in Pⁿ of dimension ≥ 3 | The BM and descent obstructions are **vacuous**: X(A)^Br = X(A)^descent = X(A) | Theorem (Poonen, Thm 8.6.12). Combined with the previous row, smooth cubic hypersurfaces of dimension ≥ 3, which are rationally connected, are expected to satisfy the Hasse principle. A local-global failure on such a variety would contradict Colliot-Thélène's conjecture |
| Bielliptic surfaces | No: Skorobogatov's surface has X(A)^Br ≠ ∅ and X(Q) = ∅. The étale–Brauer obstruction explains it | Theorem (Poonen, Thm 8.6.1) |
| General varieties | No, not even with BM applied to étale covers | Theorem: Poonen 2010, Châtelet surface bundles over a curve (Poonen, Thm 8.6.5; [arXiv 0806.1312](https://arxiv.org/abs/0806.1312)) |
| Enriques surfaces | No | Theorem ([arXiv 1501.04974](https://arxiv.org/abs/1501.04974)) |

How to use the table: an adelic point with no rational point is evidence of an obstruction only after the BM set has been computed. For a smooth complete intersection of dimension ≥ 3 there is nothing to compute, because the BM set is the full adelic set.

## Points of bounded height: Manin–Peyre

- Prediction: for Fano X and anticanonical height, N(U, B) ~ c·B·(log B)^(ρ−1) after removing an exceptional set, where c is Peyre's constant.
- **Closed-set version: false.** The first counterexample is the Batyrev–Tschinkel Fermat cubic-surface bundle, a Fano 5-fold where no proper closed exceptional set works ([Gao, arXiv 2311.04138](https://arxiv.org/html/2311.04138v3)). Others are Le Rudulier (Hilb² P²), BL17 and Browning–Heath-Brown ([Lehmann–Sengupta–Tanimoto survey, arXiv 1812.07148](https://arxiv.org/pdf/1812.07148)).
- **Thin-set version** (Peyre 2003: remove a thin set). Lehmann–Sengupta–Tanimoto give a conjectural geometric description of the exceptional set and prove it is thin ([arXiv 1805.10580](https://arxiv.org/abs/1805.10580)). Then [Lehmann–Tanimoto, arXiv 2611.08890](https://arxiv.org/pdf/2611.08890) (November 2026) show that the thin-set version **fails for rationally connected almost Fano varieties**: the count exceeds the prediction whatever thin set is removed. It remains open for smooth Fano varieties.
- Before trusting a numerical count against Peyre's constant, remove the accumulating subvarieties (for example the lines on a cubic surface) and check the type II thin sets coming from covers with larger geometric invariants.

## Bombieri–Lang, Vojta, uniformity

- **Conjectures**: Bombieri–Lang (on X of general type, X(k) is not Zariski dense) and Lang's stronger form (Poonen, Conj. 9.5.11–9.5.12). Faltings proved both for subvarieties of abelian varieties. Bombieri–Lang implies a uniform bound N(g, d) on #X(F) (Caporaso–Harris–Mazur, cited in [KRZB](https://arxiv.org/abs/1504.00694)). Vojta's conjectures are conjectures too. The unconditional uniformity results below use Vojta's *method*.
- **Theorem** (Dimitrov–Gao–Habegger + Kühne; [Gao survey, Thm 1.1](https://arxiv.org/abs/2104.03431)): for every g ≥ 2 there is c(g) such that #(C(F) − P₀) ∩ Γ ≤ c(g)^(1+ρ) for every curve C of genus g over a field F of characteristic 0 and every subgroup Γ ⊂ Jac(C)(F) of finite rank ρ. Over a number field, #C(F) ≤ c(g)^(1+rank). [DGH](https://arxiv.org/abs/2001.10276) alone gives c(g, [F:Q]), and [Kühne](https://arxiv.org/abs/2101.10272) removes the dependence on the degree. [Yuan](https://arxiv.org/abs/2108.05625) gives another proof. The bound depends on the rank, so it gives no bound uniform over all curves of genus g.
- Explicit uniform bounds for small rank (r ≤ g − 3, Stoll and KRZB) are in [rational-points-curves.md](rational-points-curves.md).

## Heights

- **Naive versus canonical.** ĥ − h is bounded on E(K) (Northcott then gives finiteness of points of bounded height). Sage `E.silverman_height_bound()` holds over every number field. `E.CPS_height_bound()` (Cremona–Prickett–Siksek) holds for points over the base field only, is usually smaller, and requires a minimal model (`RuntimeError: curve must be minimal`). Runs: CPS gives 2.877 for 11a1 and 0.0 for 5077a1. For 389a1, Silverman gives 6.154 and CPS gives 0.0. To find all points with ĥ ≤ H, search naive height h ≤ H + B. This bound is what makes saturation and generator searches complete.
- **Normalization.** PARI 2.17.4 `ellheight` and Sage 10.10 `P.height()` agree, and their regulator for 5077.a1 matches the LMFDB value 0.41714355875838396981. Before comparing heights from a paper or an older program, check them against a known regulator rather than assuming a shared normalization.
- **Lehmer (conjecture).** The Mahler measure M(α) of a non-root of unity is bounded below by an absolute constant > 1. Lehmer did not state this as a conjecture. His degree-10 polynomial gives M = 1.176280818..., the smallest value > 1 he found ([Smyth survey, §2](https://arxiv.org/abs/math/0701397); §8 there reviews later computer searches).
- **Lang (conjecture).** ĥ(P) ≥ C₁ log N(𝔇_{E/K}) − C₂ for nontorsion P, with constants depending on K ([Silverman, Conj. 1](https://arxiv.org/abs/0908.3895)). It follows from Szpiro's conjecture (Hindry–Silverman), and from a weaker "prime-depleted" Szpiro conjecture. It is proved for y² = x³ + b ([arXiv 1305.6560](https://arxiv.org/abs/1305.6560)) and over function fields.

```python
# Lehmer's polynomial: Mahler measure = product of |roots| outside the unit circle.
import numpy as np
coeffs = [1, 1, 0, -1, -1, -1, -1, -1, 0, 1, 1]          # x^10 + x^9 - x^7 - x^6 - x^5 - x^4 - x^3 + x + 1
roots = np.roots(coeffs)
M = np.prod([max(1.0, abs(r)) for r in roots])
assert abs(M - 1.17628081825991750) < 1e-12
assert sum(abs(r) > 1 + 1e-9 for r in roots) == 1          # a Salem number: one root outside, its inverse inside, the rest on |z| = 1
```

## Abelian varieties: isogenies, endomorphisms

- **Non-isogeny** is proved by one differing Euler factor. **Isogeny** within an LMFDB genus-2 class is identified heuristically, from Euler factors at good p < 2²⁰, except for Richelot isogenies ([LMFDB reliability](https://www.lmfdb.org/Genus2Curve/Q/Reliability)). Faltings' isogeny theorem makes isogeny decidable from Frobenius traces, and a Faltings–Serre argument turns that into a finite check, carried out for paramodularity of some abelian surfaces ([arXiv 1805.10873](https://arxiv.org/abs/1805.10873)).
- **Endomorphisms.** For a rigorous computation of End(J) over a number field, see Costa–Mascot–Sijsling–Voight ([arXiv 1705.09248](https://arxiv.org/abs/1705.09248)), which develops algorithms for the *rigorous* computation of End of a Jacobian over a number field. Distinguish this from heuristic numerical recognition of the endomorphism algebra. Sage `J.geometric_endomorphism_ring_is_ZZ()` and `geometric_endomorphism_algebra_is_field()` (Lombardo's algorithm) prove **True**. A **False** answer "has not been proven ... until one has exhibited a non-trivial endomorphism" (docstring). Run: `True` for y² = x⁵ − x + 1.

## Zeta functions over finite fields

| Tool | Algorithm | Rigour |
|---|---|---|
| PARI `ellcard`, `ellap` | SEA for large p | Exact integer. `ellcard(ellinit([1,1],nextprime(10^40)))` = 10000000000000000000076223842825077685727 |
| PARI `hyperellcharpoly`, Sage `frobenius_polynomial` | p-adic cohomology (Kedlaya, Harvey) or counting | Exact. y² = x⁵ − x + 1 over F₇ gives x⁴ − x³ − 7x + 49 in both |
| Magma `Order(J)` | Kedlaya in odd characteristic for any genus; Schoof and halving help in genus 2; Mestre in characteristic 2 | Exact. The handbook warns that the last phase "may still fail for g ≥ 4 in unusual cases" ([handbook](https://magma.maths.usyd.edu.au/magma/handbook/text/1617)) |
| Harvey | Average polynomial time: all p < N in N(log N)^(3+o(1)), one p in p^(1/2+o(1)), for arbitrary arithmetic schemes | [arXiv 1402.3439](https://arxiv.org/abs/1402.3439). Use it for Sato–Tate statistics and L-series coefficients |

Check a characteristic polynomial independently against point counts over F_p and F_{p²}:

```python
# y^2 = x^5 - x + 1 over F_7 and F_49; PARI/Sage gave x^4 - x^3 + 0*x^2 - 7x + 49 (coefficients s1 = 1, e2 = 0).
p = 7
def mul(a, b): return ((a[0]*b[0] + 3*a[1]*b[1]) % p, (a[0]*b[1] + a[1]*b[0]) % p)   # F_49 = F_7(i), i^2 = 3
def add(a, b): return ((a[0] + b[0]) % p, (a[1] + b[1]) % p)
def pw(a, e):
    r = (1, 0)
    for _ in range(e): r = mul(r, a)
    return r
def count(field):
    squares = {mul(y, y) for y in field}
    n = 1                                             # one point at infinity on an odd-degree model
    for x in field:
        v = add(add(pw(x, 5), ((-x[0]) % p, (-x[1]) % p)), (1, 0))
        n += 1 if v == (0, 0) else (2 if v in squares else 0)
    return n
N1 = count([(a, 0) for a in range(p)])
N2 = count([(a, b) for a in range(p) for b in range(p)])
S1, S2 = p + 1 - N1, p**2 + 1 - N2                     # power sums of the Frobenius eigenvalues
assert (S1, (S1 * S1 - S2) // 2) == (1, 0)            # trace and e2 match the computed polynomial
```
