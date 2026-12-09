---
name: math-symmetric-cryptanalysis
description: "Attack or assess block ciphers, permutations, stream ciphers, hash functions and MACs: choose the technique for a structure, test the assumptions behind a complexity estimate, model a trail search for MILP/SAT solvers, and compare a result with the published state of the art."
license: MIT
metadata:
  author: AeonDave
---

# Symmetric cryptanalysis

Compare results only at the same goal, oracle model, key class and round convention. Quote data, time and memory separately: bytes are not blocks, and additions are not encryptions.

## Triage

| Structure or observed property | Technique | The estimate is valid only if | Tool |
|---|---|---|---|
| S-box cipher, few active S-boxes over r rounds | Differential, linear | A round-product model applies; fixed-key behavior and the cluster/hull are checked separately | MILP/SAT trail search, then a reduced-round experiment |
| ARX | Differential, differential-linear, rotational-XOR | Shared operands/carries are accounted for; marginal probabilities need not multiply | SAT/SMT search; solution counting |
| Two good short trails, no long one | Boomerang, rectangle, sandwich; differential-linear | The middle rounds are evaluated exactly (BCT family, DLCT) | Tables, CP search |
| Probability-0 or correlation-0 propagation | Impossible differential, zero-correlation | The key-recovery filtering is counted correctly | CP search of full attacks |
| Low or slowly growing algebraic degree | Integral, division property, higher-order differential, cube | The propagation model is sound; a cube for key recovery must reveal key dependence | Division-property MILP/SAT, monomial prediction |
| Few key bits reach each half | Meet-in-the-middle, Demirci–Selçuk | The offline table is counted in time and memory | Autoguess, MITM models |
| Round keys differ by sparse constants; partial S-box layers | Invariant subspace, nonlinear invariant, subspace trail | The specified key class and constants preserve the proposed structure | Coset closure |
| Identical rounds; weak key schedule | Slide; related-key | Slide needs repeated keyed structure (one key suffices); related-key attacks need the stated key relations | — |
| Low-degree rounds over a large field (ZK/MPC designs) | Root finding, Gröbner bases, resultants | Solving degree and ideal degree are measured, not taken from a regularity heuristic | CAS via `math-algebraic-geometry` |
| LFSR with filter or combiner; small state | Fast correlation, annihilators, trade-offs, guess-and-determine | Keystream and precomputation fit the stated model | Sage `BooleanFunction` |
| Merkle–Damgård hash | Message modification, neutral bits; multicollision, long-message, herding | A colliding pair is shown, or dependent conditions are modelled | HashClash |
| Sponge hash or AEAD | Linearization, internal differentials, cube-like, MITM preimage | Rounds and capacity are those of the real instance | MILP models |

## Trust flags

- For a Markov differential characteristic, weight w predicts key-averaged probability 2^−w with independent uniform round keys. Attacks built on it were invalid for the real keys or constants: RECTANGLE, KNOT, Speck ([Beyne–Rijmen 2022](https://eprint.iacr.org/2022/837)); SKINNY, GIFT ([Peyrin–Tan 2022](https://eprint.iacr.org/2022/1734)).
- Solver answers: a word-level optimum bounds active S-boxes; a bit-level optimum bounds the encoded trail score, not differentials or hulls; UNSAT excludes cipher trails only if the encoding includes every relevant one. Certify UNSAT with a DRAT proof.
- Division property: "no trail" proves a balanced bit; "a trail exists" proves nothing unless the model counts trail parity (three-subset without unknown subset, monomial prediction).
- Sage `SBox.linear_approximation_table()` returns `absolute_bias` by default (#agree − 2^(n−1)); `linearity()` is the Walsh maximum, twice that entry, and correlation is Walsh/2^n.
- Biclique attacks on full AES (2^126.18) are accelerated exhaustive search. Related-key, chosen-key, free-start and superposition-query results do not transfer to single-key, collision or classical-query security.
- Degree-of-regularity estimates for arithmetization-oriented permutations have failed repeatedly (Griffin, Arion, Anemoi; Poseidon's round analysis corrected in 2025).
- Frontier figures move: A 38-step SHA-256 pair and a 39-step estimate are different results. Quote year, venue and review status.
- CLAASP, CryptoSMT, Autoguess, S-box Analyzer, sboxU and HashClash invocations here are quoted from their documentation; solver certificates and checked examples are in the references.

## Load on demand

- Load [statistical-attacks.md](references/statistical-attacks.md) when a differential, linear, boomerang, impossible-differential or differential-linear estimate must be produced, audited or verified experimentally.
- Load [structural-attacks.md](references/structural-attacks.md) for integral and division-property distinguishers, meet-in-the-middle and Demirci–Selçuk attacks, invariant subspaces, slide and related-key attacks.
- Load [automated-search.md](references/automated-search.md) when writing or interpreting a MILP, SAT/SMT or CP model, computing S-box tables, or choosing a search tool.
- Load [algebraic-attacks.md](references/algebraic-attacks.md) for degree arguments, cube attacks, polynomial-system attacks on arithmetization-oriented designs, stream-cipher attacks and S-box or Boolean-function criteria.
- Load [hash-functions-and-macs.md](references/hash-functions-and-macs.md) for generic bounds on iterated hashes and MACs, collision-attack techniques, and the MD5 and SHA-1 records.
- Load [frontier-and-quantum.md](references/frontier-and-quantum.md) before stating the best known attack on AES, SHA-2, SHA-3, ChaCha or Ascon, or any quantum claim.

Siblings, optional: `math-provable-security` (modes, reductions, what a proof assumes), `math-algebraic-geometry` (Gröbner bases, FGLM, solvers), `math-post-quantum-cryptography` (quantum resource estimates, multivariate and hash-based schemes), `math-coding-theory` (decoding behind fast correlation attacks).
