---
name: math-provable-security
description: "Referee a cryptographic definition, reduction, or protocol proof: identify the game actually proved, check its concrete loss, and separate a failed inference from a broken construction."
license: MIT
metadata:
  author: AeonDave
---

# Provable security

| Claim | Definition to freeze | Proof to inspect | First discriminating check | Load |
|---|---|---|---|---|
| “CCA secure”, “unforgeable”, “authentic” | Oracle timing, excluded queries, winning tuple | Simulation of each legal oracle, including rejection | Is a fresh encoding of an old answer a win? Is the key fixed by the challenger or chosen by the adversary? | [Games and separations](references/definitions.md) |
| “128 bits by reduction” | Time, queries, success convention, users, challenges | Rewrite the theorem with the **scheme advantage on the left** | Evaluate the additive floor first; a larger hardness parameter need not lower it. | [Loss ledger](references/reductions.md) |
| “The proof was broken” | Exact version, quantified adversary, advertised conclusion | Identify the first invalid implication and the replacement result | Is there a separating oracle, a counterexample to a lemma, or a violation of the final game? These are different findings. | [Failure calibration](references/failures.md) |
| “Proof of knowledge”, “ZK after Fiat–Shamir” | Language vs relation, verifier class, setup and extraction interface | Extractor's transcript tree; simulator's view including auxiliary input | Soundness on false statements says nothing on a language containing every public input. | [Interaction and composition](references/interactive.md) |
| “Formally verified” | Exact lemma/query, primitive axioms and modeled program | Replay artifact at its revision; compare events and semantics to the claim | Does the adversary manipulate byte strings, algebraic terms or encodings? Is the program extracted from the model, imported into it, or neither? | [Tool evidence](references/tools.md) |

**Trust flags.** A reduction proves an implication, not the hardness premise. A random-oracle result assumes access to a sampled function, not merely collision resistance; a ROM, QROM, GGM or AGM theorem is conditional on that model. EasyCrypt, SSProve and CryptoVerif retain the game’s primitive assumptions; an EasyCrypt result is also relative to every `axiom`/`admit` and to the Why3+SMT backend behind each `smt` step. Squirrel uses symbolic syntax with computational semantics; ProVerif and Tamarin prove properties of a term model, not bounds in seconds and queries. ProVerif's `is true` is a proof for the model, `is false` a real trace, `cannot be proved` unknown; a Tamarin lemma without an `exists-trace` companion can hold vacuously. hax translation and Jasmin extraction produce models, not proofs of the desired security game. No solver flag strengthens any of these model boundaries.

**Bounds to check before reading the proof** (sources and hypotheses in the references):

- Forking, Bellare–Neven Lemma 1: `frk ≥ a(a/q − 1/h)`, quadratic in the success `a` and empty for `a ≤ q/h`; for Schnorr the `q_H` loss is unavoidable for algebraic reductions under OMDL ([Loss ledger](references/reductions.md)).
- Fiat–Shamir in the ROM: knowledge error `(Q+1)κ` only for `(k_1,…,k_μ)`-special-sound protocols, `(Q+1)^μ` in general, with a factor `Q^μ/μ^(t+μ)` attained by `t`-fold parallel repetitions ([Interaction](references/interactive.md)).
- QROM: semi-classical O2H `2√((d+1)P_find)`, original O2H `2d√P_guess`, single-point measure-and-reprogram `(2q+1)²`; FO with explicit rejection `(2q_H′+q_H)√Adv_OW-PCA` against the ROM floor `q_G δ + q_V 2^(−γ)` ([Loss ledger](references/reductions.md)).

**Referee's deliverable.** Return the two experiments (who chooses keys, setup and coins), resource vector, displayed inequality, first disputed transition and smallest witness or missing lemma. For a positive proof give the simulator's answers on both sides of that transition. For a negative report distinguish “no proof by this reduction” from “no such reduction in this class” and from “scheme fails this game.”

Use `math-public-key-cryptanalysis`, `math-lattice-cryptanalysis`, `math-symmetric-cryptanalysis`, `math-elliptic-curve-cryptography` or `math-post-quantum-cryptography` to price the underlying problem; `math-computational-complexity` for complexity-class separations; `math-probability-theory` for a concentration inequality rather than a cryptographic game.
