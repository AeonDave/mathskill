# Performance, interfaces and installation

Runs: SageMath 10.10 (conda-forge, Linux), 2026-12-09. Installation statements are from the documentation pages linked.

## Interfaces and their cost

| Backend | Library interface (in-process, typed) | Process interface (pexpect, strings) | Notes |
|---|---|---|---|
| PARI/GP | `pari('factor(2^64+1)')`, `pari(obj).method()` (cypari2) | `gp('...')` | `pari(5).isprime()` returns a Python `bool`; `pari(matrix(QQ,[[1,2],[3,4]])).matdet()` gives `-2` |
| GAP | `libgap.SymmetricGroup(5).Size()` gives 120; `libgap(matrix(ZZ,[[1,2],[3,4]]))` | `gap('Size(SymmetricGroup(5))')` | GAP options such as `DefaultStabChainOptions` live in the libgap session |
| Singular | under `QQ[x,y]`, `GF(p)[...]` ideals (`groebner_basis`, `variety`) | `singular(I).std()` | Singular prints `x2` for `x^2` in raw output |
| Maxima | under `SR` (`integrate`, `limit`, `desolve`) | `maxima('integrate(x^2,x)')` | returns ASCII art; take `.sage()` or `str` |
| Macaulay2 | — | `macaulay2(...)` | define the ring first: `macaulay2.eval('R=QQ[x,y]')`, else `no method for binary operator ^ ... x (of class Symbol)` |
| msolve | `I.variety(RR or RIF or AA or GF(p), algorithm='msolve', proof=False)` | the `msolve` binary must be on `PATH` | real roots as `RIF` boxes: `{x: -0.5176380902050415?, y: -1.931851652578137?}` for `x^2+y^2-4, xy-1` |
| FLINT, NTL, M4RI | under `ZZ[x]`, `GF(p)[x]`, `matrix(GF(2), ...)` | — | `matrix(GF(2),...)` is `Matrix_mod2_dense` (M4RI); `GF(2^e)` matrices are `Matrix_gf2e_dense` (M4RIE) |

- A process interface serializes every argument to a string and parses the reply: keep data inside one backend for a whole loop and convert once. Its state is lost when the process restarts and is invisible to workers forked by `@parallel`; recreate it inside the worker.
- Round-trip one object through any new interface and compare with the native result before building a pipeline on it.

## Making loops fast

- Avoid coercion inside loops. 200000 steps of `a = a*g + 1` in `GF(1000003)` took 0.077 s with `g` a field element, 0.126 s with `g` a Python `int` (coerced every iteration) and 0.008 s in plain Python ints with `% p`. Convert constants to the parent once (`g = F(3)`) and use plain ints for pure modular bookkeeping.
- Build parents once outside the loop; `PolynomialRing(...)`, `GF(...)` are cached, but `matrix(...)`, `Sequence(...)` and point constructions are not free. Prefer vectorized calls: `M * v`, `M.solve_right`, `f.list()`, `F.coefficients_monomials()` over Python loops on entries.
- Linear algebra over `GF(2)` and `GF(2^e)` goes to M4RI/M4RIE (dense, word-packed); over `GF(p)` with small p to FLINT/LinBox; over `ZZ` LLL to fplll (`M.LLL()`), with `M.BKZ(block_size=k)` for stronger reduction.
- Cython: in a script, put the code in `f.spyx` and `load("f.spyx")` (compiled at load; a C compiler must be reachable). `cython("...")` called from a `.py` or `.sage` file failed in 10.10 with `RuntimeError: the user-space globals dictionary has not been initialized`; use it only in the REPL or notebook (`%cython` cell). Type the loop variables (`cdef long i`) or the compiled code is not much faster.
- Profile before optimizing: `%prun stmt` in the REPL, `python -m cProfile -s cumtime file.py` for a script.

## Parallel work and timeouts

- `@parallel(ncpus=4)` forks one process per input; results arrive in completion order as `((args, kwds), value)`, so sort them. Run: `parallel(ncpus=2)(lambda n: factor(n))([2^64+1, 2^67-1])` returned both factorizations. Use `@parallel(reseed_rng=True)` for randomized workers and `@parallel(timeout=s)` to kill slow ones ([decorate docs](https://doc.sagemath.org/html/en/reference/parallel/sage/parallel/decorate.html)).
- In-process deadline: `from cysignals.alarm import alarm, AlarmInterrupt, cancel_alarm`; `alarm(s)` raises `AlarmInterrupt` inside interruptible C code; call `cancel_alarm()` after success. Wrap the whole run in `timeout` as well.

## Installation reality (2026-12)

- conda-forge is the supported binary route: `mamba create -n sage sage` then `conda activate sage` ([install from conda-forge](https://doc.sagemath.org/html/en/installation/conda.html)); it is "not for development". This install provides the `python -m sage.doctest` runner, the `sagemath` Jupyter kernel and the new `sage` launcher (no `-python`, no `-t`).
- Windows: the Sage installation guide routes Windows users through WSL with Ubuntu ([installation guide](https://doc.sagemath.org/html/en/installation/index.html)); run Linux conda inside WSL, not a Windows conda seen under `/mnt/c`. Call it from Windows as `wsl -- bash -lc 'conda run -n sage python file.py'` with a timeout.
- pip: passagemath, a modularized fork, publishes `passagemath-standard` (10.8.16 on PyPI, 2026-12) and per-component packages (`passagemath-schemes`, `passagemath-groups`, ...); native Windows wheels give "partial functionality", full use still needs WSL ([README](https://github.com/passagemath/passagemath)). The import stays `from sage.all import *`. The upstream `sagemath-standard` on PyPI stops at 10.7.
- Optional pieces are separate: `msolve`, `lcalc` (for `analytic_rank(algorithm='rubinstein')`), the full Cremona database. Test the call once; a missing optional package raises at call time, not import time.
