# Hash functions and MACs: generic bounds, iterated-hash shortfalls, collision techniques, MD5 and SHA-1 records

Reduced-round results on SHA-2, SHA-3 and Ascon are in `frontier-and-quantum.md`. Security proofs of modes and MAC constructions belong to `math-provable-security`.

## Generic costs: ideal function versus iterated construction

| Goal | Ideal n-bit function | Merkle–Damgård with n-bit chaining value | Source |
|---|---|---|---|
| Collision | 2^(n/2) | 2^(n/2) | birthday bound |
| r-collision | about 2^(n(r−1)/r) | about log₂(r)·2^(n/2) | [Joux, CRYPTO 2004](https://doi.org/10.1007/978-3-540-28628-8_19) |
| H1‖H2 with n-bit outputs | about 2^n queries for one collision | Not much above 2^(n/2): build a 2^(n/2)-multicollision in the iterated one, search it for a collision in the other | [Joux](https://doi.org/10.1007/978-3-540-28628-8_19) |
| Second preimage of a 2^k-block message | 2^n | k·2^(n/2+1) + 2^(n−k+1); SHA-1 with a 2^60-byte message: 2^106 | [Kelsey–Schneier](https://eprint.iacr.org/2004/304) |
| Commit to a digest, later produce a message with any given prefix (herding, "Nostradamus") | 2^n | Online link about 2^(n−k) for width 2^k. The 160-bit example (59-block suffix, 2^108 total) is the original estimate, not a verified runtime | [Kelsey–Kohno, Table 1](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=150629); [Blackburn–Stinson–Upadhyay](https://eprint.iacr.org/2010/030) find a missing √k factor in the original diamond's hash-call count |
| H(key ‖ message) as a MAC | No length extension; tag guessing and key search still apply | Length extension when the full chaining value is exposed and the padded prefix length is known or guessed | construction property |

- For the long-message and multicollision rows, distinguish chaining width from digest length. Truncation does not remove birthday collisions on the digest; it hides part of the state needed for direct length extension. SHA-256 and SHA-512 expose the entire final chaining value.
- A sponge's preimage security is not min(2^n, 2^(c/2)). [Lefevre–Mennink (CRYPTO 2022), abstract](https://eprint.iacr.org/2022/734) give 2^192 **generic** preimage security for Ascon-Hash in the ideal-permutation model, not a proof about its concrete permutation.
- **Collision flavours are not interchangeable.** Identical-prefix: both messages share a prefix the attacker picks, then differ in attacker-computed blocks. Chosen-prefix: two arbitrary different prefixes are brought to a collision; this permits signature transfer if the two signed encodings can be made to contain those prefixes and collision suffixes. Semi-free-start uses one attacker-chosen chaining input for both blocks; free-start allows two: they attack the compression function and invalidate a proof assumption, and they are not hash collisions. Pseudo-preimages stand to preimages in the same relation.

## MACs

- A hash-based MAC with an ℓ-bit state has an existential forgery at 2^(ℓ/2) queries by internal collisions. Beyond that point the folklore "state recovery costs 2^ℓ" is false: distinguishing-H and state recovery cost Õ(2^(ℓ/2)) with messages as long as 2^(ℓ/2) blocks (§§4–5); for messages limited to 2^s blocks, s≤ℓ/4, their §6 algorithm costs O(2^(ℓ−s)). For improved bounded-length trade-offs see [Dinur–Leurent, CRYPTO 2014](https://who.rocq.inria.fr/Gaetan.Leurent/files/HMAC_CR14.pdf). HMAC with a checksum-based hash (GOST) loses its key in Õ(2^(3ℓ/4)) ([Leurent–Peyrin–Wang, ASIACRYPT 2013](https://eprint.iacr.org/2014/406)).
- A collision on the unkeyed hash is not a forgery on HMAC: the attacker does not know the keyed chaining values. Which compression-function property the HMAC proof needs is owned by `math-provable-security`.
- With superposition queries CBC-MAC, PMAC and GMAC are forged with O(n) queries (`frontier-and-quantum.md`).

## How dedicated collision attacks work

1. **Differential in the attacker's hands.** There is no key, so the message is chosen to satisfy the conditions of a characteristic deterministically in the early steps (message modification) and probabilistically afterwards. Wang's attacks use modular instead of XOR differences: MD5 collisions in 15 to 60 minutes in 2005 ([Wang–Yu](https://doi.org/10.1007/11426639_2)), full SHA-1 below 2^69 ([Wang–Yin–Yu](https://doi.org/10.1007/11535218_2)).
2. **Extending the controlled part.** Neutral bits leave the differences of the first 15 to 20 rounds of SHA-0 intact ([Biham–Chen](https://doi.org/10.1007/978-3-540-28628-8_18)); boomerangs act as stronger neutral bits and lowered the SHA-1 cost ([Joux–Peyrin](https://doi.org/10.1007/978-3-540-74143-5_14)).
3. **The probabilistic part is not a product.** Local collisions in SHA-1 are dependent; products of their probabilities were heuristic. Joint local-collision analysis computes the exact maximum success probability and the minimal message conditions ([Stevens, EUROCRYPT 2013](https://doi.org/10.1007/978-3-642-38348-9_15)). This is the hash-function form of the independence failures in `statistical-attacks.md`.
4. **Two-block structure.** A first block reaches a chaining value that makes a semi-free-start or near-collision in the second block usable. SHA-2 records follow this pattern: the 31-step SHA-256 collision converts a semi-free-start collision ([Mendel–Nad–Schläffer](https://eprint.iacr.org/2015/350)).
5. **Search is automated.** Signed differential characteristics for SHA-2 are found with SAT/SMT ([Li–Liu–Wang, EUROCRYPT 2024](https://eprint.iacr.org/2024/349)); local collisions in the message expansion are searched automatically in the 37-step SHA-256 attack ([Zhang et al., EUROCRYPT 2026](https://eprint.iacr.org/2026/232)). Meet-in-the-middle preimage searches are MILP models (`structural-attacks.md`).
6. **Chosen-prefix** = birthday search to a set of manageable chaining differences, then a sequence of near-collision blocks that cancels the difference ([Stevens et al.](https://eprint.iacr.org/2009/111); [Leurent–Peyrin](https://eprint.iacr.org/2019/459)).

The certificate of a collision attack is the colliding pair. Demand it for any "practical" claim; a complexity estimate without a pair is an estimate.

## MD5 and SHA-1 records (cost in compression-function calls)

| Function | Attack | Cost | Year, source |
|---|---|---|---|
| MD5 | Identical-prefix collision | about 2^16 | 2009, [Stevens et al.](https://eprint.iacr.org/2009/111) |
| MD5 | Single-block collision from the standard IV | 2^49.8 | 2012, [Stevens](https://eprint.iacr.org/2012/040) |
| MD5 | Chosen-prefix collision, three near-collision blocks (rogue CA certificate) | about 2^49; 2^39.1 with nine near-collision blocks ([Leurent–Peyrin, Table 1](https://eprint.iacr.org/2019/459)) | 2009, [Stevens et al.](https://eprint.iacr.org/2009/111) |
| MD5 | Preimage | Full 64 steps: theoretical preimage 2^122.4, not the pseudo-preimage cost 2^114.9 | [Guo et al., EUROCRYPT 2026, Table 1](https://eprint.iacr.org/2026/353) |
| SHA-1 | Collision, theory | below 2^69 | 2005, [Wang–Yin–Yu](https://doi.org/10.1007/11535218_2) |
| SHA-1 | First collision (SHAttered), identical-prefix | 2^63.1; about 6500 CPU-years and 100 GPU-years | 2017, [Stevens et al.](https://eprint.iacr.org/2017/190) |
| SHA-1 | Chosen-prefix collision, theory | 2^66.9 to 2^69.4 depending on near-collision block cost assumptions | 2019, [Leurent–Peyrin](https://eprint.iacr.org/2019/459) |
| SHA-1 | First chosen-prefix collision; identical-prefix improved | 2^63.4 and 2^61.2 on a GTX 970; estimated rental cost 45k and 11k USD; the run took two months on 900 GTX 1060 and cost 75k USD | 2020, [Leurent–Peyrin](https://eprint.iacr.org/2020/014) |

- MD5 and SHA-1 are therefore broken for every use that needs collision resistance, including chosen-prefix scenarios. No preimage attack on either is practical. The dollar figures are historical (literature checked 2026-12-09), not current hardware prices.
- Tools. [HashClash](https://github.com/cr-marcstevens/hashclash): `scripts/cpc.sh prefix1 prefix2` for MD5 chosen-prefix, `scripts/generic_ipc.sh prefix.txt` for identical-prefix, `scripts/textcoll.sh` for text collisions (README; not run here; latest default-branch commit May 2025 at the 2026-12-09 check). [sha1collisiondetection](https://github.com/cr-marcstevens/sha1collisiondetection) detects files produced by known SHA-1 collision attacks (the top 32 disturbance vectors) with false-positive probability below 2^-90 at under twice the cost of SHA-1 (README); the idea is counter-cryptanalysis ([Stevens, CRYPTO 2013](https://doi.org/10.1007/978-3-642-40041-4_8)).

## A collision as a checkable certificate

```python
import hashlib
# Single-block MD5 collision published by Stevens (2012): two 64-byte messages that differ in two bits
m1 = bytes.fromhex("4dc968ff0ee35c209572d4777b721587d36fa7b21bdc56b74a3dc0783e7b9518"
                   "afbfa200a8284bf36e8e4b55b35f427593d849676da0d1555d8360fb5f07fea2")
m2 = bytearray(m1); m2[35] ^= 0x02; m2[55] ^= 0x80; m2 = bytes(m2)
md5 = lambda b: hashlib.md5(b).hexdigest()
assert m1 != m2 and md5(m1) == md5(m2) == "008ee33a9d58b51cfeb425b0959121c9"
# Merkle-Damgard: same length and same chaining value, so every common suffix keeps the collision
assert md5(m1 + b"any suffix") == md5(m2 + b"any suffix")
# This particular prepended prefix destroys the collision; there is no general prefix-extension rule
assert md5(b"prefix" + m1) != md5(b"prefix" + m2)
assert hashlib.sha1(m1).digest() != hashlib.sha1(m2).digest()
```

Equal final digests alone do not prove equal intermediate states. This pair collides **before** padding, as illustrated by the suffix test; it comes from [Stevens' page](https://marc-stevens.nl/research/md5-1block-collision/). The suffix property is why one identical-prefix collision yields unlimited colliding documents, and the prefix property is why a chosen-prefix attack is a different, costlier computation.
