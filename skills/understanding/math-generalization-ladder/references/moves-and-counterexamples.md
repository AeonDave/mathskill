# Generalization moves, their true forms, and the witnesses against the naive forms

For each move: the version that is a theorem, the tool it needs, and the smallest witness against the version that drops that tool. Use the witness as the first test of any new candidate along the same move.

## Moves

| Move | True generalization (tool it needs) | Naive form | Witness |
|---|---|---|---|
| Finite → compact | Maschke → complete reducibility of finite-dimensional continuous representations of compact groups (average with Haar probability measure) | Same for locally compact groups | ℝ acting on ℂ² by t ↦ [[1, t], [0, 1]]: span(e₁) is invariant, no invariant complement. Haar measure on ℝ is infinite |
| Finite group order → characteristic | Maschke over fields of characteristic not dividing \|G\| (divide by \|G\|) | Any field | ℤ/2 swapping coordinates of 𝔽₂²: the diagonal is invariant, no invariant complement |
| Finite dimension → infinite dimension | In a dual space use bounded weak-* closed sets for weak-* compactness. A separable predual gives metrizability there. In a reflexive Banach space use bounded weakly closed sets for weak sequential compactness ([Thms. 3.2.4, 3.4.1](https://math.jhu.edu/~js/Math637/eth.functionalanalysis.pdf)) | Norm closure alone keeps the weak limit in the set | In ℓ² the norm-closed unit sphere loses eₙ ⇀ 0. For a convex set norm closure does imply weak closure |
| Fields → commutative rings | Cayley–Hamilton, adjugate formula, Cramer's rule with det a unit (determinant identities); structure theorem over a PID | Submodules of free modules are free; unique factorization in rings of integers | The ideal (2, x) ⊂ ℤ[x] is not free (two elements of an ideal are always dependent, and it is not principal). ℤ[√−5]: 6 = 2·3 = (1+√−5)(1−√−5), all four irreducible, checked below |
| Commutative → noncommutative | On quaternionic matrices the multiplicative Study determinant extends the absolute value of the complex determinant ([§4, Thm. 5.1](https://arxiv.org/pdf/math-ph/9907015)) | A multiplicative extension of the complex determinant itself | The images of diag(q,1) and diag(1,q) coincide by permutation conjugacy. Hence all such images commute. Conjugating i by j would then force i = −i |
| Smooth → real analytic, or the reverse | Identity theorem needs analyticity | Smooth functions vanishing on an open set vanish | Bump function exp(−1/(1 − x²)) on (−1, 1), 0 outside |
| Euclidean → Riemannian | Local statements in normal coordinates; Gauss–Bonnet: angle sum of a geodesic triangle = π + ∫ K dA; Hopf–Rinow for complete metrics | Unique geodesic between two points; spectrum determines the shape | Antipodal points on S²; Milnor's isospectral non-isometric flat 16-dimensional tori ([PNAS 1964](https://doi.org/10.1073/pnas.51.4.542)) |
| Deterministic → random | Check integrability before invoking the strong law | Means Mₙ of i.i.d. variables converge | For standard Cauchy variables let M′ₙ average the next n observations. M₂ₙ−Mₙ = (M′ₙ−Mₙ)/2 has characteristic function exp(−abs(t)) by independence, so the means are not even Cauchy in probability |
| Groups → groupoids | Seifert–van Kampen for the fundamental groupoid: X = U ∪ V with U, V open, base points meeting every path component of U, V and U ∩ V (R. Brown, *Topology and Groupoids*, 2006) | One base point suffices | S¹ = union of two open arcs whose intersection has two components: the one-base-point theorem does not apply, the groupoid version with one point per component gives π₁(S¹) ≅ ℤ |
| Sets → categories | Equivalences preserve universal properties. For F ⊣ G, F preserves existing colimits and G preserves existing limits ([Stacks, Tag 0038](https://stacks.math.columbia.edu/tag/0038)) | Either adjoint preserves both | The free group functor sends the terminal singleton to ℤ. Also beware mono + epi ⇒ iso in rings, where ℤ → ℚ is a counterexample |
| Existence → effective | Effective finiteness via linear forms in logarithms (Baker) for Thue equations; `math-number-theory` | Every finiteness proof yields a bound | Siegel's lower bound for L(1, χ), hence for class numbers, has an ineffective constant (`math-analytic-number-theory`); ineffectivity comes from the possible exceptional zero, not from carelessness |
| Qualitative → quantitative | Szemerédi with explicit bounds via Gowers norms ([Gowers, GAFA 2001](https://doi.org/10.1007/s00039-001-0332-9)) | Rewriting the ergodic proof with constants | Furstenberg's correspondence proof ([1977](https://doi.org/10.1007/BF02813304)) gives no bound; quantitative versions came from new proofs |
| Low → high dimension | Jordan curve theorem → Jordan–Brouwer separation in every dimension (homology) | Schoenflies: the bounded component is a ball | Alexander horned sphere in ℝ³: its exterior is not simply connected |
| Planar dynamics → higher dimension | Poincaré–Bendixson in the plane and on S² | Bounded orbits of smooth flows tend to equilibria or periodic orbits | Lorenz system in ℝ³ (chaotic attractor) |
| Dimension 1, 2 → 3 for measures | Finitely additive isometry-invariant measures on all subsets exist in dimensions 1 and 2 (amenable isometry groups) | Same in ℝ³ | Banach–Tarski paradox, from a free subgroup of SO(3) |

## Famous naive generalizations that are false

Statuses and records below are as reported by the cited sources; re-check for later improvements before quoting a "smallest" or "first".

| Naive statement | Status | Witness and source |
|---|---|---|
| Converse of Lagrange: a group of order n has a subgroup of each order dividing n | False | A₄, order 12, no subgroup of order 6 (checked below) |
| Euler: for k ≥ 3, a sum of k − 1 k-th powers is never a k-th power | False for k = 5 and k = 4 | 27⁵ + 84⁵ + 110⁵ + 133⁵ = 144⁵ ([Lander–Parkin 1966](https://doi.org/10.1090/S0002-9904-1966-11654-3)); 2682440⁴ + 15365639⁴ + 18796760⁴ = 20615673⁴ ([Elkies 1988](https://doi.org/10.1090/S0025-5718-1988-0930224-9)) |
| Hedetniemi: χ(G × H) = min(χ(G), χ(H)) for the tensor product | False (2019) | [Shitov, arXiv 1905.02167](https://arxiv.org/abs/1905.02167) |
| Borsuk: every bounded set in ℝᵈ splits into d + 1 parts of smaller diameter | True for d ≤ 3 (Borsuk 1933 for the plane; [Eggleston 1955](https://doi.org/10.1112/jlms/s1-30.1.11) for d = 3); false in high dimension | f(d) ≥ 1.2^√d for large d ([Kahn–Kalai 1993](https://arxiv.org/abs/math/9307229)). Last refereed record: dimension 64 ([Jenrich–Brouwer, EJC 2014](https://doi.org/10.37236/4069); [arXiv 1308.0206](https://arxiv.org/abs/1308.0206) is Jenrich's single-author version). Unrefereed 2026 claims lower it to 63 ([Grinsztajn, GitHub proof note, May 2026](https://github.com/maaxgrin/borsuk-63-counterexample)) and to 9 ([OpenAI Math Release preprint with Lean files, Sept 2026](https://github.com/openai/math/tree/main/lean/OAI/Geometry/Borsuk)); check their status before quoting a record |
| Keller: every tiling of ℝⁿ by unit cubes has two cubes sharing a full face | True for n ≤ 7, false for n = 8 (and above) | Dimension 7 settled by SAT with symmetry breaking; a face-share-free tiling of ℝ⁸ verified in the same paper ([Brakensiek–Heule–Mackey–Narváez, arXiv 1910.03740](https://arxiv.org/abs/1910.03740)) |
| Fermat's little theorem characterizes primes (aⁿ ≡ a mod n for all a ⇒ n prime) | False, infinitely often | Carmichael numbers, 561 the least; infinitely many ([Alford–Granville–Pomerance 1994](https://doi.org/10.2307/2118576)) |

## Witness checks

```python
from fractions import Fraction as F
from itertools import combinations
from sympy.combinatorics.named_groups import AlternatingGroup

# Commutative -> noncommutative: x^2 + 1 has infinitely many quaternion roots
# (every unit pure quaternion); here 49 rational ones from the stereographic parametrization of S^2.
def qmul(p, q):
    a1, b1, c1, d1 = p; a2, b2, c2, d2 = q
    return (a1*a2 - b1*b2 - c1*c2 - d1*d2, a1*b2 + b1*a2 + c1*d2 - d1*c2,
            a1*c2 - b1*d2 + c1*a2 + d1*b2, a1*d2 + b1*c2 - c1*b2 + d1*a2)
roots = {(0, F(s*s + t*t - 1, s*s + t*t + 1), F(2*s, s*s + t*t + 1), F(2*t, s*s + t*t + 1))
         for s in range(-3, 4) for t in range(-3, 4)}
assert len(roots) == 49 and all(qmul(q, q) == (-1, 0, 0, 0) for q in roots)

# Converse of Lagrange: A4 has order 12 and no subgroup of order 6.
A4 = list(AlternatingGroup(4).elements)
closed = lambda S: all(a * b in S for a in S for b in S)
assert len(A4) == 12 and not any(closed(set(S)) for S in combinations(A4, 6))

# Euler's sum-of-powers conjecture fails at k = 5 and k = 4.
assert 27**5 + 84**5 + 110**5 + 133**5 == 144**5
assert 2682440**4 + 15365639**4 + 18796760**4 == 20615673**4

# Fields -> rings: unique factorization fails in Z[sqrt(-5)], norm N(a + b sqrt(-5)) = a^2 + 5 b^2.
N = lambda a, b: a*a + 5*b*b
mul = lambda x, y: (x[0]*y[0] - 5*x[1]*y[1], x[0]*y[1] + x[1]*y[0])
assert mul((1, 1), (1, -1)) == mul((2, 0), (3, 0)) == (6, 0)
# no element has norm 2 or 3, so 2, 3 (norms 4, 9) and 1 +- sqrt(-5) (norm 6) are irreducible
assert not any(N(a, b) in (2, 3) for a in range(-3, 4) for b in range(-2, 3))
```

A finite subset-closure check like the A₄ one costs C(|G|, k) closure tests; for real orders use GAP's subgroup lattice or `SmallGroups` (`math-group-theory`), which covers every group of order up to 2000 except 1024.
