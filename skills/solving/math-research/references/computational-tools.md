# Choose a computational method

Start with the artifact the next deduction needs. Pick a small instance whose answer you can derive independently, including a case where changing the coefficient field, constraint or precision changes the verdict.

## Exact algebra and structure

Use **SymPy** for identities, differentiation, elimination or small exact systems in Python. Declare the coefficient domain when creating polynomials. Use **SageMath** when a calculation combines finite fields, matrix kernels, groups or graph symmetries. Run ordinary Python with the interpreter in the Sage environment and import from `sage.all`. Keep exact inputs throughout. [SymPy coefficient domains](https://docs.sympy.org/latest/modules/polys/domainsintro.html) · [Sage linear algebra](https://doc.sagemath.org/html/en/tutorial/tour_linalg.html)

```python
from sage.all import GF, QQ, matrix

rows = [[1, 1], [1, -1]]
assert matrix(QQ, rows).rank() == 2
A = matrix(GF(2), rows)
v = A.right_kernel().basis()[0]
assert A.rank() == 1 and v != 0 and A * v == 0
```

For integer matrices, a nonzero minor modulo a prime certifies its nonvanishing over the rationals. A rank drop at one prime leaves the rational rank open. For graph symmetries, pass distinguished vertex classes to Sage's `automorphism_group(partition=...)` and enable `edge_labels=True` if labels constrain allowed moves. Verify the generators preserve every constraint used by the search. [Sage graph automorphisms](https://doc.sagemath.org/html/en/reference/graphs/sage/graphs/generic_graph.html#sage.graphs.generic_graph.GenericGraph.automorphism_group)

## Discrete feasibility and bounds

| Structure | Run and interpret |
|---|---|
| Boolean choices and exclusions | Encode in CNF for a SAT solver such as CaDiCaL. Decode a satisfying assignment into the original object. For an independently checkable exclusion, retain the exact CNF, including any branch assumptions as unit clauses, and request a proof in a supported format. For DRAT, run `drat-trim instance.cnf proof.drat` and check its verdict. [CaDiCaL](https://github.com/arminbiere/cadical) · [DRAT-trim](https://github.com/marijnheule/drat-trim) |
| Bounded integers, counts, assignments | OR-Tools CP-SAT can combine integer constraints with a search objective. Scale rational coefficients exactly within the solver's integer range. Extract values only after a solution-bearing status. `FEASIBLE` gives an incumbent. `UNKNOWN` leaves the instance unresolved. A positive gap limit can also return `OPTIMAL`. For an exact integer-valued maximum, check a witness of value k and establish infeasibility at value ≥ k+1. [CP-SAT](https://developers.google.com/optimization/cp/cp_solver) · [Status semantics](https://github.com/google/or-tools/blob/stable/ortools/sat/cp_model.proto) |
| Symbolic arithmetic with logical cases | Z3 supports incremental queries under temporary assumptions. Declare the intended sorts first. Wrapping makes 255 a solution to `x+1=0` for an 8-bit variable. Over unbounded nonnegative integers the equation is infeasible. Replay the model in the original arithmetic. [Programming Z3](https://theory.stanford.edu/~nikolaj/programmingz3.html) |
| Linear inequalities admitting a useful relaxation | SciPy/HiGHS can propose primal and dual solutions. For rational input, reconstruct and check the dual inequalities and bound in exact arithmetic, including signs and variable bounds. A feasible dual bound can prune an integer search even when the relaxed optimum is fractional. [HiGHS interface](https://docs.scipy.org/doc/scipy/reference/optimize.linprog-highs.html) |

**Weighted selection with incompatible pairs.** Recalculate the score from the chosen items, then pose the strict improvement as a separate feasibility question.

```python
from itertools import combinations
from ortools.sat.python import cp_model

weights = {"a": 5, "b": 4, "c": 3}
conflicts = [("a", "b"), ("a", "c")]
model = cp_model.CpModel()
pick = {item: model.new_bool_var(item) for item in weights}
for a, b in conflicts:
    model.add_at_most_one(pick[a], pick[b])
score = sum(weight * pick[item] for item, weight in weights.items())
model.maximize(score)
solver = cp_model.CpSolver()
status = solver.solve(model)
if status not in (cp_model.FEASIBLE, cp_model.OPTIMAL):
    raise RuntimeError(solver.status_name(status))
chosen = {item for item in weights if solver.value(pick[item])}
assert all(a not in chosen or b not in chosen for a, b in conflicts)
k = sum(weights[item] for item in chosen)
model.clear_objective()
model.add(score >= k + 1)
status = solver.solve(model)
assert (sorted(chosen), k, solver.status_name(status)) == (["b", "c"], 7, "INFEASIBLE")

# Independent of the encoding: enumerate the eight subsets against the original conflicts and weights.
admissible = [set(s) for r in range(4) for s in combinations(weights, r)
              if not any(a in s and b in s for a, b in conflicts)]
assert max(sum(weights[item] for item in s) for s in admissible) == k
```

Here the witness is `["b", "c"]` with score 7. At threshold 8, `INFEASIBLE` records the solver's conclusion on the encoded model; the enumeration checks this tiny exclusion without the solver. For a larger exclusion requiring independent replay, retain a checkable proof.

## Approximate discovery and certified numerics

Use SciPy sparse solvers for candidate eigenpairs or large linear systems. A `LinearOperator` can apply a matrix to vectors without constructing the dense matrix. Verify a scaled residual and inspect conditioning before using the approximation. For a strict inequality, use FLINT/Arb when the inputs, rounding and any approximation remainder can be enclosed. [SciPy sparse operators](https://docs.scipy.org/doc/scipy/reference/sparse.linalg.html) · [Arb arithmetic](https://python-flint.readthedocs.io/en/latest/arb.html)

```python
from flint import arb, ctx

verdict = {}
for bits in (32, 128):
    with ctx.workprec(bits):
        gap = arb(2).sqrt() - arb("1.4142135623730950488")
        verdict[bits] = (bool(gap > 0), 0 in gap)
assert verdict == {32: (False, True), 128: (True, False)}
```

Here 32 bits leave zero inside the ball and 128 bits certify positivity. Rebuild the inputs at each precision. If increasing precision leaves the width dominated by uncertain inputs or interval dependency, tighten the input, subdivide or reformulate.

## Before scaling

Measure construction, conversion, solve and checking time separately on representative inputs. If conversion dominates, keep the same native representation across iterations. If repeated queries differ by a few constraints, try incremental solving. If a matrix grows too large to materialize, measure sparse storage or matrix-vector products. Compare time and peak memory to reach the same checked outcome, counting the cores and time spent verifying it.
