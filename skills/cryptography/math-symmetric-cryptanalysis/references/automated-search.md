# Automated search: MILP, SAT/SMT and CP models, tools, and what a solver answer proves

## What the answer proves

| Solver output | Proves about the model | Does not prove about the cipher |
|---|---|---|
| Optimum w, word-level (truncated) model | No activity pattern with fewer than w active S-boxes satisfies the branch-number constraints | That a trail with w active S-boxes exists: instantiate it at bit level |
| Optimum weight w, bit-level model with exact DDT/LAT constraints | DDT: best modelled product probability is 2^-w. LAT: specify whether w scores absolute correlation or squared correlation | A bound on differentials or hulls (clustering), or on any fixed key (`statistical-attacks.md`) |
| UNSAT / infeasible | No solution of this encoding | Absence when the model is a restriction: a limited input-difference weight, a fixed position of the distinguisher, a subset of trails |
| Timeout with incumbent | Upper bound on the model optimum (a feasible assignment exists) | The lower bound: report the solver's best bound separately |
| Division-property model infeasible at e_i | Bit i balanced, if every gadget is sound | See `structural-attacks.md` for the positive direction |

A relaxation (more solutions than the cipher) gives valid lower bounds; a feasible restricted solution is only a candidate, not a key recovery or a fixed-key probability. Decide which one a model is before quoting it as a security argument. Certify UNSAT with a proof (below), and test the encoding of each component by exhaustive comparison with its table on small instances: a certified proof of a wrong encoding is still wrong.

## Modelling map

| Component | Encoding | Source and pitfall |
|---|---|---|
| Word-level XOR and linear layer with branch number B | Σ inputs + Σ outputs ≥ B·d, d ≥ each variable | [Mouha–Wang–Gu–Preneel](https://mouha.be/wp-content/uploads/milp.pdf); ignores cancellation and S-box detail |
| 4-bit S-box, bit level | Inequalities from the H-representation of the convex hull of valid (Δin, Δout): 327 for PRESENT, then a greedy subset | [Sun et al., §3.1–3.2](https://eprint.iacr.org/2013/676); check the subset excludes every invalid binary pattern; it need not describe the same real polytope |
| Smaller or larger S-boxes | Minimal subsets by MILP ([Sasaki–Todo](https://doi.org/10.1007/978-3-319-69284-5_11)); 8-bit S-boxes with probabilities ([Abdelkhalek et al.](https://doi.org/10.46586/tosc.v2017.i4.99-129)); a third of the earlier inequality count for the AES S-box ([Boura–Coggia](https://doi.org/10.46586/tosc.v2020.i3.327-361)) | Convex-hull and logical-condition methods become impractical above 5 bits ([Abdelkhalek et al., abstract](https://doi.org/10.46586/tosc.v2017.i4.99-129)) |
| ARX | One set of bit equations per addition, rotation and XOR, solved by SAT/SMT | [Mouha–Preneel](https://eprint.iacr.org/2013/328): weights of consecutive additions are not additive |
| Objective in SAT | Sequential-counter cardinality constraints plus Matsui bounding conditions, solved with CaDiCaL: full-round bounds for PRESENT, GIFT-64, RECTANGLE, LBlock, TWINE | [Sun–Wang–Wang](https://eprint.iacr.org/2021/213) |
| Division property | COPY, XOR, AND and S-box propagation as linear inequalities | [Xiang et al.](https://eprint.iacr.org/2016/857); exact compact S-box models in [Udovenko](https://eprint.iacr.org/2021/1285) |
| Boomerang middle rounds | Truncated MILP model, then CP instantiation with table lookups | [Delaune–Derbez–Vavrille](https://eprint.iacr.org/2021/020); Feistel: [Hadipour–Nageler–Eichlseder](https://eprint.iacr.org/2022/745) |
| Key recovery | Guess-and-determine over key-schedule relations (key bridging); whole attacks as one CP optimization | [Autoguess](https://eprint.iacr.org/2021/1529); [Hadipour–Sadeghi–Eichlseder](https://eprint.iacr.org/2022/1147); [Derbez–Fouque](https://eprint.iacr.org/2016/579) |

## S-box tables in pure Python

```python
S = [0xC, 5, 6, 0xB, 9, 0, 0xA, 0xD, 3, 0xE, 0xF, 8, 4, 7, 1, 2]       # PRESENT
N = 16
Si = [S.index(y) for y in range(N)]
dot = lambda a, x: bin(a & x).count("1") & 1

DDT = [[sum(S[x] ^ S[x ^ a] == b for x in range(N)) for b in range(N)] for a in range(N)]
W = [[sum((-1) ** (dot(a, x) ^ dot(b, S[x])) for x in range(N)) for b in range(N)] for a in range(N)]
BCT = [[sum(Si[S[x] ^ b] ^ Si[S[x ^ a] ^ b] == a for x in range(N)) for b in range(N)] for a in range(N)]
DLCT = [[sum((-1) ** dot(b, S[x] ^ S[x ^ a]) for x in range(N)) // 2 for b in range(N)] for a in range(N)]

nz = range(1, N)
assert max(DDT[a][b] for a in nz for b in range(N)) == 4          # differential uniformity
assert max(abs(W[a][b]) for a in range(N) for b in nz) == 8       # linearity (Walsh); correlation 8/16
assert max(BCT[a][b] for a in nz for b in nz) == 16               # boomerang uniformity: a free switch exists
assert all(BCT[a][b] >= DDT[a][b] for a in range(N) for b in range(N))
assert all(2 * DLCT[a][b] == sum(DDT[a][d] * (-1) ** dot(b, d) for d in range(N)) for a in range(N) for b in range(N))
assert not any(DDT[1 << i][1 << j] for i in range(4) for j in range(4))   # no 1-bit to 1-bit transition
```

Sage gives the same values and more (run in SageMath 10.10):

```sage
sage: from sage.crypto.sboxes import PRESENT as S, APN_6, sboxes
sage: S.differential_uniformity(), S.linearity(), S.nonlinearity(), S.boomerang_uniformity(), S.max_degree()
(4, 8, 4, 16, 3)
sage: L = S.linear_approximation_table(); L[0,0], max(abs(L[a,b]) for a in range(16) for b in range(1,16))
(8, 4)
sage: D = S.difference_distribution_table()
sage: P = Polyhedron(vertices=[tuple(ZZ(a).digits(2,padto=4)[::-1] + ZZ(b).digits(2,padto=4)[::-1]) for a in range(16) for b in range(16) if D[a,b]])
sage: len(P.inequalities())
327
sage: len(sboxes), len(S.cnf())
(288, 64)
```

- Convention trap: `linear_approximation_table()` defaults to `scale="absolute_bias"`, entries #agree − 2^(n−1). The entry 4 is correlation 1/2 and Walsh value 8. Other scales: `"bias"`, `"correlation"`, `"fourier_coefficient"`. `linearity()` is the Walsh maximum. Papers mix all four.
- `sage.crypto.sboxes` holds 288 named S-boxes. `SBox` also has `boomerang_connectivity_table`, `autocorrelation_table` (twice the DLCT), `linear_structures`, `is_apn`, `interpolation_polynomial`, `polynomials` and `cnf`.

## Minimum number of active S-boxes, checked against the published table

```python
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds

def aes_min_active_sboxes(R):
    """Word-level model: x[16r + 4col + row] = 1 iff that byte is active before SubBytes of round r."""
    nx, nd = 16 * R, 4 * (R - 1)
    x = lambda r, col, row: 16 * r + 4 * col + row
    rows, lower = [], []
    def add(coeffs, lo):
        v = np.zeros(nx + nd)
        for j, c in coeffs: v[j] += c
        rows.append(v); lower.append(lo)
    add([(j, 1) for j in range(16)], 1)                               # exclude the zero trail
    for r in range(R - 1):
        for col in range(4):
            d = nx + 4 * r + col
            cells = [x(r, (col + row) % 4, row) for row in range(4)]   # ShiftRows feeds column col
            cells += [x(r + 1, col, row) for row in range(4)]          # MixColumns output
            add([(j, 1) for j in cells] + [(d, -5)], 0)                # branch number 5
            for j in cells: add([(d, 1), (j, -1)], 0)
    res = milp(np.concatenate([np.ones(nx), np.zeros(nd)]), integrality=np.ones(nx + nd), bounds=Bounds(0, 1),
               constraints=LinearConstraint(np.array(rows), np.array(lower), np.inf))
    assert res.status == 0                                            # Optimal termination of floating-point MILP, not a proof log
    return round(res.fun)

assert [aes_min_active_sboxes(R) for R in range(1, 9)] == [1, 5, 9, 25, 26, 30, 34, 50]
```

These word-model lower bounds are Table 4 of [Mouha et al.](https://mouha.be/wp-content/uploads/milp.pdf) (1, 5, 9, 25, 26, 30, 34, 50, 51, 55, 59, 75, 76, 80 for 1 to 14 rounds). `scipy.optimize.milp` calls HiGHS; its optimal status is not an independently checkable lower-bound certificate. For bit-level models switch to OR-Tools CP-SAT, Gurobi or a SAT solver; the model generator is the reusable part.

**UNSAT with a certificate.** The same model as CNF with PySAT (`CardEnc.atleast(..., encoding=EncType.seqcounter)` guarded by ¬d for the branch number, `CardEnc.atmost` for the objective): 4 rounds with at most 25 active S-boxes is SAT, at most 24 is UNSAT (1216 variables, 2429 clauses). Proof logged by CaDiCaL 3.1.0 and checked by drat-trim:

```sh
$ cadical -q aes4_le24.cnf proof.drat
s UNSATISFIABLE
$ drat-trim aes4_le24.cnf proof.drat
s VERIFIED
```

The proof certifies the CNF, not AES. Whether the CNF says "AES has no 4-round pattern with 24 active S-boxes" rests on the generator.

## Tools (repositories checked on 2026-12-09)

| Tool | Does | Invocation from its documentation | Status and trust |
|---|---|---|---|
| [CLAASP](https://github.com/Crypto-TII/claasp) | Cipher as a component graph; SAT, SMT, MILP, CP and algebraic models | `SatXorDifferentialModel(SpeckBlockCipher(number_of_rounds=5)).find_lowest_weight_xor_differential_trail()['total_weight']` gives `9.0` | [Release v3.2.0](https://github.com/Crypto-TII/claasp/releases/latest), January 2026; runs on SageMath; monomial prediction in [CLAASP-MP](https://eprint.iacr.org/2026/735) |
| [CryptoSMT](https://github.com/kste/cryptosmt) | SMT trail search and trail counting for many ARX and SPN primitives | `python3 cryptosmt.py --cipher simon --rounds 8 --wordsize 16` | Default branch updated March 2026; STP by default, `--bitwuzla`, `--boolector`; counting with CryptoMiniSat |
| [Autoguess](https://github.com/hadipourh/autoguess) | Minimum guess basis, key bridges | `python3 autoguess.py --inputfile ciphers/Example1/relationfile.txt --solver cp --maxsteps 5`; solvers `cp, milp, sat, smt, groebner, propagate` | Default branch updated April 2026 |
| [S-box Analyzer](https://github.com/hadipourh/sboxanalyzer) | Minimized CNF/MILP/CP constraints for DDT, LAT, DLCT, BCT, monomial-prediction and quasidifferential tables | `SboxAnalyzer(sb).minimized_diff_constraints()` returns `cnf, milp, cp` | Default branch updated October 2026; ESPRESSO minimization, so the constraint set is small, not guaranteed minimum |
| [sboxU](https://github.com/lpp-crypto/sboxU) | DDT, Walsh spectra, CCZ/affine equivalence, APN lists | `sage -pip install git+https://github.com/lpp-crypto/sboxU` | [Tag v2.1](https://github.com/lpp-crypto/sboxU/tags), October 2026; README cites testing with Sage 10.5 |
| [CASCADA](https://github.com/ranea/CASCADA) | Bit-vector SMT search for differential, linear, rotational-XOR, impossible and zero-correlation properties ([paper](https://eprint.iacr.org/2022/513)) | Python library | Last commit 2024 |
| [TAGADA](https://gitlab.limos.fr/iia_lulibral/tagada) | Two-step truncated-then-instantiated differential search with MiniZinc, Picat or Gurobi | Ruby/Rust/Java pipeline | Last commit October 2023; README says "under a hard refactoring process"; a boomerang extension is described in [2026/121](https://eprint.iacr.org/2026/121) |
| [zero](https://github.com/hadipourh/zero) / [zeroplus](https://github.com/hadipourh/zeroplus) | Full impossible-differential, zero-correlation and integral attacks by CP | Per-cipher model generators in Python | Last commits 2024 and 2025 |
| [divprop](https://github.com/hellman/divprop) | Exact compact division-property models | Python/C++ | Last commit 2024 |
| [PEIGEN](https://github.com/peigen-sboxes/PEIGEN) | S-box evaluation and implementation search | C++ | Last commit 2022 |

The tool-directory invocations are documentation examples, not runtime checks. Commit dates refer to the default branch, not a maintenance guarantee.

The AES experiment above times no other cipher or round count. For full-round SAT results on specific lightweight ciphers, see Sun–Wang–Wang above; do not infer optimality for a different encoding.
