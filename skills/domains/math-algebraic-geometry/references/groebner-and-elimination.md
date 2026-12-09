# Groebner bases, elimination and certificates

Runs below: Singular 4.4.1, Macaulay2 1.26.11, SageMath 10.10, msolve 0.11.0, SymPy 1.14 (2026-12). One running ideal: I = (x²−y, x³−z) ⊂ Q[x,y,z], the affine twisted cubic.

## Pick the order by the question

| Question | Order | Why |
|---|---|---|
| Membership, dimension, degree, Hilbert series, any GB at all | `dp` / `grevlex` | Usually the cheapest; every invariant of the ideal is read from any GB |
| Eliminate x₁..x_k | block order (`(dp(k),dp(n-k))`, M2 `Eliminate=>k`, msolve `-e k`) | Only the eliminated block must dominate; full `lp`/lex is rarely needed |
| Solutions of a 0-dim system in triangular form | grevlex first, then FGLM / sparse-FGLM to lex | Direct lex is usually far slower |
| Local questions at a point (multiplicity, Milnor number) | local order `ds` | Global orders compute the wrong ring (Singular `ring r=0,(x,y),ds;`) |

The variable order inside lex decides which variable is eliminated: SymPy uses the order of the generators passed, Singular and M2 the ring's order.

## Elimination, saturation, closure

- **Elimination gives the Zariski closure of the projection**, not the image (Closure Theorem, [Cox–Little–O'Shea, *IVA* 4th ed., Ch. 3 §2 Thm 3](https://link.springer.com/book/10.1007/978-3-319-16721-3)). Witness: `eliminate(ideal(x*y-1), y)` returns the zero ideal (lab run in Singular and M2), yet x=0 is not in the image. To describe the image exactly use comprehensive GB or the extension theorem fibre by fibre; over R use CAD (`real-algebraic-geometry.md`).
- **Saturation** I : J^∞ removes components inside V(J): it is how you discard a spurious locus (denominators cleared, degenerate configurations, the irrelevant ideal). Singular `sat(I,J)` (4.4.1: returns the ideal; `sat_with_exp` returns the list with the exponent; same with `primdec.lib` or `elim.lib` loaded last), M2 `saturate(I,J)`, Sage `I.saturation(J)` returns (ideal, exponent), msolve `-S` (32-bit prime fields only). Witness: (x², xy) : (x,y)^∞ = (x) removes the embedded origin (lab runs, both library orders).
- **Implicitization** of a parametrization x_i = f_i(t)/g(t): eliminate t and s from (g·x_i − f_i, 1 − s·g) (IVA Ch. 3 §3); dropping 1 − s·g adds components over the zeros of g.

## Membership and radical membership

- **Membership**: f ∈ I iff the normal form of f by a GB is 0. Reduction by the original generators is not a test: f = y³−z² reduces to itself by (x²−y, x³−z), yet f ∈ I (snippet below).
- **Certificate**: cofactors cᵢ with f = Σ cᵢ fᵢ, from Singular `lift(I,f)`, M2 `f // gens I`, Sage `f.lift(I)`, Magma `Coordinates(I,f)` on `IdealWithFixedBasis` ([Magma handbook, Groebner bases](https://magma.maths.usyd.edu.au/magma/handbook/groebner_bases); doc-verified). Check by exact expansion in any other system; the check needs no GB.
- **Radical membership / emptiness**: f ∈ √I iff 1 ∈ (I, 1−t·f) (Rabinowitsch). V(I) = ∅ over the algebraic closure iff 1 ∈ I; the cofactors of 1 are a Nullstellensatz certificate. Witness: std of (x², y², 1−t(x+y)) is (1), so x+y ∈ √(x²,y²) (lab run). Over R emptiness needs a Positivstellensatz certificate instead (`real-algebraic-geometry.md`).

## Decomposition and invariants

- `primdecGTZ` / `primdecSY` (Singular), `primaryDecomposition` (M2), Sage `primary_decomposition(algorithm='gtz'|'sy')`; minimal primes alone with `minAssGTZ`, `minimalPrimes`. Decomposition is over the coefficient field: over Q, x²+1 stays prime; use `absPrimdecGTZ` for the absolute decomposition.
- (x², xy) = (x) ∩ (x², y): dimension 1, but the origin is an embedded component, so the scheme is not reduced (all three systems agree, lab run).
- `dim`, `degree`/`mult`, `hilbPoly`, `hilbertSeries` read only leading terms: any exact GB gives them. Twisted cubic cone C = 2×2 minors of [[x,y,z],[y,z,w]]: Singular `dim`=2, `mult`=3, `hilbPoly`=1+3t; M2 `(dim C, degree C, codim C) = (2,3,2)`, `hilbertSeries C = (1−3T²+2T³)/(1−T)⁴`. Projective dimension is affine-cone dimension − 1.
- `vdim` counts solutions of a 0-dim ideal **with multiplicity** over the algebraic closure; count distinct points on the radical.

## Complexity reality

- Worst case is doubly exponential in n (lower bound via Mayr–Meyer 1982; upper bounds Giusti, Möller–Mora, Dubé), as summarized in [Bardet–Faugère–Salvy, *On the complexity of the F5 GB algorithm*, introduction](https://arxiv.org/abs/1312.1655). Do not promise polynomial time for general membership.
- The usable estimate: a degree-D grevlex GB of m homogeneous polynomials costs O(mD·C(n+D−1, D)^ω) field operations (BFS, Prop. 1). For a regular system in generic coordinates D is at most the index of regularity, itself at most Macaulay's bound Σ(dᵢ−1)+1 (BFS, §1.4 and eq. (1), after Lazard). So regular systems in generic coordinates are simply exponential in n; the crossover where a specific system becomes infeasible is decided by its actual degree of regularity, which you estimate by computing on random instances of growing n and watching the maximal degree (Singular `option(prot)`, msolve `-v 2`).
- Change of order: FGLM costs O(nD³) for a 0-dim ideal of degree D; sparse-FGLM in shape position is O(D(N₁ + n log D)) (Wiedemann) ([Faugère–Mou, *Sparse FGLM*, §1](https://arxiv.org/abs/1304.1238)). Positive-dimensional order changes use the Groebner walk (Singular `grwalk.lib`, `fwalk`).
- Coefficient growth over Q dominates in practice: use modular methods (below) or msolve; run first over a prime ≈ 2³¹ to learn the shape and timing.
- Cryptographic systems (MQ, HFE, MinRank) and their degree-of-regularity estimates belong to `math-post-quantum-cryptography` and `math-symmetric-cryptanalysis`.

## Trust: when is a GB over Q proved?

| Call | Default status |
|---|---|
| Singular `std`, `slimgb`, `groebner`; M2 `gb`, `groebnerBasis`; Sage default (`libsingular:groebner`) | Exact rational arithmetic: proved (up to software bugs) |
| Singular `modStd(I)` (exactness=1 default) | Verified to be a standard basis containing I; equal to a GB of I **only if I is homogeneous or the order is local**; otherwise "high probability" ([modstd.lib header](https://github.com/Singular/Singular/blob/spielwiese/Singular/LIB/modstd.lib)). `modStd(I,0)` skips the tests. `modSyz`, `modIntersect` are probabilistic |
| M2 `groebnerBasis(…, Strategy=>"F4"/"MGB")` | Only over ZZ/p, p < 2³²; elsewhere an error or silently the default algorithm ([M2 doc](https://macaulay2.com/doc/Macaulay2/share/doc/Macaulay2/Macaulay2Doc/html/_groebner__Basis.html)) |
| msolve over Q | Multi-modular, probabilistic; a final check over Q only for homogeneous input ([msolve paper §4](https://arxiv.org/abs/2104.03572)). Sage refuses `variety(..., algorithm='msolve')` unless `proof=False` ("msolve relies on heuristics", lab run). Linear algebra `-l 42/44/46` is probabilistic even mod p; `-l 45` re-proves mod p |
| Magma `GroebnerBasis` over Q | Modular linear algebra inside F4 ([Magma GB overview](http://magma.maths.usyd.edu.au/magma/info/topic_gb)); the handbook lists switches `SetGBGlobalModular`, `SetFaugereModular`. Verification status not stated on the pages consulted: verify as below |
| Sage `groebner_basis('giac', proba_epsilon=…)` | Probabilistic lifting by design |

**Upgrade any modular G to a proof** of G = GB(I): (1) every S-pair of G reduces to 0 (G is a GB of (G); Magma `IsGroebner`, or recompute `std` of G); (2) every generator of I reduces to 0 mod G (I ⊆ (G)); (3) every g ∈ G lies in I, shown by cofactors from `lift` (G ⊆ I). Step (3) is the one that fails for inhomogeneous modular output. A computation modulo one prime settles nothing over Q in either direction (unlucky primes exist); use it for shape and timing, then compute or verify over Q.

## Recipes

Singular (`Singular -q file`, load only `primdec.lib` and `modstd.lib`):

```singular
ring r = 0,(x,y,z),dp;
ideal I = x2-y, x3-z;  poly f = y3-z2;
reduce(f, std(I));          // 0
matrix T = lift(I, f); print(T);
matrix(I)*T - f;            // _[1,1]=0
```
Output: `0`, then `-x2y-y2-xz,` / `xy+z`, then `_[1,1]=0`.

Macaulay2 (`M2 --stop file.m2`, last line `exit 0`):

```macaulay2
R = QQ[x,y,z]; I = ideal(x^2-y, x^3-z); f = y^3-z^2;
print(f % I); c = f // gens I; print c
print((gens I)*c - matrix{{f}})
```
Output: `0`; `{2} | -x2y-y2-xz |`, `{3} | xy+z |`; `0`.

Sage (`python file.py` with `from sage.all import *`):

```sage
R.<x,y,z> = PolynomialRing(QQ, order='degrevlex')
I = R.ideal([x^2-y, x^3-z]); f = y^3-z^2
I.groebner_basis()            # [x^2 - y, x*y - z, y^2 - x*z]
f.lift(I)                     # [-x^2*y - y^2 - x*z, x*y + z]
I.elimination_ideal([x])      # Ideal (y^3 - z^2)
```

msolve (`msolve -f in.ms -o out.ms`; line 1 variables, line 2 characteristic, then polynomials comma-separated):

```text
x,y
0
x^2+y^2-4,
x*y-1
```
Default output: `[0, [1, [[[x-interval],[y-interval]], ...]]]`, four isolating boxes with dyadic endpoints (precision `-p`, default 128 bits). `-P 1` adds the rational parametrization; here the eliminating polynomial is listed as `[4, [1, 0, -4, 0, 1]]`, i.e. y⁴−4y²+1 (coefficients in increasing degree). An inconsistent system prints `[-1]:`; a positive-dimensional one `[1, nvars, -1, []]:` (lab: (x²−y, x³−z) gives `[1, 3, -1, []]:`). `-g 2` prints the reduced grevlex GB.

SymPy: no `lift`, so take the cofactors from a CAS above and check them here. Pitfalls: a float coefficient switches the domain to `RR` and a cancellation can make the ideal (1); `order=` accepts only `'lex'`, `'grlex'`, `'grevlex'` (`'degrevlex'` raises ValueError); `domain='ZZ'` returns a primitive but non-monic basis (SymPy 1.14: `[6*x+2]` gives `[3*x+1]`).

```python
from sympy import symbols, groebner, reduced, expand, Rational
x, y, z = symbols('x y z')
F = [x**2 - y, x**3 - z]
f = y**3 - z**2
# Reduction by the generators is not a membership test
assert reduced(f, F, x, y, z, order='lex')[1] == f
assert groebner(F, x, y, z, order='grevlex').contains(f)
# Certificate from Singular lift / M2 //, checked by exact expansion
c = [-x**2*y - y**2 - x*z, x*y + z]
assert expand(c[0]*F[0] + c[1]*F[1] - f) == 0
# Floats: 0.1*3 != 0.3 turns a consistent system into the unit ideal
G = groebner([x - 0.1*3, x - 0.3], x)
assert len(G.exprs) == 1 and G.exprs[0].is_number  # domain RR, basis [1.0]
assert groebner([x - Rational(3, 10), x - Rational(3, 10)], x).exprs == [x - Rational(3, 10)]
```
