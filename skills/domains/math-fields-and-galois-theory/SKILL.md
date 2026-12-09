---
name: math-fields-and-galois-theory
description: "Compute and certify Galois groups, irreducibility and factorizations of polynomials, finite-field representations and point counts, and transcendence or non-elementarity claims, judging what each tool's answer actually proves."
license: MIT
metadata:
  author: AeonDave
---

# Fields and Galois Theory

## Triage by problem shape

| Shape | Machinery | Call | What the answer gives | Reference |
|---|---|---|---|---|
| Galois group over Q, degree ≤ 11 | Resolvents (Stauduhar) | PARI `polgalois(T)` (degrees 8–11 need galdata) | Group label nTk; numerically sensitive | galois |
| Galois group, degree ≥ 12 | Stauduhar with relative invariants | Sage `algorithm='gap'` (documented to 15), Magma `GaloisGroup` then `GaloisProof` | Magma default unproved | galois |
| Show G = S_n or A_n | Dedekind cycle types mod p + discriminant | `factormod`, `poldisc` | A proof once the witnessing cycle types are found | galois |
| Galois field: automorphisms, subfields | Galois descent | `galoisinit` (returns 0, not an error, when the field is not Galois; weakly super-solvable group needed by most `galoisxxx` routines), `nfgaloisconj` | Explicit automorphisms, checkable by substitution | galois |
| Realize a group / inverse problem | Rigidity, Shafarevich, modular forms | LMFDB, Klüners–Malle tables | Status changes: M23 realized in a 2026 preprint | galois |
| Irreducible over Q? | Factor, then criteria for families | `polisirreducible`, `factor`, `fmpz_poly.factor` | Proof by complete factorization | polys |
| Factor over F_q, Z, number field | Cantor–Zassenhaus, van Hoeij, Trager | `factormod`, `nffactor`, `factor` | Factors multiply back; irreducibility of each factor is the claim | polys |
| Model F_{p^n}, embed, convert | Conway / pseudo-Conway lattice | `GF(p^n,'a')`, `ffinit`, `ffembed` | Compatibility only within one lattice | finite |
| Count points, bound sums | Weil, Deligne, Chevalley–Warning, Ax–Katz | `hyperellcharpoly`, `ellcard` | Exact zeta numerator, or a proved bound under stated hypotheses | finite |
| Is the number transcendental / irrational? | Lindemann–Weierstrass, Gelfond–Schneider, Baker, Nesterenko | none; cite | A theorem applies or the question is open | transc |
| Is ∫f elementary? | Liouville, Risch | SymPy `risch_integrate` | `NonElementaryIntegral` is a proof in the supported class | transc |

Siblings, optional: `math-group-theory` (transitive groups as permutation groups, GAP), `math-algebraic-number-theory` (rings of integers, class groups, ramification, class field theory), `math-algebraic-geometry` (Gröbner bases, varieties), `math-coding-theory` (BCH/RS over F_q), `math-number-theory` (finite-field discrete logarithms, factoring q−1 at record sizes), `math-elliptic-curve-cryptography` (curve orders for cryptographic fields), `math-computer-algebra-systems` (running the tools), `math-experimental` (PSLQ for guessed identities).

## Trust flags

- `polgalois` is proved in intent but uses complex root approximations: PARI's manual warns that "in very rare cases, a wrong result may be returned". It refuses degree ≥ 12, and with the default `new_galois_format=0` its index for degree ≤ 7 is not the nTk number. Certify with an independent Dedekind/Frobenius witness or a second system.
- Magma `GaloisGroup` returns a result its handbook calls not proven; `GaloisProof(f, S)` upgrades it. Sage's Magma path inherits this; Sage's default is PARI up to 11, GAP above (documented to degree 15).
- Frobenius cycle types (`factormod` for p not dividing disc) give lower bounds on the group: they prove elements exist. Their failure to show an element never proves its absence; the S_n/A_n theorems in the galois reference close the case.
- Factorization over F_q in PARI, FLINT and Sage is randomized (Las Vegas): the output is correct, only the running time is random. Over Z the returned factor list is a complete factorization, checkable by multiplying back; SymPy 1.14 `factor_list(f, modulus=p)` can raise `TypeError: nmods cannot be ordered` when python-flint is installed (seen at p = 17 for x^5−x−1); use `Poly(f, x, modulus=p).factor_list()`.
- A polynomial can be reducible modulo every prime and still irreducible over Q (x^4+1, Swinnerton-Dyer polynomials). Mod-p irreducibility proves irreducibility over Q only for p not dividing the leading coefficient.
- Sage `GF(p^n,'a')` uses the Conway polynomial if tabulated, else a minimal-weight polynomial (p = 2) or Adleman–Lenstra (p > 2): two sessions agree on the field only if both used Conway. `GF(p^n)` without a name builds pseudo-Conway polynomials.
- `risch_integrate` covers only exponentials and logarithms (transcendental case). `NotImplementedError` is not a non-elementarity proof, nor is a plain `integrate` returning an unevaluated `Integral`.
- Irrationality and transcendence records move fast (2026 preprints on π, ζ(3), ζ(5)); quote with year and recheck the arXiv listing before claiming a bound or an open case.

## Load on demand

- Load [galois-groups.md](references/galois-groups.md) when computing or certifying a Galois group, using LMFDB/transitive-group labels, deciding solvability by radicals or the realizability of a group.
- Load [polynomials-and-factorization.md](references/polynomials-and-factorization.md) when proving irreducibility, factoring over a finite field, Z or a number field, or using resultants, discriminants or cyclotomic facts.
- Load [finite-fields.md](references/finite-fields.md) when representing or embedding finite fields, finding primitive or normal elements, counting points, bounding character sums or deciding equations over F_q.
- Load [transcendence-and-differential-algebra.md](references/transcendence-and-differential-algebra.md) when a transcendence, irrationality or algebraic-independence claim, an irrationality measure, a numerical identity between periods or the elementarity of an integral is at stake.
