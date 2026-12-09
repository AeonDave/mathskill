# Counterexamples that break real-analysis arguments

Before proving a lemma, test it against the row whose "kills" column matches its shape. The standard catalogue is Gelbaum–Olmsted, *Counterexamples in Analysis* (Holden-Day 1964; Dover reprint 2003); for interchange failures (spikes, typewriter, escape to infinity, non-σ-finite Fubini) use the witness column of `interchange-and-convergence.md`.

## Catalogue

| Object | Construction in one line | Kills |
|---|---|---|
| Weierstrass function | W(x) = Σ aⁿ cos(bⁿπx); nowhere differentiable whenever 0 < a < 1 and ab ≥ 1, no integrality of b needed (Hardy 1916, [Trans. AMS 17](https://doi.org/10.1090/S0002-9947-1916-1501044-1)) | "Continuous ⇒ differentiable somewhere"; "uniform limit of analytic functions is differentiable". Graph dimension 2 + log_b a for integer b ≥ 2, 1/b < a < 1 ([Shen 2018](https://arxiv.org/abs/1505.03986)) |
| Takagi function | T(x) = Σ dist(2ᵏx, ℤ)/2ᵏ | Same as Weierstrass, with exact rational arithmetic: T(2^{−k})/2^{−k} = k (run below) |
| Cantor function c | Constant 1/2 on (1/3, 2/3), c(x/3) = c(x)/2, c(1−x) = 1 − c(x) | FTC for a.e.-differentiable functions (c' = 0 a.e., c(1) − c(0) = 1); "continuous + BV ⇒ AC"; Lusin (N) (maps a null set onto [0,1]). Its derivative measure is singular continuous: Lebesgue decomposition has three parts |
| Smith–Volterra–Cantor (fat Cantor) set | Remove 2^{n−1} open middle intervals of length 4^{−n} at step n | "Nowhere dense ⇒ null" (measure 1/2, [SVC set](https://en.wikipedia.org/wiki/Smith%E2%80%93Volterra%E2%80%93Cantor_set)); its indicator is not Riemann integrable; a closed set equal to its boundary with positive measure |
| Volterra's function | Copies of x² sin(1/x), cut at the last critical point, on each removed interval of a fat Cantor set | "Bounded derivative ⇒ Riemann integrable derivative" and hence FTC in Riemann form ([Volterra's function](https://en.wikipedia.org/wiki/Volterra%27s_function)) |
| e^{−1/x²} (0 at 0) | C^∞, all derivatives 0 at 0 | "C^∞ ⇒ analytic"; "Taylor series converges ⇒ to f" |
| Fabius function | C^∞ on [0,1], F(0) = 0, F'(x) = 2F(2x) on [0, 1/2], F(1 − x) = 1 − F(x); distribution of Σ 2^{−n}U_n, U_n iid uniform (Fabius 1966) | "Smooth and nowhere-flat ⇒ analytic somewhere": F is nowhere analytic; rational values at dyadic points make it exactly computable there ([Fabius function](https://en.wikipedia.org/wiki/Fabius_function)) |
| Space-filling curves (Peano 1890, Hilbert 1891) | Continuous surjection [0,1] → [0,1]², Hölder exponent 1/2 | "Continuous maps preserve dimension"; it cannot be injective (a continuous bijection from a compact space to a Hausdorff space is a homeomorphism) nor Lipschitz (Lipschitz maps do not raise Hausdorff dimension); Hölder-α maps raise dimension by at most the factor 1/α |
| du Bois-Reymond function (1873) | Continuous periodic f whose Fourier series diverges at a point; Banach–Steinhaus proof from unbounded Lebesgue constants | "Continuous ⇒ Fourier series converges pointwise". Kahane–Katznelson: for every null set E a continuous f diverging on all of E; Kolmogorov: an L¹ function with a.e. (later everywhere) divergent Fourier series; Carleson (1966): convergence a.e. for L² ([Convergence of Fourier series](https://en.wikipedia.org/wiki/Convergence_of_Fourier_series)). Owned by `math-harmonic-analysis` beyond this line |
| Vitali set | One representative of each class of ℝ/ℚ in [0,1] (choice) | "Every subset of ℝ is Lebesgue measurable"; any countably additive translation-invariant extension of length to all subsets |
| Banach–Tarski paradox | Ball in ℝ³ = finitely many pieces reassembled by isometries into two balls; free subgroup of SO(3) | "Finitely additive isometry-invariant volume on all subsets of ℝ³". Five pieces suffice and fewer do not (Robinson 1947, [Fund. Math. 34](https://doi.org/10.4064/fm-34-1-246-260)). Not a theorem of ZF + DC; follows from ZF + Hahn–Banach (Pawlikowski 1991). False in dimensions 1 and 2, where the isometry groups are amenable ([Banach–Tarski](https://en.wikipedia.org/wiki/Banach%E2%80%93Tarski_paradox)) |
| Circle squaring | Disc and square of equal area are equidecomposable by translations (Laczkovich 1990, about 10^50 non-measurable pieces); with Borel pieces (Marks–Unger 2017) ([Tarski's circle-squaring](https://en.wikipedia.org/wiki/Tarski%27s_circle-squaring_problem)) | "Paradoxical decompositions need non-measurable pieces": in the plane they do not, once area is preserved. Piece counts and complexity improve over time: re-check before citing |
| xy/(x² + y²), 0 at 0 | Separately continuous on ℝ² | "Separately continuous ⇒ continuous" |
| x²y/(x⁴ + y²), 0 at 0 | All directional derivatives exist at 0, discontinuous along y = x² | "Gateaux differentiable ⇒ continuous / Fréchet differentiable" |
| x² sin(1/x), 0 at 0 | Differentiable everywhere, f' discontinuous at 0 | "Derivatives are continuous"; derivatives still have the Darboux (intermediate value) property and are Baire class 1 |
| Thomae's function | 1/q at p/q in lowest terms, 0 at irrationals | Continuous exactly at the irrationals and Riemann integrable. The converse shape is impossible: the continuity set of any function is G_δ, and ℚ is not (Baire) |
| Projection of a Borel set | Analytic non-Borel subset of ℝ (Suslin) | "Projections and continuous images of Borel sets are Borel" (`measure-and-integration.md`) |

When a counterexample needs choice (Vitali, Banach–Tarski, non-measurable sets) say so; when the claim is about Borel or analytic objects, a choice-based witness does not refute it.

## Self-checking computation

Exact rational arithmetic for the Cantor function, the null Cantor set versus the fat Cantor set, and the unbounded difference quotient of the Takagi function at 0; under a second.

```python
from fractions import Fraction as Fr
from sympy import summation, symbols, Rational, oo

def cantor(x, digits=60):
    """Cantor function on rationals with terminating ternary expansion (exact there)."""
    if x == 1:
        return Fr(1)
    val, w = Fr(0), Fr(1, 2)
    for _ in range(digits):
        x *= 3; d = int(x); x -= d
        if d == 1:
            return val + w                       # x lies in a removed middle third
        val += w * (d // 2); w /= 2
    return val

pts = [Fr(k, 81) for k in range(82)]
assert all(cantor(t / 3) == cantor(t) / 2 for t in pts)           # self-similarity
assert all(cantor(1 - t) == 1 - cantor(t) for t in pts)           # symmetry
assert {cantor(Fr(k, 100)) for k in range(34, 67)} == {Fr(1, 2)}  # flat on the middle third
n = symbols('n', integer=True, positive=True)
assert summation(2**(n - 1) / Rational(3)**n, (n, 1, oo)) == 1    # removed length 1: Cantor set null
assert summation(2**(n - 1) / Rational(4)**n, (n, 1, oo)) == Rational(1, 2)  # fat Cantor set keeps 1/2

def takagi(x, terms=80):                                          # sum dist(2^k x, Z) / 2^k
    return sum(min((2**k * x) % 1, 1 - (2**k * x) % 1) / Fr(2**k) for k in range(terms))
assert all(takagi(Fr(1, 2**k)) / Fr(1, 2**k) == k for k in range(1, 40))   # no derivative at 0
```
