# Seven reproducible prime-field group certificates

The trace is the compact exact encoding of **both** orders: `#E=p+1−t`, `#E_twist=p+1+t`; the designated base-point order is exactly `(p+1−t)/h`. The code gives each `p` and signed `t` in full. Read `rt` as the largest prime divisor of the *quadratic* twist order over the same field, not the pairing subgroup on a higher-degree twist.

Write Δ=t²−4p (not the Weierstrass discriminant). The absolute discriminants for P-256, brainpoolP256r1, Curve25519 and Ed448 have 258, 253, 255 and 448 bits respectively.

| Group | h | Exact embedding degree of r | CM field discriminant D | bits(rt) |
|---|---:|---|---|---:|
| P-256 | 1 | (r−1)/3 | Δ | 241 |
| secp256k1 | 1 | (r−1)/6 | −3 | 220 |
| brainpoolP256r1 | 1 | (r−1)/2 | Δ/25 | **89** |
| Curve25519 | 8 | (r−1)/6 | Δ/4 | 253 |
| Ed448 | 4 | (r−1)/2 | Δ/4 | 447 |
| BLS12-381 G1 | (z−1)²/3, z=−0xd201000000010000 | 12 | −3 | 168 |
| Ethereum BN254 G1 | 1 | 12 | −3 | **94** |

Inputs: [SEC 2 v2 (2010), §§2.4.1–2, secp256k1 and secp256r1](https://www.secg.org/sec2-v2.pdf); [NIST SP 800-186 (2023), P-256](https://csrc.nist.gov/pubs/sp/800/186/final); [RFC 5639 §3.4 (2010), brainpoolP256r1](https://www.rfc-editor.org/rfc/rfc5639#section-3.4); [RFC 7748 §4 (2016), Montgomery u=9](https://www.rfc-editor.org/rfc/rfc7748#section-4); [RFC 8032 Table 2 (2017), Edwards y and d](https://www.rfc-editor.org/rfc/rfc8032#section-5.2). The sign of a lift does not affect its order. Convert **edwards448** itself here; do not identify an Ed448 public-key encoding with an X448 input. For pairing parameters use the [CFRG pairing-friendly curves draft -16 (2026-11-16), §4.2.1, BLS12-381](https://www.ietf.org/archive/id/draft-irtf-cfrg-pairing-friendly-curves-16.html) and [EIP-197, Definition of the groups (2017), alt_bn128](https://eips.ethereum.org/EIPS/eip-197); neither name denotes a NIST-recommended DH curve.

**Replay (Sage 10.10, about 85 s on one core; output below pasted from the run of 2026-12-09).** Save the [SafeCurves prime-proof index](https://safecurves.cr.yp.to/primeproofs.html) as `primeproofs.html` in the working directory (162,001 bytes on that date). It supplies factor hints so the check does not have to rediscover large factors of `r−1` or `4p−t²`. No downloaded code or claimed proof is run: each used factor is proved prime and divided out to exhaustion. For the two CM families, the square-quotient test against the fundamental discriminant −3 suffices. For each curve the prime-order point and Hasse bound certify the count independently of PARI. Without the hint file, `factor(proof=True)` and `Mod(p,r).multiplicative_order()` reproduce every entry for the six other curves in under two minutes each and the Ed448 twist and discriminant in a few more; only the Ed448 embedding degree needs the hints (Sage did not factor the 446-bit `r−1` in 15 minutes).

```sage fragment
# Sage syntax. The abscissa suffices: the two lifts are negatives.
p256 = 2^256-2^224+2^192+2^96-1
p448 = 2^448-2^224-1
F = GF(p448); d = F(-39081); B = 4/(1-d); A = 2*(1+d)/(1-d)
y = F(298819210078481492676017930443930673437544040154080242095928241372331506189835876003536878655418784733982303233503462500531545062832660)
# B*v^2 = u^3+A*u^2+u; X=B*u, Y=B^2*v.
z = -0xd201000000010000
r381 = z^4-z^2+1; p381 = (z-1)^2*r381//3+z
bn = 4965661367192848881
p254 = 36*bn^4+36*bn^3+24*bn^2+6*bn+1
rows = [
 ('P-256',p256,[-3,0x5ac635d8aa3a93e7b3ebbd55769886bc651d06b0cc53b0f63bce3c3e27d2604b],0x6b17d1f2e12c4247f8bce6e563a440f277037d812deb33a0f4a13945d898c296,1,89188191154553853111372247798585809583),
 ('secp256k1',2^256-2^32-977,[0,7],0x79be667ef9dcbbac55a06295ce870b07029bfcdb2dce28d959f2815b16f81798,1,432420386565659656852420866390673177327),
 ('brainpoolP256r1',0xa9fb57dba1eea9bc3e660a909d838d726e3bf623d52620282013481d1f6e5377,[0x7d5a0975fc2c3057eef67530417affe7fb8055c126dc5c6ce94a4b44f330b5d9,0x26dc5c6ce94a4b44f330b5d9bbd77cbf958416295cf7e1ce6bccdc18ff8c07b6],0x8bd2aeb9cb7e57cb2c4b482ffc81b7afb9de27e1e3bd23c23a4453bd9ace3262,1,300418416528525664980082381967979838673),
 ('Curve25519',2^255-19,[0,486662,0,1,0],9,8,-221938542218978828286815502327069187962),
 ('Ed448',p448,[0,A*B,0,B^2,0],B*(1+y)/(1-y),4,28312320572429821613362531907042076847709625476988141958474579766324),
 ('BLS12-381',p381,[0,4],0x17f1d3a73197d7942695638c4fa9ac0fc3688c4f9774b905a14e3a3f171bac586c55e83ff97a1aeffb3af00adb22c6bb,(z-1)^2//3,z+1),
 ('BN254',p254,[0,3],1,1,6*bn^2+1)]
# Integer factors are hints, not trusted certificates.
import re
from pathlib import Path
pool = {ZZ(i) for i in re.findall(r'href=proof/(\d+)\.html',
                                    Path('primeproofs.html').read_text())}
pool.update([29833,1860277,574969,3253197097,949639736346077761,
    204191388993823276417,198836391908022485098187219167493839452296853246577,
    1471,4622707,3034771,176675881,153004868066813576436241,13078928462937789251022701371])
def split(n):
    fs = []
    for a in sorted(pool):
        if n%a: continue
        assert a.is_prime(proof=True)
        while n%a == 0: fs.append(a); n //= a
    assert n == 1
    return fs

expected = [(3,258,241),(6,2,220),(2,253,89),(6,255,253),(2,448,447),
            (0,2,168),(0,2,94)]
for (name,p,model,x,h,t), (idx,db,tb) in zip(rows,expected):
    assert p.is_prime(proof=True)
    F = GF(p); E = EllipticCurve(F,model); P = E.lift_x(F(x))
    N = E.cardinality(algorithm='pari'); r = N//h
    assert N == p+1-t == h*r and r.is_prime(proof=True)
    assert r^2 > 16*p and P and not r*P
    Nt = E.quadratic_twist().cardinality(); assert Nt == p+1+t
    rt = max(split(Nt)); assert rt.nbits() == tb
    if idx:
        k = r-1
        for ell in split(r-1):
            if k%ell == 0 and power_mod(p,k//ell,r) == 1: k //= ell
        assert k*idx == r-1
        fs = split(4*p-t^2); D = -prod(a for a in set(fs) if fs.count(a)%2)
        if D%4 != 1: D *= 4
    else:
        k = 12; D = -3
        assert power_mod(p,k,r) == 1 and all(power_mod(p,k//a,r) != 1 for a in (2,3))
        assert (4*p-t^2)%3 == 0 and ((4*p-t^2)//3).is_square()
    assert abs(D).nbits() == db
    conductor = {'P-256':1,'brainpoolP256r1':5,'Curve25519':2,'Ed448':2}.get(name)
    if conductor: assert t^2-4*p == conductor^2*D
    print(name, r.nbits(), h, t, rt.nbits(), flush=True)
```

Output columns: name, bits(r), h, t, bits(rt).
```text
P-256 256 1 89188191154553853111372247798585809583 241
secp256k1 256 1 432420386565659656852420866390673177327 220
brainpoolP256r1 256 1 300418416528525664980082381967979838673 89
Curve25519 253 8 -221938542218978828286815502327069187962 253
Ed448 446 4 28312320572429821613362531907042076847709625476988141958474579766324 447
BLS12-381 255 76329603384216526031706109802092473003 -15132376222941642751 168
BN254 254 1 147946756881789318990833708069417712967 94
```
