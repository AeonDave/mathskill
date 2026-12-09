# BKZ simulators, dimensions for free, and LWE with hints

## BKZ simulators: predict the profile before running BKZ

A BKZ simulator takes an initial GSO profile (squared norms) and a block size β, and outputs the predicted profile after several tours—without running lattice reduction. Use it to test whether a target vector would be found before committing to a full computation.

**Chen–Nguyen (CN11).** Each simulated tour replaces each local block's shortest Gram–Schmidt norm with its Gaussian heuristic prediction, then propagates the change to the remaining profile. The last block is treated as HKZ-reduced. The head (first few vectors) almost follows the GSA in CN11's output; experiments show a concave deviation that the simulator does not capture. [Chen–Nguyen (2011), §6.1](https://doi.org/10.1007/978-3-642-25385-0_1)

**Bai–Stehlé–Wen (BSW18).** A probabilistic refinement: each local SVP call succeeds with a probability derived from the Gaussian heuristic rather than deterministically. The output is a *random* profile, so repeated calls yield a distribution. [Bai, Stehlé and Wen (2018)](https://doi.org/10.1007/978-3-030-03326-2_13)

**fpylll 0.6.4 entry points** (lab-verified on fpylll 0.6.4, SageMath 10.10, 2026-12-09):

| Function | Model | Signature | Returns |
|---|---|---|---|
| `simulate(r, param)` | CN11 | `r`: squared GSO norms or `MatGSO`; `param`: `BKZ.Param(block_size=β, max_loops=…)` | `(squared_norms, tours)` |
| `simulate_prob(r, param, prng_seed=0xdeadbeef)` | BSW18 | same, plus a PRNG seed | `(squared_norms, tours)` |
| `averaged_simulate_prob(r, param, tries=10)` | BSW18 averaged | same, plus `tries` for the number of independent PRNG seeds | `(averaged_squared_norms, tours)` |

All three live in `fpylll.tools.bkz_simulator`. The input `r` can be an `IntegerMatrix` (automatically LLL-reduced and GSO-extracted), a `MatGSO` object or a plain list of positive squared norms. The output squared norms are in ℝ, not log scale.

```sage
from fpylll import IntegerMatrix, GSO, LLL, FPLLL, BKZ
from fpylll.tools.bkz_simulator import simulate, simulate_prob

FPLLL.set_random_seed(42)
A = LLL.reduction(IntegerMatrix.random(80, "qary", bits=20, k=40))
M = GSO.Mat(A)

r_cn, tours_cn = simulate(M, BKZ.Param(block_size=30, max_loops=8))
r_bsw, tours_bsw = simulate_prob(M, BKZ.Param(block_size=30, max_loops=8))
print("CN11: tours=%d, log2(r[0])/2=%.2f" % (tours_cn, __import__("math").log2(r_cn[0]) / 2))
print("BSW18: tours=%d, log2(r[0])/2=%.2f" % (tours_bsw, __import__("math").log2(r_bsw[0]) / 2))
```

Output (fpylll 0.6.4, seed 42): `CN11: tours=8, log2(r[0])/2=11.53` / `BSW18: tours=8, log2(r[0])/2=11.53`. At small block sizes the two agree closely; BSW18 diverges at larger β where the success probability per local SVP call drops below 1.

**In the lattice-estimator** (commit `67e4e7d`), `red_shape_model` selects the profile predictor. The default is `simulator.GSA` (geometric series). Passing `red_shape_model=simulator.CN11` calls fpylll's CN11 simulator internally and can change the predicted block size. Example on Kyber512 (lab-verified 2026-12-09): GSA gives β=406, d=998; CN11 gives β=417, d=994. Neither is a measured profile; the GSA is cheaper and standard, the CN11 captures tail effects.

```python fragment
from estimator import LWE, schemes
from estimator import simulator
r_gsa = LWE.primal_usvp(schemes.Kyber512)                              # β=406, rop ≈2^143.8
r_cn  = LWE.primal_usvp(schemes.Kyber512, red_shape_model=simulator.CN11)  # β=417, rop ≈2^146.8
```

**Trust flag.** Both simulators are heuristic: they assume the local SVP oracle returns a vector at or near the Gaussian heuristic, and CN11 misses the head concavity observed in experiments ([Yu–Ducas (2017)](https://eprint.iacr.org/2017/1139)). A simulator output is a prediction, not a certificate of the reduced profile. Run actual reduction on small instances to calibrate.

## Dimensions for free

[Ducas (EUROCRYPT 2018)](https://eprint.iacr.org/2017/999) showed that SVP in dimension d can be solved by sieving in dimension d−f where f=Θ(d/log d). The idea: a sieve database at the end of BKZ already contains many short projected vectors; a nearest-plane lift recovers a full-dimensional short vector from a projected one without an extra sieve call in the full dimension.

**Practical effect on cost.** A BKZ-β tour with sieving pays the sieve cost not in dimension β but in dimension β−f. This reduces the exponent in the sieve cost by an additive factor proportional to f.

**Estimator formula.** The lattice-estimator (commit `67e4e7d`) implements `d4f(β) = max(β·log(4/3)/log(β/(2πe)), 0)` for cost models that account for it (`RC.MATZOV`, `RC.Kyber`, `RC.GJ21`). At β=406: f≈36.9. Models `RC.BDGL16` and `RC.ADPS16` do **not** include dimensions for free and therefore give higher cost estimates. If a quoted estimate uses a dims-for-free-aware model, state that; otherwise the numbers are not comparable.

**G6K's default.** G6K's BKZ implementation uses `default_dim4free_fun(β) = int(11.5 + 0.075·β)`, a linear fit to exact-SVP experiments ([G6K source, `g6k/algorithms/bkz.py`](https://github.com/fplll/g6k)). At β=100 this gives 19; at β=400 it gives 41. The linear approximation is intentionally conservative compared to the theoretical Θ(β/log β).

## LWE with hints: leaked coordinates and side information

[Dachman-Soled, Ducas, Gong and Rossi (CRYPTO 2020)](https://eprint.iacr.org/2020/292) define a framework for integrating side information ("hints") about the LWE secret or error into a primal lattice attack. The starting point is a *distorted* BDD instance DBDD(Λ, Σ, μ): a lattice Λ, a mean μ and a covariance matrix Σ describing the target distribution. Each hint transforms the DBDD instance before a final lattice reduction step.

**Hint types and their lattice effect:**

| Hint | Meaning | Effect on DBDD |
|---|---|---|
| **Perfect** | ⟨s, v⟩ = ℓ for a known v, ℓ | Intersects Λ with a hyperplane; dimension drops by 1. Equivalent to fixing a linear combination of secret/error coordinates. |
| **Modular** | ⟨s, v⟩ ≡ ℓ (mod k) | Sparsifies the lattice by a factor k along the hint direction; dimension unchanged, volume may change. |
| **Approximate** | ⟨s, v⟩ ≈ ℓ with variance σ² | Updates the covariance Σ (Bayesian conditioning); no lattice change, but the target distribution tightens. |
| **Short vector** | v ∈ Λ is a known short lattice vector | Enriches the lattice with a known relation; can be used to project out a direction, reducing effective dimension. |

Each hint changes the predicted block size needed for lattice reduction to succeed. A perfect hint on one coordinate reduces the dimension by 1 and can lower β; enough perfect hints (e.g., from a cold-boot attack recovering part of the secret) may bring an otherwise infeasible instance into range. Approximate hints (e.g., from noisy side-channel traces) contribute less per hint but accumulate.

**Security estimation.** The framework tracks log(det Λ) and tr(Σ) across hint integrations and predicts the required β from the final DBDD geometry. The prediction uses the GSA or a simulator, so the trust flags of those models apply.

**Toolkit.** The [leaky-LWE-Estimator](https://github.com/lducas/leaky-LWE-Estimator) is a Sage toolkit implementing the framework. The [repository metadata](https://api.github.com/repos/lducas/leaky-LWE-Estimator) consulted on 2026-12-09 shows a last push on 2023-08-19 and targets Sage 9.0. It is not part of the lattice-estimator and may require adaptation for current Sage versions. [Duvignau et al. (2023)](https://eprint.iacr.org/2023/777) extend the framework to integrate arbitrary numbers of perfect and modular hints in a single step, avoiding incremental recomputation.

**Practical scope.** Applications beyond side channels: decryption failures (each failure reveals an approximate hint about error coordinates), scheme-specific constraints (ternary or sparse secrets in NTRU, LAC, Round5 impose perfect hints when coordinates are known), and partial key recovery from cold-boot or fault attacks.

## Small nonce leakage: when lattice attacks stop, Fourier analysis continues

Lattice-based HNP attacks require that the target vector is distinguishably shorter than unrelated lattice vectors. For ECDSA on a curve of group order q with b bits of nonce leakage per signature, this requires roughly b ≥ log₂ q / m where m is the number of signatures—so at a fixed corpus size, reducing b eventually makes the target vector indistinguishable. At 1 bit of nonce leakage per signature on a 256-bit curve, the lattice approach is believed to fail ([LadderLeak, §1](https://eprint.iacr.org/2020/615)).

**The Bleichenbacher/Fourier route.** Bleichenbacher (unpublished, 2000; described at IEEE P1363) proposed a statistical approach: combine signatures via linear combinations to amplify bias, then use a discrete Fourier transform to recover the most significant bits of the secret key. This works for *arbitrarily small* biases given enough signatures, and tolerates erroneous samples.

Key publications formalizing and extending the approach:

| Work | Contribution | Parameters |
|---|---|---|
| [De Mulder, Burmester, Galbraith, Smart (2013)](https://doi.org/10.1007/s00145-014-9183-9) | First formal publication of Bleichenbacher's method | 160-bit DSA, 2–3 bit leakage |
| [Takahashi, Tibouchi, Abe (2019)](https://doi.org/10.1007/978-3-030-36938-5_14) | Improved space complexity; broke qDSA variant | Reduced memory from O(2^(2b)) to O(2^b) for b-bit bias |
| [Aranha, Novaes, Takahashi, Tibouchi, Yarom (CCS 2020), "LadderLeak"](https://eprint.iacr.org/2020/615) | Broke ECDSA with <1 bit nonce leakage (MSB known with probability <1) | sect163r1 and NIST P-192. Experiments (§5.2, Table 3): P-192 with 2^29 error-free or 2^35 erroneous (ε = 0.001) MSB samples; sect163r1 with 2^23 and 2^24 signatures. The earlier implementation of Aranha et al. 2014 would need over 2^33 |

**Where each approach applies:**

| Leakage regime | Method | Key constraint |
|---|---|---|
| ≥ 2 bits known per nonce, 256-bit curve | Lattice (HNP) | ~100 signatures suffice; exact leakage assumed |
| 1 bit known, 160-bit curve | Lattice or Fourier | Lattice marginal; Fourier more robust |
| < 1 bit (probabilistic MSB), any curve | Fourier/Bleichenbacher only | Requires very large signature corpus; memory intensive |
| Noisy/erroneous leakage | Fourier preferred | Lattice attacks degrade sharply with errors |

**The "lattice barrier."** For a given curve size, the lattice approach becomes impractical when the number of leaked bits per signature drops below roughly 1 (for 160-bit curves) to 2 (for 256-bit curves). Below this, the HNP lattice vector is not expected to be significantly shorter than unrelated vectors. Fourier methods do not face this geometric barrier but trade it for a sample-count and memory barrier: the number of signatures grows as ~2^(curve_bits − leaked_info_bits) and the FFT/collision-finding step uses comparable memory. The figures in the LadderLeak paper's Table 1 (reproduced above) are records for specific curve sizes, not general lower bounds.
