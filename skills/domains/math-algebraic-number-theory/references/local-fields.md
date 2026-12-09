# Local fields and ramification

Runs: GP/PARI 2.17.4 and SageMath 10.10 (December 2026); LMFDB API queried 2026-12-09. For p-adic L-functions and Galois representations of elliptic curves see `math-arithmetic-geometry`.

## Decision tools

| Question | Tool | What it decides | Where it stops |
|---|---|---|---|
| Does f have a root in Z_p / how does p factor in Q[x]/(f)? | `polrootspadic(f,p,r)`; `idealprimedec(nfinit(f),p)` | roots lifted by Hensel; e_i, f_i of every prime above p, including index divisors | `factorpadic` gives the factorization over Q_p only to the requested precision; trust e,f from `idealprimedec` |
| Valuations of roots, first guess at e | `newtonpoly(f,p)` | slopes = valuations of the roots; a single slope a/b in lowest terms forces b \| e for every root | Newton polygon of f alone does not give e when the slope is integral: use the residual polynomial (Montes/Ore) or `idealprimedec` |
| Which extensions of Q_p of degree n exist | `padicfields(p,n)` / `padicfields(p,[n,d])`; LMFDB `lf_fields`; Jones–Roberts database | complete list up to isomorphism | flag 2 counts fields in a fixed algebraic closure, not isomorphism classes |
| Is a p-adic approximation enough to fix the field? | Krasner: if \|β−α\| < min_{i≠1}\|α−α_i\| then Q_p(α) ⊂ Q_p(β) | the precision to which a defining polynomial must be known | needs a lower bound on root separation (from v_p(disc f)) |
| Is a an n-th power in K_v? | `nfislocalpower(nf, pr, a, n)` | exact local answer | — |
| Upper/lower ramification breaks, conductor exponent | Sage `G.ramification_group(P,i)`; LMFDB `slopes`; Artin conductor formula | jumps, different, Artin conductor | Sage computes global Galois closures: degree limits apply |

```gp
newtonpoly(x^4+2*x^2+4, 2)              \\ [1/2,1/2,1/2,1/2]: e is even, but the slope alone does not give e
newtonpoly(x^3+6*x+12, 3)               \\ [1/3,1/3,1/3]: totally ramified at 3
nf = nfinit(x^4-2); [[P.e,P.f] | P <- idealprimedec(nf,2)]   \\ [[4, 1]]; nf.disc = -2^11
polrootspadic(x^2-2, 7, 5)              \\ [3 + 7 + 2*7^2 + 6*7^3 + 7^4 + O(7^5), 4 + 5*7 + ... + O(7^5)]~
#padicfields(2,4)                       \\ 59 isomorphism classes
padicfields(2,4,2)                      \\ 107: Krasner's count of fields inside a fixed closure
#padicfields(3,3)                       \\ 10
```

The 59 agrees with the LMFDB count for p = 2, n = 4. Do not compare a Krasner-formula count (107) with a table of isomorphism classes.

## Databases of local fields

- **LMFDB p-adic fields** ([browse](https://www.lmfdb.org/padicField/)): 1,393,286 fields as of 2026-12-09; which (p, n) ranges are complete is stated on its Completeness page. Labels changed in 2025: new form `p.f.e.cAi.j` (residue degree f, ramification index e, discriminant exponent c, family letter A, then residual-polynomial and polynomial counters), old form `p.n.c.num` ([knowl lf.field.label](https://www.lmfdb.org/knowledge/show/lf.field.label)). The API returns both:

```text
https://www.lmfdb.org/api/lf_fields/?p=2&n=4&c=11&_fields=new_label,old_label,coeffs,galois_label,slopes&_format=json
-> (first of 20 records) new_label 2.1.4.11a1.1, old_label 2.4.11.5, coeffs [2,0,0,8,1] (x^4+8x+2), galois_label 4T3, slopes "[2, 3, 4]"
```

Old labels in papers before 2025 must be translated (the site's Find box does it). Bulk API queries can return a reCAPTCHA page instead of JSON; check the first bytes before parsing.
- **Jones–Roberts database** ([site](https://hobbes.la.asu.edu/LocalFields/); J. Symbolic Comput. 41 (2006)): the origin of the LMFDB tables, with the same slope-content convention.
- **PARI `padicfields`** generates the list itself and is the fallback for (p, n) beyond the tables; flag 1 returns `[P, e, f, d, c]` with c the number of conjugate fields.

## Ramification groups: computation and conventions

```sage
x = polygen(QQ)
K.<a> = NumberField(x^4 - 2); L.<b> = K.galois_closure(); G = L.galois_group()
P = L.primes_above(2)[0]
[G.ramification_group(P, i).order() for i in range(10)]   # [8, 8, 4, 4, 2, 2, 2, 2, 1, 1]
P.ramification_index(), P.residue_class_degree()           # (8, 1)
factor(L.discriminant())                                    # 2^24
```

Check: Hilbert's formula v_P(𝔇) = Σ_{i≥0}(|G_i|−1) = 7+7+3+3+1+1+1+1 = 24, and v_2(d_L) = f·v_P(𝔇) = 24 for the single prime above 2. Lower jumps 1, 3, 7; Herbrand's φ gives upper jumps 1, 2, 3. LMFDB and Jones–Roberts list slopes = upper jump + 1, so Q_2(2^{1/4}) shows slopes [2, 3, 4] (as in the API record above). Sage's `ramification_group(P, i)` uses lower numbering G_i = {σ : v_P(σx − x) ≥ i+1}; some texts index from i = −1. State the convention with every jump you quote.

Hasse–Arf: for abelian G the upper jumps are integers; the D₄ example above happens to have integral upper jumps too, so integrality is not a test for abelianness. For an abelian extension of Q_p, the conductor exponent is the smallest n with U^{(n)} ⊂ N(L^×), equal to (largest upper jump) + 1 when ramified (so 1 when tamely ramified).

## Conductor–discriminant formula as a check

For abelian L/K, d_{L/K} = ∏_χ 𝔣(χ) over the characters of Gal(L/K). Runs:

```gp
nfinit(polsubcyclo(7,3)).disc           \\ 49 = 1·7·7: two characters of conductor 7
[nfdisc(P) | P <- polsubcyclo(16,4)]    \\ [2048, 256, 2048]
```

Q(ζ₈) has characters of conductors 1, 4, 8, 8 (2^{2+3+3} = 256); the two cyclic quartics of conductor 16 have 1, 8, 16, 16 (2^{11}). A computed discriminant that disagrees with the product of `bnrconductor` values means the field or the character group was misidentified. For nonabelian L use Artin conductors: d_L = ∏_ρ 𝔣(ρ)^{ρ(1)} over the irreducible characters of Gal(L/Q) appearing in the permutation character.

## Local class field theory statements that get used

- Norm groups: for K/Q_p finite, L ↦ N(L^×) is a bijection between finite abelian extensions and open finite-index subgroups of K^×, with K^×/N(L^×) ≅ Gal(L/K). Upper-numbering G^u corresponds to U^{(⌈u⌉)} (Serre, *Local Fields*, Ch. XV §2).
- A unit is a norm from an unramified extension; a uniformizer is a norm iff the extension is totally ramified with that norm group. Use this to decide local solvability of norm equations before calling `bnfisnorm`; `nfhilbert(nf,a,b,pr)` decides the quadratic case.
- [K^× : K^{×n}] = n·|μ_n(K)|/|n|_K for K/Q_p finite (so 8 for Q_2, n = 2; 4 for Q_p, p odd); test membership with `nfislocalpower` rather than by hand at p = 2.

## p-adic precision: when digits are wrong

PARI p-adics and Sage's default `Zp(p)` (capped relative, `pAdicRingCappedRelative`) track precision per element: their digits are right but can be pessimistic. Fixed-modulus (`ZpFM`) and floating-point (`ZpFP`) rings do not track precision and print wrong digits after division by p.

```sage
for R in [ZpFM(2,10), ZpCA(2,10), ZpCR(2,10), ZpFP(2,10)]:
    u = R(1)/R(1-2^5)                   # 1/(1-32) known to 2^10
    print((u-1)//2^5 if R.is_fixed_mod() or 'FP' in str(type(R)) else (u-1)/2^5)
# ZpFM: 1          <- wrong: the 2^5 digit is 1
# ZpCA: 1 + O(2^5)
# ZpCR: 1 + O(2^5)
# ZpFP: 1          <- wrong
Zp(2,20)(1)/Zp(2,20)(1-32)              # 1 + 2^5 + 2^10 + 2^15 + O(2^20)
```

Element-wise tracking can also lose too much. Lattice precision (`ZpLC`; Sage docstring cites Caruso–Roe–Vaccon 2014, 2018) tracks the joint precision of all live variables:

```sage
R = ZpCR(2,10); x = R(1,10); y = R(1,5); (x+y) + (x-y)   # 2 + O(2^5)
S = ZpLC(2,10); x = S(1,10); y = S(1,5); (x+y) + (x-y)   # 2 + O(2^11)
# Somos-4 recurrence a_{n+4} = (a_{n+3}a_{n+1} + a_{n+2}^2)/a_n, a_0..a_3 = 1 + O(2^15), 18 steps:
# ZpCR: ... + O(2^12)      ZpLC: ... + O(2^15)
```

```gp
a = 1 + 3^10 + O(3^20); b = 1 + O(3^20);
a - b                                   \\ 3^10 + O(3^20)
(a - b)/3^10                            \\ 1 + O(3^10): PARI drops the absolute precision honestly
```

Rules: use FM/FP only when every operation is known to be exact modulo p^N (no division by p, no cancellation); compare a result at two precisions before trusting its last digits; `ZpLC` is slower and is the tool when a long recurrence or linear algebra collapses CR precision. `polrootspadic` and `factorpadic` results are correct to the precision they print.
