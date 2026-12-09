# Which quantity limits the signature?

## Stateless hash trees: occupancy, not just digest length

[FIPS 205, Table 2 and §11](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.205.pdf) specifies twelve SLH-DSA sets: SHA2 or SHAKE, 128/192/256, small (`s`) or fast (`f`). The 128s and 128f sets both have 32-byte public keys and category 1 claims, but signatures of 7,856 vs 17,088 bytes. The message digest selects a FORS message, tree and leaf; `H_msg(R, PK.seed, PK.root, M)` is not the tree-node hash `H(PK.seed, ADRS, M₂)`. A collision for arbitrary unkeyed messages is not a signature forgery. Count targets per function: in the SHA2 sets of categories 3 and 5, `F` and `PRF` stay on truncated SHA-256 over a 22-byte compressed `ADRS`, while `H`, `T_l` and `H_msg` use SHA-512 (§11.2.2).

The Table 2 security claims allow at most **2^64 signatures per key**. Stateless does not mean unlimited: for these sets the bound is probabilistic, not a counter that prevents reusing a FORS key. Compare the **initial public draft** [SP 800-230](https://csrc.nist.gov/pubs/sp/800/230/ipd) (2026-04-13; comments closed 2026-06-12; no final version on 2026-12-09): six sets `SLH-DSA-{SHA2,SHAKE}-{128,192,256}-24` with a single tree (`d=1`), e.g. `(h,a,k)=(22,24,6)` at category 1, signatures of 3,856 / 7,752 / 14,944 bytes, and a strict limit of **2^24** signatures per signing key counted over every device sharing it. Do not mix that draft limit with the Table 2 sets.

**Compute the multi-target term that corresponds to the event.** In the ideal uniform-address model, after `Q` signatures the number `R` that hit the address selected by *one fresh digest* has distribution `Binomial(Q,2^−h)`. Conditional on `R=r`, the probability that all `k` requested indices are already revealed is `[1−(1−2^−a)^r]^k` for `k` independent FORS trees of `2^a` leaves. Average over **r**, not just its mean: rare heavily reused addresses matter. For 128s use `(h,a,k)=(63,12,14)`; for 128f use `(66,6,33)`. This is the subset-coverage term for one trial, not the whole adaptive EUF-CMA advantage ([SPHINCS+ submission authors, §4.1 and `qhitprob`/`forgeryprob`](https://eprint.iacr.org/2019/1086)). For `u` independent signing keys a union bound can sum per-key failure probabilities; it is not a license to give every target under a different address or seed to a single untweaked hash oracle for free.

Freezing `r` at its mean overstates 128s by 20 bits, and the draft category-1 set loses 33 bits when its 2^24 limit is exceeded 64-fold:

```python
from math import exp, log1p, log2

def fors_coverage(log2Q, h, a, k, rmax=4000):
    """Sum over r of Pr[Binomial(Q, 2^-h) = r] * (1 - (1 - 2^-a)^r)^k."""
    Q, p = 2**log2Q, 2.0**-h
    pr, X = exp(Q*log1p(-p)), 0.0            # Pr[R = 0]
    for r in range(1, rmax):
        pr *= (Q-r+1)/r * p/(1-p)
        X += pr * (1 - (1 - 2.0**-a)**r)**k
    return X

X = fors_coverage(64, 63, 12, 14)                 # 128s at the 2^64 limit
plug_in = (1 - (1 - 2.0**-12)**2)**14              # r frozen at Q/2^h = 2
assert round(log2(X), 1) == -133.7 and round(log2(plug_in), 1) == -154.0
assert round(log2(fors_coverage(64, 66, 6, 33)), 1) == -131.4    # 128f
assert round(log2(fors_coverage(24, 22, 24, 6)), 1) == -128.6    # draft 128-24
assert round(log2(fors_coverage(30, 22, 24, 6)), 1) == -95.9     # 64 times over the limit
```

**Which proof?** The 2020 gap was in the tight WOTS reasoning, not a collision or a demonstrated forgery. [Hülsing–Kudinov (2022), §7.2](https://eprint.iacr.org/2022/346) repair the SPHINCS+ reduction via multi-instance WOTS-TW with the signature query chosen **before** learning the public key. This weaker game suffices for signing tree roots; the recovered bound loses a factor `w` (here 16) relative to the old claim. It does not by itself prove EUF-CMA of standalone XMSS. [Barbosa et al., Security Theorem 3](https://eprint.iacr.org/2023/408) machine-check in EasyCrypt the additional randomized message-compression step for XMSS-TW, modeling that hash as a **classical** random oracle; the authors leave the QROM version undone. This is not a machine check of every FIPS implementation or a license to change the order of adversarial queries. [Kudinov–Wagner–Wambsgans (ePrint 2026/2626, abstract)](https://eprint.iacr.org/2026/2626) prove in Lean 4, in the ROM and without hardness assumptions, a tight 127-bit strong-unforgeability bound for SLH-DSA-128s; for XMSS with 128-bit digests the figure moves between 127 and 122 bits with the convention for counting the adversary's queries.

For tight numerical claims, check whether multi-target decisional second-preimage resistance (SM-DSPR) is being **assumed**. A [2026 SLH-DSA analysis](https://eprint.iacr.org/2026/632) instead bounds SM-openPRE/SM-PRE and charges the number of exposed targets (at most `Q·k` in the relevant term), not all possible targets. For example, writing `X` for the averaged FORS coverage above, `q_h` for offline hash queries and `n` for the byte length, the paper's classical asymptotic evaluation is `O(q_h·(Qk+w+7)/2^(8n) + q_h·X)`; it is not just `q_h/2^(8n)`. The authors report up to 18 classical or 9 quantum bits regained **against the loose bound**. This changes a reduction bound, not a standardized category. For QROM query access and reduction losses use `math-provable-security`.

## Stateful profiles: an availability failure is safer than rollback

[SP 800-208 (2020), §§4–6, 8](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-208.pdf) profiles LMS/HSS and XMSS/XMSS^MT, not SLH-DSA. A height-`h` single tree has exactly `2^h` one-time leaves. Below that limit one may still reuse a leaf: a restored VM or two independent writers can sign different messages at the same index. The order **durably retire index → release signature** is normative: §8.1 says the module “shall store the incremented leaf index value” (`q` in LMS, `idx` in XMSS, `idx_sig` in XMSS^MT) “in nonvolatile storage before exporting a signature value”, inside hardware validated at FIPS 140 Level 3 or higher physical security. Audit it across crashes, clones and backup restore. Losing an index costs capacity; releasing two signatures and then reconciling counters cannot undo reuse. Test a power cut on either side of the release, not just a monotone counter on clean shutdown.

[RFC 8391, XMSS](https://www.rfc-editor.org/rfc/rfc8391.html) (2018) and [RFC 8554, LMS §9.2](https://www.rfc-editor.org/rfc/rfc8554.html) (2019) are Informational RFCs, not blanket NIST approvals. SP 800-208 selects SHA-256/SHAKE256 with 192- or 256-bit outputs and requires key and signature generation inside hardware cryptographic modules that do not export secret keying material, **even encrypted**. A software signer can match test vectors without meeting that profile.

## In-the-head constructions: identify the relation AND the proof

Read [NIST IR 8610 §§3.5, 3.7, 3.10](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8610.pdf) together with the [dated round-three packages](https://csrc.nist.gov/projects/pqc-dig-sig/round-3-additional-signatures). As of 2026-12-09 these are candidates. Sharing a proof framework does not give the same hard problem:

| Candidate | What the signer proves | What an underlying-problem estimate omits |
|---|---|---|
| FAEST | AES relation (extended key, or plaintext for the Even–Mansour variant), QuickSilver checks with vector oblivious linear evaluation in the head | Cost of breaking commitments/PRGs and beating challenge soundness. A new commitment tree or constraint degree calls for the matching proof; IR 8610 notes new QROM analyses for the second-round revision. |
| MQOM | Knowledge of a solution to a random MQ system; not a hidden oil subspace | Threshold computation in the head uses Shamir shares; random MQ cost doesn't bound the Fiat–Shamir transformation. IR 8610 specifically calls for more analysis of the quantum proof. |
| SDitH | Knowledge of a syndrome-decoding witness for an unstructured code | The proof's arithmetic encoding and VOLE checks are separate from finding a low-weight vector. Don't import a BIKE decoder's failure probability into this signature. [ePrint 2026/3185](https://eprint.iacr.org/2026/3185) (2026-12) finds two ordering issues in the QROM proof of SDitH v3 and proves EUF-CMA only asymptotically, for a repaired family, in the QROM plus quantum ideal-cipher model. |

For a transcript estimate price the **cheaper** of producing a witness and fooling the transformed verifier. If an interactive round has error `ε`, `ε^t` concerns `t` independent repetitions under a valid repetition argument; it is not automatically a bound for an adversary searching many Fiat–Shamir challenges in the QROM. For differential/linear analysis of the primitive rather than the transcript, use `math-symmetric-cryptanalysis`.

**Isogenies (status checked 2026-12-09).** [Castryck–Decru (2022)](https://eprint.iacr.org/2022/975) exploit auxiliary torsion-point images in SIDH using Kani's reducibility criterion (Kani, Thm. 2.6); their reported SIKEp434 example took about ten minutes on one core. [IR 8545](https://nvlpubs.nist.gov/nistpubs/ir/2025/NIST.IR.8545.pdf) records SIKE's removal; the current additional-signatures roster still includes **SQIsign**, not SIDH. Do not transfer a recovery that needs torsion images to a scheme without them, or an abelian hidden-shift estimate to arbitrary supersingular isogeny paths. For the actual curve/group-action problems use `math-elliptic-curve-cryptography`.
