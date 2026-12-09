# Running systems non-interactively

Every line below was run in the lab on 2026-12-09 (SageMath 10.10, PARI/GP 2.17.4, GAP 4.15.1, Singular version code 44105, Macaulay2 1.26.11, msolve 0.11.0) with stdin redirected from `/dev/null`, unless marked doc-verified.

## Invocation and exit status

| System | Command that works | On an error | Fix |
|---|---|---|---|
| Sage | `sage file.sage`, `sage -c '...'`, or `python file.py` with `from sage.all import *` | traceback, exit 1 | launcher modes, preparser, `load` paths: `sagemath` |
| PARI/GP | `gp -q file.gp` (end the file with `quit` or rely on EOF of stdin) | prints the error and `... skipping file 'err.gp'`, yet the rest of the file still ran (same with the error inside `print()` or inside `{ }`); **exit 0** | wrap: `iferr(main(), E, print(E); quit(1))` gives exit 1 |
| GAP | `gap -q --quitonbreak < file.g` | without the flag: enters a break loop, **the remaining lines run inside it**, exit 0; with it: exit 1 | always pass `--quitonbreak` in batch |
| GAP, file argument | `gap -q file.g < /dev/null` printed its output here; it reads the file at startup, then stdin | an error stops the rest of the file and GAP exits 0 at EOF; a missing file breaks into a loop, exit 0 | prefer the `<` form plus `--quitonbreak` |
| Singular | `Singular -q file.sing` ending in `quit;` | prints `? error occurred in or before file line n`, continues, **exit 0** | grep stdout for `? ` lines |
| Macaulay2 | `M2 --stop file.m2` ending in `exit 0` | backtrace, exit 1 | `--script file.m2` is documented as "first argument" only and failed under this lab's wrapper |
| msolve | `msolve -f in.ms -o out.ms` | — | input format below |

- `M2 -e 'print 1+1'` fails: `print 1+1` parses as `(print 1)+1`. Write `print(1+1)`.
- Timeouts: wrap any system in `timeout 600 ...` (exit 124 on expiry). In-process: PARI `alarm(s, expr)` returns `error("alarm interrupt after 993 ms.")` catchable by `iferr`; Sage: `sagemath` (cysignals `alarm`, `@parallel(timeout=s)`). GAP 4.15.1 without the IO package has no `CallWithTimeout`; use the shell.

### msolve input

Line 1 variables, line 2 characteristic (0 for Q, a prime below 2^31 for full functionality, `2^4`/`2^8` for GF(16)/GF(256)), then polynomials separated by commas ([README](https://github.com/algebraic-solving/msolve)):

```text
x,y
0
x^2+y^2-1,
x-y
```

`msolve -f in.ms -o out.ms` over Q isolates real roots and writes dyadic boxes such as `[-7519249036500140985782305389925783029 / 2^123, ...]`; `-g 2` returns the reduced grevlex basis (in characteristic 65521: `[1*x^1+65520*y^1, 1*y^2+32760]`); `-e k` eliminates the first k variables; `-t n` threads; `-P 1` adds the rational parametrization.

## Memory, stack, parallelism

- PARI: the stack is `parisize` (default 8 MB, printed `8000000`); set `default(parisizemax, 10^9)` so it grows instead of aborting (`Warning: new maximum stack size = 1000001536`). Without `parisizemax`, `allocatemem` must abort pending work ([GP defaults](https://pari.math.u-bordeaux.fr/dochtml/html/GP_defaults.html)). Threads: `nbthreads` (16 here) in a pthread build; total memory is `parisize + nbthreads*threadsize`, so also set `threadsizemax`. `parfor(i=1,4,expr,r,...)` and `parapply(f, v)` run in parallel; the parallel function "must not access global variables or variables declared with local(), and must be free of side effects"; pass data as arguments or `export` it ([parallel programming](https://pari.math.u-bordeaux.fr/dochtml/html/Parallel_programming.html)).
- Sage: `@parallel` and its interaction with process interfaces are in `sagemath`.
- GAP: `gap -o 8g` sets the memory ceiling (`-K` makes exceeding it fatal instead of a break loop). Process parallelism is `ParListByFork(list, f, rec(NumberJobs:=k))` in the IO package (absent in this lab; doc-verified from the [IO manual](https://docs.gap-system.org/pkg/io/doc/chap0_mj.html)). ParGAP is obsolete; HPC-GAP is a separate build.
- msolve `-t n`; FLINT threads via `flint_set_num_threads` (python-flint: `flint.ctx.threads`); Macaulay2 `--no-threads` disables its task threads.

## Seeds and reproducibility

| System | Set the seed | Observed |
|---|---|---|
| PARI | `setrand(42)`; save with `getrand()` | same `random(10^20)` after reseeding |
| Sage | `set_random_seed(5)`; receipt fields in `sagemath` | same `ZZ.random_element` |
| GAP | `Reset(GlobalMersenneTwister, 1)` | same `Random([1..10^9])` |
| Macaulay2 | `setRandomSeed 7` or start with `--no-randomize` | **without either, two runs gave different `random(10^20)`**: the default seed comes from the clock |
| Singular | `system("--random", 7)` | same `random(1,1000000)` |

Randomized algorithms (Monte Carlo recognition, random Schreier–Sims, sparse-modular GCD, probabilistic linear algebra) inherit the seed: record it in the receipt even when the result is proved.

## Saving and reloading

- PARI: `writebin("o.bin", obj)`; `read("o.bin")` (observed round trip `[1, 2, 3]`). For archives prefer text, `write("o.gp", obj)`, which any later version can reread.
- GAP: `PrintTo("o.g", "return ", obj, ";\n")` and `ReadAsFunction("o.g")()`; `SaveWorkspace` only at the top-level prompt.
- Macaulay2: `"o.m2" << toString obj << close`; `value get "o.m2"`. `print M` of a matrix gives `| x-y 2y2-1 |`, not reparsable.
- Singular: `write(":w o.ssi", obj)`; `read("o.ssi")` (binary ssi links keep rings). Default `short=1` prints `x2+y2-1`; set `short=0;` before exporting text (`x^2+y^2-1`).
- Sage: `.sobj` pickles versus text archives: `sagemath`.
- JSON: GAP's json package `GapToJsonString` (not in this lab); otherwise print nested lists, which PARI vectors (`[1,2,3]`), GAP lists and Python share. Matrices differ: PARI `[1,2;3,4]`, GAP `[[1,2],[3,4]]`, M2 `matrix{{1,2},{3,4}}`, Singular `matrix m[2][2]=1,2,3,4;`.

## Sage interfaces

Library versus process interfaces (`pari()`, `libgap`, `gp()`, `singular()`, `macaulay2()`, msolve through `variety`) and their conversion costs are in `sagemath`.

## SymPy traps

The Sage preparser (`^`, `1/2`, decimal literals in `.sage` versus `.py`) is in `sagemath`.

```python
from sympy import Rational, Symbol, simplify
x = Symbol("x")
assert 1/2 * x == 0.5 * x and (1/2 * x).has(0.5)    # Python float division happens before SymPy sees it
assert Rational(1, 2) * x == x / 2                   # exact
lhs, rhs = (x + 1)**2, x**2 + 2*x + 1
assert (lhs == rhs) is False                         # == is structural
assert lhs.equals(rhs) and simplify(lhs - rhs) == 0  # mathematical equality
assert 2**10 == 1024 and 2 ^ 10 == 8                 # plain Python: ^ is XOR (the Sage preparser rewrites it)
```

SymPy symbols are complex with no assumptions: declare `Symbol('n', integer=True, positive=True)` before `simplify`, `solve` or summation ([SymPy gotchas](https://docs.sympy.org/latest/explanation/gotchas.html)).
