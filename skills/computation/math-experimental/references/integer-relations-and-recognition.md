# Integer relations and recognition of constants

Tested 2026-12-09 with mpmath 1.3.0, python-flint 0.9.0 and PARI/GP 2.17.4. The basic PSLQ/LLL/`findpoly` recipe and the spurious-relation warning are in `math-research`, `discovery-from-data.md`; this file is the instrument manual: precision, confidence, basis design, exclusion bounds, recognition services.

## PSLQ or LLL

| Situation | Use | Call |
|---|---|---|
| n ≲ 30 reals at ≤ a few hundred digits | PSLQ | `mpmath.pslq(x, maxcoeff=H, maxsteps=S, verbose=True)`; GP `lindep(v)` |
| Degree-d polynomial of one number | PSLQ or LLL on 1, x, …, x^d | `mpmath.findpoly(x, d, maxcoeff=H)`; GP `algdep(x, d)` |
| Large n, thousands of digits, or extra linear constraints | LLL / BKZ on a scaled lattice | flint `fmpz_mat(rows).lll()`; fpylll (`LLL.reduction`, `BKZ`) in the lab |
| Complex inputs | Split into real and imaginary rows (LLL) or GP `lindep` on complex vectors | |
| Simultaneous relations (find all of them) | LLL, then read every short vector of the reduced basis | The kernel's rank is the number of short vectors with tiny residual |
| Rational p/q of bounded height | Continued fractions | GP `bestappr(x, B)`: `bestappr(0.142857142857142857, 1000)` gives `1/7`; without B it returns a 36-digit fraction |

LLL lattice for x₁…xₙ: rows (eᵢ | round(C·xᵢ)) with C ≈ 10^(digits−margin); a short vector (a | r) gives coefficients a and a scaled residual r. Weight columns to impose a size or sign preference. LLL gives an approximation factor exponential in n, so for n ≳ 50 the shortest vector may be missed: use BKZ (fpylll) before concluding there is no small relation.

## How many digits

[Bailey and Broadhurst, *Parallel integer relation detection*, §2](https://arxiv.org/abs/math/9905048): to recover a relation of length n with coefficients of at most d digits the inputs must be known, and the arithmetic carried, to at least n·d digits; PSLQ typically succeeds with about 15% more. Plan n·d·1.15 plus 20 guard digits, and compute the inputs to that accuracy by an independent method (see `high-precision-evaluation.md`).

Read the converse as a sanity check: a relation found at P digits whose coefficients have about P/n digits each is what any n generic reals give. The weight-5 test below returned 8-digit coefficients at 20 digits for 3 constants.

## Confidence test for a returned relation

1. **Size against precision.** Coefficients well below the P/n-digit generic size.
2. **Residual against precision.** Σaᵢxᵢ should be near 10^(−P), not merely small.
3. **Stability.** Recompute the inputs at 2P digits (new evaluation, not padded) and rerun: a true relation returns the same vector and its residual drops to 10^(−2P); a spurious one changes or disappears.
4. **PSLQ detection ratio.** Bailey–Broadhurst report the ratio min|yᵢ|/max|yᵢ| at detection as a confidence level: ratios like 10^(−100) "almost certainly denote a true relation" (their §2; their weight-11 Euler-sum relation, §8, had 2·10^(−355)).
5. **Structure.** A relation whose coefficients factor nicely (powers of 2, factorials, a symmetric pattern) is more credible than a random-looking one, as Bailey–Broadhurst also argue.

A relation passing all five is still a conjecture until proved, unless an a priori height bound turns the digits into a proof (two distinct algebraic numbers of degree ≤ d and height ≤ H are separated by an explicit bound, so enough correct digits plus such bounds decide equality; for transcendental bases no such bound exists in general).

## Negative results: the exclusion bound

When PSLQ ends without a relation, M = 1/maxⱼ|Hⱼⱼ| bounds from below the Euclidean norm of every integer relation ([Bailey–Broadhurst, §2, step 5](https://arxiv.org/abs/math/9905048)). mpmath prints it with `verbose=True` ("Could not find an integer relation. Norm bound: …"). State it exactly: "no integer relation among (x₁…xₙ) with Euclidean norm < M", valid only if the inputs are correct to the working precision and the run used enough steps. It says nothing about relations of larger norm, about relations with extra basis elements, or about algebraic dependence. GP `lindep` never reports failure; use mpmath or a reduced lattice to obtain a bound.

```python
import io, re, contextlib
from mpmath import mp, mpf, pslq, polylog, zeta, pi, log

def run(xs, dps, H=10**8):
    with mp.workdps(dps):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            r = pslq([x() for x in xs], maxcoeff=H, maxsteps=10**6, verbose=True)
        m = re.search(r'Norm bound: (\S+)', buf.getvalue())
        return r, (mpf(m.group(1)) if m else None)

# 1. A basis with a known dependency returns that dependency, not the answer sought.
deg = [lambda: zeta(3), lambda: pi**3, lambda: pi**2*log(2), lambda: zeta(2)*log(2), lambda: mpf(1)]
assert run(deg, 50)[0] == [0, 0, 1, -6, 0]
# 2. A true relation is the same vector at 30 and 60 digits: Li2(1/2) = pi^2/12 - log(2)^2/2.
true = [lambda: polylog(2, mpf(1)/2), lambda: pi**2, lambda: log(2)**2]
assert run(true, 30)[0] == run(true, 60)[0] == [-12, 1, -6]
# 3. zeta(5) against zeta(3)pi^2 and pi^5: a spurious hit at 20 digits disappears at 40,
#    and the failure carries a norm bound (about 1.07e8 here).
w5 = [lambda: zeta(5), lambda: zeta(3)*pi**2, lambda: pi**5]
r20, _ = run(w5, 20)
r40, M = run(w5, 40)
assert r20 is not None and max(map(abs, r20)) > 10**4
assert r40 is None and M > 10**7
```

The same degenerate basis in GP: `lindep([zeta(3),Pi^3,log(2)^3,Pi^2*log(2),zeta(2)*log(2),1])` returns `[0, 0, 0, 1, -6, 0]~`; `lindep([Pi,exp(1),1])` at 38 digits returns the 11-digit vector `[10791498368, -12701839499, 624687504]~`, and `lindep([Pi,exp(1),1], 15)` (use only 15 digits) returns `[30997, 5161, -111409]~`. `algdep(Pi, 4)` returns a quartic with 6-digit coefficients: always a polynomial, never a "no".

## Designing the basis

- **Remove known dependencies first** (example 1): ζ(2k) and π^(2k), polylog functional equations, Li₂(1/2) with π² and log²2. Otherwise PSLQ returns the dependency.
- **Grade by weight.** For MZVs and Euler sums use all basis elements of the expected weight (products included), plus lower weights only if the problem is not homogeneous. The [MZV data mine (Blümlein–Broadhurst–Vermaseren, arXiv:0907.2557)](https://arxiv.org/abs/0907.2557) gives proven reductions of all MZVs of weight ≤ 22 and all Euler sums of weight ≤ 12 to explicit bases, and modular-arithmetic evidence to weight 30; take the basis from there rather than guessing it. Euler sums of weight w are conjectured to span a space of dimension F_{w+1} (Fibonacci), as stated by Bailey–Broadhurst, §8, who tested it with PSLQ at weights 10 and 11. Basis dimensions are conjectures in general: the space could be smaller, so a "no relation" never proves independence.
- **Periods and L-values.** For an L-value of an elliptic curve or modular form, put the period of that object (LMFDB lists it; GP `lfun` evaluates the L-value) and the matching power of π into the basis, not a generic π^k. For a sum or integral attached to a cyclotomic or number field, include logs of units, Clausen values Cl₂(2πj/N) or L(χ, s) for the characters of that conductor.
- **Galois expectations.** If the target should lie in a known field of degree d, search with the d-dimensional basis of that field; if it should be rational, search [x, 1] first. If you expect conjugates to appear (an algebraic number), `findpoly` of degree exactly the expected degree beats a larger degree.
- **Keep n small.** Every added constant raises the digits needed by about d. Run nested bases (weight-graded, then adding suspected stragglers) rather than one large basis.

## Algebraic numbers and minimal polynomials

1. Compute x to P ≥ 1.15·(d+1)·(digits of the coefficients) + 20 digits; call `algdep(x, d)` or `findpoly(x, d, maxcoeff=H, maxsteps=10**5)` for increasing d.
2. Factor the candidate (`factor` in GP, `sympy.factor_list`); keep the irreducible factor that vanishes at x.
3. Identify which root: PARI `polrootsreal(P)` or `polroots(P)`, or an Arb ball for x that isolates one root.
4. Prove: exact symbolic computation (`sympy.minimal_polynomial` of a symbolic candidate, resultants), or a height argument as above. `findpoly` and `algdep` return a polynomial with root near x; that x is a root needs a proof.

## Naming a decimal: services and status (probed 2026-12-09)

- **OEIS decimal-expansion entries** (keyword `cons`): search the digits as a comma-separated list, `https://oeis.org/search?q=4,6,6,9,2,0,1,6,0,9,1,0,2,9&fmt=json` returned A006890 (Feigenbaum bifurcation velocity), keywords `cons,nonn,nice`. Drop the leading digits if the integer part is unknown, and try the continued fraction (keyword `cofr`).
- **Inverse Symbolic Calculator (Plouffe, CECM/CARMA):** both `wayback.cecm.sfu.ca/projects/ISC/` and `isc.carma.newcastle.edu.au` gave no HTTP response on 2026-12-09. [plouffe.fr](https://www.plouffe.fr/) still lists a 2016 portable version of the Plouffe Inverter with 11.3 billion entries at 41 digits. Re-check before relying on any of them.
- **RIES** (Munafo): [mrob.com/pub/ries](https://mrob.com/pub/ries/) was reachable; download the C source and compile. It finds short equations solved by x; its hits at 15 digits are numerous, so treat them as leads to test with PSLQ at higher precision.
- **mpmath `identify(x, ['pi','log(2)',...], tol=, maxcoeff=1000)`**: searches simple formulas (rational combinations, powers, logs) in the named constants; `full=True` lists all. It returned `None` for 28 digits of Euler's γ without constants and `'(1*euler)'` with them. Defaults are low-precision and small-coefficient by design.
- **Ramanujan Machine** ([ramanujantools](https://github.com/RamanujanMachine/ramanujantools), MIT, active in 2026): Python tools for polynomial continued fractions, linear recurrences and conservative matrix fields that generate conjectured formulas for constants such as e, π, Catalan's G, γ, Gompertz δ and ζ(n). Its output is a conjectured continued fraction or recurrence with numerical agreement; prove it (for instance by exhibiting the recurrence and its convergence, `math-asymptotics-and-special-functions`) before use.
