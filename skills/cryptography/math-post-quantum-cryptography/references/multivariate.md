# Multivariate estimates: specify what the solver must return

**Three different witnesses.** A preimage `x` must satisfy the original `P(x)=y` over the specified field. For homogeneous UOV, a proposed oil space must have the claimed dimension and **every** form must restrict to the zero polynomial on it: substitute a symbolic linear combination of the basis vectors, not just each basis vector separately. For MinRank, exhibit coefficients of the allowed affine matrix combination and check its rank over the original field. An MQ root is not necessarily either of the latter witnesses.

## Estimate a direct solve

- Record `(q,n,m)`, field representation, number of solutions and whether the system is planted. F4/F5-style elimination is governed by the degrees and ranks of the Macaulay matrices, not simply `q^n`. At homogeneous degree `D` there are `C(n+D−1,D)` monomials **before** field relations. A hybrid estimate guesses `h` variables and prices `q^h` residual systems for exhaustive coverage. Expected time to *one* root may be much less; repeated specializations can also share preprocessing. For XL distinguish building the lifted system from solving sparse linear algebra (e.g. block Wiedemann); for Crossbred distinguish preprocessing at degree `D` from specialized solves at degree `d` in `k` retained variables. Not every `(D,d,k)` is admissible: the generating-series test holds under stated regularity assumptions and is not sufficient, so [Baena et al. (ePrint 2024/758)](https://eprint.iacr.org/2024/758) add a further condition.
- Under the **semi-regular** model, for `m≥n` homogeneous quadrics the first nonpositive coefficient of `(1−z²)^m/(1−z)^n` predicts the regularity degree in the ordinary graded ring. Do not copy that series into the Boolean quotient. [CryptographicEstimators v2.1.1, `degree_of_regularity.semi_regular_system`](https://raw.githubusercontent.com/Crypto-TII/CryptographicEstimators/v2.1.1/cryptographic_estimators/MQEstimator/degree_of_regularity.py) uses the finite-field model `((1−z²)/(1−z^(2q)))^m ((1−z^q)/(1−z))^n` when given `q`: `degree_of_regularity.quadratic_system(10,15)` returns 4 and `quadratic_system(10,15,q=2)` returns 3. `semi_regular_system(n, degrees, q)` takes the **list** of degrees (`[2]*15`); passing `m` raises `TypeError`. A hidden common isotropic subspace violates the random-system rationale. Neither the highest degree in the final basis nor an experimentally observed fall in degree proves this model for larger instances.
- To reproduce an estimator table specify `w` (linear algebra exponent), `bit_complexities`, `memory_bound` and field size. In the [v2.1.1 `MQEstimator.table` doctest](https://raw.githubusercontent.com/Crypto-TII/CryptographicEstimators/v2.1.1/cryptographic_estimators/MQEstimator/mq_estimator.py), `MQEstimator(n=15,m=15,q=2,w=2).table(precision=3,truncate=1)` gives log₂ times 27.065 (`F5`), 17.906 (`HybridF5`), 18.174 (`Crossbred`), 17.966 (`ExhaustiveSearch`): model outputs, not elapsed times (rerun 2026-12-09, equal to the doctest).
- Structural rows live in other classes of the same release. `UOVEstimator(n=112,m=44,q=256).table()` (round-two `uov-Ip`) prints `DirectAttack 134.5`, `WedgeAttack 139.6`, `IntersectionAttack 164.6`; `MAYOEstimator(n=81,m=64,o=17,k=4,q=16).table()` (round-two MAYO2) prints `WedgeAttack 112.6`, `ClawFinding 142.1`, `DirectAttack 155.1`; `MREstimator(q,m,n,k,r)` prices MinRank. The January 2026 release implements the 2025 wedge attack but none of the divided-power, truncated-ring or Schur–Macaulay estimates [below](#price-the-revision-not-the-name): its minimum for these families is stale.

**A field choice changes the elimination answer.** In SymPy, `modulus=2` constrains coefficients, not point coordinates. Here the univariate eliminant has degree 3; only one root is in F₂. The observed degrees below are degrees of the **returned lex bases**, not peak F4 degrees.

```python
from itertools import product
from sympy import symbols, groebner

x, y = symbols('x y')
F = [x*y+1, x*x+y]
G = groebner(F, x, y, modulus=2, order='lex')
B = groebner(F+[x*x-x, y*y-y], x, y, modulus=2, order='lex')
assert list(G) == [x+y**2, y**3+1] and list(B) == [x+1, y+1]
assert [max(p.total_degree() for p in basis.polys) for basis in (G,B)] == [3,1]
roots = [(a,b) for a,b in product(range(2),repeat=2)
         if all(f.subs({x:a,y:b}) % 2 == 0 for f in F)]
assert roots == [(1,1)]
```

## When rank structure beats generic MQ

For `rank A(x)≤r` the `(r+1)`-minors vanish. Counting all these determinants as independent equations typically overcounts. Kipnis–Shamir's **MinRank** model introduces a kernel basis on a normalized chart; the equations become bilinear, but a singular choice of chart misses kernels. Support-minors uses maximal minors of a basis for a candidate row space as shared unknowns. Cost sparse linear algebra at the chosen bidegree, including relations between rows; don't equate rank of a lifted solution with existence of actual support coordinates. See [Bardet et al. §§4–6](https://arxiv.org/abs/2002.08322) and [Nakamura–Wang–Ikematsu on the multidegree of the KS model](https://eprint.iacr.org/2020/908). This use of “KS” is not the Kipnis–Shamir invariant-subspace attack on Oil and Vinegar.

For UOV compare **direct forgery** to **oil-space recovery**. With `v` vinegar and `o` oil variables, `n=v+o` and `m` equations over F_q: Kipnis–Shamir costs `O(q^(v−o−1)·o^4)`, the exponent halved by Grover. Reconciliation is bounded below by an MQ solve of `m` equations in `v` variables. Intersection with `k < v/(v−o)` matrices solves `C(k+1,2)·m − 2·C(k,2)` equations in `kv−(k−1)o` variables; for `v ≥ 2o` it is probabilistic, about `q^(v−2o+1)` systems of `3m−2` equations in `n` variables. [QR-UOV round-two specification §§6.3, 7.3.1–4, Tables 14–15](https://csrc.nist.gov/csrc/media/Projects/pqc-dig-sig/documents/qruov-spec-round2-web.pdf) compares the base-field and extension-field presentations and explains why rectangular MinRank need not apply to the corresponding plain UOV shape.

| Historical case | What generic MQ would miss |
|---|---|
| LUOV (2019/20) | Evaluation over F_(2^r) with public coefficients in F₂. [Ding et al.](https://eprint.iacr.org/2019/1490) reduced direct attacks to a subfield, below the targeted cost; this is about the **lift**, not all UOV. |
| GeMSS (2021) | HFE-derived low rank. [Improved support-minors analysis](https://eprint.iacr.org/2021/1677) estimates 2^72 for GeMSS128. An estimate, not 2^72 measured operations or a laptop demonstration. |
| Rainbow (2022) | The extra oil layers introduce structure. [Beullens](https://eprint.iacr.org/2022/214) reports **average 53 hours on a laptop for key recovery on the second-round SL 1 parameters**. The third-round SL 1 set is *estimated* there at a factor 2^8 more, not run. Do not quote 53 hours for the third-round sets, generic UOV or a direct MQ solve. |

## Price the revision, not the name

As of 2026-12-09 all four UOV-family entries below are **round-three candidates**, not standards ([NIST roster](https://csrc.nist.gov/projects/pqc-dig-sig/round-3-additional-signatures)). [IR 8610 §§3.11–3.14](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8610.pdf) describes the *previous* parameter sets. A bit deficit is relative to the paper's comparator, not evidence that a signature was produced. On the forgery side, [Sakata–Takagi (ePrint 2026/3056)](https://eprint.iacr.org/2026/3056) reoptimize direct attacks with the target quotient: nominal savings between 0.05 and 4.61 bits over the 19 recommended UOV, SNOVA and QR-UOV sets.

- **UOV:** [Ran's exterior-algebra analysis](https://eprint.iacr.org/2025/1143) uses alternating polar forms in characteristic two. For round-two `uov-Ip, III, V` it lowers previous estimates by 4, 11, 20 bits. [Furue–Ikematsu (2026)](https://eprint.iacr.org/2026/298) use truncated polynomial rings in small characteristic. For the later parameters, [Li–Tao (2026)](https://eprint.iacr.org/2026/2272) report 2 further bits for three UOV sets **conditional on Hilbert-series predictions**. Check comparisons against the same revision.
- **MAYO:** the round-two wedge cost drops by 28 bits for MAYO2, not for every whipped map. Against [round three](https://pqmayo.org/assets/specs/mayo-round3-white-back.pdf), [Ostuzzi, Table 2](https://eprint.iacr.org/2026/2247) instead prices **structural forgery**, reporting reductions of 6, 4 and 2 bits for MAYO1/2/3 and a 3-bit shortfall vs the paper's comparator for MAYO2. [Truncated Schur–Macaulay (2026)](https://eprint.iacr.org/2026/2444) reports up to 61 bits reduction on selected **additional** sets, using conjectural Hilbert series and rank predictions.
- **SNOVA:** the oil-space block ring matters, not merely the nominal MQ dimension. [Bros et al. (2026)](https://eprint.iacr.org/2026/237) report that 6 of 11 second-round sets miss target; for `(v,o,ℓ)=(29,6,5)` estimated 181 vs previously 310 bits. [Merz–Ran (2026)](https://eprint.iacr.org/2026/2181) report 7 of 11 with divided powers. Don't transfer those counts to the [August 2026 rectangular reformulation](https://snova.pqclab.org); Li–Tao instead report conditional 2–24 bit improvements for three **additional** sets there.
- **QR-UOV:** multiplication blocks encode extension-field elements, not independent entries of a random matrix. Odd characteristic excludes Ran's original characteristic-two argument, not every wedge method. IR 8610 found no second-round drop. Li–Tao 2026/2272 find no improvement for their QR-UOV sets; 2026/2444 reports improvements **over classical wedge** for selected QR-UOV sets. Improving one comparator does not imply beating all existing attacks or the claimed category.

## Fukuoka MQ: the board changes axes halfway down

[Hall of Fame](https://www.mqchallenge.org/), first listed result of each type checked 2026-12-09. [Rules](https://www.mqchallenge.org/guidance.html): types I–III have `m=2n` and a planted answer; IV–VI have `n≈1.5m`. The first three boards rank **variables**, the last three **equations**. All six top entries below use seed 0. Check the submission detail, not just the news ticker.

| Type | Field | `(n,m)` | Date | Reported method |
|---|---|---|---|---|
| I | F₂ | (83,166) | 2023-09-16 | hpXbred |
| II | F_(2^8) | (38,76) | 2026-09-28 | XL + block Wiedemann |
| III | F₃₁ | (39,78) | 2026-11-29 | hybrid matrix-free XL at `D=7`, GPU block Wiedemann |
| IV | F₂ | (114,76) | 2024-07-27 | [hpXbred: 346,670 CPU-hours, 21.5 elapsed hours](https://www.mqchallenge.org/details/details_IV_20240727.html) |
| V | F_(2^8) | (31,21) | 2026-09-17 | improved F4 |
| VI | F₃₁ | (36,24) | 2025-10-16 | [Hilbert-driven and mutant F4; detail page confirms the order of n,m](https://www.mqchallenge.org/details/details_VI_20251016_2.html) |

To check the [type III witness](https://www.mqchallenge.org/details/details_III_20261129.html), evaluate each row of `challenge-3-39-0.bz2` modulo 31 against the monomials `x_i x_j` in **outer j, inner i ≤ j** order, then `x_i`, then 1. All 78 rows vanish; replacing just the first coordinate 29 with 30 leaves only 3 vanishing rows. For types II/V the hex bytes denote F_(2^8) modulo `x^8+x^4+x^3+x^2+1`, not AES's field representation ([organizers' format](https://www.mqchallenge.org/format.html)). These are witnesses for particular seeds, not thresholds at which all MQ instances become soluble in the quoted time. Use `math-algebraic-geometry` for exact elimination and changing monomial orders.
