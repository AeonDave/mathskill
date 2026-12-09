# Floating-point arithmetic and error analysis

Run versions (2026-12-09): CPython 3.14 on Windows x86-64, NumPy 2.5.1, mpmath 1.3.0. Every Python block below ran with these and asserts what it shows.

## IEEE 754 facts that change a result

| Fact | Consequence | What to do |
|---|---|---|
| binary64: u = 2^-53 (unit roundoff, round to nearest); `np.finfo(float).eps` = 2^-52 is the spacing at 1, i.e. 2u | Mixing the two conventions doubles or halves every bound | State which one a bound uses; Ogita–Rump–Oishi and Higham write `eps`/u = 2^-53 |
| Default rounding is round-to-nearest-ties-to-even; directed modes exist in the standard | CPython and NumPy expose no portable way to switch modes; `ctypes` + `fesetround` is not honoured by every libm or by vectorised NumPy loops | For outward rounding use ball/interval libraries (`math-rigorous-numerics`), not a mode switch |
| Subnormals: smallest normal 2.2250738585072014e-308, smallest subnormal 5e-324 | Relative-error model fl(x op y) = (x op y)(1+δ), \|δ\| ≤ u fails in the subnormal range (absolute error up to 2^-1075); flush-to-zero builds (`-ffast-math`, some GPU kernels) return 0 | Rescale; do not trust relative bounds near underflow; check FTZ/DAZ flags when results differ by platform |
| Fused multiply-add rounds once | `fma(a, b, -a*b)` recovers the exact rounding error of a product (TwoProduct); but compiler contraction of `a*b+c` into an FMA changes last bits and can break symmetry (`a*b - b*a` ≠ 0) | `math.fma` exists since Python 3.13 ([math docs](https://docs.python.org/3/library/math.html)); compile C/Fortran with `-ffp-contract=off` when bitwise reproducibility matters |
| x87 80-bit extended intermediates (32-bit x86, some non-Windows libc paths) | Double rounding; `math.fsum` documents an occasional last-bit error on such builds ([math docs, `fsum`](https://docs.python.org/3/library/math.html)) | Use SSE2 builds; treat last-bit disagreement across machines as expected |

## Cancellation: the standard rewrites

Subtracting nearly equal computed quantities exposes their earlier rounding errors; the subtraction itself is exact (Sterbenz). Rewrite before raising precision.

| Unstable | Stable | Regime |
|---|---|---|
| `log(1+x)` | `log1p(x)` | \|x\| ≪ 1 |
| `exp(x)-1` | `expm1(x)` | \|x\| ≪ 1 |
| `1-cos(x)` | `2*sin(x/2)**2` | small x |
| `sqrt(x*x+y*y)` | `hypot(x, y)` | overflow/underflow of squares |
| `(-b+sqrt(b*b-4ac))/(2a)` | `q = -(b+copysign(sqrt(D),b))/2`, roots `q/a`, `c/q` | b² ≫ \|4ac\| |
| `x**2 - y**2` | `(x-y)*(x+y)` | x ≈ y |
| variance `E[x²]-E[x]²` | Welford update or two-pass | mean ≫ standard deviation |

```python
import math
x = 1e-8
assert (1 - math.cos(x)) / x**2 == 0.0                 # every digit lost (true value 0.5)
assert abs(2*math.sin(x/2)**2 / x**2 - 0.5) < 1e-15    # rewrite: full accuracy
assert math.log(1 + 1e-17) == 0.0 and math.log1p(1e-17) == 1e-17
assert math.expm1(1e-17) == 1e-17 and math.exp(1e-17) - 1 == 0.0
assert math.isinf(math.sqrt(1e200*1e200 + 1e200*1e200)) and math.hypot(1e200, 1e200) < math.inf
# quadratic x^2 + 1e8 x + 1 = 0: small root is about -1e-8
b, c = 1e8, 1.0
naive = (-b + math.sqrt(b*b - 4*c)) / 2
q = -(b + math.copysign(math.sqrt(b*b - 4*c), b)) / 2
stable = c / q
assert abs(stable + 1e-8) / 1e-8 < 1e-15 and abs(naive + 1e-8) / 1e-8 > 0.2
```

## Summation and dot products

- Recursive summation of n terms has error at most γ_{n−1} Σ\|x_i\|, γ_k = ku/(1−ku): relative error ≈ n·u·cond, cond = Σ\|x_i\|/\|Σx_i\| (Higham, *Accuracy and Stability of Numerical Algorithms*, 2nd ed. 2002, ch. 4). The bound is worst case; random-sign rounding typically behaves like √n·u.
- Kahan compensated summation carries a correction term but fails when a summand is larger than the running sum. Neumaier's variant (branch on \|s\| ≥ \|x\|) fixes this. Ogita–Rump–Oishi `Sum2` (TwoSum cascade, mathematically identical to Neumaier's Algorithm IV) satisfies \|res − s\| ≤ u\|s\| + γ_{n−1}² Σ\|p_i\| for nu < 1, also with underflow: "as if computed in twice the working precision, then rounded" ([Ogita–Rump–Oishi, SIAM J. Sci. Comput. 26 (2005) 1955–1988, Prop. 4.5](https://www.tuhh.de/ti3/paper/rump/OgRuOi05.pdf)). `SumK`/`DotK` give K-fold precision; `Dot2` uses TwoProduct (one FMA). For cond ≳ 1/u² even Sum2 returns garbage: use `math.fsum` or exact rationals.
- `math.fsum` tracks exact partial sums (Shewchuk) and returns the correctly rounded sum on IEEE round-half-even builds.
- Version trap: since CPython 3.12 the builtin `sum()` of floats uses compensated summation ("Changed in version 3.12", [built-in functions](https://docs.python.org/3/library/functions.html)), so a demonstration of naive summation written with `sum` silently stops failing. `numpy.sum` uses partial pairwise summation (error O(u log n)·Σ\|x_i\|), but along an axis the improvement "will depend on which axis is summed" ([numpy.sum](https://numpy.org/doc/stable/reference/generated/numpy.sum.html)).

```python
import math, sys
from fractions import Fraction
def naive(xs):
    s = 0.0
    for v in xs: s += v
    return s
def kahan(xs):
    s = c = 0.0
    for v in xs:
        y = v - c; t = s + y; c = (t - s) - y; s = t
    return s
def neumaier(xs):
    s, c = 0.0, 0.0
    for v in xs:
        t = s + v
        c += (s - t) + v if abs(s) >= abs(v) else (v - t) + s
        s = t
    return s + c
xs = [1.0, 1e100, 1.0, -1e100]                         # exact sum 2
assert naive(xs) == 0.0 and kahan(xs) == 0.0           # Kahan fails: summand larger than running sum
assert neumaier(xs) == 2.0 and math.fsum(xs) == 2.0
if sys.version_info >= (3, 12):
    assert sum(xs) == 2.0                              # CPython >= 3.12 builtin sum is compensated
a = 1 + 2**-30
assert Fraction(a) * Fraction(a) - Fraction(a * a) == Fraction(2**-60)  # rounding error, exactly
if hasattr(math, "fma"):                              # math.fma exists from Python 3.13
    assert math.fma(a, a, -(a * a)) == 2**-60          # TwoProduct recovers it in one operation
```

## Forward error, backward error, conditioning

- Forward error ≲ condition number × backward error (first order). Compute the backward error of the computed answer directly when possible: for a linear system, η = ‖b − Ax̂‖/(‖A‖‖x̂‖ + ‖b‖) (Rigal–Gaches); for a root of a polynomial, \|p(x̂)\|/Σ\|a_i\|\|x̂\|^i. A tiny backward error with a large condition number still permits a wrong answer; `math-linear-algebra` owns the matrix versions and their certificates.
- Condition numbers of the problem, not the algorithm: relative condition of f at x is \|x f′(x)/f(x)\|; of a sum, Σ\|x_i\|/\|Σx_i\|; of a simple polynomial root r under relative coefficient perturbations, Σ\|a_i\|\|r\|^i / \|r p′(r)\| (Wilkinson's polynomial: about 5·10^13 relative at r = 15, see the nonlinear-equations reference).
- A stable algorithm cannot beat the conditioning: if κ·u ≥ 1, no double computation has a correct digit; switch to higher precision on exact input, or reformulate.
- Rule of thumb that is only a heuristic: rerun at 2–3× the working precision (`mpmath.mp.dps`) and compare. Agreement fails to detect a wrong formula, an unconverged iteration or a truncation error independent of precision.

```python
import mpmath
mpmath.mp.dps = 15
x = mpmath.mpf('1e-8')
lo = 1 - mpmath.cos(x)                       # same cancellation at 15 digits
mpmath.mp.dps = 40
hi = 1 - mpmath.cos(mpmath.mpf('1e-8'))
assert abs(hi - mpmath.mpf('5e-17')) < mpmath.mpf('1e-32')
assert abs(lo - hi) / hi > 0.1               # 15-digit run is wrong in the first digit; rewrite or raise precision
```

## Mixed, extended and alternative precision

| Need | Tool | Trust |
|---|---|---|
| Arbitrary precision, special functions | `mpmath` (pure Python backend unless gmpy2 is installed; `mpmath.libmp.BACKEND`) | Correctly rounded basic operations; transcendental functions accurate to the working precision in practice, not as enclosures |
| Enclosures at any precision | python-flint `arb`/`acb` | Proved bounds; `math-rigorous-numerics` owns this |
| ~32 digits at hardware speed | double-double (QD library, Julia `DoubleFloats.jl`), error-free transformations | Not IEEE: ~106-bit significand but double exponent range; some operations lose the last bits (doc-verified only) |
| Low precision for speed (fp16, bfloat16, fp8) | Mixed-precision iterative refinement (`math-linear-algebra`) | bfloat16 has u = 2^-8: integers with \|x\| > 2^8 are not all exact (256 is, 257 is not) |
| Posits | [Posit Standard (2022)](https://posithub.org/docs/posit_standard-2.pdf) | Tapered precision, no subnormals or NaN payloads; error analysis in units of u does not transfer unchanged; little library support (doc-verified only) |

## Reproducibility across platforms

- Bitwise identical results are not guaranteed by IEEE 754 for different operation orders. Sources of last-bit differences: BLAS blocking and threading (OpenBLAS vs MKL vs Accelerate, `OMP_NUM_THREADS`), FMA contraction, SIMD reductions, x87 extended intermediates, libm transcendental functions (not required to be correctly rounded), and NumPy's axis-dependent summation.
- For reproducible reductions use order-independent algorithms (exact accumulation such as `fsum`, or ReproBLAS-style binned sums; the latter doc-verified only), pin thread counts, and record library builds (`numpy.show_config()`).
- When two machines disagree beyond a few ulps on an output, measure the problem's condition number before suspecting a bug: an ill-conditioned output is expected to differ.
