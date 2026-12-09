# Computation in geometric group theory: tools and what they certify

## Tool map

| Task | Tool and call | Certifies on success | On failure | Checked how |
|---|---|---|---|---|
| Automatic structure (shortlex) | kbmag (GAP): `R := KBMAGRewritingSystem(G);; AutomaticStructure(R);` | Automaticity, after kbmag's final axiom-checking stage; then `IsReducedWord`, `ReducedWord`, `Size(R)`, `GrowthFunction(R)` are exact ([kbmag manual §2.6, §2.7, §2.8, §2.9-5](https://docs.gap-system.org/pkg/kbmag/doc/chap2.html)) | `false` or memory exhaustion: no information. Options `large`, `filestore`, `diff1` | doc-verified; kbmag is not in the lab's GAP 4.15.1 |
| Knuth–Bendix completion | kbmag `KnuthBendix(R)`; Sage `G.rewriting_system().make_confluent()` | Confluent system ⇒ normal forms, solved word problem, exact `Size` | Not confluent: `Size` counts irreducible words and may exceed \|G\| | Sage run below |
| Proof of hyperbolicity via geodesics | standalone kbmag `gpgeowa <groupname>` after `autgroup` | "If it succeeds, the group has been proved" hyperbolic (Papasoglu's theorem); no δ is produced | Does not terminate on non-hyperbolic groups: put it under a timeout and read a timeout as "unknown" | doc-verified ([standalone manual, autgp.tex §gpgeowa](https://github.com/gap-packages/kbmag/tree/master/standalone/doc)) |
| Proof of hyperbolicity, polynomial time | walrus (GAP): `IsHyperbolic(P, 1/6)` on a pregroup presentation (`TriangleGroup(p,q,r)`, `PregroupPresentationFromFp(F, rred, rgreen)`); `RSymTest` | Explicit linear Dehn function, often a linear-time word problem solver ([Holt–Linton–Neunhöffer–Parker–Pfeiffer–Roney-Dougal, J. Symb. Comput. 104 (2021), arXiv:1905.09770](https://arxiv.org/abs/1905.09770)) | `fail` with reasons; the [walrus manual §1.1-5](https://gap-packages.github.io/walrus/doc/chap1.html) notes its Jack-Button group is hyperbolic yet the tester fails | doc-verified; not in the lab |
| Metric small cancellation | Python checker below | C'(1/6) or C'(1/4)–T(4) ⇒ hyperbolic (finite presentation) | Failing C'(1/6) says nothing | run |
| Coxeter and Artin groups | Sage `CoxeterGroup(['A',2,1])`, `CoxeterMatrix(...)`, `ArtinGroup(['B',3])` | `is_finite()` is true only for recognized finite type; false means infinite or unrecognized (docstring: "False if unknown"); a matrix of unrecognized type is undecided by this call | — | Sage 10.10 run below |
| 3-manifold groups | SnapPy `Manifold(M).fundamental_group()`; Regina | Presentation from a triangulation; route to `math-low-dimensional-topology` | — | run below |
| Property (T) certificate | PropertyT.jl, Groups.jl, GroupRings.jl (Julia) + an SDP solver | Ozawa SOS identity with an exact residual bound | λ₀ ≈ 0 or residual too big: inconclusive | doc-verified from [KNO §4.4](https://arxiv.org/abs/1712.07167); Julia not in the lab |
| Growth series | kbmag `GrowthFunction(R)` (rational function) after success; BFS on normal forms otherwise | Exact series only from a confluent system or a verified automatic structure; coefficients above about 16000 make it return `fail` (manual §2.8-4) | — | doc-verified; BFS run below |

MAF, a later package with programs comparable to kbmag's, was not checked here: treat any MAF call as unverified.

## Real runs (lab, SageMath 10.10, SnapPy 3.3.2, 2026-12-09)

```python fragment
from sage.all import *
W = CoxeterGroup(['A',2,1]); print(W.is_finite())        # False (affine Ã2)
print(type(ArtinGroup(['B',3])).__name__)                  # FiniteTypeArtinGroup_with_category
F = FreeGroup(2); a, b = F.gens()
k = (F/[a*b*a**-1*b**-1]).rewriting_system(); k.make_confluent(); print(k)
import snappy; print(snappy.Manifold('4_1').fundamental_group())
```

Output (verbatim, trimmed to the rules):

```text
False
FiniteTypeArtinGroup_with_category
Rewriting system of Finitely presented group < x0, x1 | x0*x1*x0^-1*x1^-1 >
with rules:
    x1^-1*x0^-1    --->    x0^-1*x1^-1
    x1^-1*x0    --->    x0*x1^-1
    x1*x0^-1    --->    x0^-1*x1
    x1*x0    --->    x0*x1
Generators:
   a,b
Relators:
   abbbaBAAB
```

The lab's GAP and Sage's libgap have no kbmag, walrus, nq or hap (`LoadPackage` returns `fail`), so Sage's `make_confluent` above ran GAP's built-in Knuth–Bendix. On a machine with kbmag, the shortlex automatic structure of a hyperbolic triangle group is the standard first test.

## Workflow: is this presentation hyperbolic?

1. Run the small cancellation checker on the symmetrized closure (below). C'(1/6) or C'(1/4)–T(4) finishes the proof.
2. Short relators (powers x^n, n small) break metric small cancellation; use walrus on a pregroup presentation (finite cyclic factors become pregroup elements).
3. Otherwise kbmag `autgroup` then `gpgeowa`, each under a timeout. Success of `gpgeowa` is a proof; a timeout is unknown.
4. To show non-hyperbolicity, find ℤ², BS(m,n) or an infinite torsion subgroup, or a quadratic lower bound on the Dehn function. No algorithm decides it.

## Workflow: certifying property (T) exactly

1. Choose a symmetric S and a support E = B(e, ρ); the residual then lives on B(2ρ) = B(2^m). KNO use ρ = 2 for SAut(F₅), so m = 2; the ball of radius 4 there has 11 154 301 elements (KNO §4.4).
2. Solve the SDP: maximize λ subject to Δ² − λΔ = x* P x, P ⪰ 0, x the vector of elements of E. Floating point, any solver.
3. Take Q ≈ √P; replace each entry by an interval of radius ~2.2·10⁻¹⁶; shift each column so its interval sum contains 0 (projection onto the augmentation ideal); set ξ_i = q_i x.
4. Compute r = Δ² − λ₀Δ − Σ ξ_i*ξ_i in interval arithmetic and an upper bound r_up on ‖r‖₁.
5. KNO Lemma 4 (from Ozawa, Netzer–Thom): r supported on B(2^m) ⇒ r + RΔ ⪰ 0 for R ≥ 2^{2m−1}‖r‖₁ (2^{2m−2} if S has no involutions). Hence the spectral gap λ(G,S) ≥ λ₀ − 2^{2m−1} r_up; positive means (T) is proved. KNO's SAut(F₅) run had λ₀ = 1.3 and used the 2²·r_up form.
6. Publish E, the multiplication table on E, P (or Q) and the residual bound; the checker recomputes step 4 with directed rounding or exact rationals.

Scaling: |E|² variables in one |E|×|E| PSD block and |E⁻¹E| linear constraints (KNO §3). Reduce the SDP by a finite symmetry group before scaling up; Nitsche's strong-duality argument simplifies the program when it carries a symmetry by finite-order inner automorphisms and was enough for Aut(F₄) ([arXiv:2009.05134](https://arxiv.org/abs/2009.05134), abstract).

## Growth by BFS against a closed form

Counts are exact for the radii computed; they prove a growth type only together with a theorem (see the QI reference). For F₂ the sphere sizes are 4·3^{n−1}, series (1+x)/(1−3x); for ℤ² they are 4n, series (1+x)²/(1−x)².

```python
from fractions import Fraction

def bfs_spheres(neighbours, identity, radius):
    seen, frontier, sizes = {identity}, [identity], [1]
    for _ in range(radius):
        nxt = []
        for g in frontier:
            for h in neighbours(g):
                if h not in seen:
                    seen.add(h); nxt.append(h)
        sizes.append(len(nxt)); frontier = nxt
    return sizes

def series_coeffs(num, den, n):          # Taylor coefficients of num/den, den[0] = 1
    c = []
    for k in range(n + 1):
        v = Fraction(num[k] if k < len(num) else 0)
        v -= sum(den[j] * c[k - j] for j in range(1, min(k, len(den) - 1) + 1))
        c.append(v)
    return c

inv = {"a": "A", "A": "a", "b": "B", "B": "b"}     # F_2 on freely reduced words
def free_nb(w):
    for x in "aAbB":
        yield w[:-1] if w and w[-1] == inv[x] else w + x
R = 8
f2 = bfs_spheres(free_nb, "", R)
assert f2 == [1] + [4 * 3 ** (n - 1) for n in range(1, R + 1)]
assert f2 == series_coeffs([1, 1], [1, -3], R)

z2 = bfs_spheres(lambda p: [(p[0]+1,p[1]),(p[0]-1,p[1]),(p[0],p[1]+1),(p[0],p[1]-1)], (0, 0), R)
assert z2 == [1] + [4 * n for n in range(1, R + 1)]
assert z2 == series_coeffs([1, 2, 1], [1, -2, 1], R)
```

For a group given by a presentation, BFS needs a solved word problem (a confluent rewriting system or automatic structure); without one, BFS on words counts words, not elements.

## Small cancellation checker C'(λ)

Input: cyclically reduced relators, none a proper power, letters a–z with inverses A–Z. The checker builds the symmetrized closure, so pieces between a relator and its own inverse or conjugates are counted.

```python
from fractions import Fraction

inv = lambda w: w[::-1].swapcase()

def symmetrized(relators):
    out = set()
    for r in relators:
        for w in (r, inv(r)):
            for i in range(len(w)):
                out.add(w[i:] + w[:i])
    return out

def max_piece_ratio(relators):           # max |piece|/|r| over r in R*
    R = sorted(symmetrized(relators)); worst = Fraction(0)
    for r in R:
        for s in R:
            if r != s:
                k = 0
                while k < min(len(r), len(s)) and r[k] == s[k]:
                    k += 1
                worst = max(worst, Fraction(k, len(r)))
    return worst

def c_prime(relators, lam):              # C'(lam) is a strict inequality
    return max_piece_ratio(relators) < lam

assert max_piece_ratio(["abABcdCD"]) == Fraction(1, 8)       # genus-2 surface group
assert c_prime(["abABcdCD"], Fraction(1, 6))                 # hence hyperbolic
assert max_piece_ratio(["abAB"]) == Fraction(1, 4)           # Z^2
assert not c_prime(["abAB"], Fraction(1, 4))                 # fails by strictness; not hyperbolic
assert not c_prime(["aabbaabbab"], Fraction(1, 6))           # long self-overlap

def t4_fails(relators):                 # three faces around a vertex of degree 3
    R = sorted(symmetrized(relators))
    by_first = {}
    for r in R:
        by_first.setdefault(r[0], []).append(r)
    for r1 in R:
        for r2 in by_first.get(inv(r1[-1]), []):
            for r3 in by_first.get(inv(r2[-1]), []):
                if r2 != inv(r1) and r3 != inv(r2) and r1 != inv(r3) and r3[-1] == inv(r1[0]):
                    return (r1, r2, r3)
    return None

assert t4_fails(["abAB"]) is None                    # Z^2 satisfies T(4)
assert t4_fails(["abC", "bcA", "caB"]) is not None   # <a,b,c | ab = c, bc = a, ca = b>: abC, caB, bCa close up
```

Cost is O(|R*|² · max|r|) for C', O(|R*|²) with the first-letter index for T(4). T(4) fails iff there are r₁, r₂, r₃ ∈ R*, pairwise non-inverse, such that each of r₁r₂, r₂r₃, r₃r₁ cancels at the junction. Lyndon–Schupp Ch. V was not re-opened for this wording: the test was checked only on the two assertions above, one per outcome.
