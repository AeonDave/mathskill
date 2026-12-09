# Simulating and verifying quantum circuits

## Choose the simulator by circuit structure, not qubit count

| Circuit | Method | Cost and limit | Tool |
|---|---|---|---|
| Any gates, small n | Dense state vector | 2^n complex amplitudes (16·2^n bytes in complex128: 16 GiB at n = 30); unitary 4^n | numpy, Qiskit `Statevector`, Cirq `Simulator` |
| Clifford gates, Pauli measurements, Pauli noise | Stabilizer tableau (Gottesman–Knill) | Polynomial in n; simulating stabilizer circuits is ⊕L-complete, so probably not even classically universal ([Aaronson–Gottesman, quant-ph/0406196](https://arxiv.org/abs/quant-ph/0406196)) | stim, Qiskit `StabilizerState` (prints `['+XX', '+ZZ']` for a Bell pair), Cirq `CliffordSimulator` |
| Clifford + t T gates | Stabilizer-rank methods | Probability of an output in poly(n,m) + 2^{0.5t}t³; sampling in poly(n,m) + 2^{0.23t}t³w³ ([Bravyi–Gosset, arXiv:1601.07601](https://arxiv.org/abs/1601.07601)) | — |
| Low entanglement or low treewidth | Tensor networks (MPS, PEPS with belief propagation, contraction ordering) | Exponential in treewidth / bond dimension, not n; approximate contraction gives a fidelity, not an exact amplitude | e.g. quimb, ITensor (not run or doc-checked here) |
| Heisenberg-picture observables, shallow noisy circuits | Sparse Pauli dynamics | Truncation error; simulated IBM's 127-qubit kicked Ising on one laptop core ([Begušić–Chan, arXiv:2306.16372](https://arxiv.org/abs/2306.16372)) | — |

A circuit "too large for state vector" is not thereby classically hard: the advantage rebuttals in `algorithms-and-complexity.md` all used structure (tensor networks, Pauli truncation, loss). Conversely a stabilizer simulation proves nothing about circuits with many T gates.

## Verify a small algorithm exactly with numpy

Grover on 3 qubits: success probability sin²((2k+1)θ) with sin²θ = M/N ([BBHT, quant-ph/9605034](https://arxiv.org/abs/quant-ph/9605034)), so 121/128 after k = 2 iterations, and a third iteration over-rotates.

```python
import numpy as np
from functools import reduce

n, marked = 3, 5                       # N = 8, one marked item |101>
N = 2**n
H1 = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
Hn = reduce(np.kron, [H1] * n)
oracle = np.eye(N); oracle[marked, marked] = -1
s = Hn @ np.eye(N)[0]
diffusion = 2 * np.outer(s, s) - np.eye(N)
psi = s.copy()
probs = []
for k in range(1, 4):
    psi = diffusion @ oracle @ psi
    probs.append(float(abs(psi[marked])**2))
theta = np.arcsin(1 / np.sqrt(N))
assert np.allclose(probs, [np.sin((2*k + 1) * theta)**2 for k in (1, 2, 3)])
assert np.isclose(probs[1], 121/128)        # k = 2 = floor(pi/4 * sqrt(8)) iterations
assert probs[2] < probs[1]                  # over-rotation: a third iteration hurts
print([round(p, 6) for p in probs])         # [0.78125, 0.945312, 0.330078]
```

QFT: unitary, order 4, sign convention opposite to `numpy.fft.fft`, and the textbook circuit without final swaps outputs the bit-reversed transform.

```python
import numpy as np

def qft(n):
    N = 2**n
    j, k = np.meshgrid(np.arange(N), np.arange(N), indexing="ij")
    return np.exp(2j * np.pi * j * k / N) / np.sqrt(N)

F = qft(3)
assert np.allclose(F.conj().T @ F, np.eye(8))                 # unitary
assert np.allclose(np.linalg.matrix_power(F, 4), np.eye(8))   # F^4 = I
x = np.random.default_rng(1).normal(size=8) + 0j
# QFT uses e^{+2 pi i jk/N}: it is sqrt(N) * numpy's ifft, not fft
assert np.allclose(F @ x, np.sqrt(8) * np.fft.ifft(x))
assert not np.allclose(F @ x, np.fft.fft(x) / np.sqrt(8))
def bit_reverse(n):
    N = 2**n
    P = np.zeros((N, N))
    for i in range(N):
        P[int(format(i, f"0{n}b")[::-1], 2), i] = 1
    return P
R = bit_reverse(3)
assert not np.allclose(R @ F, F) and np.allclose(R @ R, np.eye(8))
print("QFT checks passed")
```

Global phase and ordering: compare unitaries up to phase, but never drop a phase from a gate that will later be controlled.

```python
import numpy as np

def equal_up_to_phase(U, V, tol=1e-10):
    i = np.unravel_index(np.argmax(np.abs(V)), V.shape)
    if abs(U[i]) < tol: return False
    phase = U[i] / V[i]
    return np.isclose(abs(phase), 1) and np.allclose(U, phase * V, atol=tol)

Z = np.diag([1, -1]).astype(complex)
RZ = lambda t: np.diag([np.exp(-1j*t/2), np.exp(1j*t/2)])
assert not np.allclose(Z, RZ(np.pi)) and equal_up_to_phase(Z, RZ(np.pi))
# the global phase of RZ(pi) becomes relative once the gate is controlled
CZ = np.diag([1, 1, 1, -1]).astype(complex)
CRZ = np.block([[np.eye(2), np.zeros((2, 2))], [np.zeros((2, 2)), RZ(np.pi)]])
assert not equal_up_to_phase(CZ, CRZ)
# np.kron(A, B) puts A on the most significant bit
X = np.array([[0, 1], [1, 0]]); I = np.eye(2); e0 = np.array([1, 0])
assert np.flatnonzero(np.kron(X, I) @ np.kron(e0, e0))[0] == 2   # |10>
print("phase and ordering checks passed")
```

These scale to about n = 12 as dense matrices; beyond that apply gates to the state vector instead of building 4^n unitaries.

## Library recipes (run 2026-12-09 in a fresh venv: qiskit 2.6.3, cirq-core 1.7.0, stim 1.16.0)

```python fragment
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector, Operator
from qiskit.circuit.library import QFTGate
qc = QuantumCircuit(2); qc.x(0)
Statevector(qc).probabilities_dict()            # {'01': 1.0}: qubit 0 is the RIGHTMOST bit
a = QuantumCircuit(1); a.z(0); b = QuantumCircuit(1); b.rz(np.pi, 0)
Operator(a) == Operator(b), Operator(a).equiv(Operator(b))   # (False, True)
Operator(QFTGate(3)).data                       # equals the e^{+2 pi i jk/N}/sqrt(8) matrix above
```

```python fragment
import cirq
q = cirq.LineQubit.range(2)
c = cirq.Circuit(cirq.X(q[0]))
len(cirq.Simulator().simulate(c).final_state_vector)                  # 2: q[1] silently dropped
cirq.Simulator().simulate(c, qubit_order=q).final_state_vector        # index 2 = |10>: big-endian
```

```python fragment
import stim
c = stim.Circuit.generated("surface_code:rotated_memory_z", distance=5, rounds=5,
                           after_clifford_depolarization=1e-3)
c.num_qubits, c.num_detectors                   # 64, 120
len(c.shortest_graphlike_error())               # 5: circuit-level graphlike distance
c.detector_error_model(decompose_errors=True).num_errors   # 1953
c.compile_detector_sampler().sample(shots=1000).shape      # (1000, 120)
```

stim tracks the inverse tableau and analysed a distance-100 surface-code circuit (20,000 qubits, 8 million gates) in 15 s before sampling at about 1 kHz ([Gidney, arXiv:2103.02202](https://arxiv.org/abs/2103.02202)). Decode its detector samples with a matching decoder (PyMatching; not run here) to get logical error rates; the detector error model is the certificate of what noise was simulated.

## Common errors

| Error | Symptom | Fix |
|---|---|---|
| Endianness | Qiskit prints qubit 0 rightmost; Cirq and `np.kron(q0, q1, ...)` put qubit 0 leftmost; QPE/QFT outputs read reversed | Fix the convention in one helper; test with X on qubit 0 |
| Missing qubits | Cirq state vector shorter than expected | Pass `qubit_order` |
| Global phase | `==` fails on equivalent gates (RZ(π) vs Z; Qiskit `Operator ==` compares matrix entries within its default tolerance, rtol 10⁻⁵, global phase included) | Compare up to phase; but keep phases of gates you will control |
| QFT sign | Off by conjugation against `numpy.fft.fft` | QFT ↔ √N·`ifft` |
| Measurement basis | Expectation of X or Y read from Z-basis counts | Rotate before measuring: H for X; S† then H for Y (checked: \|+i⟩ → \|0⟩ in Qiskit); Pauli-string order follows the library's endianness |
| Shot noise read as signal | Sampled frequencies differ from probabilities by ~1/√shots | Use exact `Statevector` probabilities for verification, shots only for hardware-like data |
| Oracle cost omitted | Query count reported as gate count | Synthesize the oracle and count T/Toffoli (Qualtran, `error-correction-and-resources.md`) |
