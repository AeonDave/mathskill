# Certify a finite-field curve

Start with the exact field (including an irreducible modulus if coordinates live in an extension), equation/model, base-point encoding, claimed order `r` and cofactor `h`. Check nonsingularity over that field. In odd characteristic >3 the short-model test is `4a³+27b² ≠ 0`; that is **not** the discriminant test for a general binary Weierstrass model. Bind the decoded point to this equation before group arithmetic ([SEC 1 v2, §§3.1–3.2](https://www.secg.org/sec1-v2.pdf)).

| Question | Computation and certificate |
|---|---|
| Group size or point order? | Compute `N=E.cardinality(algorithm='pari')`, `t=q+1−N`; check `t²≤4q`, `N=hr`. PARI `ellcard(E)` dispatches; `ellsea(E)` requests SEA, **not** a factorization. On a fresh object, Sage `algorithm='all'` compares PARI and BSGS; not a sensible large-field default. See [Sage: cardinality](https://doc.sagemath.org/html/en/reference/arithmetic_curves/sage/schemes/elliptic_curves/ell_finite_field.html). |
| Independent order proof without repeating SEA? | Prove `r` prime, `P≠O`, `[r]P=O`; then `r` divides `N`. Count the multiples of `r` between `q+1−⌊2√q⌋` and `q+1+⌊2√q⌋`, inclusive. One multiple gives **exactly** `N`; `r>4√q` suffices. For composite candidate order `m` also check `[m/ℓ]P≠O` for every proved prime divisor `ℓ` of `m`. The Hasse argument needs the *order*, not an annihilator. [SafeCurves, “How do I verify the trace?”](https://safecurves.cr.yp.to/disc.html) |
| One-coordinate inputs? | In odd characteristic the quadratic twist has `Nt=q+1+t=2(q+1)−N`, not generally `N`. Factor `Nt` and prove its largest prime divisor `rt`; report `Nt/rt`. A small main cofactor says nothing about `rt`. For a Montgomery equation the square class of its cubic determines whether a generic `u` lifts on the curve or its twist; cubic roots are exceptional 2-torsion. This is **not** the sextic twist used for BLS12 G2 over `F_(p²)`. [SafeCurves, twist orders and combined-work table](https://safecurves.cr.yp.to/twist.html) |
| Additive or multiplicative transfer? | If `N=p` over `F_p`, flag the anomalous case **before** computing an embedding degree. Otherwise for prime `r∤q` compute `Mod(q,r).multiplicative_order()`; or certify `k` by `q^k≡1 (mod r)` and `q^(k/ℓ)≢1` for every prime `ℓ` dividing `k`. For a bounded test `1≤j≤B`, failure to find `q^j=1` proves only `k>B`. MOV/Frey–Rück is cheaper than rho only if the resulting field DLP plus transfer is cheaper; no universal cutoff `k=20`. [SafeCurves, Transfers](https://safecurves.cr.yp.to/transfer.html); for small `k` see [Pairings](pairings.md). |
| Small CM field? | **Ordinary** curve: let `d` be the signed squarefree part of `t²−4q`; take `D=d` if `d≡1 mod 4`, otherwise `D=4d`. Require `t²−4q=f²D`. `D` is the fundamental discriminant, not the discriminant of the integral endomorphism order, and not the Weierstrass discriminant. Small `D` can give fast automorphisms; it does not prove a subexponential prime-field ECDLP. [SafeCurves, Discriminants](https://safecurves.cr.yp.to/disc.html) |
| Ordinary binary extension curve? | For `E/F_(2^m)` examine each proper `k=F_(2^d)` with d dividing m. Vary `c≠0` in the big field; `c∈k` or `√(1/j(E))/c∈k` gives a hyperelliptic image but not necessarily a low genus. Magma `WeilDescentGenus(E,k,c)` prices the image before `C,f := WeilDescent(E,k,c)`; `HyperellipticImage` defaults to true. Require `f(P)` nonzero in the degree-zero class group (hence order `r` if `P` has prime order). For a nonhyperelliptic image the returned map may be to **divisors**, not implemented Jacobian elements. Compare the actual genus and relation/linear-algebra costs with `√r`. Composite `m` supplies candidate subfields, not a break. [Magma, Weil descent, incl. genus-31 example](https://docs.magma-maths.org/v2.30-1/ArithmeticGeometry/EllipticCurvesOverFiniteFields/ec_weil_desc.html); [Heß, §1](https://uol.de/f/5/inst/mathe/personen/florian.hess/pdf/weilrev.pdf). |
| Rigid generation? | Replay the public search: seed, admissible field/model, ordering, rejection tests and first acceptable coefficient. Reproducing a hash of an unexplained seed proves consistency, not absence of selection. P-256 has seed `c49d360886e704936a6678e1139d26b7819f7e90`; for Curve25519 the choice `A=486662` includes requirements on *both* orders. [SafeCurves, Rigidity](https://safecurves.cr.yp.to/rigid.html); [RFC 7748 (2016), App. A](https://www.rfc-editor.org/rfc/rfc7748#appendix-A). |

**Early-abort example (PARI/GP).** `ellsea(E,1)` returns 0 “as soon as it detects that the order has a small prime factor not dividing tors”; a composite order with only large factors is returned unchanged, and for `q≤523` the flag is ignored ([PARI, `ellsea`](https://pari.math.u-bordeaux.fr/dochtml/html-stable/Elliptic_curves.html#ellsea)). Below, the 0 stands for `1068=2²·3·89`, while over F_503 the composite `498=2·3·83` comes back. `gp -q file.gp` exits 0 after `error()`, so the check sets the exit status with `quit`.

```gp
E=ellinit([2,3],1009); n=ellcard(E);
v=[n,ellsea(E),ellsea(E,1),ellcard(elltwist(E)),ellsea(ellinit([2,3],503),1)];
print(v); quit(v!=[1068,1068,0,952,498])
```

Output in PARI/GP 2.17.4 (exit status 0): `[1068, 1068, 0, 952, 498]`.

**Counterexample to order-by-sampling.** Over F_7 every one of the nine points below passes the test `[3]T=O`. No number of samples will distinguish the exponent 3 from the group size 9 by this test. Two independent 3-torsion points prove that 9 divides the order; Hasse then determines it.

```sage
E = EllipticCurve(GF(7),[0,2]); pts = E.points()
P = next(T for T in pts if T)
Q = next(T for T in pts if T not in [0*P,P,-P])
assert len(pts) == 9 and all(3*T == E(0) for T in pts)
assert P.weil_pairing(Q,3).multiplicative_order() == 3
print(len(pts), P.order(), Q.order())
```
Output in Sage 10.10: `9 3 3`.

## SafeCurves is a particular set of tests, not a standards list

[Summary table, version 2017-01-22](https://safecurves.cr.yp.to/), checked 2026-12-09. Field, equation, base point and prime proofs; [rho](https://safecurves.cr.yp.to/rho.html) (`r≥2^200`), no additive transfer, `k≥(r−1)/100`, `|D|>2^100`, rigidity; then simple fast constant-time single-coordinate [ladder](https://safecurves.cr.yp.to/ladder.html), twist security (combined work ≥`2^100`), [complete formulas](https://safecurves.cr.yp.to/complete.html) and [indistinguishability from random strings](https://safecurves.cr.yp.to/ind.html). A failed *ladder* column does not mean there is no constant-time scalar multiplication. A passed *completeness* column does not make every implementation complete.

| SafeCurves row | Result; discriminating columns |
|---|---|
| Curve25519; Ed448-Goldilocks | Both pass every column. This is not a verdict on a particular signature verifier. |
| NIST P-256 | Fails rigidity, ladder, completeness, indistinguishability; passes the twist column. |
| secp256k1 | Fails discriminant (`D=−3`), ladder, completeness and indistinguishability; passes rigidity and twist. |
| brainpoolP256t1 | Fails ladder, twist, completeness, indistinguishability. The `t1` model in [RFC 5639 (2010), §3.4](https://www.rfc-editor.org/rfc/rfc5639#section-3.4) is isomorphic over the base field to `r1` by `(x,y)↦(xZ²,yZ³)` and has the same trace; RFC 5639 §2.2 itself calls it “the quadratic twist”, but it is **not** the nonsquare twist whose order is `p+1+t`. |
| BN(2,254) | Fails transfer and discriminant among others. This row is `y²=x³+2`; Ethereum BN254 is `y²=x³+3` over a different prime. BLS12-381 has no row. A pairing curve deliberately fails the large-embedding-degree test. |

For exact traces, both orders, prime subgroup witnesses and discriminant sizes on the named curves, use the [seven-curve parameter certificates](parameters.md).
