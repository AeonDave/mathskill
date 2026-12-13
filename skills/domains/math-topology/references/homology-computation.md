# Homology and cohomology computation

The SageMath calls use 10.10. GAP HAP, Kenzo, CHomP and Perseus entries follow their documentation.

## Choose the pipeline

| Input | Reduce first | Then | Watch for |
|---|---|---|---|
| Simplicial complex, ≤ 10⁵ simplices | nothing | Sage `homology()` (SNF via PARI) | Default reduced homology |
| Large simplicial/cubical complex | discrete Morse matching, coreductions, edge collapse | SNF on the Morse complex | Reduction is exact; the matching must be acyclic |
| Cubical data (images, voxels, rigorous dynamics) | cubical coreduction | CHomP, HAP `PureCubicalComplex`, Perseus | Pixel adjacency convention changes H₁ |
| Δ-complex or CW with known boundary maps | none | `ChainComplex` or SymPy SNF of the cellular boundaries | Signs and orientation of attaching maps |
| Group G, H_n(G, Z) | free resolution | GAP HAP `GroupHomology(G, n)` (`math-group-theory` owns it) | Degree limited by resolution size |

- SNF over Z: for `∂_{k+1}` with invariant factors `d_1 | d_2 | …`, `H_k = Z^{n_k − rank ∂_k − rank ∂_{k+1}} ⊕ ⊕ Z/d_i` over the `d_i > 1`. Intermediate coefficient growth is the real cost at scale; Sage's `'dhsw'` option (Dumas–Heckenbach–Saunders–Welker elimination) is chosen automatically for large matrices under `algorithm='auto'` (Sage 10.10 docstring; default is `'pari'`).
- Field coefficients cost only ranks and scale much further (sparse elimination, mod-p). Run at least p = 2 and a large odd prime: a jump in a Betti number between them is p-torsion in H_{k} or H_{k−1} (universal coefficients). Two primes agreeing does not exclude torsion at a third prime; only an integral SNF or a complete bad-prime list certifies the integral answer.
- Discrete Morse theory (Forman): an acyclic matching leaves a Morse complex with one cell per critical cell and the same homology; computing its boundary requires gradient-path enumeration. [Mischaikow–Nanda 2013](https://doi.org/10.1007/s00454-013-9529-6) extend it to filtrations; it is the engine of Perseus. Perseus 6 ([page, version 6.1.0](https://people.maths.ox.ac.uk/nanda/perseus/), read 2026-12-09) states that one run returns the rational barcode with every prime p where F_p differs, plus homology over Z.

## Verified Sage calls

```sage
sage: K = simplicial_complexes.RealProjectivePlane()
sage: K.homology(); K.cohomology()
{0: 0, 1: C2, 2: 0}
{0: 0, 1: 0, 2: C2}
sage: simplicial_complexes.KleinBottle().homology()
{0: 0, 1: Z x C2, 2: 0}
sage: X = K.product(K, rename_vertices=True); X.homology(), X.f_vector()
({0: 0, 1: C2 x C2, 2: C2, 3: C2, 4: 0}, [1, 36, 405, 1270, 1500, 600])
```

`simplicial_complexes.KleinBottle().cohomology_ring(ZZ)` raises `ValueError: the coefficient ring must be a field` (Sage 10.10).

H₃(RP² × RP²) = Tor(Z/2, Z/2) = Z/2: a Künneth Tor term in a degree where neither factor has homology. A rational or F₃ computation sees nothing; F₂ sees extra classes in degrees 2, 3 and 4.

Cohomology rings and Steenrod squares (field coefficients; basis elements are `h^{deg,index}`):

```sage
sage: K = simplicial_complexes.RealProjectivePlane()
sage: H = K.cohomology_ring(GF(2)); x = H.basis()[1,0]
sage: x**2, x.Sq(1)
(h^{2,0}, h^{2,0})
sage: C = simplicial_complexes.ComplexProjectivePlane()      # 9-vertex triangulation
sage: C.homology(), C.f_vector()
({0: 0, 1: 0, 2: Z, 3: 0, 4: Z}, [1, 9, 36, 84, 90, 36])
sage: y = C.cohomology_ring(GF(2)).basis()[2,0]; y.Sq(2)
h^{4,0}
sage: T = simplicial_complexes.Torus().cohomology_ring(QQ)
sage: T.basis()[1,0] * T.basis()[1,1]
-h^{2,0}
```

- Sq²y ≠ 0 on CP² means the Wu class v₂ ≠ 0, so w₂(CP²) = v₂ ≠ 0 (Wu: w = Sq(v)) and CP² is not spin. Computing Stiefel–Whitney classes of a triangulated manifold this way needs only `Sq` on its F₂ cohomology ring.
- Cup products distinguish spaces with equal homology: S² ∨ S⁴ vs CP² (y² = 0 vs y² ≠ 0); S¹×S¹ vs S¹ ∨ S¹ ∨ S² (nonzero vs zero product of degree-one classes). Sq¹ = mod-2 Bockstein detects Z/2 vs Z/4 that F₂ Betti numbers cannot.
- Integral ring structure is not available from `cohomology_ring`. Combine F_p rings for the relevant primes with the integral groups, or build cochains and compute cup products by Alexander–Whitney yourself.

## Self-checking integral computation

Δ-complex boundaries: Klein bottle (one vertex, edges a, b, face `a b a⁻¹ b`), RP² (one vertex, edge a, face `a a`), torus (face `a b a⁻¹ b⁻¹`).

```python
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

def homology(cells, bd):
    """cells[k] = number of k-cells; bd[k] = matrix of d_k : C_k -> C_{k-1} (k >= 1). Returns (betti, torsion) per degree."""
    out = []
    for k in range(len(cells)):
        dk = bd.get(k)
        rk = dk.rank() if dk is not None else 0
        d1 = bd.get(k + 1)
        tors = []
        r1 = 0
        if d1 is not None:
            r1 = d1.rank()
            snf = smith_normal_form(d1, domain=ZZ)
            diag = [abs(snf[i, i]) for i in range(min(snf.shape))]
            tors = [d for d in diag if d > 1]
        out.append((cells[k] - rk - r1, tors))
    return out

klein = homology([1, 2, 1], {1: Matrix([[0, 0]]), 2: Matrix([[2], [0]])})
rp2 = homology([1, 1, 1], {1: Matrix([[0]]), 2: Matrix([[2]])})
torus = homology([1, 2, 1], {1: Matrix([[0, 0]]), 2: Matrix([[0], [0]])})
assert klein == [(1, []), (1, [2]), (0, [])]      # H_1 = Z + Z/2, H_2 = 0
assert rp2 == [(1, []), (0, [2]), (0, [])]        # H_1 = Z/2
assert torus == [(1, []), (2, []), (1, [])]

def betti_mod_p(cells, bd, p):
    from sympy import GF
    from sympy.polys.matrices import DomainMatrix
    rk = lambda m: DomainMatrix.from_Matrix(m).convert_to(GF(p)).rank() if m is not None else 0
    return [cells[k] - rk(bd.get(k)) - rk(bd.get(k + 1)) for k in range(len(cells))]

# mod-p Betti numbers depend on p when there is p-torsion
assert betti_mod_p([1, 2, 1], {1: Matrix([[0, 0]]), 2: Matrix([[2], [0]])}, 2) == [1, 2, 1]   # Klein over F_2 looks like a torus
assert betti_mod_p([1, 2, 1], {1: Matrix([[0, 0]]), 2: Matrix([[2], [0]])}, 3) == [1, 1, 0]
```

The Klein bottle over F₂ has the Betti numbers of the torus: a single-prime computation cannot separate them, an integral SNF or w₁ (Sq¹ on H¹) does.

## Torsion and convention pitfalls

- Cohomology torsion shifts up one degree: H^{k}(X; Z) ≅ Hom(H_k, Z) ⊕ Ext(H_{k−1}, Z), as Sage shows for RP² (C2 in H¹ of homology, in H² of cohomology).
- A nonorientable closed n-manifold has H_n(M; Z) = 0 but H_n(M; F₂) = F₂; Poincaré duality over Z needs orientability, over F₂ it does not.
- Euler characteristic must be taken with unreduced homology; Sage `reduced=True` lowers b₀ by one.
- Sage's built-in complexes are specific triangulations (`f_vector` above): products of them grow fast (RP² × RP² has 3811 nonempty simplices); for products use Künneth instead of computing.
- Software for persistence (`applied-and-computational-topology`) computes over a field only, default F₂; it never reports Z-torsion except Perseus 6 (doc).

## Other systems, doc-verified

- GAP HAP ([tutorial ch. 2](https://docs.gap-system.org/pkg/hap/tutorial/chap2.html)): `PureCubicalComplex(A)` from a 0/1 array, `ZigZagContractedComplex`, `RegularCWComplex`, `ContractedComplex`, then `Homology(K, n)` (abelian invariants) and `FundamentalGroup(W)`; the tutorial computes the Alexander polynomial of a knot complement this way.
- Kenzo ([Sage interface](https://doc.sagemath.org/html/en/reference/interfaces/sage/interfaces/kenzo.html), optional package, not installed): effective homology of infinite simplicial objects, e.g. `EilenbergMacLaneSpace(ZZ, n)` homology, Serre and Eilenberg–Moore spectral sequences, `homotopy_group(n)` for simply connected spaces.
- CHomP ([GitHub](https://github.com/shaunharker/CHomP), last push 2024-02-24): cubical homology by coreduction; no longer called by Sage 10.10.

## Test an orientation convention before canceling double points

For an immersion of a closed oriented n-manifold into an oriented 2n-manifold with only transverse double points, put the two **pushed-forward positive frames** side by side in positive ambient coordinates. For even n, sum the determinant signs once per unordered pair of preimages ([Cieliebak–Eliashberg, §4.1, p. 54](https://math.stanford.edu/~eliash/Public/Site/Eilenberg_Lectures_files/stein7.pdf#page=54)). Three checks distinguish conventions.

- Exchanging blocks gives (−1)^(n²). For odd n an unordered pair has no such canonical sign.
- Changing the orientation of just one source chart reverses the computed sign unless the frame is corrected. Reversing the entire source orientation reverses both frames and leaves the sign unchanged.
- Under a parameter-dependent modification, propagate source orientations through both branches before comparing endpoints. An [October 2026 withdrawal](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Algebraicity-of-Weil-classes-on-split-abelian-eightfolds-September-18-2026/README.md) records how a branch sign made the intended cancellation `−m+m` become `−m−m`. All downstream steps requiring zero count then lose that input.

**Calibration.** Use the unit sphere in coordinates (t,x,y), outward normal first, and `f(t,x,y)=(x,y,tx,ty)`. Only the poles coincide since away from them (x,y) determines t from the last two components. At the equator the t derivative contributes (0,0,x,y), independent of the equatorial tangent. Off the equator (x,y) are local coordinates. Their order is positive at the north pole and negative at the south pole.

```python
from sympy import eye, diag
A = eye(2).col_join(eye(2))
B = eye(2).col_join(-eye(2))
R = diag(-1,1)
def sign_test(U,V): return U.row_join(V).det()
assert sign_test(A,B)==4                    # raw chart mismatch
assert sign_test(A,B*R)==sign_test(B*R,A)==-4
assert sign_test(A*R,B)==-4                 # both orientations reversed
```

For an independent check, intersect f with a small generic normal push-off. Near the diagonal the intersections are the signed zeros of the normal section. Each double point contributes twice, once from each ordered pair with equal signs for even n. Thus `(f_*[M])²=⟨e(ν_f),[M]⟩+2I(f)`, orienting tangent then normal as ambient. In the example the ambient homology class is zero and I=−1, forcing normal Euler number 2. A zero signed sum alone supplies neither a Whitney disk nor its framing.
