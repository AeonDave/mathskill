# Error correction, fault tolerance and resource estimation

## Stabilizer codes: what to check

An [[n,k,d]] stabilizer code is an abelian subgroup S of the Pauli group with −I ∉ S ([Gottesman thesis, quant-ph/9705052](https://arxiv.org/abs/quant-ph/9705052)). In symplectic form (x|z) ∈ F₂^{2n}: generators pairwise symplectic-orthogonal, k = n − rank S, d = minimum weight of N(S) \ S (not of N(S), and not the minimum stabilizer weight). Degenerate codes have stabilizers lighter than d; a "distance" computed from stabilizer weights is wrong. Classical and quantum code families, CSS constructions and LDPC decoders live in `math-coding-theory`.

Certificate for a claimed [[n,k,d]]: the check matrix, a pairwise-commutation check, the rank, and a logical operator of weight d plus an exhaustive (or integer-programming) proof that no lighter element of N(S) \ S exists. Brute force over 4^n Paulis is fine to n ≈ 10:

```python
import itertools
import numpy as np

# Steane [[7,1,3]]: X- and Z-type stabilizers from the Hamming [7,4] parity checks.
H = np.array([[1,0,1,0,1,0,1],[0,1,1,0,0,1,1],[0,0,0,1,1,1,1]])
n = 7
Z0 = np.zeros_like(H)
S = np.vstack([np.hstack([H, Z0]), np.hstack([Z0, H])])   # rows (x|z)

def symp(a, b):  # 0 iff the Paulis commute
    return (a[:n] @ b[n:] + a[n:] @ b[:n]) % 2

def gf2_rank(M):
    M = M.copy() % 2; r = 0
    for c in range(M.shape[1]):
        piv = [i for i in range(r, len(M)) if M[i, c]]
        if not piv: continue
        M[[r, piv[0]]] = M[[piv[0], r]]
        for i in range(len(M)):
            if i != r and M[i, c]: M[i] ^= M[r]
        r += 1
    return r

assert all(symp(a, b) == 0 for a in S for b in S)          # abelian
k = n - gf2_rank(S); assert k == 1
XL = np.array([1]*7 + [0]*7); ZL = np.array([0]*7 + [1]*7)
assert all(symp(XL, s) == 0 and symp(ZL, s) == 0 for s in S)
assert symp(XL, ZL) == 1                                    # logical pair
# distance = min weight over N(S) \ S, by brute force over all 4^7 Paulis
rS = gf2_rank(S); d = None
for v in itertools.product([0, 1], repeat=2*n):
    v = np.array(v)
    if not v.any() or any(symp(v, s) for s in S): continue
    if gf2_rank(np.vstack([S, v])) == rS: continue          # v is a stabilizer
    w = int(np.sum(v[:n] | v[n:]))
    d = w if d is None else min(d, w)
assert d == 3
print("[[7,%d,%d]] verified" % (k, d))
```

For a circuit-level distance (including hook errors from syndrome extraction), use stim's `circuit.shortest_graphlike_error()` on the noisy circuit; it returned 5 for the generated d = 5 rotated surface-code memory (see `computation-and-verification.md`).

## Structural limits that redirect work

| Limit | Statement | Source |
|---|---|---|
| Eastin–Knill | A code that detects an arbitrary error on any single physical subsystem has no universal transversal encoded gate set | [arXiv:0811.4262](https://arxiv.org/abs/0811.4262) |
| Bravyi–Poulin–Terhal | 2D geometrically local commuting-projector codes satisfy kd² = O(n) | [arXiv:0909.5200](https://arxiv.org/abs/0909.5200) |
| Fresh ancillas | Noisy quantum circuits with all inputs present at time 0 need size exponential in depth: the threshold theorem needs a supply of fresh qubits | [Aharonov–Ben-Or–Impagliazzo–Nisan, quant-ph/9611028](https://arxiv.org/abs/quant-ph/9611028) |

So beating the surface code's k = 1 per patch at fixed d needs non-local connectivity (qLDPC), and non-Clifford gates need magic states, code switching or another non-transversal route.

## Threshold theorem: which version, which hypotheses

| Version | Noise model | Yields | Source |
|---|---|---|---|
| Aharonov–Ben-Or | Constant error rate, general (not necessarily probabilistic) local noise; also 1D nearest-neighbour | Existence of a threshold, polynomial codes, concatenation | [quant-ph/9906129](https://arxiv.org/abs/quant-ph/9906129) |
| Aliferis–Gottesman–Preskill | Adversarial independent stochastic noise; also correlated faults | Rigorous ε₀ > 2.73 × 10⁻⁵ for concatenated distance-3 codes (computer-assisted) | [quant-ph/0504218](https://arxiv.org/abs/quant-ph/0504218) |
| Aharonov–Kitaev–Preskill | Non-Markovian, correlations decaying faster than 1/r^D in D dimensions | Threshold survives | [quant-ph/0510231](https://arxiv.org/abs/quant-ph/0510231) |
| Gottesman | Common FT model with qLDPC codes | Constant ratio of physical to logical qubits asymptotically | [arXiv:1310.2984](https://arxiv.org/abs/1310.2984) |

Rigorous thresholds are orders of magnitude below the ~1% numerical surface-code figures; the latter assume a specific circuit, noise model (usually uniform depolarizing) and decoder. Do not quote "threshold 1%" as a theorem. Rare correlated events (cosmic rays, leakage) violate the independence hypothesis; Google's repetition codes to distance 29 were limited by correlated events about once an hour (about 3 × 10⁹ cycles) ([arXiv:2408.13687](https://arxiv.org/abs/2408.13687)).

## Surface code and qLDPC numbers (dated; re-check)

| Datum | Value | Source |
|---|---|---|
| Standard planning model (Azure QRE `surface_code`, gate-based) | P_L ≈ 0.03·(p/0.01)^{(d+1)/2} per logical cycle; 2d² physical qubits per logical qubit; logical cycle (4·t_2q + 2·t_meas)·d; max d = 50 | `jobParams.qecScheme` printed by `qsharp` 1.31.0, run 2026-12-09 |
| Below-threshold memory (Google Willow, Aug 2024) | d = 7 on 101 qubits, 0.143% error per cycle, Λ = 2.14 per d → d+2, 2.4× beyond best physical qubit; real-time decoding at d = 5 with 63 μs latency, 1.1 μs cycle | [arXiv:2408.13687](https://arxiv.org/abs/2408.13687) |
| Bivariate bicycle ("gross") codes, IBM 2023 | 0.8% circuit-noise threshold; 12 logical qubits for ~10⁶ cycles on 288 physical qubits at p = 10⁻³, versus ~3000 for surface code; needs a degree-6 connectivity graph (two edge-disjoint planar layers) | [Bravyi et al., arXiv:2308.07915](https://arxiv.org/abs/2308.07915) |
| Asymptotically good qLDPC (2021–22) | Exist; linear-time decoders exist | `math-coding-theory` (Panteleev–Kalachev, Leverrier–Zémor, Dinur–Hsieh–Lin–Vidick) |

A qLDPC memory result is not a qLDPC computer: logical gates, magic-state supply and decoding speed are separate costs.

## Magic states

| Method | Statement | Source |
|---|---|---|
| Distillation | Clifford gates + noisy ancillas: purification along magic directions gives universality above a polarization threshold | [Bravyi–Kitaev, quant-ph/0403025](https://arxiv.org/abs/quant-ph/0403025) |
| Low-distance distillation | Most distillation qubits can sit at low code distance; a magic state can cost less than a full-distance logical Clifford | [Litinski, arXiv:1905.06903](https://arxiv.org/abs/1905.06903) |
| Cultivation | T states grown inside one surface-code patch, cost about a lattice-surgery CNOT; logical error 2·10⁻⁹ at 10⁻³ depolarizing, 4·10⁻¹¹ at 5·10⁻⁴; authors suggest distillation may be unnecessary in practice (simulation-based estimate) | [Gidney–Shutty–Jones 2024, arXiv:2409.17595](https://arxiv.org/abs/2409.17595) |

T-count (or CCZ/Toffoli count) and T-depth set factory count and runtime.

## Resource estimation tools

**Azure Quantum Resource Estimator** (run here, `pip install qsharp`, version 1.31.0; the import warns that `qsharp` is deprecated in favour of the `qdk` package):

```python fragment
import qsharp
qsharp.eval("""operation Main() : Unit {
    use qs = Qubit[3];
    for _ in 1..100 { CCNOT(qs[0], qs[1], qs[2]); T(qs[0]); }
    ResetAll(qs); }""")
d = qsharp.estimate("Main()", params={"qubitParams": {"name": "qubit_gate_ns_e3"},
                                      "errorBudget": 0.001}).data()
```

Real output: `physicalQubits 167464`, runtime 1.76 ms, code distance 11, logical cycle 4400 ns, 17 T factories; `physicalQubitsForAlgorithm 2904` versus `physicalQubitsForTfactories 164560`. The `qubit_gate_ns_e3` profile is 50 ns two-qubit gates, 100 ns measurement, 10⁻³ gate and T error. A toy is dominated by factories; never extrapolate linearly. The framework and its application results ("hundreds of thousands to millions of physical qubits") are in [Beverland et al., arXiv:2211.07629](https://arxiv.org/abs/2211.07629).

**Qualtran** (run here, `pip install qualtran`, version 0.7.0): bloq-level logical costs.

```python fragment
from qualtran import QUInt
from qualtran.bloqs.arithmetic import Add
from qualtran.resource_counting import get_cost_value, QECGatesCost, QubitCount
get_cost_value(Add(QUInt(32)), QECGatesCost()), get_cost_value(Add(QUInt(32)), QubitCount())
```

Real output: n = 8 gives `and_bloq: 7, clifford: 46, measurement: 7`, 23 qubits; n = 32 gives `and_bloq: 31, clifford: 214, measurement: 31`, 95 qubits: n − 1 logical ANDs, uncomputed by measurement. Convert ANDs to T or CCZ only under a stated gate set.

## Reading a resource estimate

Extract and compare, line by line, before comparing two estimates:

1. **Logical cost**: logical qubits, T/Toffoli/CCZ count, rotation count and synthesis precision; per run or per success (expected repetitions).
2. **Physical error rate p** and noise model (uniform depolarizing vs biased; measurement error separate?).
3. **Cycle time and reaction time** (Willow: 1.1 μs cycle); runtime scales linearly with both, so a slower platform multiplies days into months.
4. **Code and distance**: surface code vs qLDPC; d chosen for which total error budget.
5. **Connectivity**: planar nearest-neighbour vs long-range (qLDPC, atom shuttling); a qLDPC saving assumes the latter.
6. **Decoder**: assumed fast enough to keep up? Real-time latency is a separate hardware claim.
7. **Factories**: distillation or cultivation, count, footprint.

Quadratic speedups do not give advantage on early surface-code machines even with 10× faster logical gates; quartic look far better ([Babbush et al., arXiv:2011.04149](https://arxiv.org/abs/2011.04149)). Cryptographic targets (Shor on RSA-2048 and ECC, Grover on AES): `math-public-key-cryptanalysis` and `math-post-quantum-cryptography`.
