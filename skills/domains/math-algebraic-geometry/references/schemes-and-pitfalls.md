# Scheme-theoretic pitfalls that break arguments

Each entry: the inference that fails, the witness, the exact statement to use instead. Stacks Project tags were opened at `https://stacks.math.columbia.edu/tag/XXXX` (2026-12); Macaulay2 1.26.11 runs are from the lab. Hartshorne locators (*Algebraic Geometry*, GTM 52) are standard-text pointers.

## Counting and dimension

- **Bézout without its hypotheses.** The product of degrees counts intersection points in **projective** space, over an **algebraically closed** field, **with multiplicity**, when the intersection is **proper**, i.e. of the expected dimension (for two plane curves: no common component). Hartshorne I.7.7–7.8 state it for a variety and a hypersurface; for arbitrary subvarieties the product of degrees is only an upper bound for the number of isolated points, with equality after a generic translate. Witness: the circles x²+y²=1 and x²+y²=4 have no affine points (the ideal is (1)), but the homogenized ideal has degree 4, supported at the two circular points (1:±i:0), each with multiplicity 2 (M2 below). An affine count, a real count or a count of distinct points is a lower bound, nothing more; before quoting "∏dᵢ solutions" check that the solutions at infinity and multiplicities are accounted for (`numerical-and-certified.md` for BKK and solutions at infinity).
- **Expected versus actual dimension.** Each equation cuts dimension by at most one (affine dimension theorem: every component of Y∩Z in Aⁿ has dimension ≥ dim Y + dim Z − n, Hartshorne I.7.1); equality needs a regular sequence. Witness: the twisted cubic C ⊂ P³ has codimension 2, but two of its three quadrics (y²−xz, yz−xw) cut out C ∪ {x=y=0}, degree 4 = 3+1 (M2 `decompose`); the two quadrics are a regular sequence (`isRegularSequence` from package `Depth` returns `true`), so they cut a complete intersection that is C plus an extra component. "c equations, so codimension c" and "codimension c, so c equations" are both false; check `codim`, then decide whether the scheme you need is the complete intersection or one of its components.
- **Excess intersection.** When components meet in more than the expected dimension, intersection numbers come from the excess intersection formula (Fulton, *Intersection Theory*, Ch. 6), not from counting points; a self-intersection of a curve on a surface can be negative (exceptional curve E² = −1).

## Families

- **Flatness and the flat limit.** For a flat projective family over a connected base the Hilbert polynomial of the fibres is constant (Hartshorne III.9.9); conversely a family whose fibre Hilbert polynomial jumps is not flat. The flat limit is the closure of the generic family, **not** the union of limits of components. Witness: skew lines (x,y) and (z, x−tw) in P³; the flat limit at t=0 is (x,y)∩(x,z) **plus an embedded point** at (0:0:0:1), Hilbert polynomial 2n+2 like the generic fibre, while the reduced union of the limit lines has 2n+1 (M2 below). Compute the limit by saturating with respect to t, then setting t=0.
- **Generic flatness.** Over an integral base, a finite-type morphism is flat over a dense open subset (Stacks [052A](https://stacks.math.columbia.edu/tag/052A)): conclusions for "all fibres" need the closed complement handled separately.
- **Semicontinuity.** Fibre dimension of a proper morphism is upper semicontinuous ([0D4I](https://stacks.math.columbia.edu/tag/0D4I)). For F flat over S and f proper of finite presentation, s ↦ dim H^i(X_s, F_s) is upper semicontinuous with locally constructible level sets ([0BDN](https://stacks.math.columbia.edu/tag/0BDN)). Values can jump **up** on closed subsets: on an elliptic curve E, the line bundle O(P−O) has h⁰ = 1 exactly when P = O and h⁰ = 0 otherwise, so h⁰ in the family over E jumps at one point. An invariant computed at one random specialization gives a bound for the generic value (≤ for h^i), not the generic value itself.
- **Base change and cohomology.** For f proper, F coherent and flat over Noetherian A, RΓ(X,F) is perfect and commutes with **derived** base change ([07VK](https://stacks.math.columbia.edu/tag/07VK)); the naive identity H^i(X,F)⊗A' = H^i(X_{A'},F_{A'}) needs the cohomology and base change theorem's hypotheses (Hartshorne III.12.11), and fails at jump points such as the one above.

## Reducedness, smoothness, characteristic p

- **Embedded points.** An embedded point is an associated point of O_X that is a specialization of another associated point, i.e. not maximal among them ([05AK](https://stacks.math.columbia.edu/tag/05AK)). (x², xy) has the same radical as (x) but a different Hilbert polynomial and a primary component (x², y) at the origin. Radical-based tools (`radical`, `minAssGTZ`, numerical witness sets) silently drop such components; degree, Hilbert polynomial, flat limits and intersection multiplicities count them. Decide which object the argument needs before computing.
- **Generic smoothness needs characteristic 0** (Hartshorne III.10.7: a dominant morphism of varieties over an algebraically closed field of characteristic 0 is smooth over a dense open subset of the target). In characteristic p the relative Frobenius is a universal homeomorphism with purely inseparable residue extensions ([0CCB](https://stacks.math.columbia.edu/tag/0CCB)); the map A¹ → A¹, t ↦ t^p is bijective on points and every fibre is non-reduced, so "general fibre is smooth" fails. Over an imperfect field, a reduced scheme contains a smooth dense open iff it is geometrically reduced ([056V](https://stacks.math.columbia.edu/tag/056V)); Spec F_p(s)[x]/(x^p − s) is regular (a field) and nowhere smooth. Over a perfect field the regular locus of a reduced scheme equals its smooth locus and is a dense open ([0B8X](https://stacks.math.columbia.edu/tag/0B8X)); over an imperfect field a regular point need not be smooth.
- **Computations mod p.** A Groebner basis over F_p describes the reduction of the ideal only for good primes; Sage's msolve interface rejects small characteristics (`NotImplementedError: characteristic 3 too small` in the `variety` docstring), and may fail in small characteristic (its docstring shows `NotImplementedError: characteristic 3 too small` for ideals of high degree relative to the characteristic; GF(3) with (a, b) succeeds in the lab). "Generic linear change of coordinates" may not exist over F_q (below).

## Properness and moduli

- **Valuative criterion.** For f of finite type and quasi-separated, f is proper iff every Spec K → X over Spec A → Y (A a valuation ring with fraction field K) lifts **uniquely** ([0BX5](https://stacks.math.columbia.edu/tag/0BX5)). Existence of limits along curves through one point is not enough; non-uniqueness signals non-separatedness (the line with doubled origin).
- **Coarse versus fine moduli.** A coarse moduli space classifies isomorphism classes of objects over algebraically closed fields but carries no universal family. Algebraic stacks with finite inertia have a coarse space (Keel–Mori, [0DUT](https://stacks.math.columbia.edu/tag/0DUT)). Witness: elliptic curves and the j-line A¹; the quadratic twist family t·y² = x³ + x + 1 over G_m has constant j but is not pulled back from a point, so no fine moduli space exists (every elliptic curve has the automorphism −1). An argument that "the family is constant because its moduli map is constant" is wrong on a coarse space.

## "Generic", "general", "very general"

- *Generic point* of an irreducible X is the scheme point η. A property holds for the **general** member if it holds on a nonempty Zariski open set, for the **very general** member if it holds outside a countable union of proper closed subsets.
- Over an uncountable algebraically closed field (C) very general points exist. Over a countable field they may not: P¹(Q̄) is a countable union of points, so "very general" says nothing about any Q̄-point. Results of Noether–Lefschetz type (very general member) do not specialize to number fields or F̄_p.
- Over a finite field a nonempty open set can have no rational points: the complement of V(x^q − x) in A¹ contains no F_q-point. Arguments of the form "choose a general hyperplane / linear change of coordinates" over F_q need a field extension or a counting argument. Fanography distinguishes "rational", "not rational" and "very generally not rational" columns for the same family; quote the qualifier.

## Witness runs (Macaulay2)

```macaulay2
S = QQ[x,y,z]; K = ideal(x^2+y^2-z^2, x^2+y^2-4*z^2);
print(dim K, degree K, primaryDecomposition K)
R = QQ[x,y,z,w]; J = ideal(y^2-x*z, y*z-x*w);
print(codim J, degree J, decompose J)
T = QQ[t,x,y,z,w]; F = intersect(ideal(x,y), ideal(z, x - t*w));
U = QQ[x,y,z,w]; G0 = sub(sub(saturate(F, t), {t => 0}), U);
print hilbertPolynomial(G0, Projective=>false)
print hilbertPolynomial(intersect(ideal(x,y), ideal(x,z)), Projective=>false)
print primaryDecomposition G0
```
Output: `(1, 4, {ideal (z^2, x^2 + y^2)})`; `(2, 4, {ideal (y, x), ideal (z^2 - y*w, y*z - x*w, y^2 - x*z)})`; `2i + 2`; `2i + 1`; `{ideal (z, x), ideal (y, x), ideal (z, y, x^2)}`.

## Resources

| Resource | Query | Pitfalls |
|---|---|---|
| [Stacks Project](https://stacks.math.columbia.edu/) | `https://stacks.math.columbia.edu/tag/XXXX`; full-text search `/search?query=...` | Cite tags, not lemma numbers (numbers change); check standing hypotheses of the chapter (Noetherian, finite presentation) |
| [Macaulay2 packages](https://macaulay2.com/doc/Macaulay2/share/doc/Macaulay2/Macaulay2Doc/html/_packages_spprovided_spwith_sp__Macaulay2.html) | Index of shipped packages, starred = refereed: e.g. `Schubert2` (intersection theory), `NumericalAlgebraicGeometry`, `NumericalCertification`, `Varieties` (coherent sheaves), `SumsOfSquares` | Unrefereed packages are code, not theorems; `needsPackage` before use |
| [Graded Ring Database](http://www.grdb.co.uk/) | Toric log del Pezzo surfaces, polarised K3 surfaces, Fano 3- and 4-folds, CY 3-folds, toric Fano varieties; downloads page | Its Warnings page types each list: classification (toric terminal/canonical Fano 3-folds), filtered classification (toric log del Pezzo up to height 17, smooth toric Fano up to dimension 5), sublist, **overlist** (Fano 3-folds: candidates may not exist), hybrid (K3) |
| [Fanography](https://www.fanography.info/) | Smooth Fano 3-folds by ID ρ–n (Mori–Mukai numbering), with −K³, h^{1,2}, index, rationality, Aut⁰ | Rationality qualifiers ("very generally not") are family-level |
| [Kreuzer–Skarke](http://hep.itp.tuwien.ac.at/~kreuzer/CY/) | 4319 reflexive 3-polytopes; 473,800,776 reflexive 4-polytopes with Hodge numbers; PALP | Polytope ⇒ toric CY hypersurface family; distinct polytopes can give the same CY |
| [LMFDB genus 2 curves](https://www.lmfdb.org/Genus2Curve/Q/) | 66,158 curves over Q with \|Δ\| ≤ 10⁶ (2026-12); arithmetic use belongs to `math-arithmetic-geometry` | Completeness only within the stated discriminant bound |
