# Characteristic p methods, big Cohen–Macaulay algebras and conjecture status

Macaulay2 1.26.11 with TestIdeals and FrobeniusThresholds in the lab (2026-12-09); outputs pasted from that run. Statuses are as of the sources linked, read on 2026-12-09: re-check before calling a problem open or solved.

## Frobenius toolbox

| Question | Criterion or call | What it certifies | Source |
|---|---|---|---|
| Is A regular | Kunz: Noetherian A of characteristic p is regular iff Frobenius is flat | Proof of regularity or non-regularity from flatness | [Stacks 0EC0](https://stacks.math.columbia.edu/tag/0EC0) |
| F-pure (F-split) | Fedder: for R = S/I, S regular F-finite local, R is F-pure iff (I^[p] : I) ⊄ m^[p]; hypersurface: f^{p−1} ∉ m^[p]. M2 `isFPure` | Exact | Fedder 1983, Trans. AMS 278; Ma–Polstra, *F-singularities: a commutative algebra approach* |
| Strongly F-regular | M2 `isFRegular`; `testIdeal R == ideal 1_R` | `true` proves it; `false` proves the negation only for normal Q-Gorenstein R | [isFRegular doc](https://macaulay2.com/doc/Macaulay2/share/doc/Macaulay2/TestIdeals/html/_is__F__Regular.html) |
| F-rational, F-injective | `isFRational`, `isFInjective` | Exact | TestIdeals package |
| F-pure threshold of f | `fpt f` (FrobeniusThresholds); ν(p^e) = max{r : f^r ∉ m^[p^e]} | ν(q)/q ≤ fpt ≤ (ν(q)+1)/q for every q = p^e; `fpt` returns a rational or `{lower, upper}` | [fpt doc](https://macaulay2.com/doc/Macaulay2/share/doc/Macaulay2/FrobeniusThresholds/html/_fpt.html) |
| Asymptotic splitting count | F-signature s(R); exists for Noetherian local R of characteristic p | s(R) > 0 iff strongly F-regular | Tucker, [arXiv:1103.4173](https://arxiv.org/abs/1103.4173); Polstra–Tucker [arXiv:1608.02678](https://arxiv.org/abs/1608.02678) |

- Implications (Ma–Polstra): strongly F-regular ⇒ F-rational ⇒ normal and CM; strongly F-regular ⇒ F-pure ⇒ F-injective. For Gorenstein rings, F-rational ⇔ strongly F-regular and F-pure ⇔ F-injective. Weakly F-regular (all ideals tightly closed) ⇒ strongly F-regular is known for Gorenstein and for graded rings and open in general.
- Reduction mod p links to characteristic 0: fpt(f mod p) ≤ lct(f) with limit lct as p → ∞. The cusp x²+y³ has lct 5/6, and `fpt` returned 5/6 for p = 13, 19 but (5p−1)/(6p) for p = 17, 23: 5/6 exactly when p ≡ 1 mod 6 (run 2026-12-09). Dense F-pure type implies log canonical (Hara–Watanabe); the converse is "widely open", and the ordinary-varieties conjecture (Conj. 1.1) of Mustaţă–Srinivas ([arXiv:1012.2818](https://arxiv.org/abs/1012.2818)) implies that test ideals of the reductions equal the multiplier ideal on a dense set of primes (Conj. 1.2, Thm 1.3).

```macaulay2
needsPackage "TestIdeals";
isFRegular(ZZ/5[x,y,z]/ideal(x^2+y^3+z^5))           -- false: E8 is not F-regular in characteristic 5
B = ZZ/5[x,y,z]/ideal(x^3+y^3+z^3); (isFPure B, isFRegular B)    -- (false, false): supersingular
C = ZZ/7[x,y,z]/ideal(x^3+y^3+z^3); (isFPure C, isFRegular C)    -- (true, false): ordinary
testIdeal C                                            -- ideal(z,y,x)
(isFInjective C, isFRational C)                        -- (true, false)
needsPackage "FrobeniusThresholds";
R11 = ZZ/11[x,y]; fpt(x^2+y^3)   -- 9/11
R5 = ZZ/5[x,y]; fpt(x^2+y^3)     -- 4/5
```

The E8 `false` is a proof because the hypersurface is normal and Gorenstein. `isFRegular` checks every point unless `AtOrigin=>true`: the documentation's shifted cubic `(x-1)^3+(y+1)^3+z^3` over ZZ/7 is `false` globally and `true` at the origin. Declare each ring separately (or `use` it): reusing variables of another ring raised "expected ideal of the same ring".

```python
from fractions import Fraction
from math import factorial

def fedder_cubic(p):
    """Fedder: k[x,y,z]/(f) is F-pure at the origin iff f^(p-1) is not in (x^p, y^p, z^p).
    f = x^3 + y^3 + z^3; f^(p-1) = sum multinomial * x^(3a) y^(3b) z^(3c), a+b+c = p-1."""
    n = p - 1
    for a in range(n + 1):
        for b in range(n + 1 - a):
            c = n - a - b
            coeff = factorial(n) // (factorial(a) * factorial(b) * factorial(c))
            if coeff % p and max(3*a, 3*b, 3*c) < p:
                return True
    return False

for p in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]:
    assert fedder_cubic(p) == (p % 3 == 1)       # ordinary iff p = 1 mod 3
# Macaulay2 isFPure agreed: false for p = 5, true for p = 7.

def binom_nonzero_mod_p(r, k, p):        # Lucas: every base-p digit of k is at most that of r
    while k:
        if k % p > r % p: return False
        r, k = r // p, k // p
    return True

def nu(p, e):
    """nu(p^e) = max r with (x^2+y^3)^r not in (x^q, y^q), q = p^e."""
    q = p**e
    best = 0
    for r in range(q + 1):
        if any(binom_nonzero_mod_p(r, k, p) for k in range(max(0, r - (q - 1) // 3), min(r, (q - 1) // 2) + 1)):
            best = r
    return best

def fpt_cusp(p):          # known closed form for f = x^2 + y^3
    if p == 2: return Fraction(1, 2)
    if p == 3: return Fraction(2, 3)
    return Fraction(5, 6) if p % 6 == 1 else Fraction(5*p - 1, 6*p)

for p in [2, 3, 5, 7, 11, 13]:
    for e in [1, 2, 3]:
        q, v = p**e, nu(p, e)
        assert Fraction(v, q) <= fpt_cusp(p) <= Fraction(v + 1, q)   # nu(q)/q <= fpt <= (nu(q)+1)/q
assert fpt_cusp(11) == Fraction(9, 11) and fpt_cusp(5) == Fraction(4, 5)  # Macaulay2 fpt output
assert all(fpt_cusp(p) < Fraction(5, 6) for p in [2, 3, 5, 11])   # below the log canonical threshold 5/6
```

Scaling: Fedder and ν(p^e) need the coefficients of f^{p^e−1}, which grow like p^{e·n}; for real instances let `isFPure`/`fpt` work with Frobenius roots (`frobeniusRoot`) instead of expanding powers.

## Tight closure

- I* lies in the integral closure of I, and I* = I for every I in a regular ring. Test ideals τ(R) = ⋂ (I* : I) make it computable: `testIdeal`.
- Tight closure does not commute with localization (Brenner–Monsky, [arXiv:0710.2913](https://arxiv.org/abs/0710.2913), Ann. of Math. 171 (2010) 571–588): a proof that localizes a tight closure statement needs a separate argument for the ring at hand. Likewise prove weak F-regularity claims with `isFRegular` (strong), not by localizing.

## Big Cohen–Macaulay algebras and the homological conjectures

| Problem | Status (source) |
|---|---|
| Direct summand conjecture: a regular ring is a direct summand of every module-finite extension | Proved in all characteristics: André 2016 via perfectoids ([arXiv:1609.00345](https://arxiv.org/abs/1609.00345)); quicker proof and derived variant by Bhatt ([arXiv:1608.08882](https://arxiv.org/abs/1608.08882)). Equivalent forms (monomial, canonical element, improved new intersection) follow by Hochster's reductions; see André's survey ([arXiv:1801.10006](https://arxiv.org/abs/1801.10006)) |
| Existence and weak functoriality of big CM algebras | Proved in mixed characteristic: André 2018 ([arXiv:1801.10010](https://arxiv.org/abs/1801.10010)); char p via R⁺ (Hochster–Huneke) |
| Vanishing conjecture for maps of Tor | Proved in mixed characteristic: Heitmann–Ma ([arXiv:1703.08281](https://arxiv.org/abs/1703.08281)), with direct summands of regular rings pseudo-rational |
| R⁺ is CM | Modulo every p^n for excellent Noetherian domains: Bhatt ([arXiv:2008.08070](https://arxiv.org/abs/2008.08070)) |
| Total rank conjecture: Σβ_i(M) ≥ 2^d for M ≠ 0 of finite length and finite pd | Odd characteristic: Walker ([arXiv:1702.02560](https://arxiv.org/abs/1702.02560)); characteristic 2: VandeBogert–Walker ([arXiv:2305.09771](https://arxiv.org/abs/2305.09771)). The generalized total rank conjecture is false in odd characteristic (Iyengar–Walker, [arXiv:1706.02156](https://arxiv.org/abs/1706.02156)) |
| Buchsbaum–Eisenbud–Horrocks: β_i(M) ≥ C(d, i) | Open in general (Walker 2017 abstract) |
| Lech: e(R) ≤ e(S) for flat local R → S | Known for dim R ≤ 2; dim 3 in equal characteristic (Ma, [arXiv:1609.00095](https://arxiv.org/abs/1609.00095)); "wide open when dim R > 3, even in equal characteristic" (Ma 2020, [arXiv:2005.02338](https://arxiv.org/abs/2005.02338)) |
| Small CM modules; Serre's positivity of intersection multiplicities (ramified mixed characteristic) | Open as of André's 2018 survey |

- Pending claims, not checked: the `openai/math` release of 2026-09-23 ([preprints](https://github.com/openai/math/tree/main/preprints)) carries manuscripts titled *Positivity of Serre's Intersection Multiplicity*, *Lech's multiplicity conjecture* and *A Complete Local Domain without a Small Cohen–Macaulay Module*; the last would refute the domain form of the small CM module conjecture. They are release preprints, not journal publications as of 2026-12-09, and their contents were not verified for this skill: the table is the status as of its sources, and these three must be read before calling any of those problems open.
- Multiplicity conjecture of Herzog–Huneke–Srinivasan: proved for CM modules by Eisenbud–Schreyer ([arXiv:0712.1843](https://arxiv.org/abs/0712.1843)) and, for the upper bound without CM, by Boij–Söderberg ([arXiv:0803.1645](https://arxiv.org/abs/0803.1645)); use it from [resolutions-and-local-cohomology.md](resolutions-and-local-cohomology.md).
- Stillman's problem: for n forms of degree ≤ d in a polynomial ring in N variables, the projective dimension of the ideal is bounded independently of N. Proved by Ananyan–Hochster ([arXiv:1610.09268](https://arxiv.org/abs/1610.09268), from 2016; JAMS 2020) through small subalgebras, over an algebraically closed field of any characteristic; two further proofs by Erman–Sam–Snowden ([arXiv:1801.09852](https://arxiv.org/abs/1801.09852)). The bound is not explicit in general: do not quote a numerical Stillman bound without a paper that computes it for your (n, d).
- When a mixed-characteristic statement is needed, look first for a perfectoid proof (André, Bhatt, Heitmann–Ma) before attempting reduction to characteristic p, which does not apply there.
