# Infinite-dimensional and geometric representation theory: routing

None of the tools here (atlas, QPA) was run in the lab; tool lines are doc-verified (2026-12-09).

## Real reductive groups and the unitary dual
- The atlas software ([liegroups.org](http://www.liegroups.org/software/)) takes a complex connected reductive group with a real form, given by root datum and involution. It computes: K-orbits on G/B, Langlands parameters and irreducible (g,K)-modules, branching to K, Kazhdan–Lusztig–Vogan polynomials, composition series of standard modules, Jantzen filtrations, and the signature of the invariant Hermitian form, hence unitarity of a given irreducible.
- The algorithm is finite for the whole unitary dual of a real reductive group ([Adams–van Leeuwen–Trapa–Vogan, arXiv:1212.2192](https://arxiv.org/abs/1212.2192)): Hermitian representations are deformed along the Langlands classification (Knapp–Zuckerman form) to tempered ones, and signatures are tracked by KLV polynomials. Use atlas output as the check for any unitarity claim about a specific group and parameter; a hand argument via complementary series misses isolated unitary representations.
- Scope: real points of connected complex reductive groups. p-adic groups, non-reductive groups (Mackey machine for semidirect products) and non-linear covers outside the software's model need other methods.
- Langlands classification at statement level: irreducible admissible representations of a real reductive G correspond to triples (P = MAN cuspidal parabolic, tempered irreducible σ of M, ν ∈ a*_C with Re ν strictly dominant), the representation being the unique irreducible quotient of the induced standard module. Tempered representations come from discrete series and limits by induction. Do not equate "irreducible" with "unitary": the Langlands quotient is unitary only for special ν.

## Category O
- Multiplicities [M(w·λ) : L(y·λ)] for λ dominant integral (so for every regular integral block, by translation) are values at 1 of Kazhdan–Lusztig polynomials, under one of several index conventions (w versus w₀w); test a known small case (sl2, sl3) before using a formula. For anti-dominant λ the Verma module M(λ) is simple and the formula does not apply. The positivity of KL polynomials for all Coxeter systems and an algebraic proof of the KL conjecture follow from Soergel's conjecture ([Elias–Williamson, arXiv:1212.0791](https://arxiv.org/abs/1212.0791)).
- Singular and non-integral blocks reduce to regular integral blocks of an integral Weyl group (Soergel's results); compute with KL polynomials of that group (Sage, Coxeter3; see [lie-theory.md](lie-theory.md)).
- In characteristic p the analogous multiplicities are governed by p-KL polynomials, not ordinary ones (Williamson's counterexamples; see [lie-theory.md](lie-theory.md)).

## Quivers and finite-dimensional algebras
- Gabriel (1972): a connected quiver has finitely many indecomposables iff its underlying graph is ADE, and dimension vectors of indecomposables are the positive roots ([statement](https://en.wikipedia.org/wiki/Gabriel%27s_theorem)). Dlab–Ringel extend this to all Dynkin diagrams via valued quivers; Kac extends it to arbitrary quivers with Kac–Moody root systems (dimension vectors of indecomposables are positive roots, real roots giving unique indecomposables over algebraically closed fields).
- Representation type: Drozd's dichotomy says a finite-dimensional algebra over an algebraically closed field is of finite, tame or wild type. Wild means classifying its modules contains classifying pairs of matrices up to simultaneous similarity: a barrier, so do not attempt a complete list of indecomposables for a wild algebra; classify a subclass (by dimension vector, rigid or τ-tilting modules) instead. Quivers of tame infinite type are the extended Dynkin ones.
- Group algebras in characteristic p: kG has finite type exactly when Sylow p-subgroups are cyclic; tame blocks occur only for p = 2 with dihedral, semidihedral or generalized quaternion defect groups, and their Morita classes are classified (Erdmann's lists, refined by [Macgregor, arXiv:2106.13056](https://arxiv.org/abs/2106.13056)). All other blocks with non-cyclic defect groups are wild.
- QPA ([GAP package manual, version 1.37, 2025](https://docs.gap-system.org/pkg/qpa/doc/chap0_mj.html)): `Quiver`, `PathAlgebra`, `DynkinQuiver`, `RightModuleOverPathAlgebra`, `IndecProjectiveModules`, `IsFiniteTypeAlgebra`. Use it for Auslander–Reiten theory, projective resolutions and Ext of small path algebras with relations; Ext and derived categories in general belong to `math-homological-algebra`.

## Geometric methods and what they prove
| Method | What it yields | Source |
|---|---|---|
| Beilinson–Bernstein localization, Hodge theory of Soergel bimodules | KL conjecture for category O; KL positivity for every Coxeter group | [Elias–Williamson, arXiv:1212.0791](https://arxiv.org/abs/1212.0791) |
| Geometric Satake | Rep of the Langlands dual group ≃ spherical perverse sheaves on the affine Grassmannian, with coefficients in any commutative ring (so it reaches modular representations) | [Mirković–Vilonen, arXiv:math/0401222](https://arxiv.org/abs/math/0401222) |
| Parity sheaves | Modular replacement for IC sheaves; p-canonical bases; the tool behind Williamson's counterexamples and tilting character formulas | [Juteau–Mautner–Williamson, arXiv:0906.2994](https://arxiv.org/abs/0906.2994) |
| Deligne–Lusztig theory | Ordinary characters of finite groups of Lie type, by Lusztig series; generic tables in CHEVIE and Lübeck's data | — |
| Springer correspondence | Irreducible Weyl group representations ↔ pairs (nilpotent orbit, local system); links nilpotent orbits ([lie-theory.md](lie-theory.md)) to W-representations | — |

- Rows without a source are pointers only; open the primary source (Deligne–Lusztig 1976; Lusztig's book on characters of reductive groups over finite fields; Springer 1976) before relying on a specific statement.
