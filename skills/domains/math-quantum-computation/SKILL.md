---
name: math-quantum-computation
description: "Decide what a quantum algorithm, error-correcting scheme or resource estimate actually proves: speedup statements and their input models, dequantization, BQP relations, advantage claims and their classical rebuttals, fault-tolerance overheads, and exact verification of small circuits with numpy, Qiskit, Cirq or stim."
license: MIT
metadata:
  author: AeonDave
---

# Quantum Computation

## Triage by question

| Question | Framework | What is proved, and where it stops | Tool | Load |
|---|---|---|---|---|
| Superpolynomial speedup for an algebraic problem | Abelian hidden subgroup (order finding, phase estimation) | Abelian HSP: polynomial time. Dihedral: only exp(C√log N) (Kuperberg). Symmetric group: coset-state approaches provably weak | numpy for small QFT checks | algorithms |
| Unstructured search, counting, mean estimation | Amplitude amplification and estimation | Quadratic, optimal (BBBV, Zalka); no better parallelization than splitting the space | numpy statevector | algorithms |
| Linear systems, ML, "exponential" linear algebra | HHL, QSVT, block encodings | Exponential only in a state-in/state-out model with fast state preparation and κ, s small; low-rank QRAM-model claims are dequantized | — | algorithms |
| Hamiltonian simulation | Product formulas, qubitization, QSVT | O(t + log 1/ε) queries for block-encoded H (Low–Chuang); Trotter bounds via commutators | Qiskit/Cirq for small checks | algorithms |
| Variational (VQE, QAOA, QNN) | Hybrid loop | Heuristic; training NP-hard; barren plateaus; plateau-free often means classically simulable | — | algorithms |
| Is BQP ⊄ X, is a class separated | Oracle results vs unconditional | Only oracle separations (BQP ⊄ PH relative to an oracle); BQP ⊆ PP unconditionally | `math-computational-complexity` | algorithms |
| "Quantum advantage" experiment | Sampling or simulation task + best classical spoof | Sycamore 2019, Jiuzhang 2020, IBM 2023, D-Wave 2024 each drew a classical simulation; date both | — | algorithms |
| Logical error rate, threshold, overhead | Stabilizer codes, threshold theorem, surface code, qLDPC | Theorem needs local, weakly correlated noise and fresh ancillas; constants come from simulation | stim | error-correction |
| Qubits and runtime for a target algorithm | Logical counts → T/CCZ factories → code distance → physical | Estimate under named hardware assumptions, not a bound | Azure QRE (`qsharp`), Qualtran | error-correction |
| Check a circuit, code or identity exactly | State vector, stabilizer tableau, tensor network | Exact for small n; Clifford circuits any n (Gottesman–Knill) | numpy, Qiskit, Cirq, stim | computation |

Siblings, optional: `math-public-key-cryptanalysis` (Shor cost for RSA/ECC sizes), `math-post-quantum-cryptography` (Grover and quantum estimates per scheme, NIST categories), `math-computational-complexity` (class definitions, QMA, MIP*), `math-coding-theory` (classical and quantum LDPC families), `math-linear-algebra`, `math-functional-analysis` (operator algebras, Tsirelson).

## Trust flags

- **Oracle versus explicit.** BBBV, glued trees and Raz–Tal separations are query statements relative to an oracle; they say nothing about an explicit function. An exponential query separation with an exponential-time quantum algorithm (Ettinger–Høyer–Knill for general HSP) is not a fast algorithm.
- **Dequantization.** A claimed exponential speedup on classical data in a QRAM / ℓ²-sampling input model is suspect: Tang 2018 and Chia et al. 2019 give classical algorithms polynomially slower for low-rank QSVT, Bakshi–Tang 2023 shrink the polynomial. Survivors need high rank, sparse well-conditioned structure, or quantum input.
- **HHL fine print** (Aaronson): loading b, applying e^{-iAt}, condition number κ and reading out x each can erase the speedup; the output is a state |x⟩, not x.
- **Asymptotic versus estimated.** A quadratic speedup does not survive early surface-code overheads (Babbush et al. 2020); a resource estimate is a function of physical error rate, cycle time, code, decoder and connectivity, and changes by orders of magnitude between papers (RSA-2048: 2×10⁷ qubits in 2019, <10⁶ in 2025; `math-public-key-cryptanalysis`). Quote the assumptions with the number.
- **Advantage claims are dated.** Sycamore 2019 was sampled classically in 2021 (one tensor-network contraction, fidelity ≈ 0.0037, 15 h on 512 GPUs); IBM's June 2023 utility experiment drew two classical simulations within two weeks, D-Wave's 2024 claim two in March 2025. Search for the rebuttal of any current claim.
- **Simulation limits.** A dense state vector holds 2^n complex amplitudes, 16 TiB at n = 40 in complex128; stabilizer simulation is exact only for Clifford circuits plus Pauli noise, costing about 2^{0.23t}–2^{0.5t} with t T-gates (Bravyi–Gosset); tensor networks depend on treewidth or entanglement, not qubit count.
- **Conventions.** Qiskit is little-endian (qubit 0 is the rightmost bit); Cirq is big-endian and silently drops qubits absent from the circuit unless `qubit_order` is passed. `Operator ==` in Qiskit is false up to global phase; use `.equiv`.
- **Quantum estimators.** Azure QRE output for a 3-qubit, 100-CCZ toy is 167,464 physical qubits, 98% of them T factories: a small program is dominated by fixed factory cost, so scale estimates are not linear in logical size.

## Load on demand

- Load [algorithms-and-complexity.md](references/algorithms-and-complexity.md) when stating a speedup, its input model or optimality, checking dequantization, citing a BQP relation, or assessing an advantage experiment and its rebuttal.
- Load [error-correction-and-resources.md](references/error-correction-and-resources.md) when using stabilizer codes, the threshold theorem, surface or qLDPC overheads, magic states, or running or reading a resource estimate.
- Load [computation-and-verification.md](references/computation-and-verification.md) when simulating or verifying a circuit, choosing a simulator, or debugging endianness, phase or basis errors.
