# Isogenies: specify which information crosses the boundary

An isogeny given by its kernel, an unspecified isogeny between two given curves, a path of prescribed degree, and the particular isogeny agreeing with published torsion images are different computational problems. The following distinctions change both the algorithm and the security conclusion.

## Known kernel: construct and verify the quotient

For a separable cyclic kernel `H=⟨P⟩` of prime order ℓ≠p, verify `P≠0`, `ℓP=0`. Vélu sums translations by the nonzero elements of H: away from poles the new x-coordinate at R is `x(R)+Σ(x(R+T)−x(T))`. The codomain and map are determined up to isomorphism; compare isomorphism over the *intended field*, degree and kernel, not printed coefficients. For large odd prime ℓ, [Bernstein–De Feo–Leroux–Smith (ANTS 2020)](https://velusqrt.isogeny.org/) compute the codomain and an evaluation in Õ(√ℓ) field operations via baby/giant reindexing and resultants. It is not possible to print Θ(ℓ) coefficients in √ℓ time. Sage [`algorithm='velusqrt'`](https://doc.sagemath.org/html/en/reference/arithmetic_curves/sage/schemes/elliptic_curves/hom_velusqrt.html) has an implementation cutoff: Sage 10.10 rejects degree 5 with “only implemented for odd degrees >= 9”. Admissible is not profitable: the same page puts the crossover against the Vélu-formula class at degree ≈100 at best and typically closer to ≈1000 (Sage 9.7 experiments).

```sage
E = EllipticCurve(GF(43),[1,0])
P = next(4*T for T in E.points() if 4*T)
f = E.isogeny(P); g = E.isogeny(P, algorithm='velusqrt')
assert P.order() == f.degree() == g.degree() == 11
assert not f(P) and not g(P) and f.codomain().is_isomorphic(g.codomain())
print(g.degree(), g.codomain().j_invariant())
```
Output in Sage 10.10: `11 41` (degree, codomain j).

## Which graph?

For prime ℓ≠p there are ℓ+1 cyclic order-ℓ subgroups of geometric ℓ-torsion. Keep edge multiplicities; discarding loops or identifying parallel edges changes the adjacency operator. Frobenius-stable kernels give rational isogenies; this need not give rational generators. For the full supersingular component over F_(p²) use the Brandt/Hecke graph (nontrivial eigenvalues bounded by 2√ℓ); in the uncomplicated case p≡1 mod 12 it is an undirected (ℓ+1)-regular Ramanujan graph. At j=0,1728 account for automorphisms before using a symmetric adjacency matrix. Expansion means short mixing, **not** a short algorithm to find a path between specified vertices. For ordinary components over F_q, [Sutherland, *Isogeny volcanoes*, Remark 4, Thm 7 and Remark 8](https://msp.org/obs/2013/1-1/obs-v1-n1-p25-s.pdf): away from 0,1728 the surface has horizontal edges controlled by splitting in the CM order, vertical edges change the ℓ-part of the conductor; below the surface there is a unique ascending edge. Do not apply that navigation rule to the full supersingular graph.

A walk on *models*, displaying geometric j-invariants. Avoid the last two j-values to get a visible path here; this is not a general sampler for nonbacktracking edges (the reverse **isogeny** is the dual, not any edge to a previous j).

```sage
K = GF(59^2,'a'); E = EllipticCurve(K,[1,0]); path = [E.j_invariant()]
assert E.is_supersingular()
for i in range(3):
    edges = E.isogenies_prime_degree(2)
    assert len(edges) == 3
    phi = next(f for f in edges if f.codomain().j_invariant() not in path[-2:])
    E = phi.codomain(); path.append(E.j_invariant())
print(path)
```
Output in Sage 10.10: `[17, 48, 28, 15]`. The example checks the three kernels at each visited model, not the spectrum of the whole graph.

## CSIDH: signed class-group steps, not arbitrary graph edges

For the CSIDH family `p=4∏ℓ_i−1` prime with distinct odd ℓ_i, the starting curve `y²=x³+x` is supersingular over F_p. Distinguish the commutative **F_p-rational** order `Z[π]` with `π²=−p` from the full quaternionic endomorphism ring. The invertible ideal `(ℓ,π−1)` selects the +1 Frobenius eigenspace; its conjugate `(ℓ,π+1)` selects the −1 eigenspace (rational points on the twist after transport). Composition gives the class-group action on the appropriate F_p-isomorphism classes; the ideal class, not an exponent vector as a unique integer encoding, acts. [Castryck et al. (2018), “Computing the group action”, Alg. 2](https://eprint.iacr.org/2018/383.pdf).

One signed ℓ=3 step for p=4·3·5−1 and its inverse. The inverse kernel is rational *as a subgroup*, though its generator is not F_p-rational. Enumerating all points here replaces torsion sampling only on this tiny field.

```sage
p = 59; E = EllipticCurve(GF(p),[1,0]); ell = 3
P = next(20*T for T in E.points() if 20*T)
phi = E.isogeny(P); C = phi.codomain()
assert P.order() == phi.degree() == ell and phi(P) == C(0)
assert E.is_supersingular() and C.cardinality() == p+1
K = GF(p^2,'i'); C2 = C.change_ring(K)
R = next(T for T in C2.points() if T and ell*T == 0
         and C2(T[0]^p,T[1]^p) == -T)
back = C2.isogeny(R)
Cback = EllipticCurve(GF(p),[GF(p)(a) for a in back.codomain().a_invariants()])
assert Cback.is_isomorphic(E)  # over F_p, not only after extension
assert all(phi.dual()(phi(T)) == ell*T for T in E.points())
print(E.j_invariant(), C.j_invariant(), back.codomain().j_invariant())
```
Output in Sage 10.10: `17 47 17`. The last equality of j-values alone would not distinguish twists; the code checks an F_p-isomorphism and the dual composition separately.

**Quantum estimate: ask for oracle cost, depth and memory.** Vectorization of an abelian action gives a hidden shift. A Kuperberg-type sieve has subexponential query complexity in the bit length of the class group (original sieve: `2^O(√log |Cl|)`), not a Shor polynomial-time discrete log. For CSIDH-512, [Peikert, *He Gives C-Sieves*, §4 and Fig. 1](https://web.eecs.umich.edu/~cpeikert/pubs/csidh-sieve.pdf) reports ~2^16 coherent action queries with 2^40 bits of quantumly addressable classical memory, or ~2^19.3 with 2^32 such bits. The same study estimates ~2^26 and ~2^39 queries for -1024 and -1792 with 2^40 bits. These are not T-gate counts: Fig. 1's T column (2^60, 2^74, 2^90 at 2^40 bits for -512, -1024, -1792) assumes an oracle costing little more than the best-case evaluation. Earlier Bonnetain–Schrottenloher estimates used ~2^32.5 queries and ~2^31 quantum memory for -512. The [CSIDH designers' response (2018), Analysis](https://csidh.isogeny.org/analysis.html) challenges the cost *per query*: evaluating in superposition precludes ordinary input-dependent branches and must include torsion-point generation and prime-field arithmetic; it quotes Bernstein–Lange–Martindale–Panny at 2^40 quantum operations on 2^40 qubits for **one** CSIDH-512 oracle call. Peikert's subsequent analysis varies the coherent oracle cost and MAXDEPTH. An AES category does not follow from either a 512-bit p or a query exponent alone.

## SIDH/SIKE versus endpoint-only problems

SIDH gives more than `E0,E1`: for a secret smooth-degree isogeny φ it publishes the images of a **basis of complementary coprime torsion**. This describes φ on an entire subgroup. On products of elliptic curves these data constrain a polarized isogeny and its splitting. The 2022 results concern the particular secret isogeny compatible with this extra information; a random starting curve is not a repair.

| Result | Input/hypothesis that matters |
|---|---|
| [Castryck–Decru, 2022 announcement, EUROCRYPT 2023](https://eprint.iacr.org/2022/975) | Kani reducibility on products uses the auxiliary point images. Particularly effective with a small-degree nonscalar endomorphism of E0; authors report ~10 minutes on one core for SIKEp434. Their general heuristic polynomial estimate with known End(E0) excludes factoring certain parameter-dependent integers. |
| [Maino–Martindale, 2022](https://eprint.iacr.org/2022/1026); [Maino–Martindale–Panny–Pope–Wesolowski, EUROCRYPT 2023](https://eprint.iacr.org/2023/640) | The arbitrary-starting-curve analysis gives a subexponential attack without End(E0); with known ring the latter paper proves polynomial time under GRH. Do not ascribe the unconditional arbitrary-starting-curve polynomial bound to this surface argument. |
| [Robert, 2022, §2 (EUROCRYPT 2023)](https://eprint.iacr.org/2022/1038.pdf) | Higher dimension (up to 8), classical polynomial time for SIDH parameters even with random E0; randomized parameter precomputation. Does not provide a polynomial-time endpoint-only path finder, vectorization of CSIDH, or a forgery of SQIsign. |

## What Deuring makes equivalent

Fix an identification `End(E0)≅O0` with a maximal order in the quaternion algebra ramified at p and ∞. For an integral left ideal I of norm prime to p, the kernel consists of points annihilated by **all** its elements; the quotient isogeny has degree the ideal norm, and the right order represents the endomorphism ring of the quotient. An abstract maximal order does not supply evaluable endomorphisms or a secret right-order identification. [Original SQISign, §2.3 and Remark 1](https://eprint.iacr.org/2020/1240.pdf).

- [Wesolowski (2021), abstract](https://eprint.iacr.org/2021/919): path finding by ℓ-isogenies and EndRing are equivalent by expected-polynomial reductions **assuming GRH**.
- [Herlédan Le Merdy–Wesolowski, 2026 revision, Thm 1, §2.5](https://arxiv.org/pdf/2502.17010): unrestricted Isogeny, EndRing (an evaluable basis), MaxOrder (abstract quaternion order), HomModule (a lattice basis), OneEnd (one nonscalar endomorphism) are equivalent by *unconditional probabilistic polynomial-time reductions*. This is not a hardness proof. Specifying degree a power of ℓ is **not** a harmless reformulation: the reduction from ℓ-IsogenyPath to EndRing still uses GRH. Thm 2's worst-to-average statements have further exceptions: GRH for source ℓ-IsogenyPath, or target MaxOrder/MaxOrderQ with p≡1 mod 8; the specified-model MaxOrderQ reductions need access to the model oracle.

## Higher-dimensional representations used constructively

- **Signatures.** [SQIsignHD (2023)](https://eprint.iacr.org/2023/436) represents an elliptic isogeny as a component of a more easily evaluated product isogeny: dimension 4 for speed, dimension 8 for the more rigorous variant. [SQIsign2D-West (2024), §§1–2 and Def. 19](https://www.normalesup.org/~robert/pro/publications/articles/sqisign2d.pdf) gives a dimension-2 representation and faster verification; the reduction uses an oracle supplying random isogenies, not just unqualified EndRing hardness. For the actual submission use the [SQIsign v3.0 specification, 2026-09-01](https://sqisign.org/), not the timing or wire format of an earlier variant. As of **2026-12-09** NIST lists SQIsign as a [round-three additional signature candidate](https://csrc.nist.gov/projects/pqc-dig-sig/round-3-additional-signatures), **not a standard**. [NIST IR 8610, May 2026, SQIsign evaluation](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8610.pdf) describes the change from the original KLPT-based construction and why the SIDH auxiliary-torsion break does not apply.
- **Encryption.** [FESTA (2023)](https://eprint.iacr.org/2023/660) uses the ability to evaluate a hidden isogeny *given the trapdoor* constructively; its trapdoor function and its transformed PKE are different security objects. [QFESTA (2023)](https://eprint.iacr.org/2023/1468) uses quaternion methods so evaluation needs (2,2)- and 3-isogenies. Distinguish passive public-key claims from [Moriya et al., PQCrypto 2024](https://www.maths.ox.ac.uk/system/files/attachments/pqcrypto2024-Moriya_0.pdf) and the [2026 masked-degree variant analysis](https://eprint.iacr.org/2026/1240): the latter assumes an adaptive checking oracle and excludes POKE-4D from its demonstrated coverage. These are research schemes, not NIST selections by association with SQIsign.
