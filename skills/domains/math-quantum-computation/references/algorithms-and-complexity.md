# Quantum algorithms, speedups and complexity

Fix four things before quoting a speedup: the **input model** (oracle, explicit circuit, sparse-access, QRAM / ℓ²-sampling, quantum state), the **output** (classical answer or a quantum state), the **classical baseline** (best known, or a proved lower bound in the same model) and whether the statement is **query** or **time**.

## Algorithm families

| Family | Exact statement | Caveat that changes conclusions | Source |
|---|---|---|---|
| Factoring, discrete log | Polynomial-time quantum algorithms (randomized) | A run can fail; check the candidate order r classically (a^r ≡ 1 mod N) and repeat. Concrete gate and qubit counts for RSA/ECC sizes: `math-public-key-cryptanalysis` | [Shor, quant-ph/9508027](https://arxiv.org/abs/quant-ph/9508027) |
| Abelian stabilizer, phase estimation | Polynomial algorithm for the abelian stabilizer problem; QFT over any finite abelian group | The eigenvalue-measurement primitive is the general tool; the group must be given explicitly | [Kitaev, quant-ph/9511026](https://arxiv.org/abs/quant-ph/9511026) |
| Factoring, Regev variant | √n + 4 independent runs of a circuit with Õ(n^{3/2}) gates, then classical lattice post-processing | Correctness relies on a number-theoretic **heuristic**; practical gain over Shor unclear in the paper itself | [Regev 2023, arXiv:2308.06572](https://arxiv.org/abs/2308.06572) |
| Unstructured search | ~ (π/4)√N queries for one marked item, near-certain success; exact success formula for any iteration count; unknown number of solutions handled | Optimal: relative to a random oracle NP ⊄ BQTIME(o(2^{n/2})) ([BBBV, quant-ph/9701001](https://arxiv.org/abs/quant-ph/9701001)); Zalka proves exact optimality for every success probability and that parallelization beats splitting the space by nothing ([quant-ph/9711070](https://arxiv.org/abs/quant-ph/9711070)) | [BBHT, quant-ph/9605034](https://arxiv.org/abs/quant-ph/9605034) |
| Amplitude amplification / estimation | O(1/√a) uses of A and A⁻¹ to find a good item, for any A without measurements; amplitude estimation for counting | Query count excludes the cost of A and of the oracle; quadratic only | [BHMT, quant-ph/0005055](https://arxiv.org/abs/quant-ph/0005055) |
| Quantum walk, exponential | Glued-trees: oracular problem solved exponentially faster, with a proved classical subexponential lower bound | Oracle separation, not an explicit problem | [Childs et al., quant-ph/0209131](https://arxiv.org/abs/quant-ph/0209131) |
| Quantum walk, polynomial | Element distinctness in O(N^{2/3}) queries, matching Shi's lower bound; k-distinctness O(N^{k/(k+1)}) | Query bounds; time adds data-structure cost | [Ambainis, quant-ph/0311001](https://arxiv.org/abs/quant-ph/0311001) |
| Hamiltonian simulation | Qubitization: O(t + log(1/ε)) queries to block-encoding oracles, optimal in all parameters, ≤ 2 extra ancillas | Cost of the block encoding (λ, LCU normalization) dominates in practice | [Low–Chuang, arXiv:1610.06546](https://arxiv.org/abs/1610.06546) |
| Product formulas | Trotter error bounded by nested commutators, tighter than BCH truncation | Use these bounds before declaring Trotter worse than qubitization for a local H | [Childs–Su–Tran–Wiebe, arXiv:1912.08854](https://arxiv.org/abs/1912.08854) |
| Linear systems | HHL: poly(log N, κ) for an estimate of x†Mx with sparse A; Childs–Kothari–Somma: poly(log 1/ε) | See the HHL fine print below | [HHL, arXiv:0811.3171](https://arxiv.org/abs/0811.3171) · [CKS, arXiv:1511.02306](https://arxiv.org/abs/1511.02306) |
| QSVT | Polynomial transformations of the singular values of a block-encoded matrix, often optimal, constant ancillas | Unifies search, phase estimation, simulation, linear systems ([Martyn et al., arXiv:2105.02859](https://arxiv.org/abs/2105.02859)); speedup still hinges on the block encoding | [GSLW, arXiv:1806.01838](https://arxiv.org/abs/1806.01838) |
| Optimization by decoding | DQI: superpolynomial speedup over known classical algorithms for optimal polynomial fits over finite fields (OPI) | On a sparse max-XORSAT instance a tailored classical solver beats DQI (stated in the abstract) | [Jordan et al. 2024, arXiv:2408.08292](https://arxiv.org/abs/2408.08292) |
| Variational (VQE, QAOA, QNN) | No speedup theorem | Training is NP-hard, robustly ([Bittel–Kliesch, arXiv:2101.07267](https://arxiv.org/abs/2101.07267)); gradients vanish exponentially for 2-design-like circuits ([McClean et al., arXiv:1803.11173](https://arxiv.org/abs/1803.11173)); models with provably no barren plateau are often classically simulable after a data-acquisition phase (evidence case by case, not a theorem: [Cerezo et al., arXiv:2312.09121](https://arxiv.org/abs/2312.09121)) | — |

For end-to-end costs per application (chemistry, optimization, finance, ML) with all oracles instantiated, start from [Dalzell et al., arXiv:2310.03011](https://arxiv.org/abs/2310.03011) before claiming an application speedup.

## HHL fine print

[Aaronson, "Read the fine print" (author's copy)](https://www.scottaaronson.com/papers/qml.pdf) lists four conditions, each of which can erase the exponential speedup:

1. |b⟩ must be prepared fast; with QRAM this works only when amplitudes are spread fairly uniformly.
2. e^{−iAt} must be applied fast (s-sparse with row access gives cost nearly linear in s); n^c cost kills the speedup.
3. κ enters nearly linearly; κ = n^c kills it.
4. The output is |x⟩; learning one entry x_i needs many repetitions. Only sampling or ⟨x|M|x⟩ estimates come cheaply.

Overall cost is roughly log(n)·s·κ/ε. Instantiate all four, then compare with the best classical method under the same conditions: uniform amplitudes often enable a classical sampler at most quadratically slower (Aaronson).

## Dequantization

| Result | Statement | Source |
|---|---|---|
| Recommendation systems | Given ℓ²-norm sampling access to an m×n matrix, sample from a rank-k approximation in O(poly(k) log(mn)): the Kerenidis–Prakash algorithm is not exponentially faster | [Tang 2018, arXiv:1807.04271](https://arxiv.org/abs/1807.04271) |
| PCA, supervised clustering | Exponential speedup of quantum PCA rests on state-preparation assumptions; classical analogues in the sampling model | [Tang, arXiv:1811.00414](https://arxiv.org/abs/1811.00414) |
| Low-rank regression (HHL analogue) | Pseudoinverse of a low-rank matrix with log-dimension dependence | [Gilyén–Lloyd–Tang, arXiv:1811.04909](https://arxiv.org/abs/1811.04909) |
| General low-rank QSVT | Dimension-independent classical SVT under sampling assumptions; covers recommendation, PCA, SVM, low-rank regression, SDP solving, low-rank Hamiltonian simulation | [Chia et al. 2019, arXiv:1910.06151](https://arxiv.org/abs/1910.06151) |
| Improved classical SVT | ‖v − p(A)b‖ ≤ ε‖b‖ in Õ(d^{11}‖A‖_F⁴/(ε²‖A‖⁴)), versus Õ(d^{22}‖A‖_F⁶/(ε⁶‖A‖⁶)) before and Õ(d‖A‖_F/(ε‖A‖)) for QSVT after QRAM loading | [Bakshi–Tang 2023, arXiv:2303.01492](https://arxiv.org/abs/2303.01492) |

Test for a candidate: if the speedup needs low stable rank ‖A‖_F/‖A‖ and ℓ²-sampling access to classical data, expect a polynomial classical gap at most. Remaining candidates for exponential speedup: sparse, high-rank, well-conditioned A built on the fly (not loaded), quantum-state inputs, or algebraic structure (HSP, DQI-type).

## Hidden subgroup status (as of 2026-12; re-check)

| Group | Status | Source |
|---|---|---|
| Finite abelian | Polynomial time | Shor; Kitaev |
| Any finite G, queries only | Polynomially many queries, exponential time | [Ettinger–Høyer–Knill, quant-ph/0401083](https://arxiv.org/abs/quant-ph/0401083) |
| Dihedral D_N | exp(C√log N) time and queries; also hidden shift over finitely generated abelian groups | [Kuperberg, quant-ph/0302112](https://arxiv.org/abs/quant-ph/0302112) |
| Dihedral → lattices | A coset-sampling dihedral HSP solution gives poly(n)-unique-SVP (Corollary 1.2; Θ(n^{1+2f}) for DCP with failure parameter f, Theorem 1.1). The quoted Θ(n^{2.5}) is the combined reduction from average-case subset sum (Corollary 1.5) | [Regev, cs/0304005](https://arxiv.org/abs/cs/0304005) |
| Symmetric S_n (graph isomorphism case) | Strong Fourier sampling fails even with arbitrary POVM on one coset state; entangled measurements on Ω(n log n) coset states are necessary | [Moore–Russell–Schulman, quant-ph/0501056](https://arxiv.org/abs/quant-ph/0501056) · [Hallgren–Rötteler–Sen, quant-ph/0511148](https://arxiv.org/abs/quant-ph/0511148) |

Survey of algebraic problems with superpolynomial speedup: [Childs–van Dam, arXiv:0812.0380](https://arxiv.org/abs/0812.0380). A new lattice attack phrased as dihedral HSP inherits Kuperberg's subexponential cost and Regev's reduction; route scheme-level impact to `math-post-quantum-cryptography`.

## BQP relations

- Proved unconditionally: BPP ⊆ BQP ⊆ PP, via PostBQP = PP ([Aaronson, quant-ph/0412187](https://arxiv.org/abs/quant-ph/0412187)); hence BQP ⊆ PSPACE, and an unconditional BQP ≠ BPP would imply P ≠ PSPACE. Do not expect one.
- Oracle only: NP ⊄ BQTIME(o(2^{n/2})) relative to a random oracle (BBBV); BQP^O ⊄ PH^O, from a distribution one quantum query distinguishes and no quasipolynomial constant-depth circuit does ([Raz–Tal, ECCC TR18-107](https://eccc.weizmann.ac.il/report/2018/107/)); relative to a random oracle, NP search problems that quantum polynomial time solves and classical probabilistic polynomial time does not, with publicly verifiable advantage ([Yamakawa–Zhandry 2022, arXiv:2204.02063](https://arxiv.org/abs/2204.02063)).
- Open: NP ⊆ BQP?, BQP ⊆ PH?, BQP = BPP? unconditionally. MIP* = RE ([arXiv:2001.04383](https://arxiv.org/abs/2001.04383)) and QMA belong to `math-computational-complexity`.

## Advantage experiments and classical responses (dated; re-check, both sides move)

| Claim | Task | Classical response |
|---|---|---|
| Google Sycamore, Nature Oct 2019 ([SI, arXiv:1910.11333](https://arxiv.org/abs/1910.11333)) | 53-qubit, 20-cycle random circuit sampling | Pan–Chen–Zhang 2021: one million samples at fidelity ≈ 0.0037 in about 15 h on 512 GPUs, one tensor-network contraction ([arXiv:2111.03011](https://arxiv.org/abs/2111.03011)) |
| USTC Jiuzhang, Dec 2020 ([arXiv:2012.01625](https://arxiv.org/abs/2012.01625)) | Gaussian boson sampling, 50 squeezed inputs, 100 modes, up to 76 clicks | Oh–Liu–Alexeev–Fefferman 2023: loss-exploiting tensor network beats the largest GBS experiments on their own benchmarks ([arXiv:2306.03709](https://arxiv.org/abs/2306.03709)) |
| IBM Eagle "utility", Nature 618, 500 (2023) | 127-qubit kicked Ising with error mitigation | Tindall et al., belief-propagation tensor network, more accurate than the device ([arXiv:2306.14887](https://arxiv.org/abs/2306.14887)); Begušić–Chan, sparse Pauli dynamics on one laptop core ([arXiv:2306.16372](https://arxiv.org/abs/2306.16372)) |
| Google RCS, 67 qubits, 32 cycles ([Morvan et al., arXiv:2304.11119](https://arxiv.org/abs/2304.11119)) | RCS with noise phase transitions | Claimed beyond classical even accounting for noise; no classical reproduction found by a Dec 2026 search (not a proof); the objection is asymptotic: expectation values of noisy circuits in polynomial time on average, sampling quasi-polynomial when anti-concentrated ([arXiv:2407.12768](https://arxiv.org/abs/2407.12768)) |
| D-Wave annealing quench, Mar 2024 ([King et al., arXiv:2403.00910](https://arxiv.org/abs/2403.00910)) | Spin-glass quench dynamics in 2D, 3D, infinite-D | Tindall et al., 2D/3D tensor networks with BP ([arXiv:2503.05693](https://arxiv.org/abs/2503.05693)); Mauron–Carleo, t-VMC up to 128 spins on a diamond lattice ([arXiv:2503.08247](https://arxiv.org/abs/2503.08247)), both Mar 2025 |
| Google OTOC⁽²⁾ ("quantum echoes"), largest circuits 65 qubits, arXiv Jun 2025, Nature 22 Oct 2025 ([arXiv:2506.10191](https://arxiv.org/abs/2506.10191), [journal](https://www.nature.com/articles/s41586-025-09526-6)) | Time-reversed random-circuit correlators | Claimed 13,000× the tensor-network cost (3.2 years on Frontier vs 2.1 h); no classical reproduction found by a Dec 2026 search; belief-propagation tensor networks argued infeasible ([arXiv:2604.15427](https://arxiv.org/abs/2604.15427)) |

Newer sampling claims not tracked above: Zuchongzhi 3.0 (83 qubits, 32 cycles, Dec 2024, [arXiv:2412.11924](https://arxiv.org/abs/2412.11924)) and IBM Nighthawk (78 qubits, 40 cycles, Sep 2026, [arXiv:2609.28657](https://arxiv.org/abs/2609.28657)).

Before citing any row as "quantum advantage", search for responses newer than the last one listed. An advantage claim for a sampling task is not evidence of advantage for a decision or optimization problem.
