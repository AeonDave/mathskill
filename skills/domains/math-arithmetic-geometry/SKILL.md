---
name: math-arithmetic-geometry
description: "Determine and certify arithmetic invariants of elliptic curves, abelian varieties and curves over number fields (Mordell–Weil groups, torsion, Sha, integral and rational points, Galois images, modular forms and L-functions), test Vojta height bounds and Zilber–Pink optimality, and judge whether a PARI, Sage, Magma or LMFDB answer is proved, conditional or numerical."
license: MIT
metadata:
  author: AeonDave
---

# Arithmetic geometry

The calls below were run in Sage 10.10 with PARI 2.17.4 (2026-12). Magma calls are checked against its handbook only.

| Question | Machinery and call | Default status, then how to upgrade | Load |
|---|---|---|---|
| Rank of E/Q | 2-descent with the Cassels pairing (`ellrank`, Sage `E.rank()`); Magma higher descents | Proved bounds r1 ≤ r ≤ r2 that never meet when Sha has 4-torsion. Upgrade with 4-, 8- or 3-descent, or with r_an ≤ 1 (Gross–Zagier–Kolyvagin) | [EC](references/elliptic-curves.md) |
| Generators, integral points | `ellsaturation`, Sage `saturation`, `integral_points` | `ellrank` points can have index > 1 (index 3 on 5077a1). Points are complete only for a proved, saturated basis | [EC](references/elliptic-curves.md) |
| Torsion, Sha | `elltors`; Sage `sha().an()` | Torsion is proved. `sha().an()` is the BSD-predicted value: exact at r_an = 0, a float at r_an ≥ 2 | [EC](references/elliptic-curves.md) |
| Newforms, identities, congruences | `mfinit`, `mfeigenbasis`, `mfsturm`; Sage `Newforms` | Exact. An identity is proved once checked up to the Sturm bound inside one space | [MF](references/modular-forms-l-functions.md) |
| L-values, analytic rank | `lfun`, `lfunorderzero`, `ellanalyticrank` | Numerical. No curve is proved to have analytic rank ≥ 4 | [MF](references/modular-forms-l-functions.md) |
| Galois image of E/Q | Sage `galois_representation().non_surjective()`; LMFDB adelic data | Primes listed only *might* fail surjectivity; surjectivity is proved at every prime not listed | [MF](references/modular-forms-l-functions.md) |
| Points on a curve of genus ≥ 2 | Chabauty–Coleman (r < g), Mordell–Weil sieve, elliptic Chabauty, quadratic Chabauty (r = g, ρ > 1): Magma, QCMod | A search (`hyperellratpoints`) never proves a list complete | [RP](references/rational-points-curves.md) |
| Modular curves, Serre uniformity | Quadratic Chabauty; LMFDB | Open only for normalizers of non-split Cartan subgroups, p > 37 | [RP](references/rational-points-curves.md) |
| Hasse principle, Brauer–Manin, Manin counts, heights, endomorphisms, zeta functions over F_q | Brauer–Manin set; Peyre's constant; CPS/Silverman bounds; `ellcard`, `hyperellcharpoly` | Mostly conjectures, each tied to a class of varieties. Point counts are exact | [HD](references/higher-dimensional-heights.md) |

Siblings, optional: `math-number-theory` (Diophantine triage, Thue and Mordell equations, PARI basics), `math-algebraic-number-theory`, `math-analytic-number-theory`, `math-algebraic-geometry`, `math-elliptic-curve-cryptography` (curves over finite fields as groups).

## Trust flags

- The PARI manual describes its L-function package as built "not to prove theorems, but to experiment and formulate conjectures". `lfuncheckfeq` returns a bit accuracy, for example −133. Sage `analytic_rank_upper_bound` assumes GRH.
- LMFDB's r_an is rigorous for r_an ≤ 3 and N ≤ 500000, and a displayed r_an = 4 means only r_an ∈ {2, 4}. Genus-2 isogeny classes are identified heuristically. Read `mw_rank_proved`.
- Labels: Cremona `11a1` is LMFDB `11.a2`, confirmed by a live query. The two schemes order curves within a class differently.
- Sturm conventions: PARI `mfsturm([23,2])` = 4 is the largest order of vanishing; Sage `sturm_bound()` = 5 is the number of coefficients to check.
- The rank record is ≥ 32 (Elkies–Klagsbrun–Li, 2026); its rank is proved = 32 only under GRH for totally real Dedekind zeta functions (Jain, 2026). The largest rank known unconditionally is 22 ([Dujella](https://web.math.pmf.unizg.hr/~duje/tors/rankhist.html)). Check again before citing.
- Magma 2.26-11 fixed bugs in its Chabauty code ([patch notes](https://docs.magma-maths.org/patchnotes/2.26-11.html)). Record the version.
- Without PARI's `elldata`, `ellinit("11a1")` raises an error, so pass the coefficients. Sage's default Cremona database stops at N = 9999. Repeated LMFDB API queries can return a reCAPTCHA page instead of JSON.

## Load on demand

- Load [elliptic-curves.md](references/elliptic-curves.md) for the rank, generators, torsion, Sha, integral points, isogenies, CM, the Cremona and LMFDB databases, rank records or rank heuristics of an elliptic curve over Q or a number field.
- Load [modular-forms-l-functions.md](references/modular-forms-l-functions.md) for spaces of modular forms, eta quotients, half-integral weight, Sturm proofs, L-function rigour, modularity, the modular method, Sato–Tate, or Galois images.
- Load [rational-points-curves.md](references/rational-points-curves.md) when the rational points of a curve of genus ≥ 2 must be determined or bounded, or when a question involves modular curves, Serre uniformity or Program B.
- Load [exceptional-sets.md](references/exceptional-sets.md) to normalize Vojta contact counts, derive abc, or separate an optimal-subvariety degree bound from a listing.
- Load [higher-dimensional-heights.md](references/higher-dimensional-heights.md) for local-global principles, Brauer–Manin, Manin–Peyre counts, Bombieri–Lang and uniformity, heights, endomorphisms of abelian varieties, or zeta functions over finite fields.

For LMFDB SQL queries (joins, statistics, bulk export) beyond the paginated REST API, see `math-experimental`, reference `databases-and-lookup.md` §"LMFDB SQL access".
