---
name: math-computer-algebra-systems
description: "Choose, script and cross-check computer algebra systems (SageMath, PARI/GP, GAP, Singular, Macaulay2, msolve, FLINT, Magma, Mathematica, Maple, OSCAR) for an exact computation, and state whether each output is proved, conditional, probabilistic or heuristic, with a replayable receipt."
license: MIT
metadata:
  author: AeonDave
compatibility: "Recipes were run on SageMath 10.10, PARI/GP 2.17.4, GAP 4.15.1, Singular (version code 44105), Macaulay2 1.26.11, msolve 0.11.0, python-flint 0.9 and SymPy 1.14 (2026-12-09). Magma, Mathematica, Maple and OSCAR are doc-verified only."
---

# Computer algebra systems

## Triage by problem shape

| Shape | Machinery | Call | What the answer certifies, or the barrier | Load |
|---|---|---|---|---|
| Which system can do X at all | Capability matrix; run it small first | — | A tool's feature list is a claim until a 10-second instance returns | choosing |
| Number fields, class groups, L-data | PARI (library under Sage) | `bnfinit(f,1)`, `bnfcertify` | GRH-conditional until `bnfcertify` returns 1 | choosing, trust |
| Groups, characters | GAP | `gap -q --quitonbreak < f.g` | Proved for perm groups by default; matrix-group recognition is Monte Carlo | running |
| Ideals, Groebner, primary decomposition | Singular, Macaulay2, msolve | `std`, `gb`, `msolve -g 2` | Singular/M2 exact over Q and Z/p; msolve over Q checks its lift only at extra primes | choosing, trust |
| Large exact linear algebra over Z/Q | FLINT, LinBox, modular + CRT | `fmpz_mat.det()`, Dixon lifting | Proved with a Hadamard-bound stop; early termination is probabilistic | big |
| Product, rank, det, kernel claimed by a tool | Certificate | Freivalds, kernel vector, exact substitution | A checked certificate is independent of the tool | big |
| Integrals, sums, simplification in closed form | Mathematica, Maple, FriCAS, Sage SR, SymPy | `integrate`, `simplify` | Heuristic on branch cuts and generic parameters; check numerically and by differentiation | trust |
| Pipeline across systems | Sage interfaces, text files | `libgap`, `pari()`, `singular()`, `macaulay2()` | Formats differ (`x2` vs `x^2`); round-trip once and compare | running |
| Batch job, cluster, CI | Non-interactive invocation | per-system table | Several systems exit 0 after an error | running |

Siblings, optional: `math-research` (SAT/CP/LP/interval choice for finite search), `math-tools` (SymPy calculator), `math-rigorous-numerics`, `math-experimental`, `math-lean-formalization`. Field-specific calls live in `math-algebraic-number-theory`, `math-arithmetic-geometry`, `math-group-theory`, `math-algebraic-geometry`, `math-combinatorics`, `math-graph-theory`.

## Trust flags

- **Sage** `proof.all()` is True by default: `is_prime`, `factor`, `K.class_group()` prove (the class group docstring: "compute the class group provably correctly"). `proof.arithmetic(False)` or `proof.number_field(False)` makes them probabilistic or GRH-conditional for the rest of the session, including library code you call; scope it with `with proof.WithProof('arithmetic', False):` ([proof flags](https://doc.sagemath.org/html/en/reference/structure/sage/structure/proof/proof.html)).
- **Sage symbolic ring**: `bool(a == b)` returns False when it cannot decide, and `bool(y != 0)` is True for a free variable ([expression.pyx `__bool__`](https://github.com/sagemath/sage/blob/develop/src/sage/symbolic/expression.pyx)). Neither is a proof; use an exact ring (`QQ[x]`, `QQbar`, `NumberField`).
- **PARI** `factor` returns pseudoprime factors unless `default(factor_proven,1)`; `bnfinit` is GRH-conditional; `isprime` proves, `ispseudoprime` does not ([GP defaults](https://pari.math.u-bordeaux.fr/dochtml/html/GP_defaults.html)).
- **GAP** `DefaultStabChainOptions.random = 1000`: permutation-group `Size` is proved; lower values are Monte Carlo (`math-group-theory`).
- **msolve** over Q: CRT + rational reconstruction checked at further primes, "not a certificate that the result is a Groebner basis"; over Z/p, `-l 42/44/46` are probabilistic and `-l 45` re-proves ([README](https://github.com/algebraic-solving/msolve)).
- **FLINT** `fmpz_mat_det` and friends prove; `*_modular(..., proved=0)` stops when the value is stable for 100 more bits of primes, probabilistically ([det docs](https://flintlib.org/doc/fmpz_mat/det.html)).
- **Mathematica** `Integrate` under the default `GenerateConditions -> Automatic` states a condition "only if it is not generically satisfied"; rerun with `GenerateConditions -> True` ([doc](https://reference.wolfram.com/language/ref/GenerateConditions.html)). Maple results hold only under its `assume` properties.
- **SymPy**: `==` is structural and `1/2*x` is `0.5*x`. An unevaluated `Integral` or Sage `integrate(...)` proves nothing (Sage `algorithm='giac'` left `1/(x^3+1)` unevaluated in the lab).
- **Exit codes**: PARI `gp -q f.gp` prints `skipping file` yet still runs the rest of the file and exits 0; Singular `-q` prints the error, continues and exits 0; GAP fed by `<` keeps executing in a break loop and exits 0 unless `--quitonbreak`. Check output, not just status.
- Every published computed claim needs a receipt: system, version, exact input file, flags, seed, wall time, output hash ([trust-model](references/trust-model.md)).

## Load on demand

- Load [choosing-a-system.md](references/choosing-a-system.md) when deciding which system is strongest for a task, what is free versus commercial, whether OSCAR, FLINT, FriCAS, polymake or a tensor package beats Sage, or when evaluating Jacobian as a typed exact-operation backend (§"Jacobian").
- Load [running-and-scripting.md](references/running-and-scripting.md) when running a system non-interactively, setting memory, parallelism, seeds, timeouts, saving results, avoiding Sage preparser or SymPy traps, or moving data between systems.
- Load [trust-model.md](references/trust-model.md) when classifying an output as proved, conditional, probabilistic or heuristic, setting proof flags, handling zero-testing or suspected bugs, or writing a computation receipt.
- Load [big-computations.md](references/big-computations.md) when an exact computation is too large: modular/p-adic methods, rational reconstruction, CRT bounds, sparse linear algebra, certificates for linear algebra, time estimates and checkpointing.
