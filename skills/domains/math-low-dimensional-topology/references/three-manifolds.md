# 3-manifolds: recognition, verified hyperbolic structures, surgery, status

## What geometrization makes decidable
| Problem | Status | Source |
|---|---|---|
| Homeomorphism of closed oriented triangulated 3-manifolds | Decidable from the geometrization statement; elementary recursive (bounded tower of exponentials) | [Kuperberg 2015](https://arxiv.org/abs/1508.06720) |
| 3-sphere recognition | In NP | [Schleimer 2004](https://arxiv.org/abs/math/0407047) |
| 3-sphere recognition | In coNP if GRH holds (every integer homology sphere ≠ S³ has an irreducible SL(2,C) representation, plus Kuperberg) | [Zentner 2016](https://arxiv.org/abs/1605.08530) |
| Word, conjugacy, isomorphism for 3-manifold groups | Solvable (closed orientable for isomorphism) | `math-group-theory` (Aschenbrenner–Friedl–Wilton table) |

None of these yields a practical algorithm; in practice combine SnapPy (hyperbolic pieces) and Regina (normal surfaces). "Decidable" is not "SnapPy decides".

## Verified hyperbolic structures (SnapPy 3.3.2 in Sage; lab 2026-12-09)
- `M.verify_hyperbolicity()` returns `(True, shape intervals)` or `(False, [])` and never raises; it certifies a complete hyperbolic structure on M or its filling by interval Newton/Krawczyk ([HIKMOT 2013](https://arxiv.org/abs/1310.3410); [SnapPy verify docs](https://snappy.computop.org/verify.html)). `(False, [])` proves nothing: raise `bits_prec` or retriangulate (`M.randomize()`).
- `M.volume(verified=True, bits_prec=100)` gives an interval: `4_1` → `2.029883212819307250042405109?`.
- `M.isometry_signature(verified=True)` is a complete invariant of the (unoriented by default; `ignore_orientation=False` for oriented) hyperbolic manifold; `of_link=True` adds peripheral curves and makes it a complete invariant of a hyperbolic link. Closed case: canonical surgery on a 1-cusped manifold, e.g. Weeks `m003(-3,1)` → `cPcbbbdxm(2,1)`; orientable only ([manifold docs](https://snappy.computop.org/manifold.html)). Without `verified=True` the canonical triangulation is numerical.
- `M.is_isometric_to(N)`: True rigorous, False may be wrong; RuntimeError is common for closed manifolds. Use signatures instead.
- `M.identify()` searches the SnapPy censuses by isometry; `[]` means nothing for non-hyperbolic M or M outside the tables. `identify(extends_to_link=True)` requires meridians to map to meridians.
- Equal volume is weak: 9_42 and 10_132 have volume 4.05686022423682 and different verified signatures; so do the Conway and Kinoshita–Terasaka complements (11.2191177254).

## Regina (7.4) for recognition and normal surfaces
- Transfer: `regina.Triangulation3.fromIsoSig(M.filled_triangulation().triangulation_isosig(decorated=False))` (undecorated: Regina takes the plain isomorphism signature).
- `isSphere()` (Rubinstein's algorithm plus Jaco–Rubinstein 0-efficiency), `isBall()`, `isSolidTorus()` (unknot complement test, ideal or real boundary), `summands()` (prime decomposition into 0-efficient pieces, or minimal RP³, S²×S¹, S²×̃S¹), `isIrreducible()` (closed; crushing and branch-and-bound if orientable), `isHaken()` (closed orientable connected; False on reducible input), `isTxI()`, `isHandlebody()`: exact, worst-case exponential ([Triangulation3 docs](https://regina-normal.github.io/engine-docs/classregina_1_1Triangulation_3_013_01_4.html)). `knowsSphere()` etc. say whether the answer is cached or cheap.
- `regina.NormalSurfaces(tri, regina.NS_QUAD)` enumerates vertex surfaces (4 for `m004`); `tri.turaevViro(r)` gives an exact invariant for distinguishing non-hyperbolic manifolds (Σ(2,3,7): `1/10 x^3 - 1/10 x^2 + 7/10` at r = 5).
- `regina.Census.lookup(tri)` matches stored triangulations by isomorphism signature: `m004` → `['m004 : #1', 'L104001']`. No hit is no information. `regina.StandardTriangulation.recognise(tri)` returns None unless the triangulation is in a recognised combinatorial family (it returned None for a simplified 7-tetrahedron Σ(2,3,7)).

## Identify a manifold
1. Homology first (`M.homology()`), then `verify_hyperbolicity()`.
2. Hyperbolic: `isometry_signature(verified=True)` against the candidate's; `identify()` for census names.
3. Not verified hyperbolic: Regina `summands()`, `isIrreducible()`, `isHaken()`, then Turaev–Viro at several r, JSJ by `M.splitting_surfaces()` (searches only normal tori/Klein bottles in degenerate tetrahedra; neither complete nor certified incompressible).
4. Censuses (lab counts): `OrientableCuspedCensus` 212,641; `OrientableClosedCensus` 11,031; `HTLinkExteriors` (knots ≤ 14, links ≤ 14 crossings).

## Dehn surgery
- Fill with `snappy.Manifold('4_1(p,q)')` or `M.dehn_fill((p,q), cusp)`. Knot-table names use meridian–longitude framing; for census names check `M.homological_longitude()` before reading (p,q) as a surgery coefficient on a knot in S³.
- Degenerate or flat `solution_type()` signals a possible exceptional filling, not a proof. Lab: `4_1(p,1)` is positively oriented for |p| = 5, flat or degenerate for |p| ≤ 4; `4_1(1,1)` = Σ(2,3,7) gives `identify() == []`, while Regina certifies an irreducible, non-Haken homology sphere that is not S³.
- For purely cosmetic surgery see the [September 2026 manuscript, first theorem](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Purely-Cosmetic-Surgery-on-Knots-in-the-Three-Sphere-September-23-2026/build/sections/01-introduction.tex#L3-L26). It asserts that orientation-preservingly homeomorphic fillings of the **same smooth nontrivial knot in S³** have equal slopes in the meridian and preferred longitude basis. Compare primitive pairs up to simultaneous sign by `pq′−p′q=0`, including the meridian. A certificate ignoring orientation cannot trigger the theorem. [Hanselman](https://arxiv.org/abs/1906.06773) restricts the candidate pairs independently. [Ren](https://arxiv.org/abs/2604.02672) gives chirally cosmetic and multi-cusp examples outside the stated hypotheses.

## Repeat a cobordism while protecting a nonzero pairing

The [repetition step](https://github.com/openai/math/blob/0a7d702ba75d/preprints/Purely-Cosmetic-Surgery-on-Knots-in-the-Three-Sphere-September-23-2026/build/sections/05-stack.tex#L937-L982) needs a nonzero integer count and a large positive index simultaneously. The algebra transfers whenever gluing really composes the maps on a common free integral lattice of rank r.

Clear the fixed probe denominators **once**, obtaining a vector v, covector u and nonzero `q=u v`. For an integral block T with odd determinant, take N=v₂(q)+1 so q survives modulo 2ᴺ. To distinguish q from −q use one more bit. The block may depend on the final length. A uniform exponent avoids choosing the length from an as yet unknown matrix.

1. Put `h=∏_{j=0}^{r−1}(2^r−2^j)`, the number of ordered bases over F₂. Then T^h is identity mod 2. Squaring a matrix congruent to identity mod 2ʲ makes it identity mod 2^(j+1) for j≥1.
2. Thus `E=h·2^(N−1)` works simultaneously for every such block. For a required divisibility d use lcm(E,d). For an offset congruence solve the two congruences first. Increase the repetition count within that class to meet an index lower bound with positive drift.
3. Prove the actual stack uses the **same** block at every repeat, including orientation and boundary identifications. Other fixed pieces can be absorbed into the probe vectors before testing q. Different blocks can each be units yet destroy the pairing.

For r=2, v=(1,0)ᵀ and u=(2,0), q=2 is invisible mod 2. Mod 4 the exponent above is 12. Twelve copies of any one odd-determinant matrix preserve nonvanishing. Eleven identities followed by a coordinate swap give zero. This argument preserves only the modular count. It supplies no analytic gluing theorem.

## Virtual properties as tools
- Every closed hyperbolic 3-manifold has a finite Haken cover and is virtually fibered ([Agol 2012](https://arxiv.org/abs/1204.2810), cubulated hyperbolic groups are virtually special, building on Haglund–Wise). The degree is not effectively small: SnapPy `M.covers(n)` on Weeks finds no cover with b₁ > 0 for n ≤ 5 (lab: all have H₁ = Z/5 + Z/25). Use `covers` to search for a certificate (a cover with b₁ > 0), never to refute one.
- Consequences usable as lemmas: linearity over Z, separability of quasiconvex subgroups (group-theoretic side in `math-group-theory`).

## L-space conjecture
For prime closed orientable M (irreducible rational homology sphere): not an L-space ⇔ π₁ left-orderable ⇔ co-orientable taut foliation. Proved for non-hyperbolic geometric manifolds and double branched covers of non-split alternating links ([Boyer–Gordon–Watson 2011](https://arxiv.org/abs/1107.5016)); open in general, still stated as a conjecture in [2025 work](https://arxiv.org/abs/2508.06395); a 2023 result of F. Lin forces either a geography restriction on HF⁻ or a counterexample ([2024 discussion](https://arxiv.org/abs/2404.00490)). Re-check before citing. L-space knots: SnapPy HFK `L_space_knot`; KnotInfo column `l_space`.

## Runnable check (lab, about 7 s; needs SnapPy inside Sage and Regina)

```python
import snappy, regina
M = snappy.Manifold('4_1(5,1)')
ok, shapes = M.verify_hyperbolicity()
assert ok and 'm003(-2,3)' in [str(N) for N in M.identify()]
assert M.isometry_signature(verified=True) == snappy.Manifold('m003(-2,3)').isometry_signature(verified=True)
P, Q = snappy.Manifold('9_42'), snappy.Manifold('10_132')
assert abs(P.volume() - Q.volume()) < 1e-12
assert P.isometry_signature(verified=True) != Q.isometry_signature(verified=True)
S = snappy.Manifold('4_1(1,1)')                 # Brieskorn sphere Sigma(2,3,7)
assert S.homology().order() == 1 and S.identify() == []
R = regina.Triangulation3.fromIsoSig(S.filled_triangulation().triangulation_isosig(decorated=False))
assert R.isIrreducible() and not R.isSphere() and not R.isHaken()
```
