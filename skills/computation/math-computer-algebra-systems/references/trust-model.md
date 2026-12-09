# Trust model for computed results

Classify every output before it enters an argument. Lab runs: SageMath 10.10, PARI/GP 2.17.4, GAP 4.15.1, msolve 0.11.0, python-flint 0.9, SymPy 1.14 (2026-12-09). Magma, Mathematica and Maple statements are from their documentation; Magma's site was unreachable while this was written, so its specific parameters below are not checked.

## The five classes

| Class | Meaning | Typical sources | What upgrades it |
|---|---|---|---|
| Proved | Deterministic algorithm, exact arithmetic, termination certifies | GAP perm-group `Size`; PARI `isprime`; FLINT `fmpz_mat_det`; Groebner bases over Q in Singular/M2 (`std`, `gb`); Sage defaults with `proof.all()` True | A certificate that a second tool checks (below) |
| Conditional | Proved assuming a named hypothesis | PARI `bnfinit`, `quadclassunit`, `bnfisintnorm` (GRH); Sage with `proof.number_field(False)`; rank or Sha statements via BSD or parity | `bnfcertify(bnf)` = 1; a descent proving the rank; Sage default `K.class_group()` |
| Monte Carlo | Fast, may be wrong with small probability, no signal | recog `RecognizeGroup`, Magma `RandomSchreier` before `Verify`, PARI `ispseudoprime`, msolve `-l 42/44/46`, FLINT `*_modular(..., proved=0)` | Verification routine; rerun with the proved variant; independent certificate |
| Las Vegas | Randomized running time, output verified (or `fail`) | Cantor–Zassenhaus factoring over F_q; Schreier–Sims with verification; Dixon-type lifting checked by substitution | Already proved if the verification step ran; record the seed for replay |
| Heuristic | No error bound, or symbolic output derived under generic assumptions | `Integrate`, `FullSimplify`, `Reduce`, Maple `simplify` under `assume`, SymPy `simplify`/`integrate`, Sage SR `bool(...)`, numeric root finders, `nsimplify`/`identify` guesses | Differentiate the antiderivative and check on each branch; prove identities in an exact ring; validated numerics (`math-rigorous-numerics`) |

Early termination of CRT/p-adic lifting (stop when the image stabilises) is Monte Carlo even inside an otherwise exact system; a stop at a proved bound (Hadamard for determinants) is proved. msolve over Q checks its reconstructed basis at extra primes only, "not a certificate that the result is a Groebner basis" ([README](https://github.com/algebraic-solving/msolve)); certify by Buchberger's criterion in Singular (`reduce` of all S-polynomials to 0) when the claim depends on it.

## Global proof flags

- **Sage**: `proof.all()`, `proof.arithmetic()`, `proof.number_field()`, `proof.elliptic_curve()`, `proof.linear_algebra()`, `proof.polynomial()`, `proof.other`; all True at start (`proof.all()` printed `{'arithmetic': True, 'elliptic_curve': True, 'linear_algebra': True, 'number_field': True, 'polynomial': True, 'other': True}`). After `proof.arithmetic(False)`, `is_prime(2^607-1)` still printed `True` but is now a pseudoprime test. A library or a notebook cell that set a flag to False changes every later answer; check `proof.all()` in the receipt or use `with proof.WithProof('arithmetic', False):` ([proof flags](https://doc.sagemath.org/html/en/reference/structure/sage/structure/proof/proof.html)). Per-call: `K.class_group(proof=False)` is GRH-conditional; the default `proof=None` follows `proof.number_field()` ([source](https://github.com/sagemath/sage/blob/develop/src/sage/rings/number_field/number_field.py)).
- **PARI**: `default(factor_proven, 1)` proves every factor returned by integer factorization (not partial factorization, and not entries added by `addprimes`) ([GP defaults](https://pari.math.u-bordeaux.fr/dochtml/html/GP_defaults.html)). With it on, `factor(2^128+1)` returned `[59649589127497217, 1; 5704689200685129054721, 1]`, now proved. `bnfinit(f,1)` stores units for `bnfcertify`; `bnfcertify` returned `1` on `bnfinit(x^3-x-1,1)`.
- **GAP**: `DefaultStabChainOptions` printed `rec( random := 1000, reduced := true, tryPcgs := true )`; 1000 means deterministic. A package or user file can lower it: print it in the receipt (`math-group-theory` owns the details).
- **Magma**: randomized group and module algorithms come with explicit verification intrinsics (`Verify` after `RandomSchreier`, `CompositionTree(G : Verify := true)`; sourced in `math-group-theory`). Check the handbook entry for any class-group or `Proof`-type parameter before calling a Magma number-field result unconditional.

## Generic simplification and branch cuts

- Mathematica `Integrate`, `Sum` and friends take `GenerateConditions`: `Automatic` "return[s] a condition only if it is not generically satisfied", `True` returns every needed condition, `False` none, `All` a `Piecewise` of all cases ([doc](https://reference.wolfram.com/language/ref/GenerateConditions.html)). A parameter-dependent answer under the default can be wrong on a measure-zero or boundary set (a = 0, integer parameters, a pole hitting the contour). Rerun with `GenerateConditions -> True` and with `Assumptions`.
- Maple: `assume` attaches properties; results are valid only under them, and `additionally` stacks them ([assume](https://www.maplesoft.com/support/help/maple/view.aspx?path=assume)). A result computed before `assume` keeps the old variable.
- SymPy: `integrate(exp(-a*x),(x,0,oo))` returned `Piecewise((1/a, Abs(arg(a)) < pi/2), (Integral(...), True))`; keep the condition. `sqrt(x**2)`, `log(exp(x))`, `asin(sin(x))` stay unsimplified for an assumption-free `x`; declaring `positive=True` licenses the rewrite. Classes to check by hand: definite integrals through an antiderivative with a discontinuity on the path, `solve` dropping solutions where a denominator vanishes, `simplify` choosing a branch. Check any definite integral numerically (`Integral(...).evalf()` or `mpmath.quad`) and any antiderivative by differentiation.
- SymPy 1.14 signals that look like answers (local run, 2026-12-09): `simplify((x**2-1)/(x-1))` gives `x + 1` and drops x ≠ 1; `S('0.1')+S('0.2')-Rational(3,10)` gives `5.55e-17` (a decimal literal is a float: write `Rational(1,10)`); `solveset(x**2+1, x)` is over ℂ (`{-I, I}`) and `EmptySet` only with `Reals`; `roots(x**5-x-1)` returns `{}`, which means "no radical roots found", not "no roots" (`Poly(...).all_roots()` gives `CRootOf(x**5 - x - 1, 0)`); a divergent definite integral has no single signal: `nan` for ∫₋₁¹ dx/x, `oo` for ∫₀¹ dx/x, `AccumBounds(0, 2)` for ∫₀^∞ sin x dx; `limit(1/x, x, 0)` is the right-hand limit `oo` (pass `dir='+-'` for two-sided); `isprime(2**127-1)` is `True`, but above 2^64 that is a BPSW verdict, and with `gmpy2` installed SymPy runs BPSW from the start: certify with PARI `isprime` or an ECPP certificate.
- Sage symbolic ring (Maxima, Pynac, optionally Giac/SymPy backends): `bool(sqrt(x^2) == x)` is `False` ("could not prove", not "unequal"); `bool(y != 0)` is `True` for a free variable; an unevaluated `integrate(...)` can be a backend failure. Move the question into `QQ[x]`, `QQbar`, `NumberField` or `PowerSeriesRing` where equality is decided.

## Zero testing

Richardson's theorem: let E be the expressions built from x, the rationals, π, log 2, exp and sin by +, −, × and composition; deciding whether f ∈ E is nonnegative everywhere is undecidable, and once |x| is added so is deciding f ≡ 0 ([Richardson, JSL 33 (1968) 514–520](https://doi.org/10.2307/2271358); statement compared with the [Wikipedia formulation](https://en.wikipedia.org/wiki/Richardson%27s_theorem), not with the paper). Systems prove nonzero by interval evaluation and zero only by algebra (exact rings, algebraic-number arithmetic, exact real fields such as FLINT's Calcium module). Tolerance tests prove neither:

```python
import mpmath
from flint import arb, ctx
from sympy import E, Integer, Symbol, pi, sqrt

mpmath.mp.dps = 15
assert abs(mpmath.exp(mpmath.pi * mpmath.sqrt(163)) - (640320**3 + 744)) > 100   # cancellation noise
mpmath.mp.dps = 30
v = mpmath.exp(mpmath.pi * mpmath.sqrt(163)) - (640320**3 + 744)
assert abs(v) < 1e-10                       # a tolerance test would call this zero
e = E**(pi * sqrt(163)) - (Integer(640320)**3 + 744)
assert e.evalf(20) < 0                      # SymPy evalf raises precision adaptively: about -7.5e-13
with ctx.workprec(200):
    ball = (arb.pi() * arb(163).sqrt()).exp() - (arb(640320)**3 + 744)
assert 0 not in ball and ball < 0           # ball arithmetic proves the sign
x, y = Symbol("x"), Symbol("y", positive=True)
assert sqrt(x**2) != x and sqrt(y**2) == y  # simplification depends on declared assumptions
```

## Certificates and second opinions

| Claim | Certificate | Checker |
|---|---|---|
| p prime | ECPP certificate `primecert(p)` | `primecertisvalid` (PARI) |
| Factorization | factors with primality proofs | multiply back; `factor_proven` |
| Class group / units | `bnfcertify` = 1 | rerun in Magma or Sage with proof on |
| G = <gens> has order n | BSGS, or a homomorphism to a known group | GAP deterministic `Size`; Magma `Verify` |
| Groebner basis | the basis plus reductions of all S-pairs to 0 | Singular/M2 `reduce` |
| det, rank, kernel, A·B = C | see `big-computations` | exact substitution, Freivalds, mod-p minors |
| Closed form of an integral | derivative of the antiderivative; numerical value at 50 digits on several parameter points | `diff` then exact simplification in a ring; `mpmath.quad` |

"Two systems agree" is evidence only if they use different algorithms: Sage's number-field and elliptic-curve calls usually call PARI, Sage Groebner calls Singular, and OSCAR wraps Singular/GAP/polymake. Compare with an independent implementation (Magma, a hand-written check) or a certificate.

## Suspected bugs

Search before trusting or reporting: Sage [github.com/sagemath/sage/issues](https://github.com/sagemath/sage/issues) and ask.sagemath.org; PARI [pari.math.u-bordeaux.fr/Bugs](https://pari.math.u-bordeaux.fr/Bugs/); GAP [github.com/gap-system/gap/issues](https://github.com/gap-system/gap/issues); Singular [github.com/Singular/Singular/issues](https://github.com/Singular/Singular/issues); Macaulay2 [github.com/Macaulay2/M2/issues](https://github.com/Macaulay2/M2/issues); FLINT [github.com/flintlib/flint/issues](https://github.com/flintlib/flint/issues); SymPy [github.com/sympy/sympy/issues](https://github.com/sympy/sympy/issues); OSCAR [github.com/oscar-system/Oscar.jl/issues](https://github.com/oscar-system/Oscar.jl/issues). Reduce to a minimal input, reproduce in a second system and on the latest release, then report with the receipt below. A fixed bug still affects every result computed with the old version: the receipt's version line tells which.

## Computation receipt

A computed claim is replayable only with:

```text
system + version     SageMath 10.10 (PARI 2.17.4), python 3.14
input                exact script file, sha256 of it
flags                proof.all()=True; default(factor_proven)=1; DefaultStabChainOptions
seed                 set_random_seed(5) / setrand(42) / M2 --no-randomize
resources            wall time, peak memory, threads, machine
output               the printed result and its sha256; certificate file and checker used
class                proved / conditional on GRH / Monte Carlo (error bound) / heuristic
```

Hash the canonical text output (`sha256sum out.txt`), not a pickle.
