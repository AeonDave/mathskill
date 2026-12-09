# Read a concrete lattice-security estimate

## Fix the input and the success event

For b=As+e mod q, record (n,q,m), the secret and error **distributions** and any dependence between samples. Record if a quoted width means standard deviation σ, relative width σ/q or the parameter in exp(−πx²/s²). Flattening a module sample gives coefficient equations but not an equal number of *independently sampled* ring elements. If the intended goal is instead an SIS collision, specify nonzero z, Az=0 mod q, its norm and length bound. A single LWE estimate cannot stand in for all ways of forging a signature. The [estimator examples](https://lattice-estimator.readthedocs.io/en/latest/readme_link.html) even give separate SIS unforgeability and NTRU secret-key-recovery inputs for Falcon.

| Family | What drives the estimate | Check before taking the minimum |
|---|---|---|
| Primal uSVP | A planted short vector in an embedding becomes visible in a projected block. | Record embedding norm, dimension d, block size β and shape model. A predicted intersection of lengths is not guaranteed extraction. |
| Primal BDD / decoding | Reduce first, then pay to decode near a target. | β describes preprocessing; η can describe a **different** final SVP dimension. Charge both; the cheapest reduction need not minimize the total. |
| Dual | For a short w with wᵀA=0 mod q, wᵀb=wᵀe mod q. Its distribution may differ from uniform. | Distinguishing advantage, number of independent trials and key recovery are different claims. A long list of vectors from one sieve is not automatically independent evidence. |
| Hybrid | Trade guessing some coordinates for smaller lattice dimension or a cheaper distinguishing task. | Report guessed dimensions ζ, probability mass covered and repeat cost; number of guesses is not just the support size when the secret is nonuniform. |

See the estimator's [primal models](https://lattice-estimator.readthedocs.io/en/latest/algorithms/lwe-primal.html) and [dual models](https://lattice-estimator.readthedocs.io/en/latest/algorithms/lwe-dual.html) (consulted 2026-12-09). The minimum of modeled feasible costs says which *considered* algorithm is predicted cheapest, not that no cheaper algorithm exists.

## Reproduce the comparison, not just the smallest number

From a [lattice-estimator checkout](https://github.com/malb/lattice-estimator), record `git rev-parse HEAD`, Sage version and nondefault settings. In its root run the following in the Sage interpreter. These are parameter-only calculations; they do not solve an LWE instance.

```python fragment
from estimator import LWE, schemes
p = schemes.Kyber512
print(p)
rough = LWE.estimate.rough(p)
full = LWE.estimate(p)
```

Read the named rows and the printed input, not just the scheme tag. The [maintainers' worked example](https://lattice-estimator.readthedocs.io/en/latest/readme_link.html) consulted 2026-12-09 shows `usvp` with β=406 and d=998 in **both** outputs, but `rop` ≈2^118.6 vs ≈2^143.8. The rough routine changes the reduction cost model **as well as** the algorithms considered. In the source read on 2026-12-09 (commit `67e4e7d`), `rough` costs `usvp` and `dual_hybrid` with `RC.ADPS16`, while the full call defaults to `red_cost_model=RC.MATZOV` with the GSA shape ([`conf.py`](https://raw.githubusercontent.com/malb/lattice-estimator/main/estimator/conf.py)); its `dual_hybrid` row is `lwe_dual.matzov`, and it is the smallest row of both README outputs (2^115.5 rough, 2^139.7 full). `LWE.estimate(p, red_cost_model=RC.BDGL16, deny_list=("dual_hybrid",))` changes the sieve cost model and omits that row ([`lwe.py`](https://raw.githubusercontent.com/malb/lattice-estimator/main/estimator/lwe.py)); its smallest row is then `bdd` at ≈2^142.6, with `usvp` at ≈2^147.9. All figures in this paragraph were reproduced on 2026-12-09 with commit `67e4e7d` under SageMath 10.10. They are outputs of one estimator revision, not stable regression values or new measurements of ML-KEM. A Sage-free check on any pasted comparison: match the input distributions, sample assumptions, attack tag, β and d before interpreting a change in `rop` as a change in geometry.

`rop` estimates total operations in the selected model; `red` is its reduction component, not a second total to add. Check `mem` and `m` against the stated budget; if an algorithm produces or combines samples, distinguish derived samples and their cost from independent external samples. Report success `prob` and repetition factor where supplied. Preserve failures and unavailable attacks rather than treating missing rows as infinite security.

## Cost-model sensitivities that change the verdict

**Dual-sieve dispute.** [MATZOV (2022)](https://zenodo.org/record/6412487) reported lower costs using dual sieve vectors and FFT batching. [Ducas–Pulles (CRYPTO 2023), §§4–5](https://ir.cwi.nl/pub/33407/33407.pdf) showed that independence assumptions can give the wrong *tail* of the score distribution: among many wrong targets rare high scores matter even if a single typical score is predicted well. Their contradictions are unconditional in some regimes; the extrapolation to the proposed practical parameters also uses heuristics. The [journal analysis (2026)](https://link.springer.com/article/10.1007/s00145-025-09560-7) predicts separate score distributions for correct and incorrect candidates and concludes that the published parameterizations yield many false positives; filtering them at higher cost is left as future work (§8.4). Do not report the old minimum as settled; show it separately and say what changes without that row. This is not a disproof of ordinary dual distinguishing. [Carrier et al. (CRYPTO 2025)](https://eprint.iacr.org/2022/1750) report comparable costs for a *different* dual variant without the disputed independence assumption, in a specified nearest-neighbor cost model. That is neither a validation of the original derivation nor an implementation benchmark at standard parameters.

**Quantum cost is not half the classical exponent.** For sieve dimension k, [Chailloux–Loyer (2021), Thm. 1 and Fig. 5](https://eprint.iacr.org/2021/570.pdf) compare heuristic time exponents 0.2925 (classical), 0.2653 (earlier quantum) and 0.2570 (quantum random walks) in times 2^(ck+o(k)). The last uses efficient QRAM of size 2^(0.0767k), quantum memory of size 2^(0.0495k) and classical memory poly(k)·2^(0.2075k). State which operations on that memory are costed. [Bonnetain et al. (EUROCRYPT 2023)](https://eprint.iacr.org/2022/676) lower the quantum exponent to 0.2563 (abstract read 2026-12-09). These are dated algorithmic models, not measured gate counts, current-record assertions or a proven floor. Here k is the **local sieve dimension**, not the module degree or full primal dimension.

**Structured results.** [Langlois–Stehlé (2012)](https://eprint.iacr.org/2012/090) give worst-case-to-average-case reductions involving *module* lattices under their parameters. The direction is hardness evidence, not a solver or a concrete bit count for one standard. [Cramer et al. (2015)](https://eprint.iacr.org/2015/313) obtain a 2^Õ(√n)-approximate shortest vector for **principal ideals in prime-power cyclotomics** with a quantum component. Neither the input promise nor the approximation factor gives exact SVP or decoding for arbitrary noisy module samples. Require an actual reduction preserving the distribution, approximation factor and parameters before transferring a structured result.

## Arora–Ge and BKW: when many samples beat lattice reduction

Lattice attacks (primal, dual) use a bounded number of samples. When the sample budget m is very large or unlimited, two other algorithm families can dominate.

**Arora–Ge (2011).** Treat each LWE sample (a, b=⟨a,s⟩+e mod q) as a polynomial equation ∏_{x∈S}(b−⟨a,s⟩−x)=0 where S is the error support. Collect enough samples to form a determined system of degree-|S| equations and solve with linearization and Gröbner bases. Complexity is subexponential when σ ≤ √n, but fully exponential otherwise. The bottleneck is the number of monomials in the linearized system: (n+|S| choose |S|). Practical instances at standard parameters require more memory than lattice attacks. [Arora–Ge (2011)](https://doi.org/10.1007/978-3-642-22006-7_34)

**BKW (Blum–Kalai–Wasserman).** A combinatorial approach originally for LPN: in each step pairs samples that agree on a block of b coordinates to cancel them; n/b steps are needed, so a small b means many steps and many samples. Coded-BKW ([Guo, Johansson, Stankovski (2015)](https://doi.org/10.1007/978-3-662-47989-6_2)) uses lattice codes in the reduction step, lowering the sample and memory cost. BKW's strength is at small n with many samples.

**In the lattice-estimator** (commit `67e4e7d`), the rows are named `arora-gb` (function `LWE.arora_gb`) and `bkw` (tag `coded-bkw`). `LWE.estimate()` prints every row with a finite cost, cheaper than lattice attacks or not; only a 2^∞ row is dropped. With unlimited samples (m=∞), `bkw` often dominates for small n. Example (lab-verified 2026-12-09):

```python fragment
from estimator import LWE
from estimator import nd
params = LWE.Parameters(n=40, q=127, Xs=nd.Ternary, Xe=nd.DiscreteGaussian(3.2), m=LWE.oo)
result = LWE.estimate(params)
# bkw     :: rop: ≈2^30.0, m: ≈2^22.8, mem: ≈2^23.8, b: 3, ..., tag: coded-bkw
# bdd     :: rop: ≈2^38.2, β: 40, η: 47, d: 70, tag: bdd
# usvp    :: rop: ≈2^38.3, β: 40, d: 77, tag: usvp
# the arora-gb row is dropped here (cost 2^∞); LWE.arora_gb(params) alone gives ≈2^169.6
```

At n=40, q=127, ternary secret, σ=3.2, unlimited samples: `bkw` at ≈2^30 operations beats every lattice row (`bdd` ≈2^38.2, `usvp` ≈2^38.3). `LWE.arora_gb(params)` alone gives ≈2^169.6 (degree of regularity 49; cost C(n+dreg, dreg)^ω, ω=2), although σ=3.2<√40: Gaussian error forces a high degree. For Kyber512 `bkw` stays at ≈2^178.8 against `usvp` ≈2^143.8: at standard parameters neither family undercuts lattice attacks.

**When to check these rows.** Quote the `bkw` row whenever the application supplies many samples (decryption oracles, repeated re-encryptions, public-key material with many ring elements). If `m` is capped at the scheme's design value, BKW and Arora–Ge may be absent or dominated. Report both the lattice minimum and the non-lattice minimum when they differ.

## Standards: categories are comparisons, not core-SVP bit counts

| Source and date | What can be quoted |
|---|---|
| [FIPS 203, §8](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.203.pdf), published 2024-08-13; final with an errata planning note on its CSRC page, checked 2026-12-09 | ML-KEM-512/768/1024 claim categories 1/3/5. The suffix is not bits of security. |
| [FIPS 204, §§3.6.1 and 4](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.204.pdf), published 2024-08-13; final with an errata planning note, checked 2026-12-09 | ML-DSA-44/65/87 claim categories 2/3/5. The standard explicitly reduces ML-DSA-44's claim to category 1 if key generation uses an RBG with at least 128 but less than 192 bits of strength. |
| [NIST PQC project status](https://csrc.nist.gov/projects/post-quantum-cryptography/post-quantum-cryptography-standardization), checked 2026-12-09; [NIST IR 8547 (2026), §2.1.1](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf) | NIST lists Falcon as selected, with the Falcon-derived FN-DSA standard FIPS 206 **in development**, not a final FIPS. Recheck the publication status rather than citing a presentation or submission as the standard. |

[NIST IR 8547, §4.1, Table 1](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf) uses reference primitives across relevant resource metrics: categories 1/3/5 compare AES-128/192/256 key search; 2/4 compare collision search for 256/384-bit hash outputs. Do not convert an isolated classical or quantum core-SVP exponent into a NIST category without a comparable cost model for the reference primitive. Nor does a category certify an implementation's side-channel resistance.
