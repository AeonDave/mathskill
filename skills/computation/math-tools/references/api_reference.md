# Calculator interface

From the checkout root or exported skill directory, run `python script/math_calculator.py OPERATION ARG ...`. Use `--help` to list the installed operations. A single JSON object supplies keyword arguments. JSON arrays supply matrices or observations. On shells that handle quotes differently, pass each argument as a string through a process API.

| Operation | Positional parameters or JSON keys |
|---|---|
| `add`, `multiply`, `gcd`, `lcm` | Separate operands. Use integers for `gcd` and `lcm`. |
| `subtract`, `divide`, `mod`, `compare` | `a, b` |
| `power` | `base, exp` |
| `abs`, `sqrt` | `x` |
| `factorial`, `is_prime`, `prime_factors`, `nth_prime` | Integer `n`. The first prime has index 1. |
| `binomial` | Integers `n, k` |
| `simplify`, `expand`, `factor`, `trig_expand`, `trig_simplify`, `latex` | `expr_str` |
| `solve` | `equation_str, variable_str="x"`. Supply `lhs=rhs` or a residual equal to zero. |
| `solve_system` | `equations, variables` as arrays. |
| `substitute` | `expr_str, substitutions`, a map of simultaneous replacements. |
| `derivative` / `diff` | `expr_str, var_str="x", order=1` |
| `partial` | `expr_str` followed by the differentiation variables, in order. |
| `integrate` / `integral` | `expr_str, var_str="x"`. Supply both `lower, upper` for a definite integral. |
| `limit` | `expr_str, var_str, point, direction`. At finite points the default is from the right. Use `-` for the left limit or `+-` to check agreement. |
| `series` / `taylor` | `expr_str, var_str="x", point=0, order=6`. Inspect the order term before truncating. |
| `sum` | `expr_str, var_str, start, end`. Both finite endpoints are included. |
| `to_radians`, `to_degrees` | `degrees` or `radians` respectively. |
| `matrix`, `det` / `determinant`, `inverse`, `rref`, `eigenvalues`, `eigenvectors` | `rows`. Rectangular arrays with equal row lengths. Determinants, inverses and eigendata require a square matrix. |
| `matrix_mult` | `matrix_a, matrix_b` as row arrays. |
| `mean`, `variance`, `std_dev` | `numbers` array. Variance uses squared modulus for complex observations. The latter two accept `population` (default true). Set it to false in JSON for the sample denominator n−1. |
| `evaluate` / `eval` | `expr_str, precision=15` decimal digits. Read `result` to retain the digits. |

## Input and output

- Expressions accept integers, decimals, rational division, `+`, `-`, `*`, `/`, `%`, `**`, and parentheses. Use `**` for exponents. `2x` and `(x+1)(x-1)` are products. Adjacent letters form one variable. Write function calls with parentheses. Use explicit multiplication when a name could be ambiguous.
- Constants include `pi`, `E`, `I`, and `oo`. Common functions include `sqrt`, `Abs`, `sin`, `cos`, `tan`, reciprocal and inverse trigonometric functions, `sinh`, `cosh`, `tanh`, `exp`, and `log` (`ln` or `log(x,base)`). Use the SymPy API directly for domains, assumptions or functions beyond this grammar.
- A successful scalar operation returns `success`, `result`, `latex`, `type`, and an approximate `numeric` field. Large integers and exact values belong in `result`. Complex, infinite or symbolic approximations can be strings. A failed operation emits `success: false`, an error message and a nonzero exit status.
- Single-equation `solve` returns the complex `solution_set` and lists finite solutions when available. `EmptySet`, an infinite set, and an unresolved `ConditionSet` carry different conclusions. A null count means no unconditional finite count was established. With free parameters the listed solutions describe a generic case: for `a*x=0`, also test `a=0`. The helper retains explicit denominator exclusions. Check original function domains, parameter exceptions and branches. System `solutions` lists candidates. Check the returned nonzero conditions and substitute in the original equations. [SymPy set-based solvers](https://docs.sympy.org/latest/modules/solvers/solveset.html)
- `compare` reports whether the simplified difference is zero on the common domain, with `null` for an inconclusive zero test. A simplification can erase information about definedness. An assumed branch or a numeric comparison needs independent justification.
- Matrices return `matrix`, `shape` and LaTeX. `rref` gives zero-based pivot columns. Eigenvalue multiplicities and eigenvector bases are separate. Integer factorization gives a factor-to-exponent map. Multiply it back; if primality is part of a proof, check the factors. Above the deterministic range of SymPy's `isprime`, a positive result is labeled probable. [SymPy primality testing](https://docs.sympy.org/latest/modules/ntheory.html#sympy.ntheory.primetest.isprime)

```sh
python script/math_calculator.py solve_system '{"equations":["x+y=7","x-y=1"],"variables":["x","y"]}'
python script/math_calculator.py substitute '{"expr_str":"x-y","substitutions":{"x":"y","y":"x"}}'
python script/math_calculator.py limit "x/Abs(x)" x 0 -
python script/math_calculator.py variance '{"numbers":[2,4,6],"population":false}'
```
