---
name: math-algebraic-geometry
description: "Decide and certify questions about polynomial systems and varieties (emptiness, ideal or radical membership, dimension and degree, elimination, real solutions, polynomial inequalities, invariants) with Groebner, real-algebraic and numerical tools, and audit geometric arguments for broken scheme-theoretic hypotheses."
license: MIT
metadata:
  author: AeonDave
---

# Algebraic geometry

Name the object first: the ideal, its radical, the scheme, or the set of real or rational points. Most wrong conclusions answer a question about a different one of these. Calls below were run in Singular 4.4.1, Macaulay2 1.26.11, Sage 10.10 and msolve 0.11.0 (2026-12).

| Task | Machinery and call | What the answer certifies | Load |
|---|---|---|---|
| Emptiness over the algebraic closure | GB = {1}; cofactors of 1 via `lift` | Nullstellensatz certificate, checked by expansion | [GB](references/groebner-and-elimination.md) |
| Ideal / radical membership | Normal form by a GB; 1 ∈ (I, 1−tf) | Cofactors from Singular `lift`, M2 `//`, Sage `f.lift(I)` | [GB](references/groebner-and-elimination.md) |
| Dimension, degree, Hilbert series | `dim`, `degree`/`mult`, `hilbPoly`, `hilbertSeries` on an exact GB | Exact invariants of the scheme, embedded components included | [GB](references/groebner-and-elimination.md) |
| Eliminate variables | Block order, `eliminate`, saturation | Zariski closure of the projection, not the image | [GB](references/groebner-and-elimination.md) |
| Count or isolate real solutions | `polsturm`, Sage `real_roots`, msolve, `variety(AA)` | Isolating intervals or boxes, exact arithmetic | [real](references/real-algebraic-geometry.md) |
| Prove a polynomial inequality | SOS/Positivstellensatz by SDP, rounded to an exact rational Gram matrix; CAD; critical points | Identity verified by expansion; CAD cell list | [real](references/real-algebraic-geometry.md) |
| Solve a large square system | Homotopy continuation; Bézout / multihomogeneous / BKK root counts | Lower bound on the solution count until certified | [num](references/numerical-and-certified.md) |
| Invariant of a variety | Hilbert polynomial, cohomology (M2 `Varieties`), databases | Exact over the field used; database lists may be overlists | [pitfalls](references/schemes-and-pitfalls.md) |
| Check a geometric argument | Hypothesis audit: Bézout, dimension, flatness, base change, characteristic | A discriminating witness or the Stacks tag that repairs it | [pitfalls](references/schemes-and-pitfalls.md) |

Siblings, optional: `math-arithmetic-geometry` (rational points, elliptic curves, modular forms), `math-fields-and-galois-theory` (factorization, Galois groups), `math-discrete-geometry` (polytopes), `math-optimization` (SDP solvers and duality), `math-post-quantum-cryptography` and `math-symmetric-cryptanalysis` (algebraic attacks, MQ degree of regularity).

## Trust flags

- **Exact GB over Q**: Singular `std`/`slimgb`/`groebner`, M2 `gb`, Sage default (`libsingular:groebner`) are exact. Singular `modStd(I)` verifies a standard basis that contains I; it equals GB(I) only for homogeneous I or a local order, otherwise "high probability"; `modStd(I,0)`, `modSyz`, `modIntersect` skip tests. msolve over Q is multi-modular and probabilistic (final check only for homogeneous input); Sage refuses `variety(algorithm='msolve')` without `proof=False`. Magma uses modular linear algebra in F4 over Q; its verification status is not documented on the pages consulted. M2 `Strategy=>"F4"/"MGB"` works only over ZZ/p. Upgrade any modular G: S-pairs reduce to 0, I ⊆ (G), and G ⊆ I by `lift` cofactors.
- **Reduction is not membership** unless the divisor set is a GB. SymPy: a float coefficient turns the domain to `RR` and can make a consistent system look like (1); `order=` takes only `'lex'`, `'grlex'`, `'grevlex'`.
- **Elimination and resultants** give closures and can carry extraneous factors (vanishing leading coefficients): factor and test each factor back in the system.
- **Numerical homotopy output is not a proof.** `certify` (Krawczyk) or alphaCertified proves that each box holds a distinct nonsingular solution; completeness needs the certified count to reach a proved upper bound. Floating `variety(RR)`, `numpy.roots` and "real" tolerances (`real_atol = 1e-6`) miscount.
- **A numeric SDP optimum or a Z3 `unsat` is not a certificate.** Round to an exact rational SOS identity (needs strict feasibility) and verify by expansion; Z3 `unknown` means a resource limit, never "no counterexample".
- **Generic / general / very general** differ (point η, dense open, outside countably many closed sets); very general statements say nothing over Q̄ or F̄_p, and a dense open set may have no F_q-points.
- **Characteristic p** breaks generic smoothness (Frobenius) and regular = smooth; a computation mod one prime proves nothing over Q.

## Load on demand

- Load [groebner-and-elimination.md](references/groebner-and-elimination.md) when computing a GB, choosing an order, eliminating, saturating, decomposing, estimating feasibility, or producing and checking a membership certificate.
- Load [real-algebraic-geometry.md](references/real-algebraic-geometry.md) when real solutions, quantifier elimination, an inequality, an SOS or Positivstellensatz certificate, or a numeric optimum is at stake.
- Load [numerical-and-certified.md](references/numerical-and-certified.md) when using homotopy continuation, monodromy or witness sets, comparing root counts, or certifying approximate solutions.
- Load [schemes-and-pitfalls.md](references/schemes-and-pitfalls.md) when an argument counts intersections, infers dimension, takes limits in families, uses genericity, base change, characteristic p or moduli, or queries the Stacks Project, Graded Ring Database, Fanography or Kreuzer–Skarke data.
