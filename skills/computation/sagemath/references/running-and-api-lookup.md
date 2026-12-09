# Running Sage and finding the right API

Runs: SageMath 10.10 from conda-forge, Python 3.14, Linux, 2026-12-09, stdin from `/dev/null`. Lines marked *doc* were not run.

## Invocation modes

| Mode | Command | Preparsed | Notes |
|---|---|---|---|
| REPL | `sage` | yes | IPython: `X?`, `X??`, `%prun stmt`, `%time`, `%cython` are available here |
| Script | `sage file.sage` | yes | traceback, exit 1; the preparsed copy went to `/tmp/sage_*/...sage.py`, not next to the script |
| One-liner | `sage -c 'print(factor(2^67-1))'` | yes | |
| Python file | `python file.py` with `from sage.all import ...` | no | the form a library, a test runner or another agent tool can import |
| Notebook | `sage -n jupyter` or `sage -n jupyterlab` | yes | `jupyter kernelspec list` shows a `sagemath` kernel; register that kernel directory with an outside Jupyter instead of installing a second Sage |
| Doctests | `python -m sage.doctest file.sage` | yes | prints `usage: sage -t ...`; the 10.10 `sage` launcher has no `-t` |

- The conda-forge 10.10 launcher is the new Python CLI (`sage [-h] [-v] [-q] [--simple-prompt] [-V] [-n ...] [-c ...] [file ...]`): `sage -python file.py` fails with `unrecognized arguments: -python`. In the classical sage-the-distribution build (*doc*), `sage -python` runs the bundled Python without importing `sage.all` and without the preparser, so a script run that way must import Sage explicitly. Write scripts that work under plain `python` and both launchers survive.
- Neither `sage -c` nor `sage file.sage` predefines `x` (`NameError`). Write `x = polygen(QQ)` for a polynomial or `x = var('x')` for a symbolic variable; they live in different parents.
- `load("lib.sage")` resolves against the working directory, not the calling script: run from elsewhere it raised `OSError: did not find file 'lib.sage' to load or attach`. Anchor it: `load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "lib.sage"))`. `attach("lib.sage")` reloads the file whenever it changes (REPL use). `load("f.spyx")` compiles and imports a Cython file (run: `sq(12)` returned 144).
- Redirected output is block-buffered by Python ([`sys.stdout`](https://docs.python.org/3/library/sys.html#sys.stdout)): a killed or timed-out job can lose every line it printed. Run long jobs as `PYTHONUNBUFFERED=1 sage job.sage > run.log 2>&1` or `print(..., flush=True)`, and never pipe a running job into `tail`.

## The preparser and the Python form

`preparse()` shows what a `.sage` line becomes (run):

```text
R.<x,y> = PolynomialRing(QQ); a = 2^3/4 + 1.1
R = PolynomialRing(QQ, names=('x', 'y',)); (x, y,) = R._first_ngens(2); a = Integer(2)**Integer(3)/Integer(4) + RealNumber('1.1')
```

In a `.py` file write that form by hand: `R = PolynomialRing(QQ, names=('x','y')); x, y = R.gens()` (or `R._first_ngens(2)`), `Integer(2)**10`, `QQ(1)/2`. Prefer explicit imports (`from sage.all import GF, PolynomialRing, matrix`) or `import sage.all as sa` in library code and compiled `.spyx` modules, so a name such as `log`, `sqrt` or `I` is never shadowed silently. There is no `sageall` module in Sage 10.10 or on PyPI (2026-12); the import is `sage.all`. The passagemath notes say `from sage.all import *` does not work inside a reactive marimo notebook; import names one by one there ([passagemath README](https://github.com/passagemath/passagemath)).

## Finding the API instead of inventing it

1. In the REPL: `GF?` (docstring), `GF??` (source), `R.<TAB>` (methods). These are IPython features and absent from scripts.
2. In a script: `from sage.misc.sageinspect import sage_getdoc, sage_getsource, sage_getargspec`. They are not in the `sage.all` namespace of a `.py` file (`NameError` without the import). `sage_getargspec(E.rank)` printed the real keywords `use_database, verbose, only_use_mwrank, algorithm, proof, pari_effort`.
3. Grep the installed source: `search_src("def small_roots")` and `search_def("lagrange_polynomial")` print `file:line:` hits (they work in the conda install; they print and return `None`). The first hit found the generic `small_roots(self, X=None, beta=1.0, epsilon=None, **kwds)` in `polynomial_modn_dense_ntl.pyx`.
4. `search_doc("...")` searches the built HTML documentation by any word, which helps when you know the object but not the method name. The conda-forge build ships no documentation: there it prints `Warning: the Sage documentation is not available` and returns an empty string, which says nothing about whether the method exists. Search the online manual instead.
5. The reference manual at [doc.sagemath.org/html/en/reference](https://doc.sagemath.org/html/en/reference/) is per release: check that its version matches `sage.version.version` before trusting a signature, because names do change (`coefficient_matrix` became `coefficients_monomials`, [PR #37035](https://github.com/sagemath/sage/pull/37035)).
6. Grep docstrings for the trust words before relying on a call: `[l for l in sage_getdoc(f).splitlines() if 'proof' in l or 'heuristic' in l]`.
7. Run the documented example first, then adapt it. If Sage is unavailable, say so; do not fall back silently to floats or SymPy for an exact task.

## Errors that point at the wrong place

- A Sage routine that builds its own ring with generator `x` can fail on your ring named otherwise. Run: `HyperellipticCurve(v^5-1).change_ring(Qp(11,6)).coleman_integrals_on_basis(...)` raised `TypeError: unsupported operand parent(s) for -: '... in x over 11-adic Field' and '... in X ...'` with `v` the generator of `PolynomialRing(QQ,'X')`, and worked with `'x'`. When parents "should" match, compare the variable names printed in both.
- Cached constructors can return elements of an earlier parent: after `Subsets([t4])` with `t4` in `GF(4)['t']`, the elements of `Subsets([t2])` with `t2` in `GF(2)['t']` lived in the `GF(4)` ring (run). Use `itertools.combinations` when elements of different parents compare equal.
- Function fields: `K.extension(y^2 - x^2)` over `FunctionField(GF(3))` accepts the reducible polynomial and `genus()` returns `-1` (run); check `f.is_irreducible()` first. `places_infinite()` returns only degree-1 places: for `y^2 - (2x^4+x+1)` it gave `[]` while `places_infinite(2)` found the place (run). These two and the cache trap were reported for Sage 10.8 by [iwaokimura/sagemath-skill](https://github.com/iwaokimura/sagemath-skill) and reproduced here on 10.10.

## Reproducibility receipt

```sage
import sage.version
set_random_seed(5)
a = ZZ.random_element(10^20)
set_random_seed(5)
assert ZZ.random_element(10^20) == a and initial_seed() == 5
print(sage.version.version, proof.all())
```

Record `sage.version.version` (`version()` still works but emits a `DeprecationWarning`, [issue 39015](https://github.com/sagemath/sage/issues/39015)), `proof.all()`, the seed (`initial_seed()`, or `current_randstate().seed()` when none was set), the exact input file, and the versions of PARI (`pari.version()`) or other backends that did the work. Workers forked by `@parallel` need `reseed_rng=True` to get distinct streams. Archive results as text (`str(list(M))`, `f.list()`, `E.ainvs()`): `save(obj,'name')` writes a pickle (`name.sobj`) that a later release may fail to load, so keep `.sobj` for short-lived caches.
