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

**Trust flag.** Both simulators are heuristic: they assume the local SVP oracle returns a vector at or near the Gaussian heuristic, and CN11 misses the head concavity observed in experiments ([Yu–Ducas, SAC 2017](https://doi.org/10.1007/978-3-319-72565-9_1)). A simulator output is a prediction, not a certificate of the reduced profile. Run actual reduction on small instances to calibrate.

## Dimensions for free

[Ducas (EUROCRYPT 2018)](https://eprint.iacr.org/2017/999) showed that SVP in dimension d can be solved by sieving in dimension d−f where f=Θ(d/log d). The idea: a sieve database at the end of BKZ already contains many short projected vectors; a nearest-plane lift recovers a full-dimensional short vector from a projected one without an extra sieve call in the full dimension.

**Practical effect on cost.** A BKZ-β tour with sieving pays the sieve cost not in dimension β but in dimension β−f. This reduces the exponent in the sieve cost by an additive factor proportional to f.

**Estimator formula.** The lattice-estimator (commit `67e4e7d`) implements `d4f(β) = max(β·log(4/3)/log(β/(2πe)), 0)` for cost models that account for it (`RC.MATZOV`, `RC.Kyber`, `RC.GJ21`). At β=406: f≈36.9. Models `RC.BDGL16` (`2^(0.292β+16.4)` per call) and `RC.ADPS16` (`2^(0.292β)` in classical mode) apply no dimensions for free; `RC.Kyber`, `RC.GJ21` and `RC.MATZOV` sieve in β−⌊d4f(β)⌋ (`reduction.py`, commit `67e4e7d`). Their exponents differ too, so name the model; the numbers are not comparable.

**G6K's default.** G6K's BKZ implementation uses `default_dim4free_fun(β) = int(11.5 + 0.075·β)`, a linear fit to exact-SVP experiments ([G6K source, `g6k/algorithms/bkz.py`](https://github.com/fplll/g6k)). At β=100 this gives 19; at β=400 it gives 41 (`dim4free_wrapper` caps it at (β−40)/2). This is not the estimator's formula, which gives ≈16.3 and ≈36.5 at those block sizes: the two tools cost different sieve dimensions.

## LWE with hints: leaked coordinates and side information

[Dachman-Soled, Ducas, Gong and Rossi (CRYPTO 2020)](https://eprint.iacr.org/2020/292) define a framework for integrating side information ("hints") about the LWE secret or error into a primal lattice attack. The starting point is a *distorted* BDD instance DBDD(Λ, Σ, μ): a lattice Λ, a mean μ and a covariance matrix Σ describing the target distribution. Each hint transforms the DBDD instance before a final lattice reduction step.

**Hint types and their lattice effect:**

| Hint | Meaning | Effect on DBDD |
|---|---|---|
| **Perfect** | ⟨s, v⟩ = ℓ for a known v, ℓ | Intersects Λ with a hyperplane; dimension drops by 1. Equivalent to fixing a linear combination of secret/error coordinates. |
| **Modular** | ⟨s, v⟩ ≡ ℓ (mod k) | Sparsifies the lattice; dimension unchanged, volume grows by a factor k under a primitivity condition (§4.2). |
| **Approximate** | ⟨s, v⟩ ≈ ℓ with variance σ² | Updates the covariance Σ (Bayesian conditioning); no lattice change, but the target distribution tightens. |
| **Short vector** | A short v ∈ Λ supplied by the scheme's design (e.g. a q-vector), not by leakage | Project orthogonally to v: dimension drops by 1. A dimension–volume trade-off, not always worth integrating (§4.5). |

Each hint changes the predicted block size needed for lattice reduction to succeed. A perfect hint on one coordinate reduces the dimension by 1 and can lower β; enough perfect hints (e.g., from a cold-boot attack recovering part of the secret) may bring an otherwise infeasible instance into range. Approximate hints (e.g., from noisy side-channel traces) contribute less per hint but accumulate.

**Security estimation.** The framework tracks log(det Λ) and tr(Σ) across hint integrations and predicts the required β from the final DBDD geometry. The prediction uses the GSA or a simulator, so the trust flags of those models apply.

**Toolkit.** The [leaky-LWE-Estimator](https://github.com/lducas/leaky-LWE-Estimator) is a Sage toolkit implementing the framework. The [repository metadata](https://api.github.com/repos/lducas/leaky-LWE-Estimator) consulted on 2026-12-09 shows a last push on 2023-08-19 and targets Sage 9.0. It is not part of the lattice-estimator and may require adaptation for current Sage versions. [May–Nowakowski (ASIACRYPT 2023)](https://eprint.iacr.org/2023/777) integrate an arbitrary number of perfect and modular hints in a single step and build the bases far faster than DDGR's implementation: Kyber-512 keys fall to plain LLL after 449 mod-q hints or 234 perfect hints.

**Practical scope.** Beyond side channels: decryption failures, and scheme constraints. LAC, Round5 and NTRU-HPS fix the numbers of 1's and −1's in their ternary secret, which induces one or two perfect hints by design (§6.3). Noisy leakage with high guessing confidence, as in a cold-boot scenario, becomes a perfect hint when the guess is made, at the cost of success probability (§4.1, §6.1).

## Small nonce leakage: when lattice attacks stop, Fourier analysis continues

Lattice-based HNP attacks require that the target vector is distinguishably shorter than unrelated lattice vectors. For ECDSA they are efficient once well over 4 nonce bits are known on a 256-bit curve and from at least 2 bits on a 160-bit curve; for single-bit leakage they are believed to fail with high probability, because the secret's vector is no longer expected to be significantly shorter than the others. They also need exact leaked bits and behave very poorly with erroneous leakage ([LadderLeak, §1](https://eprint.iacr.org/2020/615)).

**The Bleichenbacher/Fourier route.** Bleichenbacher (unpublished, 2000; described at IEEE P1363) proposed a statistical approach: combine signatures via linear combinations to amplify bias, then use a discrete Fourier transform to recover the most significant bits of the secret key. This works for *arbitrarily small* biases given enough signatures, and tolerates erroneous samples.

Key publications formalizing and extending the approach:

| Work | Contribution | Parameters |
|---|---|---|
| [De Mulder, Hutter, Marson, Pearson (CHES 2013)](https://doi.org/10.1007/978-3-642-40349-1_25) | First formally published treatment of Bleichenbacher's method | 384-bit ECDSA, 5-bit bias; LadderLeak notes lattice attacks are cheaper there |
| [Takahashi, Tibouchi, Abe (TCHES 2018)](https://doi.org/10.46586/tches.v2018.i3.331-371) | Schroeppel–Shamir range reduction removes the memory barrier of earlier Bleichenbacher implementations; broke qDSA | qDSA on Curve25519 (252-bit subgroup) with 2- and 3-bit nonce exposure obtained by fault |
| [Aranha, Novaes, Takahashi, Tibouchi, Yarom (CCS 2020), "LadderLeak"](https://eprint.iacr.org/2020/615) | Broke ECDSA with <1 bit nonce leakage (MSB known with probability <1) | sect163r1 and NIST P-192. Experiments (Table 3): P-192 with 2^29 error-free or 2^35 erroneous (ε = 0.01) MSB samples; sect163r1 with 2^23 and 2^24 signatures. Aranha et al. (ASIACRYPT 2014) had needed 2^33 signatures for 160 bits with 1-bit bias (§4.1) |

**Where each approach applies:**

| Leakage regime | Method | Key constraint |
|---|---|---|
| > 4 bits known per nonce, 256-bit curve; ≥ 2 bits on a 160-bit curve | Lattice (HNP) | Efficient ([LadderLeak, §1]); the leaked bits must be exact |
| 1 bit known, 160-bit curve | Fourier (Bleichenbacher) | Records: 2^33 signatures (Aranha et al. 2014), 2^23 (LadderLeak); lattice believed to fail with high probability |
| < 1 bit (probabilistic MSB), any curve | Fourier/Bleichenbacher only | Requires very large signature corpus; memory intensive |
| Noisy/erroneous leakage | Fourier preferred | Lattice attacks degrade sharply with errors |

**The "lattice barrier."** The lattice approach stops at single-bit leakage on every curve size; the 1-bit "lattice barrier" was crossed by Fourier analysis, not by lattices ([LadderLeak, §1–2, Table 1]). Fourier methods trade it for a time–space–data trade-off (LadderLeak §4.1, Table 2): their experiments take 2^23–2^35 signatures and up to 4 TB for the FFT table (Table 3). LadderLeak's Table 1 lists which works cover each (curve size, leaked bits) pair; the counts above are records for those instances, not general lower bounds.
