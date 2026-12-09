# Exact enumeration: method by structure, nature of the generating function

## Decision map

| Structure | Method | Hypothesis that must hold | Yields | Where it stops |
|---|---|---|---|---|
| Configurations on a strip of fixed width w with local rules | Transfer matrix T on boundary states | Finitely many states; the cut-and-glue is a bijection | Rational GF, denominator `det(I - x T)`; dominant eigenvalue gives growth | State count grows exponentially in w. For square-lattice self-avoiding walks the boundary configurations grow like 3^l, time like N²·3^l ([Jensen 2004, §2](https://arxiv.org/abs/cond-mat/0409381)): the GF in the plane is never obtained, only series |
| Walks with a linear boundary (half-line, half-plane) | Kernel method: substitute the root of the kernel that is a formal power series | The step set is finite; choose the root with no negative powers | Algebraic GF | Two boundaries (quadrant) need the group of the walk, below |
| Recursive decomposition (trees, maps, words) | Symbolic method; for T = x·φ(T), Lagrange inversion | Unique decomposition; φ(0) ≠ 0 | Algebraic system, coefficient formula | Unlabelled MSET/CYC need Pólya exponentials, not `exp` |
| Unlabelled species or structures modulo a group | Cycle index Z_G, Pólya substitution | Count orbits, not objects divided by \|G\| | Exact orbit count; the unlabelled OGF is Z_F(x, x², x³, ...), not F(x) | Large groups: cycle index by conjugacy classes (Sage `G.cycle_index()`) |
| Forbidden configurations, connected from all | Inclusion–exclusion; Möbius inversion on the poset | Correct poset (subsets, partitions, divisors) | μ on partitions Π_n of bottom to top is (−1)^{n−1}(n−1)!: the exp/log relation between all and connected | Alternating sums lose precision in floating point |
| Families of non-intersecting lattice paths | Lindström–Gessel–Viennot `det(e(A_i, B_j))` | Every path family with a non-identity permutation intersects (planar DAG, sources and sinks in compatible order) | Count as one determinant ([Gessel–Viennot 1985, Adv. Math. 58:300](https://doi.org/10.1016/0001-8708(85)90121-5)) | Without compatibility the determinant is a signed sum, not a count |
| Perfect matchings, dimers | Kasteleyn: \|Pf(A_K)\| for a Pfaffian orientation | Planar graph (orientation with an odd number of clockwise edges per face) | Exact count as a Pfaffian, product formulas on rectangles | General graphs: counting perfect matchings is #P-complete (Valiant 1979, permanent) |
| Spanning trees, arborescences | Matrix-tree theorem: any cofactor of the Laplacian | Directed case: in- versus out-arborescences pick in- or out-degree Laplacian, delete the root's row and column | Exact count | Weighted variants require consistent edge weights in both diagonal and off-diagonal |

## Quarter-plane walks: the model case for "which nature"

- Small steps S ⊆ {−1,0,1}², start (0,0), stay in ℕ². After removing trivial and half-plane-equivalent cases there are **79** distinct models; the group of the walk is finite for exactly **23**; 22 are D-finite by a uniform orbit-sum argument and the 23rd, Gessel's, is algebraic ([Bousquet-Mélou–Mishna 2010, abstract](https://arxiv.org/abs/0810.4387); Gessel trivariate GF algebraic: [Bostan–Kauers 2009](https://arxiv.org/abs/0909.1965)).
- The 56 infinite-group models are not D-finite. For the 51 non-singular ones (at least one step in {(−1,0),(−1,−1),(0,−1)}) even the excursion series F(0,0,t) is not D-finite ([Bostan–Raschel–Salvy 2014, Thm 1](https://arxiv.org/abs/1205.3300); the full series earlier by Kurkova–Raschel). The 5 singular ones: Mishna–Rechnitzer (2 cases), Melczer–Mishna (3), as cited in BRS §1.4. BRS Cor. 2: for the 74 non-singular models, finite group ⇔ D-finite ⇔ excursion exponent rational.
- D-algebraicity: infinite-group models that admit a decoupling function have a D-algebraic GF ([Bernardi–Bousquet-Mélou–Raschel 2017](https://arxiv.org/abs/1708.08215)); difference Galois theory proves some of the others satisfy no algebraic ODE at all ([Dreyfus–Hardouin–Roques–Singer 2017](https://arxiv.org/abs/1702.04696)).
- Workflow for a new model with weights, larger steps or a cone other than the quadrant: generate terms by DP; compute the group; guess (route to `experimental-mathematics`); then prove by orbit sums or invariants, or disprove D-finiteness by the exponent criterion below. Do not infer D-finiteness from a guessed recurrence on 50 terms.

Excursion counts discriminate algebraic, D-finite and neither. The simple walk has e_{2n} = C_n·C_{n+1} ~ (4/π)·16ⁿ·n⁻³: a negative-integer exponent, so the GF is D-finite and not algebraic. Gessel has exponent −7/3, consistent with its algebraicity:

```python
from fractions import Fraction
from math import comb

def excursions(steps, N):
    """Quarter-plane walks from (0,0) back to (0,0), exact DP; returns e_0..e_N."""
    cur, out = {(0, 0): 1}, [1]
    for _ in range(N):
        nxt = {}
        for (i, j), c in cur.items():
            for dx, dy in steps:
                if i + dx >= 0 and j + dy >= 0:
                    nxt[(i + dx, j + dy)] = nxt.get((i + dx, j + dy), 0) + c
        cur = nxt
        out.append(cur.get((0, 0), 0))
    return out

cat = lambda n: comb(2 * n, n) // (n + 1)
simple = excursions([(1, 0), (-1, 0), (0, 1), (0, -1)], 24)
assert all(simple[2 * n] == cat(n) * cat(n + 1) for n in range(13))

def poch(a, n):
    r = Fraction(1)
    for k in range(n):
        r *= a + k
    return r
gessel = excursions([(1, 0), (-1, 0), (1, 1), (-1, -1)], 24)
assert all(gessel[2 * n] == 16**n * poch(Fraction(5, 6), n) * poch(Fraction(1, 2), n)
           / (poch(Fraction(5, 3), n) * poch(Fraction(2), n)) for n in range(13))
```

## Classes of generating functions

Rational ⊂ algebraic ⊂ D-finite ⊂ D-algebraic, all strict. Use the class to choose the proof tool and the asymptotic shape.

- **D-finite closure**: sums, products, Hadamard products, algebraic substitution, and diagonals: the diagonal of a D-finite series in several variables is D-finite ([Lipshitz 1988, J. Algebra 113:373](https://doi.org/10.1016/0021-8693(88)90166-4)); reciprocals and general composition are not closed. The foundational reference is [Stanley 1980, Eur. J. Comb. 1:175](https://doi.org/10.1016/s0195-6698(80)80051-5).
- A sequence is P-recursive iff its OGF is D-finite. A D-finite sequence admits an O(n)-arithmetic-operation evaluation from its recurrence, which is an answer in Wilf's sense below.

### Proving a series is not algebraic, not D-finite

| Criterion | Rules out | Typical witness |
|---|---|---|
| Coefficients ~ C·μⁿ·n^α with α a negative integer, or a log n factor | Algebraic (Puiseux expansions give α ∈ ℚ∖{−1,−2,...}, no logs; Flajolet–Sedgewick, *Analytic Combinatorics*, Ch. VII) | Simple-walk excursions above, n⁻³ |
| Integer coefficients, a_n ~ K·μⁿ·n^α with μ transcendental or α irrational | D-finite ([BRS 2014, Thm 3](https://arxiv.org/abs/1205.3300): exponentially bounded integer D-finite series are G-functions; Chudnovsky–André plus Katz give regular singularities with rational exponents) | Infinite-group excursions: α = −1 − π/arccos(−c), shown irrational in BRS |
| Infinitely many singularities, or a natural boundary | D-finite (a D-finite series has finitely many singularities; [Stanley 1980](https://doi.org/10.1016/s0195-6698(80)80051-5)) | Partitions ∏(1−x^k)⁻¹, natural boundary on \|x\|=1 |
| Entire function of infinite order | D-finite (entire solutions of linear ODEs with polynomial coefficients have finite order) | Bell numbers, EGF exp(eˣ−1), which is D-algebraic |
| Difference Galois group of the functional equation | D-algebraic | Quadrant models in Dreyfus–Hardouin–Roques–Singer |

Pitfalls: a constant like 1/√π or 1/π in the leading term does not rule out algebraicity (Catalan has 1/√π). The exponent must come from a proof (singularity analysis of an equation, or a probabilistic local limit theorem as in BRS), not from a numerical fit. A mod-p periodicity or a congruence never proves algebraicity over ℚ.

## Polynomial time and "closed form"

- [Wilf, "What is an answer?", Amer. Math. Monthly 89 (1982) 289](https://doi.org/10.1080/00029890.1982.11995435) treats an algorithm computing a_n in time polynomial in n as an answer; a closed form that hides an exponential sum is not one. Use this to decide whether a "formula" improves on enumeration.
- Self-avoiding walks: no polynomial-time algorithm is known; the best methods are exponential transfer-matrix algorithms (square lattice counted to n = 79 by [Jensen 2013](https://arxiv.org/abs/1309.6709); OEIS A001411 b-file covers 0..79, checked 2026-12). Claiming a new term or record means comparing with the OEIS b-file and the latest series paper.
- Rational and algebraic GFs give linear recurrences or algebraic equations that compute a_n mod p, or a_n exactly, in polynomial time; a guessed equation is heuristic until proved (see the tools reference and `experimental-mathematics`).

## Choosing between an exact formula and a method

1. Bounded width or finite memory → transfer matrix; report the matrix or the rational GF as the certificate.
2. One boundary → kernel method, algebraic GF.
3. Two boundaries → compute the group; finite group → orbit sums (D-finite), infinite → expect non-D-finite and prove by the exponent criterion.
4. Non-intersection, planarity, trees → a determinant; check the hypothesis first, then compute it in exact integer arithmetic.
5. Symmetry → cycle index before dividing.
