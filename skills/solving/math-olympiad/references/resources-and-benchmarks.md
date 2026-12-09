# Olympiad resources, technique hypotheses and the AI landscape

## Archives and how to reach them (checked 2026-12-09)

| Source | Content | Access |
|---|---|---|
| [IMO official problems](https://www.imo-official.org/problems.aspx) | Papers by year and language | Plain HTTP redirects to HTTPS. Shortlists with solutions at `https://www.imo-official.org/problems/IMO<year>SL.pdf`, which redirects to `/assets/documents/problems/<year>/`: `IMO2024SL.pdf` returned 200, `IMO2025SL.pdf` returned 404 |
| IMO Shortlist | About 30 problems per year with official solutions and proposing countries | The 2024 booklet states it "has to be kept strictly confidential until the conclusion of the following International Mathematical Olympiad" (General Regulations §6.6). Older shortlists are also in training data, so a model may recall them |
| AoPS contest collections (`artofproblemsolving.com/community/c13`) | Largest archive of national, TST and shortlist problems with solution threads | `curl` and extraction got HTTP 403: use a browser, or web-search the statement text |
| [Kalva copy](https://mks.mff.cuni.cz/kalva/) | Static copy of the old Kalva site as last updated in May 2007: about 4,100 olympiad problems, solutions to about 2,300; IMO, shortlist, Putnam, AIME, APMO, national olympiads | The original `kalva.demon.co.uk` domain no longer resolves |
| [MathArena](https://matharena.ai/) | Model evaluations on newly released competitions, proof-based ones included (USAMO 2025/2026, IMO 2025, Putnam 2025 listed) | Compare a model on problems released after its training data |

To find whether a problem is known, search a distinctive phrase plus the answer, then a paraphrase: problems recur across national olympiads and TSTs under other wordings.

## Technique catalogue: exact hypotheses and the case that breaks them

**Inequalities**

- **SOS, Schur form.** Write a symmetric or cyclic f(a,b,c) = S_a(b−c)² + S_b(c−a)² + S_c(a−b)². It suffices that S_a, S_b, S_c ≥ 0. For a ≥ b ≥ c it also suffices that S_b ≥ 0, S_a + S_b ≥ 0 and S_c + S_b ≥ 0, because (a−c)² ≥ (a−b)² + (b−c)². The representation is not unique; a failed sign check on one representation proves nothing.
- **SOS, Gram form.** A polynomial nonnegative on ℝⁿ may be a sum of squares mᵀQm with Q ⪰ 0. The exact certificate is a rational Q and an expanded identity (example below). A polynomial nonnegative only on the nonnegative orthant, like Schur's, has no global SOS certificate. Substitute a = x², or use the S_a criteria. Float SDP output must be rounded and rechecked: `math-real-analysis`, `math-algebraic-geometry`.
- **uvw (Tejs' theorem).** For a, b, c ≥ 0 put 3u = a+b+c, 3v² = ab+bc+ca, w³ = abc. With u and v fixed, the admissible w³ form an interval whose endpoints come from triples with two equal variables, or with one variable 0 at the minimum ([Brilliant wiki, Tejs' theorem](https://brilliant.org/wiki/the-uvw-method)). So an expression that is monotone, linear, or concave or convex as appropriate in w³ has its extremum there. A symmetric polynomial of degree ≤ 5 is linear in w³. Degree 6 can contain w⁶: check the sign of that coefficient first. The method needs symmetry, not cyclicity.
- **pqr.** Rewrite in p = a+b+c, q = ab+bc+ca, r = abc. Schur's degree-3 inequality reads p³ − 4pq + 9r ≥ 0, which gives a lower bound on r. Real triples need the discriminant p²q² − 4q³ + 18pqr − 4p³r − 27r² ≥ 0; without it the bound may use (p, q, r) of no real triple.
- **Tangent line trick.** For Σ f(xᵢ) with Σ xᵢ fixed, prove f(x) ≥ f(1) + f′(1)(x−1) on the whole domain, not near 1. Example: x³ − (3x − 2) = (x−1)²(x+2) ≥ 0 holds for x ≥ −2. Where the tangent bound fails for x > t, treat the case "some xᵢ > t" separately.
- **Schur.** For t > 0 and a, b, c ≥ 0, Σ aᵗ(a−b)(a−c) ≥ 0. At (a, b, c) = (−1, 0, 0) and t = 1 the sum is −1: nonnegativity is essential.

**Functional equations.** Substitute, find candidates, then prove completeness. Checking a candidate proves only that it is a solution. A polynomial ansatz finds solutions only in its class (example below). Cauchy's equation over ℝ has non-linear solutions unless a regularity hypothesis holds: monotone, continuous at one point, or bounded on an interval. Over ℚ every solution is linear. Watch the domain: a substitution that leaves ℝ⁺ or divides by f(x) needs f(x) ≠ 0 shown first.

**Combinatorics.** An invariant shows that a state is unreachable. To show a state is reachable, give a construction. The extremal principle needs an extremum: a finite set or a ℕ-valued measure. An infinite set of reals may have no minimal element. A monovariant needs a strict decrease of a well-ordered quantity.

**Geometry bashing: when it is feasible.** Complex numbers suit a configuration on one circle: on the unit circle, conj(a) = 1/a, and chords AB and CD meet at (ab(c+d) − cd(a+b))/(ab − cd). Barycentric coordinates suit a configuration built from one triangle: cevians, centers, and circles through vertices. The circumcircle is a²yz + b²zx + c²xy = 0. Lines and circles are homogeneous, so unnormalized coordinates are fine for them. The distance formula |PQ|² = −a²yz − b²zx − c²xy needs a displacement vector (x + y + z = 0), and area needs normalized points ([Schindler–Chen, *Barycentric coordinates in olympiad geometry*, 2012, Thm 7 and §4.2](https://web.evanchen.cc/handouts/bary/bary-full.pdf)). A bash becomes infeasible when points come from intersections of circles with no common chord structure, which gives square roots and degree growth. Then switch to inversion or a projective map (cross-ratio, poles and polars), or prove the incidence by Groebner or Wu with explicit nondegeneracy conditions (`math-euclidean-geometry`). Such a proof certifies only over ℂ and generically; order and betweenness need a real argument.

**Number theory.**

- **LTE.** For an odd prime p with p | x − y and p ∤ xy: v_p(xⁿ − yⁿ) = v_p(x − y) + v_p(n). For p = 2, x and y odd, and n even: v₂(xⁿ − yⁿ) = v₂(x − y) + v₂(x + y) + v₂(n) − 1. Using the odd-prime form at p = 2 is the classic error: v₂(3² − 1) = 3, not 2.
- **Zsigmondy.** For coprime a > b ≥ 1 and n ≥ 2, aⁿ − bⁿ has a prime factor dividing no aᵏ − bᵏ with k < n. The exceptions are (a, b, n) = (2, 1, 6) and n = 2 with a + b a power of 2. For aⁿ + bⁿ the only exception is 2³ + 1³.
- **Orders.** For p ∤ a (otherwise the order is undefined), ord_p(a) divides p − 1 and every n with aⁿ ≡ 1 (mod p). For a prime p, a prime q | aᵖ − 1 with q ∤ a − 1 has ord_q(a) = p, so q ≡ 1 (mod p).
- **Quadratic residues.** −1 is a residue mod an odd prime p iff p ≡ 1 (mod 4). 2 is a residue iff p ≡ ±1 (mod 8). A Jacobi symbol equal to 1 does not make a number a square (`math-number-theory`).

## Self-checking examples

An SOS certificate for x⁴ + y⁴ + z⁴ ≥ xyz(x + y + z), checked exactly, and the global SOS that Schur's inequality cannot have:

```python
from sympy import symbols, Matrix, Rational, expand
x, y, z = symbols('x y z', real=True)
f = x**4 + y**4 + z**4 - x*y*z*(x + y + z)
m = Matrix([x**2, y**2, z**2, x*y, y*z, z*x])
B = Matrix(3, 3, lambda i, j: 1 if i == j else Rational(-1, 2))
Q = Matrix.diag(B, B)
assert expand((m.T * Q * m)[0] - f) == 0
assert all(ev >= 0 for ev in Q.eigenvals())      # Q is PSD: eigenvalues 0, 3/2
schur = sum(a*(a-b)*(a-c) for a, b, c in [(x, y, z), (y, z, x), (z, x, y)])
assert schur.subs({x: -1, y: 0, z: 0}) == -1     # negative on R^3: no global SOS
p, q, r = x+y+z, x*y+y*z+z*x, x*y*z
assert expand(schur - (p**3 - 4*p*q + 9*r)) == 0
```

The same inequality is kernel-checked in Lean 4 with mathlib (Lean 4.37.0-rc2 in the lab, 2026-12-09) by `nlinarith` fed with the six squares (x²−y²)², …, (zx−xy)². `#print axioms` gave `[propext, Classical.choice, Quot.sound]`.

A functional-equation candidate checked symbolically, with the ansatz that finds it. The ansatz does not prove that the list is complete:

```python
from sympy import symbols, expand, solve, Poly
x, y, a, b = symbols('x y a b')
lhs = lambda f: f(f(x) + y)
rhs = lambda f: 2*x + f(f(y) - x)          # f(f(x)+y) = 2x + f(f(y)-x)
lin = lambda t: a*t + b
eqs = Poly(expand(lhs(lin) - rhs(lin)), x, y).coeffs()
assert solve(eqs, [a, b], dict=True) == [{a: 1}]   # b free: f(x) = x + c
assert expand(lhs(lambda t: t + 7) - rhs(lambda t: t + 7)) == 0
assert expand(lhs(lambda t: -t) - rhs(lambda t: -t)) != 0
```

The hypotheses of LTE and Zsigmondy, tested exhaustively on a range. This is evidence about the stated hypotheses, not a proof:

```python
from sympy import factorint, gcd
from sympy.ntheory import multiplicity
v = multiplicity
for x in range(3, 40, 2):
    for y in range(1, x, 2):
        for n in range(2, 13, 2):
            assert v(2, x**n - y**n) == v(2, x-y) + v(2, x+y) + v(2, n) - 1
assert v(2, 3**2 - 1) == 3                      # odd-prime formula would say 2
def primitive(a, b, n):
    old = set().union(*(factorint(a**k - b**k) for k in range(1, n)))
    return set(factorint(a**n - b**n)) - old
bad = [(a, b, n) for a in range(2, 12) for b in range(1, a) if gcd(a, b) == 1
       for n in range(2, 11) if not primitive(a, b, n)]
assert (2, 1, 6) in bad and all(n == 2 and ((a+b) & (a+b-1)) == 0
                                for a, b, n in bad if (a, b, n) != (2, 1, 6))
plus = lambda a, b, n: set(factorint(a**n + b**n)) - set().union(
    *(factorint(a**k + b**k) for k in range(1, n)))
assert all(plus(a, b, n) for a in range(2, 12) for b in range(1, a) if gcd(a, b) == 1
           for n in range(1, 11) if (a, b, n) != (2, 1, 3))   # a^n + b^n: the one exception
```

## AI on olympiad problems (status as of 2026-12-09; recheck)

- **IMO 2024.** AlphaProof with AlphaGeometry 2 reached the silver-medal standard (28 points, 4 of 6). Experts first translated the problems into Lean, and the run took two to three days ([DeepMind, July 2025](https://deepmind.google/discover/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/)).
- **IMO 2025.** An advanced Gemini Deep Think solved 5 of 6 problems for 35 points. It worked in natural language within 4.5 hours and was graded and certified by IMO coordinators (same source). OpenAI announced a gold-level result from an experimental model and published its proofs ([repository](https://github.com/aw31/openai-imo-2025-proofs); its README says only "our experimental reasoning LLM", and the owner's GitHub profile lists OpenAI). Harmonic's Aristotle reports gold-medal-equivalent performance with Lean proofs and a geometry solver ([arXiv 2510.01346](https://arxiv.org/abs/2510.01346)). Seed-Prover reports 78.1% of formalized past IMO problems ([arXiv 2507.23726](https://arxiv.org/abs/2507.23726)).
- **IMO 2026.** Huawei's Celia and Xiaohongshu's dots-note-3.0 each reported 42/42, against 7 perfect scores among 666 contestants; Xiaohongshu says it got the problems after the human papers, had a time limit and no human intervention, and submitted its solutions to IMO organisers for grading ([AFP, 23 July 2026](https://techxplore.com/news/2026-07-ai-humans-score-math-contest.html)). A vendor-announced score is reported, not official, until the IMO or the proof files confirm it.
- **Geometry.** AlphaGeometry2: language coverage of IMO 2000–2024 geometry 66% → 88%, 84% solved ([arXiv 2502.03544](https://arxiv.org/abs/2502.03544)); baselines in `math-euclidean-geometry`.
- **Formal benchmarks.** A 2025 audit of miniF2F found formal and informal statements disagreeing in more than half of the problems. An end-to-end formalize-then-prove pipeline reached about 36%, against reported 97% autoformalization and 69% proving accuracy ([arXiv 2511.03108](https://arxiv.org/abs/2511.03108)); the audit released miniF2F-v2. For PutnamBench's answer-in-statement convention and the prover table, see `math-lean-formalization` (formalization landscape).

What this changes when checking a solution:

1. A correct final answer is weak evidence of a correct proof. Grade the proof step by step with `math-research-conduct` (`references/proof-failure-modes.md`), which reports the measured gaps between answer and proof.
2. A Lean proof certifies its formal statement. Compare that statement with the official wording yourself, including answer sets, domains (ℕ including 0, real versus integer) and "find all", before accepting it.
3. A model may recall a shortlist solution it could not find: test on problems newer than its training data, and quote official grading apart from self-reported scores.
