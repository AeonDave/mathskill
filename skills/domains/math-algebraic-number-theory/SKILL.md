---
name: math-algebraic-number-theory
description: "Compute and certify number-field and local-field invariants (rings of integers, class groups, units, ramification, ray class fields) and judge which results and heuristics about them are proved, GRH-conditional or conjectural."
license: MIT
metadata:
  author: AeonDave
---

# Algebraic Number Theory

## Triage by question

| Question | Machinery | Call (PARI unless noted) | Default status → upgrade | Load |
|---|---|---|---|---|
| Z_K, disc, prime decomposition | Round 4; `idealprimedec` at index divisors | `nfinit`, `nfinit([T,listP])`, `idealprimedec` | proved, except partial-factorization input → `nfcertify(nf)==[]` | [computation](references/number-field-computation.md) |
| Class group, regulator, units | Buchmann subexponential | `bnfinit(T,1)`; Sage `class_group()`; Magma `ClassGroup` | PARI: GRH → `bnfcertify`; Sage: proved by default; Magma: proved by default (Minkowski) | [computation](references/number-field-computation.md) |
| S-units, norm equations, principal ideals | S-unit lattice | `bnfunits(K,S)`, `bnfisintnorm`, `bnfisnorm`, `bnfisprincipal` | inherit the BNF; `bnfisnorm` needs Galois K or a large S | [computation](references/number-field-computation.md) |
| Ray class group, conductor | idèle class group | `bnrinit(bnf,f,,cycmod)`, `bnrconductor`, `rnfconductor` | inherit the BNF | [CFT](references/class-field-theory.md) |
| Construct a class field | CM, Stark units, Kummer | `quadhilbert`, `quadray`, `bnrstark`, `bnrclassfield` | Stark only guides; outputs are relative equations; verify conductor and degree of the output | [CFT](references/class-field-theory.md) |
| Local structure, extensions of Q_p, jumps | Newton polygon, Krasner, Herbrand | `newtonpoly`, `padicfields`, LMFDB `lf_fields`, Sage `ramification_group` | proved; precision model matters | [local](references/local-fields.md) |
| Existence of a field with local conditions | Grunwald–Wang | `nfgrunwaldwang` (prime degree) | check the special case (8 \| n over Q) | [CFT](references/class-field-theory.md) |
| Frobenius search bound | effective Chebotarev | — | (log d_L)² only under GRH | [CFT](references/class-field-theory.md) |
| Expected size or count | Cohen–Lenstra–Martinet, Malle, Bhargava | — | conjecture unless listed as proved | [statistics](references/arithmetic-statistics.md) |
| Novelty or minimality of a field | LMFDB, Jones–Roberts, `nflist` | API `nf_fields`, `lf_fields` | coverage per search region | [statistics](references/arithmetic-statistics.md) |
| Bernoulli/irregularity, λ, μ, main conjecture | Iwasawa theory | `subcycloiwasawa`, `bernfrac` | rests on Mazur–Wiles | [Iwasawa](references/iwasawa-and-galois-representations.md) |

Siblings, optional: `math-number-theory` (Diophantine equations, Thue, primality, PARI trust table), `math-analytic-number-theory` (L-functions, explicit estimates), `math-arithmetic-geometry` (elliptic curves, modular forms, modularity), `math-fields-and-galois-theory` (Galois group computation, finite fields), `math-lattice-cryptanalysis` (ideal and module lattices), `math-homological-algebra` (Galois cohomology machinery).

## Trust flags

- `bnfinit` is GRH-conditional for class number, structure, generators, regulator and units, each of which "may be wrong, independently of each other" (PARI manual §3.13.7). Certify with `bnfcertify(bnfinit(T,1))`; the cost grows like a power of |d_K| (11.9 s at |d| ≈ 10^14 for an imaginary quadratic field, 2.17.4). `quadclassunit`, `bnfisintnorm`, `bnfsunit`, `bnrinit`, `bnrclassfield` inherit the status. Sage's `proof.number_field(False)` silently switches a whole session to GRH.
- Use `bnfinit(T,1)`: flag 0 can make later `bnfisprincipal`, `bnrclassfield` or `bnfcertify` fail for lack of precision. Keep units compact (`bnfunits`); `K.fu` can expand to millions of digits.
- `nfinit([T,B])` is p-maximal only for p ≤ B; nonempty `nfcertify` output means unproved, not wrong. Never read the decomposition of an index divisor from `factormod(T,p)` (Dedekind's cubic x³−x²−2x−8: `factormod` says p²q at 2, the truth is three primes of degree 1).
- `bnfisnorm(K,x,0)` is decisive only for Galois K; Hasse's norm theorem fails beyond cyclic extensions (3 is a local norm everywhere from Q(√13,√−3), not a global norm).
- `bnrstark` and real `quadhilbert`/`quadray` use Stark's conjecture to find a polynomial; the output field is proved correct once its conductor, degree and abelianness are checked.
- Sage `ZpFM`/`ZpFP` print wrong digits after division by p; capped-relative (default `Zp`) and PARI track precision; `ZpLC` avoids precision collapse.
- p-adic field labels changed in 2025 (`p.f.e.cAi.j` replaces `p.n.c.num`); LMFDB slopes are upper jumps + 1.
- Cohen–Lenstra fails for p with μ_p in the base (always p = 2); Malle's log exponent is false (Klüners, C₃ ≀ C₂); tables to 10^6 undershoot predictions because of the X^{5/6} term. Vandiver is verified only below 2^31; Leopoldt is known for abelian fields over Q or imaginary quadratic fields.
- Bach (12 log²|d|) and Grenié–Molteni (4.01 log²|d|) bounds are GRH statements: quoting them certifies nothing unconditionally.

## Load on demand

- Load [number-field-computation.md](references/number-field-computation.md) when computing or certifying Z_K, class groups, units, S-units, ray class groups, relative extensions, norm equations or prime decompositions, or reading LMFDB number-field data.
- Load [local-fields.md](references/local-fields.md) when working over Q_p: Newton polygons, Krasner, enumerating local fields, ramification groups, conductors, local class field theory or p-adic precision.
- Load [class-field-theory.md](references/class-field-theory.md) when constructing a class field, computing conductors, bounding a Chebotarev search, checking Grunwald–Wang, class field towers or Leopoldt.
- Load [arithmetic-statistics.md](references/arithmetic-statistics.md) when a heuristic, a count of fields, a discriminant bound, a class number problem or a database coverage claim is at stake.
- Load [iwasawa-and-galois-representations.md](references/iwasawa-and-galois-representations.md) when citing Herbrand–Ribet, the main conjecture, μ = 0, Vandiver, or routing a Galois-representation question.
