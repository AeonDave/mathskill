# Integer relations and recognition of constants

Tested 2026-12-09 with mpmath 1.3.0, python-flint 0.9.0 and PARI/GP 2.17.4. The basic PSLQ/LLL/`findpoly` recipe and the spurious-relation warning are in `math-research`, `discovery-from-data.md`; this file is the instrument manual: precision, confidence, basis design, exclusion bounds, recognition services.

## PSLQ or LLL

| Situation | Use | Call |
|---|---|---|
| n ≲ 30 reals at ≤ a few hundred digits | PSLQ | `mpmath.pslq(x, maxcoeff=H, maxsteps=S, verbose=True)`; GP `lindep(v)` |
| Degree-d polynomial of one number | PSLQ or LLL on 1, x, …, x^d | `mpmath.findpoly(x, d, maxcoeff=H)`; GP `algdep(x, d)` |
| Large n, thousands of digits, or extra linear constraints | LLL / BKZ on a scaled lattice | flint `fmpz_mat(rows).lll()`; fpylll (`LLL.reduction`, `BKZ`) in the lab |
| Complex inputs, integer coefficients | Append two columns, rounded real and imaginary parts, to one identity matrix | Separate searches can return different coefficient vectors |
| Several relations | Reduce once, test short vectors independently | Tiny residuals establish neither exact kernel membership nor completeness |
| Rational p/q of bounded denominator | Continued fractions | GP `bestappr(x, B)` bounds q. Check the numerator separately for a height bound |

For a candidate from rows (eᵢ, round(Cxᵢ)), the last coordinate differs from C·Σaᵢxᵢ by up to Σ|aᵢ|/2 even with exact inputs. Column scaling cannot select a sign. Re-evaluate the original linear form.

## How many digits

[Bailey and Broadhurst, §2](https://arxiv.org/pdf/math/9905048#page=3) give a planning estimate of n·d digits for n inputs and d-digit coefficients, with roughly 15% extra in their runs. Budget for cancellation in evaluating the inputs separately. This estimate is neither a success guarantee nor a requirement for special inputs.

For a generic basis, coefficients with about P/n digits at P digits of precision are consistent with accidental cancellation. Compare residuals at higher precision against the *weighted* input errors Σ|aᵢ|εᵢ.

## Separate detection from exclusion

In [mpmath 1.3.0, `pslq` termination](https://github.com/mpmath/mpmath/blob/1.3.0/mpmath/identification.py#L258-L296) the coefficient test is strict. The run can exhaust `maxsteps`. Its printed norm uses rounded fixed-point entries and a safety factor. The exact-arithmetic bound in [Bailey–Broadhurst §2, step 5](https://arxiv.org/pdf/math/9905048#page=3) needs a justified lower bound for the actual inputs.

```python
from mpmath import mp
mp.dps = 50
x = [mp.polylog(2, mp.mpf(1)/2), mp.pi**2, mp.log(2)**2]
assert mp.pslq(x, maxsteps=1) is None
assert mp.pslq(x, maxcoeff=12) is None
a = mp.pslq(x, maxcoeff=13)
assert a and a[0] and all(12*c == a[0]*b for c,b in zip(a, [12,-1,6], strict=True))
```

Check that the coefficient of the target is nonzero. Including both π²log 2 and ζ(2)log 2 lets the solver succeed without ever using the target. Re-evaluate the **same** vector on tighter independent enclosures. A residual ball excluding zero refutes it. Containing zero still leaves a proof obligation, even when the residual shrinks.

## Certify that no small integer relation exists

For n real numbers choose integers qᵢ with **proved** |Cxᵢ−qᵢ| < 1. If a·x = 0 and |aᵢ| ≤ H, the row lattice of B = [I | q] contains (a, a·q) of squared length ≤ (n+n²)H². Reduce B only to improve the bound. Verify the change of basis over ℤ.

Let Dᵢ be the leading i-row Gram determinant of the new basis, D₀ = 1. Every nonzero lattice vector has squared length at least minᵢ Dᵢ/Dᵢ₋₁. Indeed, project away the rows before its last nonzero coefficient i. What remains is a nonzero integer multiple of the i-th orthogonalized row, whose squared length is the ratio of successive squared volumes. This gives an integer-only check after rounding, independent of how well LLL reduced the basis.

```python
from flint import arb, ctx, fmpz_mat

def excludes(xs, H):
    C, n = 10**50, len(xs)
    q = [(C*x + arb(1)/2).floor().unique_fmpz() for x in xs]
    assert all(t is not None and abs(C*x - t) < 1 for x, t in zip(xs, q))
    B = fmpz_mat([[int(i == j) for j in range(n)] + [t] for i, t in enumerate(q)])
    R, U = B.lll(transform=True)
    assert abs(U.det()) == 1 and U*B == R
    G, prev = R*R.transpose(), 1
    for i in range(1, n+1):
        D = fmpz_mat([[G[j,k] for k in range(i)] for j in range(i)]).det()
        if D <= (n+n*n)*H**2 * prev:
            return False  # inconclusive
        prev = D
    return True

with ctx.workdps(80):
    p = arb.pi()
    assert excludes([arb(5).zeta(), arb(3).zeta()*p**2, p**5], 10**16)
    assert not excludes([arb(2).zeta(), p**2], 6)  # 6 zeta(2) = pi^2
    # A correct certificate for the wrong inputs: the binary floats are not in ratio 1:3.
    assert excludes([arb(0.1), arb(0.3)], 3)
    assert not excludes([arb("0.1"), arb("0.3")], 3)
```

Save the enclosure derivation, C, q, H and U. Rebuild R = UB and check the determinant inequalities. A failed rounding check calls for tighter input balls or a smaller C. A weak lattice bound can improve with a larger C and correspondingly tighter balls. For large bases get all Dᵢ in one fraction-free elimination of the positive definite Gram matrix. This test excludes only nonzero vectors in the specified box. [python-flint `unique_fmpz`](https://python-flint.readthedocs.io/en/latest/arb.html#flint.arb.unique_fmpz) · [`lll(transform=True)`](https://python-flint.readthedocs.io/en/latest/fmpz_mat.html#flint.fmpz_mat.lll)

**Replay the rounding with rational arithmetic.** For s = 3, 5, use the [Hasse–Sondow expansion, first formula](https://arxiv.org/abs/1910.05754) for (1−2^(1−s))ζ(s). Its k-th term (k ≥ 0) is 2^(−k−1) times Σⱼ₌₀ᵏ (−1)ʲ C(k,j)/(j+1)ˢ. The inner sum is the integral of (1−x₁⋯xₛ)ᵏ over the unit s-cube by expansion. Hence the tail after N terms lies in [0,2^(−N)] **before** dividing by 1−2^(1−s). With N=220 and 80 alternating Taylor terms per arctangent in [Machin's formula, §1](https://arxiv.org/pdf/2004.11711#page=2), π=16 atan(1/5)−4 atan(1/239), bounding each remainder by its next term gives |Cxᵢ−qᵢ| < 1/2 for all three entries above. This checks the zeta and π inputs independently of Arb.

## Designing the basis

- **Remove known dependencies first**: ζ(2k) and π^(2k), polylog functional equations, Li₂(1/2) with π² and log²2. Otherwise PSLQ returns the dependency.
- **Grade by weight.** For MZVs and Euler sums use all basis elements of the expected weight (products included), plus lower weights only if the problem is not homogeneous. The [MZV data mine (Blümlein–Broadhurst–Vermaseren, arXiv:0907.2557)](https://arxiv.org/abs/0907.2557) gives proven reductions of all MZVs of weight ≤ 22 and all Euler sums of weight ≤ 12 to explicit bases, and modular-arithmetic evidence to weight 30; take the basis from there rather than guessing it. Euler sums of weight w are conjectured to span a space of dimension F_{w+1} (Fibonacci), as stated by Bailey–Broadhurst, §8, who tested it with PSLQ at weights 10 and 11. Basis dimensions are conjectures in general: the space could be smaller, so a "no relation" never proves independence.
- **Periods and L-values.** For an L-value of an elliptic curve or modular form, put the period of that object (LMFDB lists it; GP `lfun` evaluates the L-value) and the matching power of π into the basis, not a generic π^k. For a sum or integral attached to a cyclotomic or number field, include logs of units, Clausen values Cl₂(2πj/N) or L(χ, s) for the characters of that conductor.
- **Known number field.** If the target should lie in a known degree-d field, use a ℚ-basis in the intended embedding. For a rational search try [x, 1] first. A small polynomial residual alone does not identify a conjugate.
- **Nested bases.** Add candidate constants in stages. Each extra coordinate raises the generic precision budget by roughly d digits.

## Algebraic numbers and minimal polynomials

1. Compute x to P ≥ 1.15·(d+1)·(digits of the coefficients) + 20 digits; call `algdep(x, d)` or `findpoly(x, d, maxcoeff=H, maxsteps=10**5)` for increasing d.
2. Factor the candidate over ℚ and use ball evaluation to *discard* factors whose images exclude zero. Refine the enclosures when several survive.
3. Prove vanishing from the definition of x (for example by exact elimination), then isolate the intended conjugate. An isolating interval containing both x and one root of P alone does not imply P(x) = 0. For a known algebraic expression use `sympy.minimal_polynomial` directly.

## Naming a decimal: services and status (probed 2026-12-09)

- **OEIS decimal-expansion entries** (keyword `cons`): search the digits as a comma-separated list, `https://oeis.org/search?q=4,6,6,9,2,0,1,6,0,9,1,0,2,9&fmt=json` returned A006890 (Feigenbaum bifurcation velocity), keywords `cons,nonn,nice`. Drop the leading digits if the integer part is unknown, and try the continued fraction (keyword `cofr`).
- **Inverse Symbolic Calculator (Plouffe, CECM/CARMA):** both `wayback.cecm.sfu.ca/projects/ISC/` and `isc.carma.newcastle.edu.au` gave no HTTP response on 2026-12-09. [plouffe.fr](https://www.plouffe.fr/) still lists a 2016 portable version of the Plouffe Inverter with 11.3 billion entries at 41 digits. Re-check before relying on any of them.
- **RIES** (Munafo): [mrob.com/pub/ries](https://mrob.com/pub/ries/) was reachable; download the C source and compile. It finds short equations solved by x; its hits at 15 digits are numerous, so treat them as leads to test with PSLQ at higher precision.
- **mpmath `identify(x, ['pi','log(2)',...], tol=, maxcoeff=1000)`**: searches simple formulas (rational combinations, powers, logs) in the named constants; `full=True` lists all. It returned `None` for 28 digits of Euler's γ without constants and `'(1*euler)'` with them. Defaults are low-precision and small-coefficient by design.
- **Ramanujan Machine** ([ramanujantools](https://github.com/RamanujanMachine/ramanujantools), MIT, active in 2026): Python tools for polynomial continued fractions, linear recurrences and conservative matrix fields that generate conjectured formulas for constants such as e, π, Catalan's G, γ, Gompertz δ and ζ(n). Its output is a conjectured continued fraction or recurrence with numerical agreement; prove it (for instance by exhibiting the recurrence and its convergence, `math-asymptotics-and-special-functions`) before use.
