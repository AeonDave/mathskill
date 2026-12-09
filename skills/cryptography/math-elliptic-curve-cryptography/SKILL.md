---
name: math-elliptic-curve-cryptography
description: "Assess finite-field curve groups used in cryptography: certify parameters, price an elliptic or Jacobian discrete logarithm, check pairing inputs, or distinguish an isogeny problem from a broken protocol."
license: MIT
metadata:
  author: AeonDave
---

# Elliptic-curve cryptography

Identify the field **and** the group: write `q, E, P, r=ord(P), h=#E(F_q)/r`. A 381-bit field, a 255-bit subgroup and a degree-12 transfer describe the *same* BLS12-381 instance. For a Jacobian use the divisor class and its order, not the number of rational points of the curve.

| Property or information | Attack or check | Exact condition | Cost or distinguishing quantity |
|---|---|---|---|
| Advertised order `hr` | [Hasse certificate](references/assessment.md) | `r` proved prime, `P≠0`, `rP=0`, unique multiple of `r` in the Hasse interval | One scalar multiplication after proving `r`; no SEA required |
| Smooth part of point order | [Pohlig–Hellman](references/ecdlp.md) | Factor **ord(P)**, not `q−1` | For `ℓ^e`, `e` logs of order `ℓ`; only a residue until all factors covered |
| No extra information / known scalar interval | [Rho / kangaroo](references/ecdlp.md) | Prime order `r` / certified interval of width `w<r` | Ideal negation rho `0.886√r` additions; kangaroo order `√w`, not `√r` |
| Trace one / small embedding degree | [Additive / multiplicative transfer](references/ecdlp.md) | `#E(F_p)=p` / `r≠char(F_q)`, `k=ord_r(q)`, nontrivial pairing | Polynomial in `log p` / price the DLP in `F_(q^k)*` |
| Extension field or genus ≥3 | [Descent or index calculus](references/ecdlp.md) | A usable subfield decomposition or a low-cost divisor-class relation problem | Price the resulting genus and field; `√r` can overstate security |
| Received coordinates, cofactor >1, or x-only input | [Validation](references/ecdlp.md) | Full-point and ladder interfaces have different domains | Equation test then subgroup test; for a ladder count **both** orders |
| Powers `g^(α^i)`, i≤d, published (q-SDH, KZG setup) | [Cheon](references/pairings.md) | `d` divides `r−1` (or `r+1`) | `√(r/d)+√d` (resp. `√(r/d)+d`) group operations times `log r`, not `√r` |
| Pairing-based protocol | [Source and target tests](references/pairings.md) | Correct Frobenius eigenspaces and nondegenerate reduced pairing | Minimum of source rho and target field sieve, including tower structure |
| Isogeny between given endpoints | [Identify auxiliary data](references/isogenies.md) | Endpoint alone, known kernel, oriented ideal, and images of a torsion basis are four different inputs | Known prime-order kernel: Õ(√ℓ) evaluation; SIDH polynomial-time result is **not** endpoint-only |

## Trust flags

- Fresh Sage `E.cardinality(algorithm='pari')` uses PARI `ellcard`; calling both is not independent. An exact finite-field count need not come with a portable proof. `P.order()` is the point order, `E.order()` the group size. Neither reading a cached order after `set_order` nor testing a purported group order on a few random points certifies it ([Sage: cardinality](https://doc.sagemath.org/html/en/reference/arithmetic_curves/sage/schemes/elliptic_curves/ell_finite_field.html), [point order](https://doc.sagemath.org/html/en/reference/arithmetic_curves/sage/schemes/elliptic_curves/ell_point.html)).
- [PARI `ellsea(E,1)`](https://pari.math.u-bordeaux.fr/dochtml/html-stable/Elliptic_curves.html#ellsea) returns **0** as soon as it meets a small prime factor of the order (the flag is ignored for q≤523); a nonzero result is a count, not a prime proof. Use `isprime(r)`, not `ispseudoprime(r)`; in Sage pin [`ZZ(r).is_prime(proof=True)`](https://doc.sagemath.org/html/en/reference/rings_standard/sage/rings/integer.html#sage.rings.integer.Integer.is_prime) rather than inheriting the global arithmetic proof setting. Magma [`Order(E)`](https://docs.magma-maths.org/v2.30-1/ArithmeticGeometry/EllipticCurvesOverFiniteFields/ff_curves-group_points.html) counts points; [`IsPrime(r : Proof := true)`](https://docs.magma-maths.org/v2.30-1/BasicRings/Integers/prime.html) proves (default); `IsProbablePrime` is not that check.
- Sage [`discrete_log(Q,P,ord=r,operation='+')`](https://doc.sagemath.org/html/en/reference/groups/sage/groups/generic.html) takes target first; `ord` can be a multiple of the order. The returned integer is an exact witness once `s*P == Q` is checked. `P.padic_elliptic_logarithm(Q,p)` does not test `#E(F_p)=p`: on a 103-point curve over F_101, Sage 10.10 returned 24 for `Q=37P` without an error. A randomized walk's expected runtime is not a bound on a failed run; a witness does not certify uniqueness in a claimed interval without checking its length against `ord(P)`.

## Load on demand

- [Assessment](references/assessment.md): audit an unfamiliar curve, twist, CM discriminant, subfield or SafeCurves verdict.
- [Parameter certificates](references/parameters.md): reproduce seven named groups, base-point orders, embedding degrees and quadratic-twist checks in Sage.
- [ECDLP and input checks](references/ecdlp.md): choose between generic and field-specific methods, run a Smart, MOV or invalid-curve recovery, or check a cofactor/validation argument.
- [Records and frontier](references/records.md): before calling a computation a record, quoting a quantum resource estimate, or citing the conditional `2^o(b)` prime-field claims of late 2026.
- [Pairings](references/pairings.md): price a curve family after exTNFS, select or verify a pairing or hash-to-curve suite.
- [Isogenies](references/isogenies.md): construct a quotient, distinguish graphs and actions, or evaluate which security reduction or break applies.

Use `math-arithmetic-geometry` for curves over Q and descent there; `math-lattice-cryptanalysis` for biased signing nonces; `math-public-key-cryptanalysis` for finite-field DH/RSA; `math-number-theory` for integer factor and primality certificates; `math-post-quantum-cryptography` for cross-family scheme and standards comparisons.
