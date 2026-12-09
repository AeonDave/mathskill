# Iwasawa theory and Galois representations: citable statements and routing

Use this file to cite the right theorem with its exact scope. Modularity, Galois representations attached to elliptic curves and modular forms, p-adic L-functions of elliptic curves and BSD belong to `math-arithmetic-geometry`; L-function zero statistics and explicit estimates to `math-analytic-number-theory`.

## Cyclotomic fields: what is proved

| Statement | Status and scope | Source |
|---|---|---|
| Herbrand: for p odd, k even, 2 ≤ k ≤ p−3, if the ω^{1−k}-eigenspace of Cl(Q(ζ_p))/p is nonzero then p \| B_k | proved | Herbrand (1932) |
| Ribet: the converse, p \| B_k ⇒ that eigenspace is nonzero | proved, via a congruence between an Eisenstein series and a cusp form | Ribet, Invent. Math. 34 (1976) |
| Iwasawa main conjecture over Q: characteristic ideal of the χ-part of the unramified Iwasawa module equals the Kubota–Leopoldt p-adic L-function | proved for odd p and abelian fields over Q | Mazur–Wiles, Invent. Math. 76 (1984); totally real base fields, odd p: Wiles, Ann. of Math. 131 (1990) |
| μ = 0 for the cyclotomic Z_p-extension of any abelian number field | proved | Ferrero–Washington, Ann. of Math. 109 (1979) |
| μ = 0 for non-abelian base fields | conjecture (Iwasawa) | |
| Kummer–Vandiver: p ∤ h(Q(ζ_p)^+) | verified for all p < 2^31; open in general | [Hart–Harvey–Ong, arXiv:1605.02398](https://arxiv.org/abs/1605.02398) |
| Greenberg: λ = μ = 0 for the cyclotomic Z_p-extension of a totally real field | conjecture | |
| Leopoldt | see `references/class-field-theory.md` | |

Herbrand–Ribet gives the eigenspace decomposition of the p-rank only; the size of each eigenspace beyond nonvanishing, and the plus part, need the main conjecture or Vandiver. Do not quote Vandiver as a theorem; quote the verified range with its date. Results "for all regular primes" are unconditional only after checking regularity of the specific p.

```gp
\\ irregular pairs (p, k) with p | B_k, p < 100:
concat(vector(25,i, my(p=prime(i)); [[p,k] | k<-[2..p-3], k%2==0 && numerator(bernfrac(k))%p==0]))
\\ [[37, 32], [59, 44], [67, 58]]
subcycloiwasawa(37, 37)               \\ [1]: λ⁻ = 1 for Q(ζ₃₇), p = 37 (one irregular pair)
```

`subcycloiwasawa(fH, p, n)` (§3.13.216 of the 2.17.4 manual) computes the minus part of Iwasawa polynomials and λ-invariants of an abelian field F from Stickelberger elements; it requires p odd, p ∤ [F:Q], and p⁴, p^{n+1}, f below the machine word size. Its correctness as an Iwasawa invariant rests on the Mazur–Wiles theorem (the manual says so). `subcyclopclgp` computes p-parts of class groups of abelian fields; `subcyclohminus` gives h⁻.

## Iwasawa invariants: what to compute and how far to trust it

- For a Z_p-extension, |Cl(K_n)[p^∞]| = p^{e_n} with e_n = μpⁿ + λn + ν for n ≫ 0. The formula is asymptotic: computing e_0, e_1 does not determine λ unless you also prove n is in the stable range (for example by Fukuda's criterion, Proc. Japan Acad. 70 (1994): if every prime ramified in K_∞/K is totally ramified and e_{n+1} = e_n for some n, then e_m = e_n for all m ≥ n).
- For imaginary quadratic and abelian fields, λ⁻ from Stickelberger elements is a theorem-backed computation (Mazur–Wiles); λ⁺ (real fields) is predicted 0 by Greenberg and usually checked by Fukuda-type criteria or by computing class numbers in the first layers.
- A positive μ-invariant cannot occur for abelian fields (Ferrero–Washington); Iwasawa's examples of μ > 0 use non-cyclotomic Z_p-extensions.

## Galois representations attached to number fields

| Question | Where it is settled |
|---|---|
| Artin L-function of a 1-dimensional character | entire (Hecke L-function); compute with `lfun` over a `bnr` or `gchar` structure in PARI |
| Artin conjecture for odd irreducible 2-dimensional ρ over Q | follows from Serre's modularity conjecture (Khare–Wintenberger); details in `math-arithmetic-geometry` |
| Artin conjecture in general (even 2-dim, higher dim) | open in general; Brauer's induction theorem gives meromorphy only |
| Conductor of an Artin representation | from ramification groups via the Artin conductor formula; see `references/local-fields.md`; LMFDB Artin representations list conductors and Galois labels |
| Frobenius distribution | effective Chebotarev, `references/class-field-theory.md` |

When an argument needs a specific Galois representation of a number field to be modular or automorphic, name the theorem and its hypotheses (residual image, oddness, p-distinguishedness) from `math-arithmetic-geometry`, not from memory.
