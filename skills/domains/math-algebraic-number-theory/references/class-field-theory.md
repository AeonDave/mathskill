# Class field theory: explicit constructions and effective statements

Runs: GP/PARI 2.17.4 (December 2026); semantics from the [PARI 2.17.4 user's guide](https://pari.math.u-bordeaux.fr/pub/pari/manuals/2.17.4/users.pdf) §3.8 and §3.13. Every class field built from a `bnf` inherits that BNF's GRH status (see `references/number-field-computation.md`): certify the base with `bnfcertify` before calling the result unconditional.

## Which construction

| Target | Call | Method | Status of the output |
|---|---|---|---|
| Hilbert class field of Q(√D), D < 0 | `quadhilbert(D)` | CM, Schertz's variant | a **relative** equation over Q(√D) (§3.8.98), degree h; its coefficients may all be rational, so `x^3 - x^2 + 1` read over Q is the non-Galois cubic of disc −23, not the class field; check with `rnfdisc(bnf,pol)[1]==1` and degree h |
| Ray class field of Q(√D), D < 0 | `quadray(D, f)` | σ-function, Schertz | relative equation (§3.8.100); as above |
| Hilbert/ray class field of Q(√D), D > 0 | `quadhilbert(D)`, `quadray(D,f)` | Stark units | Stark's conjecture is used to *find* the polynomial; verify the output independently |
| Class field over a totally real base, totally real target | `bnrstark(bnr,H)` | Stark units | conjecture-guided; can fail ("need ... coefficients in initzeta") |
| Any abelian extension given by (bnr, H) | `bnrclassfield(bnr,H,flag)` | Kummer theory via adjoined roots of unity | proved given the BNF; flag 2 returns an absolute polynomial |
| Fields with given local behaviour, prime degree | `nfgrunwaldwang(nf,Lpr,Ld,pl)` | Kummer | degree must be prime for the construction |
| Hilbert class polynomial | `polclass(D, inv)` | modular j or class invariants | `inv=0` gives the classical H_D with huge coefficients |

```gp
quadhilbert(-23)                 \\ x^3 - x^2 + 1, relative over Q(√-23)
polclass(-23)                    \\ x^3 + 3491750*x^2 - 5151296875*x + 12771880859375 (same field, j-invariants)
quadhilbert(-47)                 \\ x^5 + 2*x^4 + 2*x^3 + x^2 - 1
quadray(-23, 3)                  \\ x^6 + x^5 + x^4 + 2*x^3 + x^2 + 1
quadhilbert(229)                 \\ x^3 - 4*x - 1   (h(229) = 3)
bnr = bnrinit(bnfinit(y^2-3,1), 5); bnr.cyc     \\ [4]
bnrstark(bnr)                    \\ x^4 + Mod(-5*y - 8, y^2 - 3)*x^3 + ... (Stark-unit equation)
bnrclassfield(bnr)               \\ [x^4 - 4*y*x^3 + 3*x^2 + (18*y - 10)*x + (10*y - 31)]
K = bnfinit(y^3+14*y-1,1); K.cyc                \\ [4, 2]
poldegree(bnrclassfield(K,,2))   \\ 24 = 3·8: absolute Hilbert class field
```

How to trust a Stark output: the defining polynomial is an algebraic object you can check without the conjecture. Compute `rnfconductor(bnf, pol)` and compare with the target modulus and subgroup, and check that the relative degree equals the index of H. A field with the right conductor and degree, abelian over K (`rnfisabelian`), is the class field: no Stark hypothesis remains. Prefer `bnrclassfield` when K is not totally real or the ray class group is not cyclic; `bnrstark` may return several polynomials whose compositum is the field. Pass `cycmod` to `bnrinit` when you only need an n-elementary quotient.

## Conductors and discriminants

- `bnrconductor(bnr, H)` returns the conductor of the class field of H; `bnrisconductor` is the fast yes/no; `rnfconductor(bnf, pol)` goes from a polynomial to `[conductor, bnr, H]` and fails if the extension is not abelian.
- `bnrdisc(bnr, H)` and `bnrdisclist(bnf, B)` give relative discriminants of all class fields of conductor norm ≤ B: the standard way to enumerate abelian extensions of bounded discriminant (tables of Cohen–Diaz y Diaz–Olivier type).
- Use the conductor–discriminant formula as a consistency check (`references/local-fields.md`).

## Effective Chebotarev

For L/K Galois with group G, class C, d_L = |disc L|, n_L = [L:Q]:

| Result | Bound | Hypothesis | Source |
|---|---|---|---|
| Least prime with Frobenius C, degree 1 over Q | N𝔭 ≤ (4 log d_L + 2.5 n_L + 5)² | GRH for ζ_L | Bach–Sorenson, Math. Comp. 65 (1996) 1717–1735, as quoted with this constant by [Ahn–Kwon, Ann. Inst. Fourier 69 (2019)](https://www.numdam.org/item/10.5802/aif.3274.pdf) |
| Same, order of magnitude | N𝔭 ≤ A₀ (log d_L)², A₀ effective | GRH | Lagarias–Odlyzko (1977) |
| Least prime, unconditional | N𝔭 ≤ d_L^{16} for d_L sufficiently large (improves Zaman's bound) | none | [Kadiri–Ng–Wong, Proc. AMS 147 (2019), Thm 1.1](https://www-math.nsysu.edu.tw/~pjwong/stuff/leastprime.pdf) |
| Least prime, unconditional, fully explicit | N𝔭 ≤ d_L^{c} with explicit c (much larger) | none | Ahn–Kwon (2019), link above |
| Lower-bound side | some fields need N𝔭 ≫ (log d_L · log log log d_L / log log d_L)² | — | [arXiv:1810.09566](https://arxiv.org/abs/1810.09566) |

Consequences: under GRH a finite, polylogarithmic search over Frobenius elements identifies a Galois group or proves two abelian fields different; unconditionally the bound is a power of d_L and only "sufficiently large" for the best exponent, so an unconditional finite check usually means using the Minkowski-type bound instead. The class-group generation bounds of Bach and Grenié–Molteni are a separate statement (generators of Cl_K), not the Chebotarev least-prime bound.

## Grunwald–Wang: the special case

Power form: let K(n,S) = {x ∈ K : x ∈ K_𝔭^n for all 𝔭 ∉ S}. Then K(n,S) = K^n except in the special case, where the kernel of K^×/K^{×n} → ∏_{𝔭∉S} K_𝔭^×/K_𝔭^{×n} has order 2. Put η_s = ζ_{2^s} + ζ_{2^s}^{−1}; K is *s-special* if η_s ∈ K but none of i, η_{s+1}, iη_{s+1} is. The special case is: K is s-special with 2^{s+1} | n, **and** S contains every dyadic 𝔭 with K_𝔭 s-special. Q is 2-special with S₀ = {2}, so over Q the special case is exactly 8 | n and 2 ∈ S ([Wikipedia, statement and explanation of Wang's counterexample](https://en.wikipedia.org/wiki/Grunwald%E2%80%93Wang_theorem); primary: Artin–Tate, *Class Field Theory*, Ch. X). The same dichotomy governs the existence of a global cyclic extension of degree n with prescribed local completions at S. Check it before asserting existence. Witness over Q:

```gp
prod(i=2, 1229, ispower(Mod(16, prime(i)), 8))   \\ 1: 16 is an 8th power mod every odd p < 10^4 (Hensel lifts)
nfislocalpower(nfinit(y), idealprimedec(nfinit(y),2)[1], 16, 8)   \\ 0: not an 8th power in Q_2
iferr(nfgrunwaldwang(nfinit(y), [2], [8], Vecsmall([0])),E,E)
\\ error: sorry, nfgrunwaldwang for nonprime degree is not yet implemented.
nfgrunwaldwang(nfinit(y), [2,3], [2,2], Vecsmall([-1]))   \\ x^2 + Mod(13, y): Q(√−13), complex, local degree 2 at 2 (ramified) and 3 (inert)
```

16 is an 8th power in every Q_p with p odd (x⁸ − 16 = (x²−2)(x²+2)(x²+2x+2)(x²−2x+2) and one of 2, −2, −1 is a square mod p) but not in Q_2 or Q; consequently no cyclic octic field over Q has 2 inert, i.e. completion at 2 equal to the unramified octic extension of Q_2 ([Wikipedia summary of Wang 1948](https://en.wikipedia.org/wiki/Grunwald%E2%80%93Wang_theorem)). Over Q(√7) the same 16 is an 8th power everywhere locally but not globally. `nfgrunwaldwang` constructs only prime degree; build 2-power degree by hand and verify the local degrees with `idealprimedec`.

## Class field towers and Golod–Shafarevich

- Criterion (Golod–Shafarevich, Vinberg/Gaschütz refinement): K has an infinite p-class field tower if rank_p Cl(K) ≥ 2 + 2√(1 + rank_p(O_K^×/O_K^{×p})) ([Benjamin, Pacific J. Math. 201 (2001), Introduction](https://msp.org/pjm/2001/201-2/pjm-v201-n2-p01-p.pdf)). For imaginary quadratic K and p = 2 this needs 2-rank ≥ 5, i.e. at least 6 prime discriminant divisors.
- Imaginary quadratic, p odd: p-rank ≥ 3 suffices (Koch–Venkov); p = 2: a subgroup of type (4,4,4) suffices ([Schoof, Pacific J. Math. 176 (1996)](https://msp.org/pjm/1996/176-1/pjm-v176-n1-p02-s.pdf)). Q(√−105) has Cl ≅ (2,2,2) and a finite tower, proved via Odlyzko's bound (same source).
- Open (Martinet's question, as of the 2016 survey slides of [V. Wang](https://web.math.princeton.edu/~vywang/jmm-2016-slides.pdf)): imaginary quadratic fields with 2-rank 4 in general.

```gp
K = bnfinit(x^2+3*5*7*11*13*17*19*23, 1); K.cyc   \\ [42, 2, 2, 2, 2, 2, 2]: 2-rank 7 ≥ 5, infinite 2-tower
```

- Root-discriminant records from towers: an infinite unramified tower keeps rd constant, so it bounds lim inf rd. Totally complex: Martinet 1978, 92.37 (K = Q(√2, √−23, cos 2π/11)); Hajir–Maire 2002, 82.10; Hajir–Maire–Ramakrishna 2019, 78.43. Totally real: 857.57 (HMR 2019). GRH lower bound for totally complex: 8πe^γ ≈ 44.76. Sources: [optimization-constants page with references](https://teorth.github.io/optimizationproblems/constants/87a.html), [Maire's 2019 talk](https://www.rnta.eu/4MSRNTA/Maire-Boughadi.pdf). Recheck before quoting a record.

## Leopoldt's conjecture: what is known

The p-adic regulator of K is nonzero, equivalently the maximal abelian pro-p extension of K unramified outside p has Z_p-rank r₂ + 1. Proved for K abelian over Q or over an imaginary quadratic field (Ax's reduction plus Brumer's p-adic Baker theorem); open in general, including most non-abelian totally real fields. A claimed general proof for CM fields (Mihăilescu) is announced, not accepted ([Wikipedia: Leopoldt's conjecture](https://en.wikipedia.org/wiki/Leopoldt%27s_conjecture)). Any argument using Z_p-ranks of ray class groups or the count of Z_p-extensions (r₂ + 1 + δ) of a non-abelian field is conditional on Leopoldt for that field and p. To check one field and one p numerically, compute the p-adic regulator from compact units (`bnfunits`, then p-adic logarithms in the completions above p) with precision-tracking p-adics: a value whose valuation is below the tracked precision is provably nonzero and proves Leopoldt for that (K, p) (if the BNF is certified).
