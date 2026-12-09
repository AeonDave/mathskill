---
name: math-tools
description: "Check an exact calculation, symbolic identity, finite instance or numerical estimate with a JSON-returning SymPy CLI. Use for algebra, calculus, matrices, integer arithmetic or summary statistics."
license: MIT
metadata:
  author: AeonDave
compatibility: "Python 3 with SymPy. Use the Mathskill checkout or export this skill with its calculator."
---

# Math tools

`script/math_calculator.py` is a one-call SymPy wrapper that returns JSON. Run it from the checkout root or the exported skill directory; for an instructions-only install, fetch the [calculator from the matching Mathskill revision](https://github.com/AeonDave/mathskill/blob/main/script/math_calculator.py). Every output below is a real run (SymPy 1.14.0, Python 3.14, 2026-12-09).

## Use it, or switch

| Task | Right tool |
|---|---|
| One identity, factorization, derivative, limit, small exact matrix, a root check in an olympiad or a proof step | This CLI |
| Assumptions (`positive=True`), real-domain `solveset(f, x, S.Reals)`, inequalities, Groebner bases, loops over many instances | SymPy directly in Python |
| Number fields, class groups, groups, ideals, large linear algebra, proved primality | `math-computer-algebra-systems` (PARI/GP, Sage, GAP, Singular, FLINT) |
| A numerical sign, root or integral that a proof rests on | `math-rigorous-numerics` (interval/ball arithmetic); `numeric` here is an unvalidated float |
| Recognizing a constant, guessing a sequence or recurrence, high-precision evidence | `math-experimental` |
| A step that must be machine-checked | `math-lean-formalization` |

## Trust flags (each line is a real run)

- **`simplify` works on a generic domain.** `simplify "(x**2-1)/(x-1)"` returns `x + 1` and drops x ≠ 1. Symbols carry no assumptions, so `simplify "sqrt(x**2)"` stays `sqrt(x**2)`: correct, since x may be negative or complex. The CLI has no assumption flag; for x > 0 use `Symbol('x', positive=True)` in Python.
- **`compare` returns `null`, not `false`, when it cannot decide.** `compare "sqrt(x**2)" "x"` and `compare "log(x*y)" "log(x)+log(y)"` both give `"equal": null`. Both identities are false in general (x = −1; x = y = −1). A `null` is no evidence either way: substitute a witness to refute, or prove it under stated assumptions.
- **`solve` is `solveset` over the complex numbers.** `solve "x**2+1=0" x` gives `{-I, I}`. Restrict to reals in Python. `solve "sin(x)=0" x` gives an `ImageSet` union with `"solutions": []` and `"count": null`: the empty list does not mean no solutions. Read `solution_set` first.
- **Parameters are treated generically.** `solve "a*x=b" x` gives `{b/a}` with `"scope": "generic parameters; check exceptional values"`. The case a = b = 0 (every x) and a = 0 ≠ b (no x) are silently absent. Split the parameter cases yourself.
- **Domain exclusions are kept for denominators and principal square roots.** `solve "(x**2-1)/(x-1)=2" x` gives `EmptySet`; `solve "sqrt(x)=x-2" x` gives `{4}` (the squared equation's root 1 is rejected); `solve "sqrt(x)=-1" x` gives `EmptySet`. Other branches (log, fractional powers of negatives) follow SymPy's principal values: substitute back.
- **`solve_system` returns candidates.** For `x*y=1, x/y=1` it returns both solutions with `"required_nonzero": ["y"]`. Substitute each candidate and check the listed nonzero conditions.
- **Decimal literals become floats.** `simplify "0.1+0.2-3/10"` returns `5.55111512312578e-17`, and `compare "0.1+0.2" "3/10"` returns `false`; `compare "0.1" "1/10"` returns `true`, a float equality only. Write `1/10`, never `0.1`, in an exact claim.
- **`numeric` is a double.** `evaluate "exp(pi*sqrt(163))" 30` gives `result` `262537412640768743.999999999999` but `numeric` `2.6253741264076874e+17`, which hides the gap from an integer. Read `result`; a near-integer at 30 digits is evidence, not a proof (`math-rigorous-numerics`, `math-experimental`).
- **`limit` defaults to the right-hand side.** `limit "1/x" x 0` gives `oo`; with direction `+-` it fails with `Two-sided limit not established: left=-oo, right=oo`.
- **Divergent definite integrals have no single signal.** `integrate "1/x" x -1 1` returns `nan`, not the principal value 0; `integrate "1/x" x 0 1` returns `oo`; `integrate "sin(x)" x 0 oo` returns `AccumBounds(0, 2)`, which is no warning at all. A `nan` also covers a failed evaluation: settle convergence by hand before a finite value enters a proof.
- **`is_prime` labels probable primes.** `is_prime 170141183460469231731687303715884105727` (2^127 − 1) returns `"status": "probable prime"`; above 2^64 SymPy uses BPSW without a proof (below it, deterministic Miller-Rabin, unless `gmpy2` is installed, which makes 1.14.0 run BPSW above the sieve range instead; [`primetest.py`](https://github.com/sympy/sympy/blob/sympy-1.14.0/sympy/ntheory/primetest.py), `if _gmpy is not None`). `is_prime 318665857834031151167461` returns `not prime` (a strong pseudoprime to the first 12 prime bases). For a proof use PARI `isprime` or an ECPP certificate (`math-number-theory`).
- **Closed forms are exact when returned.** `sum "1/n**2" n 1 oo` gives `pi**2/6`. A polynomial root with no radical form (`x**5-x-1`) comes back as `CRootOf(..., k)`: an exact isolated root, with `solutions_numeric` only as floats. `x**5-2=0` still returns radicals; symbolic coefficients give a `ConditionSet` with `"count": null`. In Python, `roots(x**5-x-1)` returns `{}`, which means "no radical roots found", not "no roots"; `Poly(x**5-x-1).all_roots()` gives 5 `CRootOf`, and `roots(..., strict=True)` raises `UnsolvableFactorError`.

## Calls

```sh
python script/math_calculator.py factor "x**4-1"
python script/math_calculator.py solve "(x**2-1)/(x-1)=2" x
python script/math_calculator.py det '[["1/3",1],[1,3]]'
python script/math_calculator.py limit "1/x" x 0 "+-"
```

`--help` lists every operation. A failed operation prints `success: false` and exits nonzero; test the exit status in scripts.

Load [the operation reference](references/api_reference.md) for positional and JSON arguments, output fields, the solver families and matrix and statistics conventions.

A calculation checks finitely many instances. For a statement about a family, give the argument that connects the computed cases to every case (`math-proof-solo`).
