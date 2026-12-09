# ECDLP: price the particular instance

## Select the search space before counting additions

- **Known point order** `m=∏ℓ^e`: project to each Sylow component by `m/ℓ^e`; Pohlig–Hellman costs `e` order-ℓ logs per component, plus scalar multiplications and CRT. One large prime times a smooth cofactor is not a smooth order. An order-ℓ residue is not a log mod `m`. Certify a candidate on the original relation `sP=Q`, not just after projection ([Sutherland, Lecture 9, §9.5](https://math.mit.edu/classes/18.783/2022/LectureNotes9.pdf)).
- **Prime order r, unrestricted scalar**: parallel rho takes an *expected* `√(πr/2) ≈ 1.253√r` additions summed over all machines, `√(πr/4) ≈ 0.886√r` on negation orbits; neither is a worst case or a wall time. A walk on `{±R}` falls into fruitless 2-cycles unless they are handled: [Bernstein–Lange–Schwabe (2011), abstract](https://eprint.iacr.org/2011/003) reach “almost twice the speed” of the 2009 secp112r1 code, mostly from a branchless negation walk, the rest from modular arithmetic. Divide `r` by a larger orbit size `m` inside the root (`m=6` when `j=0`: secp256k1, BN) only if the automorphism is cheaper than an addition **and** its eigenvalue on `⟨P⟩` is known.
- **Distinguished points**: with reporting density θ expect `0.886·θ√r` stored points and walks of `1/θ` steps; each record needs the coefficients `(a,b)` of `R=aP+bQ` or a seed to recompute them. [Bernstein et al., 2016, target117 results](https://eprint.iacr.org/2016/382.pdf) used θ=2^−30 on a 117.35-bit order, expected 379,821,956 distinguished points and needed 968,531,433 (2.55×). The stopping time has that much variance: an overrun of this size is not evidence of a wrong order.
- **Certified interval [a,b]**: shift the target to `Q−aP`; for width `w=b−a<r`, BSGS costs order √w time **and storage**, kangaroo order √w expected time at low storage. The four-kangaroo estimate is ~1.71√w group operations under the walk/uniform-target model, not the negation-rho constant. A biased scalar without a containing interval does not give this bound (for biased nonces use `math-lattice-cryptanalysis`). [Galbraith, *Random walks*, “DLP in an Interval”](https://www.math.auckland.ac.nz/~sgal018/ECC2012.pdf).

## Two transfers that look similar only in the output

**Trace one.** On `E/F_p` with `#E(F_p)=p`, lift the curve and points to the p-adics. Multiplication by p lands in the formal group; its first quotient gives a map into the *additive* field. If the chosen lift of the curve is the canonical lift, both formal logarithms vanish modulo p² and the quotient is 0/0: change the lift, do not conclude anything. Smart, Satoh–Araki and Semaev apply only when `#E(F_p)=p`. [Sage, `padic_elliptic_logarithm`](https://doc.sagemath.org/html/en/reference/arithmetic_curves/sage/schemes/elliptic_curves/ell_point.html) implements Smart's method “with a loop to avoid the canonical lift”. Run in Sage 10.10 (2026-12-09); on a curve with `p+2` points the same call returns a value that fails the assertion:

```sage
p = 101; F = GF(p)
E = next(C for a in F for b in F if 4*a^3+27*b^2
         if (C := EllipticCurve(F,[a,b])).cardinality() == p)
P = next(P for P in E.points() if P); Q = 37*P
s = P.padic_elliptic_logarithm(Q,p)
assert s == 37 and s*P == Q
print(E.a4(), E.a6(), s)
```
Output: `1 32 37` (coefficients and recovered log).

**MOV/Frey–Rück.** For prime `r≠p`, use a pairing whose value on the base has exact order r. Weil pairs two r-torsion points; a reduced Tate pairing takes a class in the second argument. The multiplicative DLP costs what it does in the actual field, not `O(k)` because the embedding degree is k. Here `p≡3 mod 4`, `y²=x³−x` is supersingular and `(x,y)↦(−x,iy)` with `i²=−1` supplies the independent argument. Pairing with P itself, or with any multiple of P, collapses every Weil value to 1 ([Sage, `weil_pairing`](https://doc.sagemath.org/html/en/reference/arithmetic_curves/sage/schemes/elliptic_curves/ell_point.html): its first example has `Px.weil_pairing(17*Px,41) == 1`). Sage 10.10:

```sage
F = GF(43); E = EllipticCurve(F,[-1,0]); r = 11
P = next(4*T for T in E.points() if 4*T)
assert P.order() == r and Mod(43,r).multiplicative_order() == 2
A.<x> = PolynomialRing(F)
K.<i> = GF(43^2, modulus=x^2+1)
C = E.change_ring(K); P = C(P); R = C(-P[0],i*P[1])
Q = 7*P; g = P.weil_pairing(R,r); v = Q.weil_pairing(R,r)
assert P.weil_pairing(P,r) == 1 and g.multiplicative_order() == r
s = discrete_log(v,g,ord=r)
assert s == 7 and s*P == Q
print(g.multiplicative_order(), s)
```
Output: `11 7` (order of the pairing value and recovered log).

## Index calculus: which asymptotic varies?

| Group | Applicable comparison | What it does not prove |
|---|---|---|
| `E(F_(q^n))`, small fixed n, q growing | Gaudry restricts scalars, chooses a factor base of dimension one and solves point-decomposition systems. A Semaev summation polynomial vanishes for suitable choices of signs of points with those abscissae; split relations still need actual points and consistent signs. [Gaudry, JSC 2009, abstract](https://www.sciencedirect.com/science/article/pii/S074771710800182X) gives **heuristic** Õ(q^(4/3)) for n=3 and Õ(q^(3/2)) for n=4 (also genus 2 over F_(q²)). These costs model relation generation; they do not prove a uniform Gröbner-degree bound. | Do not transplant a fixed-n exponent to n growing or to a prime field. A zero of the polynomial over an algebraic closure need not give a rational decomposition. |
| Growing n and q | [Diem, *On the discrete logarithm problem in elliptic curves*, Compositio Math. 147 (2011), §1, main Theorem and Result 3](https://doi.org/10.1112/S0010437X10005075): proved expected `exp(O(max(log q,n²)))`; if `a√log q ≤ n ≤ b√log q` for fixed `0<a<b`, this is `exp(O((log(q^n))^(2/3)))`. | Not a proved subexponential algorithm for arbitrary `F_(2^n)` with fixed q=2 or for P-256; for the conditional 2026 prime-field claims see [Records and frontier](records.md). Do not equate solving degree bounds conjectured for a summation-polynomial system with this theorem. |
| Hyperelliptic Jacobian or image of GHS | Work in `Pic⁰(C)(F_q)`, with reduced divisors, not in `C(F_q)`. [Diem, 2006, main Theorem](https://arxiv.org/pdf/math/0606607): fixed g≥2, bounded-degree plane model, degree-zero class group **cyclic or supplied with a basis of known orders**, expected Õ(q^(2−2/g)). For g=3 this is Õ(q^(4/3)), below q^(3/2) for generic search in a group of size ~q³. For g=2 both exponents are 1. | The practical double-large-prime variant and the variant admitting a rigorous analysis are not the same; see [Gaudry–Thomé–Thériault–Diem, §7](https://eprint.iacr.org/2004/153.pdf). On a descended curve first show the image of the designated point still has order r. |

## Input-domain failures are not faster generic ECDLPs

For SEC 1 full public keys check in the standard's order: `Q≠O`, both coordinates in field range, the curve equation, `[r]Q=O` ([SEC 1 v2, §3.2.2.1](https://www.secg.org/sec1-v2.pdf); the last step is implied by the others when `h=1`). On a group of order hr with r prime and r∤h this selects the designated subgroup. If full rational r-torsion has rank two, annihilation by r alone does not pick a line. On a correct full-point model cofactor clearing *changes* Q and can produce O; it does not validate the encoded Q.

- Short Weierstrass addition and doubling use `a` but never `b`, so a reused scalar multiplies points of `y²=x³+ax+c` for any `c` the peer chooses. Each query on a point of small order ℓ leaks the scalar mod ℓ; residues for coprime orders determine it only modulo their **product**, which must exceed `r` (or the remaining interval must be finished by kangaroo). The attack fails as soon as the receiver checks the equation or `[r]Q=O` on the received point ([Antipa et al., PKC 2003, §3 Def. 1 and §4](https://iacr.org/archive/pkc2003/25670211/25670211.pdf)).
- X25519 is not SEC 1 full-point ECDH. Its single-coordinate ladder uses adjacent multiples with fixed difference; the differential-addition formula is not a general addition law, and the final `x2·z2^(p−2)` maps `z2=0` to 0 instead of failing. Clamping clears small torsion of both curve and twist, but a small-order input can yield an all-zero shared value. [RFC 7748 (2016), §§5–7](https://www.rfc-editor.org/rfc/rfc7748#section-5) mandates acceptance/reduction of noncanonical field encodings, specifies input masking for X25519, and makes the all-zero check optional at the primitive's DH interface; a protocol requiring contributory behaviour must make that check itself.
- Ed25519 verification in [RFC 8032 (2017), §5.1.7](https://www.rfc-editor.org/rfc/rfc8032#section-5.1.7) allows the cofactored equation `[8S]B=[8]R+[8k]A`; checking the unmultiplied equation is sufficient, **not equivalent** on mixed-order inputs. Neither clamping the signing scalar nor decoding an Edwards point proves received A has order r. If the abstraction needed is a prime-order group with canonical encodings, use the actual `ristretto255` or `decaf448` decode/encode/equality functions and their invalid vectors ([RFC 9496 (2023), §§4–5, Apps. A.2/B.2](https://www.rfc-editor.org/rfc/rfc9496)); multiplying an Edwards point by 8 is not a Ristretto encoding.

**Invalid-curve key recovery (runs alone).** The oracle multiplies any received pair by `d` with formulas that never read `b`; points of prime order ℓ on other curves `y²=x³+ax+c` give `d mod ℓ`, and CRT finishes once `∏ℓ>r`. With an equation check in the oracle every query below is rejected (the code asserts each one is off-curve). The primes ℓ≤193 already have product >2^256, and a residue costs ℓ comparisons, or √ℓ by BSGS when the point itself is returned; an x-only or hashed output gives each residue up to sign.

```python
from math import prod
p, a, b, d = 1009, 2, 25, 777         # victim: y^2=x^3+ax+b, prime order r=991, secret d
def add(P, Q):                         # affine chord-tangent law: uses a, never b
    if P is None or Q is None: return P or Q
    (x1, y1), (x2, y2) = P, Q
    if x1 == x2 and (y1+y2) % p == 0: return None
    m = (3*x1*x1+a)*pow(2*y1, -1, p) if P == Q else (y2-y1)*pow(x2-x1, -1, p)
    x3 = (m*m-x1-x2) % p
    return x3, (m*(x1-x3)-y1) % p
def mul(k, P):
    R = None
    while k:
        if k & 1: R = add(R, P)
        P, k = add(P, P), k >> 1
    return R
def order(P):
    n, R = 1, P
    while R: R, n = add(R, P), n+1
    return n
def point(c):                          # an affine point of y^2=x^3+ax+c
    return next((x, y) for x in range(p) for y in range(p) if (y*y-x**3-a*x-c) % p == 0)
G = point(b); r = order(G)
assert r == 991 and all(r % q for q in range(2, 32))
oracle = lambda P: mul(d, P)           # the flaw: no curve-equation check
res = {}                               # ell -> d mod ell
for c in range(1, p):
    if c == b or (4*a**3+27*c*c) % p == 0: continue
    T = point(c); n = order(T)
    for ell in (2, 3, 5, 7, 11, 13, 17, 19, 23):
        if n % ell == 0 and ell not in res:
            S = mul(n//ell, T)                      # order ell on the wrong curve
            assert (S[1]**2-S[0]**3-a*S[0]-b) % p   # an equation check rejects S
            res[ell] = next(k for k in range(ell) if mul(k, S) == oracle(S))
    if prod(res) > r: break
M = prod(res)
s = sum(v*(M//l)*pow(M//l, -1, l) for l, v in res.items()) % M   # CRT
assert M > r and s == d and mul(s, G) == oracle(G)
print(r, sorted(res), s)
```
Output: `991 [2, 5, 7, 11, 13] 777` (group order, moduli used, recovered scalar).
