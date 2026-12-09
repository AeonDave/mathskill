# Choosing a system

Rows marked *run* were executed in the lab on 2026-12-09 (SageMath 10.10, PARI/GP 2.17.4, GAP 4.15.1, Singular, Macaulay2 1.26.11, msolve 0.11.0, Normaliz 3.11.0, nauty, gfan present). Magma, Mathematica, Maple, OSCAR, FriCAS, polymake, CoCoA, Cadabra and xAct were not run: their rows are from documentation or are routing advice to be confirmed by a small run.

## Capability matrix

| Task | First choice (free) | Strong commercial option | Call or note |
|---|---|---|---|
| Exact linear algebra over Z, Q, F_p | FLINT (via python-flint, Sage `matrix(ZZ/QQ/GF(p))`), LinBox for black-box sparse | Magma | `fmpz_mat.det()` proved by default; Sage `GF(2)` matrices use M4RI (`Matrix_mod2_dense`, *run*); see `big-computations` |
| Polynomial factorization | FLINT and Singular (multivariate over Q, F_q); PARI `factor`, `nffactor` (univariate, number fields) | Magma, Mathematica `Factor` | Sage dispatches to these; over Q the factorization is proved |
| Groebner bases, elimination, primary decomposition | msolve (0-dim solving, Q and F_p, `-g 2`, *run*), Singular (`std`, `primdecGTZ`), Macaulay2 (`gb`, `decompose`) | Magma F4 | msolve over Q checks its CRT lift at extra primes only (`trust-model`); `math-algebraic-geometry` owns the method choice |
| Number fields, class groups, units, CFT | PARI (`bnfinit`, `bnrinit`, `rnf*`), OSCAR/Hecke (orders, class and unit groups, class field theory, Hermitian lattices; [Hecke README](https://github.com/thofma/Hecke.jl)) | Magma | GRH-conditional defaults; `math-algebraic-number-theory` |
| Elliptic curves, modular forms | PARI (`ellrank`, `ellinit`, `mfinit`), Sage (eclib `mwrank`, modular symbols, LMFDB labels `EllipticCurve('389a1')`, *run*) | Magma (higher descents, genus-2 machinery) | `ellrank` returns bounds `[r, R, s, ...]`: `[2, 2, 0]` for 389a1 (*run*); `math-arithmetic-geometry` |
| Groups, character tables | GAP (+ packages), Sage via `libgap` | Magma (matrix-group recognition with verification) | `math-group-theory`, `math-representation-theory` |
| Lattices (LLL, BKZ, enumeration) | fpylll/FLINT/PARI `qflll`, G6K sieving | Magma | `math-lattice-cryptanalysis` owns reduction strategy |
| Polytopes, cones, Ehrhart, Hilbert bases | Normaliz (*run*: Hilbert basis of cone(1,3),(2,1) has 4 elements), polymake ([polymake](https://polymake.org): polytopes, fans, matroids, tropical hypersurfaces), Sage `Polyhedron(backend='normaliz')` | — | Sage `ehrhart_polynomial()` defaults to LattE (`count` missing here raised `FeatureNotPresentError`); then `Polyhedron(..., backend='normaliz')` and `engine='normaliz'` are both needed (`engine` alone raises `TypeError`; *run*: `3*t^2 + 3*t + 1` for the triangle (0,0),(2,0),(0,3)) |
| Combinatorial generation, canonical forms | nauty (`geng -c 6` gives 112 graphs), Sage `graphs(n)`, `combinat` | — | `math-graph-theory`, `math-combinatorics` |
| Indefinite integration | FriCAS (its docs claim the "most complete implementation of the Risch algorithm"; [features](https://fricas.github.io/features.html)), Sage (Maxima, Giac), SymPy | Mathematica, Maple | Sage 10.10 *run*: `integrate(exp(x^2), x)` gave `-1/2*I*sqrt(pi)*erf(I*x)`; `algorithm='giac'` left `1/(x^3+1)` unevaluated |
| Definite sums, creative telescoping, D-finite functions | Sage + `ore_algebra` (creative telescoping, guessing, rigorous numerical analytic continuation; [README](https://github.com/mkauers/ore_algebra)), SymPy `holonomic` | Mathematica, Maple | `math-asymptotics-and-special-functions` |
| Special functions, high precision | mpmath, FLINT/Arb (rigorous balls), PARI | Mathematica (widest coverage) | `math-rigorous-numerics` for enclosures; Sage `bessel_J(1, 2.5).n(30)` = `0.49709410` (*run*) |
| ODEs in closed form | Maxima via Sage `desolve` (*run*: y' + y = x gives `((x - 1)*e^x + _C)*e^(-x)`), SymPy `dsolve` | Maple `dsolve`, Mathematica `DSolve` | `math-differential-equations` |
| Tropical, toric | gfan (present in the lab), OSCAR tropical geometry, polymake, Sage `ToricVariety` | — | — |
| Invariant theory | Macaulay2 `InvariantRing` (*run*: S_2 swap on QQ[x,y] gives `{x+y, x^2+y^2}`), Singular `finvar.lib` | Magma | — |
| Tensors, field theory | Cadabra (multi-term symmetries such as Bianchi, anticommuting variables; [cadabra.science](https://cadabra.science)), SageManifolds (inside Sage) | xAct (Mathematica package) | xAct not checked here |
| Real solving, CAD, quantifier elimination | msolve real roots (*run*), QEPCAD, Maple `RegularChains` | Mathematica `Reduce`, `CylindricalDecomposition` | `math-algebraic-geometry` |

## Commercial systems and access

- **Magma**: online calculator, "Calculations are restricted to 120 seconds. Input is limited to 50000 bytes." Running V2.29-4 in the [archived page](https://web.archive.org/web/2025id_/http://magma.maths.usyd.edu.au/calc/) (2025 snapshot; the live site did not respond on 2026-12-09). Use it to cross-check one small instance against an independent implementation, not for production runs.
- **Wolfram Engine**: "Community Edition is freely available for pre-production software development" after a free license sign-in; version 15.0 offered on 2026-12-09; scripted with `wolframscript -code '...'` ([engine page](https://www.wolfram.com/engine/)). Production use needs a paid license.
- **Maple**: commercial only. Its `assume` facility changes what results mean (`trust-model`).
- Results from closed systems cannot be audited at source level: prefer them as a second, independent opinion and certify the claim (`trust-model`, certificates table).

## OSCAR, Nemo, Hecke, FLINT

- OSCAR (Julia) embeds GAP, Singular, polymake and ANTIC "at a low level" so objects move between them without conversion ([about](https://www.oscar-system.org/about/)); OSCAR 1.9.0 was released on 2 Dec 2026 ([home](https://www.oscar-system.org/), re-check). Hecke (number theory) builds on Nemo and AbstractAlgebra.
- Prefer OSCAR over Sage when the task mixes these components in one data structure (a polyhedral fan feeding a Groebner computation, a number field feeding a group action), needs Hecke's relative extensions, orders or class field theory, or needs compiled loops in the same language as the library. Prefer Sage for breadth (PARI, eclib, LMFDB-style labels, combinatorics, plotting) and Python interoperability.
- FLINT 3.0 (2023-10-20) merged Arb, Calcium and Antic ([history](https://flintlib.org/doc/history/flint3/v3-0.html)); it is the arithmetic core under Sage, Nemo and python-flint. Call it directly (python-flint or C) when a tight loop over integer, polynomial, matrix or ball arithmetic dominates and an interpreter layer costs more than the arithmetic.
- Niche systems: Maxima (Sage's symbolic backend; limits and integrals), FriCAS (Risch integration, typed algebra), Reduce, CoCoA (commutative algebra, Groebner), Giac (bundled with Sage). They are worth a run as an independent second opinion for a symbolic result.

## Checking a capability claim

A function's presence in a manual does not mean it finishes on your input. Before planning around a system:

1. Run the call on a toy instance whose answer is known and on one at about one tenth of the target size; time both.
2. Confirm the convention of the output. *Run*: Sage `ModularForms(Gamma0(11), 2).dimension()` is `2` (full space, Eisenstein included) while PARI `mfdim([11,2],1)` is `1`: its space codes are 0 new, 1 cusp, 2 old, 3 Eisenstein, 4 full (the default; `mfdim([11,2])` printed `2`) ([mfdim](https://pari.math.u-bordeaux.fr/dochtml/html/Modular_forms.html#se:mfdim)). Elliptic-curve labels: Cremona (`389a1`) and LMFDB (`389.a1`) orderings are claimed to differ; not checked here, and Sage 10.10 has `cremona_label()` but no `lmfdb_label()` method, so read the Cremona label off the LMFDB curve page before matching.
3. Treat an unevaluated result, `fail`, or a silently returned input as "this system did not do it", not as a mathematical negative.
4. Confirm the trust class of the default call (`trust-model`) and whether a flag upgrades it.
5. Prefer the system whose answer comes with a certificate (`big-computations`, `trust-model`) over the one that is fastest.

## Jacobian: optional exact-operation backend

[Jacobian](https://github.com/morluto/jacobian) (MIT; v0.23.0 on PyPI since 2026-10-03, repository last pushed 2026-12-02) is a typed catalog of 1791 atomic mathematical operations with explicit result status. It wraps SymPy, NetworkX, Z3, python-flint, cypari and pplpy under a uniform CLI and Python API. Install: `pip install jacobian` (CPython 3.12–3.13, glibc Linux tested; on Windows pplpy may fail to build). CLI: `jacobian catalog` (full JSON), `jacobian inspect <operation_id>`, `jacobian run <operation_id> --json '{...}'`.

**Discovery → inspect → run flow.** There is no `search` or `find` subcommand. Pipe `jacobian catalog` through `jq` or Python to grep `operation_id` fields, then `jacobian inspect <id>` for the schema and examples, then `jacobian run`.

**Result status semantics.** Each operation returns a `status` field (or typed `verdict`). The catalog uses over 100 distinct status values including `EXACT`, `INCOMPLETE`, `UNKNOWN`, `CERTIFIED`, `CERTIFIED_OPTIMUM`, `EXHAUSTED_UP_TO_BOUND`, `PRECISION_INSUFFICIENT`, among others. `INCOMPLETE` means the computation did not finish within the declared budget; `UNKNOWN` means the tool could not decide. **Neither constitutes a proof or a refutation.** Treat `EXACT` and `CERTIFIED` as proved; everything else as a lead requiring independent verification.

**Two-sided certificate checkers.** Several `.check` operations verify claims from both sides. Example: `graph.coloring.chromatic_number.check` takes a claimed χ, a proper k-coloring (upper witness) and nonnegative rational vertex weights whose sum on every independent set is ≤ 1 (fractional-clique lower witness). It replays all 2^n subsets inside an admission envelope of ≤ 20 vertices and returns `ACCEPTED` or a deterministic `REJECTED` with a witness (blocking edge, overweight independent set). The check is exact and read-only.

**Platform limits.** The chromatic-number checker admits graphs with at most 20 vertices (the 2^n replay). The compute variant (`graph.invariant.chromatic_number.compute`) handles up to 12,256 vertices but uses bounded Z3 decisions with a wall-clock budget (default 5 s, max 120 s) and may return `UNKNOWN` with partial bounds.

Verified in the lab (2026-12-09, Jacobian 0.23.0 via `uvx --python 3.12 --from jacobian`):

```bash
jacobianrun integer.compute.extended_gcd --json '{"left":"84","right":"30"}'
# {"operation_id": "integer.compute.extended_gcd",
#  "output": {"gcd": "6", "left_coefficient": "-1", "right_coefficient": "3"},
#  "runtime_ms": 0}
```

Result: gcd(84,30) = 6, coefficients −1·84 + 3·30 = 6. Scaling to research sizes: the integer and polynomial operations handle arbitrary-precision inputs via python-flint; graph operations are bounded by vertex/edge caps in each operation's schema (inspect to check).
