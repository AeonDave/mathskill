# Worked dissections

Three templates in different fields. Each gives the version, the role of each hypothesis with its counterexample, the key step, the formal statement, the quantitative form and the sharp example. Lean output is from Lean 4.37.0-rc2 with a mathlib checkout of 2026-12; re-run `#check` on your own pin.

## 1. Banach fixed-point theorem (analysis)

**Version.** X a nonempty complete metric space, f : X → X with d(fx, fy) ≤ K d(x, y) for some K < 1. Then f has a unique fixed point x*, and fⁿx → x* for every x.

| Hypothesis | Role in the proof | Drop it, keeping the rest |
|---|---|---|
| Completeness | The Cauchy sequence fⁿx has a limit | f(x) = x/2 on (0, 1]: contraction, no fixed point |
| A uniform K < 1 | Geometric series makes fⁿx Cauchy | f(x) = x + 1/x on [1, ∞): d(fx, fy) < d(x, y) for x ≠ y, and f(x) > x, so no fixed point |
| K < 1 instead of K = 1 | Uniqueness and convergence | Isometries: translation of ℝ has no fixed point; the identity has many |
| Nonempty | Supplies the starting point | Empty space |

**Weakening that survives.** Strict contraction suffices on a compact space ([Edelstein 1962, J. London Math. Soc. 37, 74–79](https://zbmath.org/?q=an:0113.16503)); Lipschitz constant < 1 for some iterate fⁿ suffices (mathlib `ContractingWith.isFixedPt_fixedPoint_iterate`).

**Key step.** The single estimate d(fⁿx, fⁿ⁺¹x) ≤ Kⁿ d(x, fx); everything else is the triangle inequality and completeness.

**Formal statement.** Loogle `ContractingWith.fixedPoint` (9 hits) and lab run:

```lean
#check @ContractingWith.fixedPoint
-- {α : Type u_1} → [inst : MetricSpace α] → {K : NNReal} → (f : α → α) → ContractingWith K f →
--   [Nonempty α] → [CompleteSpace α] → α
#check @ContractingWith.apriori_dist_iterate_fixedPoint_le
-- (hf : ContractingWith K f) [Nonempty α] [CompleteSpace α] (x : α) (n : ℕ),
--   dist (f^[n] x) (ContractingWith.fixedPoint f hf) ≤ dist x (f x) * ↑K ^ n / (1 - ↑K)
```

Check the instance arguments. [`ContractingWith.efixedPoint`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Topology/MetricSpace/Contracting.html#ContractingWith.efixedPoint) still needs `[CompleteSpace α]` and a starting x with `edist x (f x) ≠ ⊤`. Uniqueness is within finite distance of x (`efixedPoint_eq_of_edist_lt_top`). The identity on two points at infinite distance contracts with K = 1/2 and fixes both.

**Quantitative form.** The a priori estimate above is the effective version: it bounds the iteration count before running it.

```python
import math
# Drop "K < 1" for "d(f x, f y) < d(x, y)": f(x) = x + 1/x on the complete space [1, oo).
f = lambda x: x + 1 / x
for x, y in [(1, 2), (3, 50), (10, 10.5)]:
    assert abs(f(x) - f(y)) < abs(x - y)      # strictly contractive (|f'(x)| = 1 - 1/x^2 < 1) ...
assert all(f(x) > x for x in [1, 10, 1e6])    # ... and no fixed point.
# Keep K < 1: g = cos on [0, 1], K = sin(1). A priori bound (mathlib apriori_dist_iterate_fixedPoint_le):
# |g^n(x) - x*| <= |x - g(x)| K^n / (1 - K).
g, K, x0 = math.cos, math.sin(1.0), 0.0
xs = x0
for _ in range(200): xs = g(xs)               # fixed point 0.739085...
x = x0
for n in range(1, 30):
    x = g(x)
    assert abs(x - xs) <= abs(x0 - g(x0)) * K ** n / (1 - K)
print("x* =", round(xs, 6), "; iterations for 1e-10 by the a priori bound:",
      math.ceil(math.log(1e-10 * (1 - K)) / math.log(K)))
```

Output: `x* = 0.739085 ; iterations for 1e-10 by the a priori bound: 145`. The bound is sharp for f(x) = Kx on [0, ∞) and pessimistic for cos, whose contraction rate near x* is sin(x*) ≈ 0.67, not sin 1 ≈ 0.84.

## 2. Sylvester–Gallai (combinatorial geometry)

**Version.** A finite set of points in the real plane, not all collinear, determines an ordinary line (one through exactly two of the points).

| Hypothesis | Role | Drop it |
|---|---|---|
| Real field | Kelly's proof uses the metric (minimal point–line distance); Melchior's uses the Euler characteristic of the real projective plane ([Melchior 1941](https://zbmath.org/?q=an:0025.09105)) | Over ℂ: the 9 inflection points of a smooth plane cubic (Hesse configuration) span 12 lines, each through 3 points. Over F₃: every line of AG(2, 3) has 3 points |
| Finite | Minimality and counting | ℤ² has no ordinary line |
| Not all collinear | Excludes the trivial case | A collinear set |

[Kelly's complex theorem](https://zbmath.org/?q=an:0593.51002) forces coplanarity of a finite configuration with no ordinary line. A classification inside the plane would require more. Replace the three cube roots of unity by the four fourth roots in the coordinate construction. The twelve points still have no ordinary line, and three lines now carry four points each. [Fermat configurations, §1, (1.1)–(1.2) and the additional hypotheses in Thm. 1.2](https://arxiv.org/pdf/2508.21241#page=1). To get [affine witnesses](https://arxiv.org/pdf/1611.08740#page=2) choose x+2y+4z=0 as the line at infinity. It misses every point since the two nonzero coordinates have equal modulus.

```python
from collections import Counter
from itertools import combinations
from sympy import Matrix, Poly, cyclotomic_poly, symbols

z = symbols("z")
def lines(m):
    # Test each determinant modulo the minimal polynomial of a primitive root.
    phi = Poly(cyclotomic_poly(m,z), z)
    points = [(0,1,-z**j) for j in range(m)] + [(1,0,-z**j) for j in range(m)]
    points += [(1,-z**j,0) for j in range(m)]
    through = {pair:set(pair) for pair in combinations(range(3*m),2)}
    for triple in combinations(range(3*m),3):
        det = Matrix([points[i] for i in triple]).det()
        if Poly(det,z).rem(phi).is_zero:
            for pair in combinations(triple,2):
                through[pair].update(triple)
    return Counter(map(len, set(map(frozenset,through.values()))))

assert lines(3) == {3:12}
assert lines(4) == {3:16, 4:3}
```

**Key step.** In Kelly's proof, the point–line pair at minimal positive distance; in Melchior's, the inequality t₂ ≥ 3 + Σ_{k≥4}(k − 3)tₖ (points not all on one line) from Euler's formula, which already gives three ordinary lines.

**Quantitative and sharp.** For n large there are at least n/2 ordinary lines, with the exact extremisers described ([Green–Tao, arXiv:1208.4714](https://arxiv.org/abs/1208.4714), Discrete Comput. Geom. 2013), confirming Dirac–Motzkin for large n; without a size assumption the best bound is 6n/13, sharp for the McKee configuration, except for a pencil and the Kelly–Moser example (7 points, 3 ordinary lines) ([Csima–Sawyer 1993](https://zbmath.org/?q=an:0771.52003)). Check later work before quoting either as current.

**Formal.** Not found in mathlib by Loogle (2026-12-09); a missed search proves no absence, so search LeanSearch by statement before formalizing.

## 3. Szemerédi regularity lemma (graph theory)

**Version** (mathlib). For every ε > 0 and l ≤ |V| there is an equipartition P with l ≤ |P| ≤ bound(ε, l) and at most an ε share of non-ε-uniform pairs of parts.

```lean
#check @szemeredi_regularity
-- ∀ {α} [DecidableEq α] [Fintype α] (G : SimpleGraph α) [DecidableRel G.Adj] {ε : ℝ} {l : ℕ},
--   0 < ε → l ≤ Fintype.card α →
--   ∃ P, P.IsEquipartition ∧ l ≤ P.parts.card ∧ P.parts.card ≤ SzemerediRegularity.bound ε l ∧ P.IsUniform G ε
#print Finpartition.IsUniform
-- ↑(P.nonUniforms G ε).card ≤ ↑(P.parts.card * (P.parts.card - 1)) * ε
```

Differences from textbooks: no exceptional class (parts differ in size by at most one); non-uniform pairs are counted as ordered pairs against k(k − 1), not unordered against k²; the same ε measures both pair uniformity and the share of bad pairs; the bound is the explicit function `SzemerediRegularity.bound`, which the triangle removal bound `SimpleGraph.triangleRemovalBound` inherits.

| Feature | Role | What fails without it |
|---|---|---|
| Density scale n² | [Absolute ε-uniformity](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Combinatorics/SimpleGraph/Regularity/Uniform.html#SimpleGraph.IsUniform) | With fixed ε > 0 and o(n²) edges, equipartitions have o(1) share of irregular pairs. Each costs at least ε³ times the product of the two part sizes in edges. Arbitrary partitions fail this test |
| Many parts allowed | Energy increment | Gowers: some graphs need a tower of 2's of height of order ε^(−1/64) parts ([GAFA 7 (1997) 322–337](https://zbmath.org/?q=an:0876.05053)); Fox–Lovász 2017 fix the order in the Lovász–Szegedy version (at most M(ε) parts, total irregularity at most ε·n²): M(ε) is a tower of height between c·ε⁻² and O(ε⁻²), so the mean-square density increment argument is already optimal there ([Combinatorica 37 (2017) 911–951](https://arxiv.org/abs/1403.1768), Thms 1.1–1.2); mathlib's `bound` iterates `stepBound` ⌊4/ε⁵⌋ times |

To test the density claim, take three parts of sizes 2, 2, n−4 and a single edge between the small parts. At ε = 1/4 its endpoints form singleton subsets of density 1 against pair density 1/4. Both ordered pairs fail, giving a bad fraction 2/6 > ε.

**Key lemma.** Energy (index) increment: if P is not ε-uniform, a refinement raises the mean-square density by at least about ε⁵, and the energy is at most 1, so at most about ε⁻⁵ refinements occur; each refinement exponentiates the number of parts, giving the tower.

**Quantitative alternatives.** When the application only needs cut-norm control, a weak regularity partition ([Frieze–Kannan, Combinatorica 19 (1999) 175–220](https://zbmath.org/?q=an:0933.68061)) with exponentially rather than tower-many parts suffices; check whether the downstream counting lemma needs pairwise uniformity before paying for the tower.
