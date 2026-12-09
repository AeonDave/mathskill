# Search for a construction at research scale

Use this when a named instance needs an object beyond the published record: a colouring, a packing, a code, a design, a set avoiding a pattern. No skill lists the record for every instance. Take the frontier from the live literature (`math-research-conduct`, source-check reference) and the method from here. [Finite search](finite-search.md) owns what a run establishes, pruning and resuming; this file owns the tools that find the object.

## Start from the published witnesses

- Download the record's explicit witnesses: the paper's appendix, supplementary files, the authors' repository. Run your own checker on each one, written from the definition and not from the authors' encoding, before building on it. A witness that fails your checker reveals a convention difference: index origin, whether x = y is allowed, a modulus, an endpoint.
- Count the published witnesses up to the problem's symmetry group, then measure what they share. Look for a fixed point of an involution, invariance under a cyclic shift or modular reduction, the same block at the same position, the same partial frame. Shared structure is the cheapest ansatz for the next size. Compute the agreement between witnesses position by position: positions where all witnesses agree are where a large-neighbourhood search can start fixed.
- Deduplicate new finds by a canonical form: the lexicographically least image under the group (permutations of colours or symbols, the problem's automorphisms), or nauty's canonical labelling when the object is a graph or can be encoded as one (`math-graph-theory`). Report counts of inequivalent objects, not raw solver hits.

## Impose an ansatz and know what it buys

| Ansatz | Shrinks the search by | Check before trusting it |
|---|---|---|
| Invariance under an involution (reflection x ↦ N − x, complement) | About half the variables | It can make the next size infeasible outright (below) |
| Invariance under a cyclic group, or the constraint read modulo N | A factor near the group order | The modular constraint is stronger than the integer one: a modular witness is a witness, a modular failure excludes nothing |
| Prescribed automorphism group (Kramer–Mesner, orbit variables) | The number of orbits | Only objects with that group are reachable |
| Fixed frame copied from known witnesses | The fixed positions | The frame may be the obstruction; free it when cores keep naming it |
| Block or template structure from a smaller object | Everything inside the blocks | The template's hypotheses on the base object must hold, and the assembled object still needs the checker |

Three trust flags follow.

- A witness found under an ansatz is a witness only after the checker accepts it against the original definition.
- An infeasible ansatz excludes the ansatz, never the instance. Say "no reflection-invariant solution exists at n", not "no solution exists".
- Feasibility under an ansatz tied to n is not monotone in n, while the unrestricted problem usually is: restricting a witness for n to its first n − 1 positions keeps it a witness. Restricting it does not keep reflection invariance. Scan every n, or every residue class of n, separately. Increasing n until the first failure, or bisecting, misses the record.

Discriminating example. Colour 1..n with 3 colours avoiding a monochromatic 3-term progression; the unrestricted maximum is 26. Under reflection invariance, every odd n from 13 to 25 is infeasible, because the centre m and a reflected pair m − d, m + d form a progression. Yet n = 26 is feasible. A scan that stops at the first failure reports 12.

```python
from pysat.solvers import Solver

def var(i, c, k):
    return (i - 1) * k + c + 1

def clauses(n, k, reflect=False):
    cl = []
    for i in range(1, n + 1):
        cl.append([var(i, c, k) for c in range(k)])
        cl += [[-var(i, a, k), -var(i, b, k)] for a in range(k) for b in range(a + 1, k)]
    for a in range(1, n + 1):
        for d in range(1, (n - a) // 2 + 1):
            cl += [[-var(a, c, k), -var(a + d, c, k), -var(a + 2 * d, c, k)] for c in range(k)]
    if reflect:
        cl += [[-var(i, c, k), var(n + 1 - i, c, k)] for i in range(1, n + 1) for c in range(k)]
    return cl

def feasible(n, k, reflect=False):
    with Solver(name="cadical195", bootstrap_with=clauses(n, k, reflect)) as s:
        return s.solve()

assert feasible(26, 3) and not feasible(27, 3)                  # unrestricted maximum 26
assert [n for n in range(1, 27) if feasible(n, 3, reflect=True)][12:] == [14, 16, 18, 20, 22, 24, 26]
assert not feasible(13, 3, reflect=True)                         # the first failure is not the maximum
```

## Exact solvers as construction engines

- **SAT through PySAT** (`python-sat`, which bundles CaDiCaL, Glucose, MiniSat and others; `Solver(name="cadical195")`). Keep one solver object alive and pass decisions as `assumptions`, so fixing and freeing a window costs no re-encoding. After an UNSAT answer under assumptions, `get_core()` returns assumptions sufficient for the conflict. Free those positions and solve again: this is the conflict-driven version of "extend a smaller witness" in [finite search](finite-search.md). The core is not minimal, so it frees more than necessary.
- **Seed the solver with a known object.** `set_phases(literals)` makes the solver try the old witness's values first without forcing them. It changes the search order, never the answer.
- **Cardinality and weights.** Use `pysat.card.CardEnc` (or the incremental `ITotalizer` for a bound that will be tightened) rather than hand-written pairwise clauses. For linear objectives with many integer variables, OR-Tools CP-SAT with `model.add_hint(var, value)` from a known witness is often faster; its status semantics are in [computational tools](computational-tools.md).
- **Value symmetry.** When colours or symbols are interchangeable, require that symbol j + 1 first appears after symbol j. This keeps at least one representative of every orbit, so it is exact for existence. Variable symmetries need a lex-leader constraint for generators of the group you actually verified. For an exclusion, the symmetry-breaking argument is part of the proof and sits outside DRAT (`math-combinatorial-designs`, computation reference).
- **Near-witnesses by MaxSAT.** Make the domain constraints hard and each forbidden pattern a soft clause of weight 1; `pysat.examples.rc2.RC2` returns an assignment with the fewest violations. Cost 0 is a witness. A positive optimum means the encoded instance has no witness, not only the neighbourhood. A good near-witness is a seed for the next round. Use it to find where the obstruction concentrates. An exact optimum is within reach only for small instances; at research size, run MaxSAT on the window a large-neighbourhood step frees, and take the violation count of local search as the global measure.

```python
from pysat.examples.rc2 import RC2
from pysat.formula import WCNF
from pysat.solvers import Solver

def var(i, c, k):
    return (i - 1) * k + c + 1

def progressions(n):
    return [(a, d) for a in range(1, n + 1) for d in range(1, (n - a) // 2 + 1)]

def hard(n, k):
    cl = [[var(i, c, k) for c in range(k)] for i in range(1, n + 1)]
    cl += [[-var(i, a, k), -var(i, b, k)] for i in range(1, n + 1) for a in range(k) for b in range(a + 1, k)]
    return cl

def colouring(model, n, k):
    true = set(model)
    return {i: next(c for c in range(k) if var(i, c, k) in true) for i in range(1, n + 1)}

def check(col, n):        # the original definition, independent of the encoding
    return all(len({col[a], col[a + d], col[a + 2 * d]}) > 1 for a, d in progressions(n))

k = 3
ap = lambda n: [[-var(a + j * d, c, k) for j in range(3)] for a, d in progressions(n) for c in range(k)]
with Solver(name="cadical195", bootstrap_with=hard(20, k) + ap(20)) as s:
    assert s.solve()
    old = colouring(s.get_model(), 20, k)

# Extend to 26 keeping as much of the old witness as cores allow.
fixed = dict(old)
with Solver(name="cadical195", bootstrap_with=hard(26, k) + ap(26)) as s:
    s.set_phases([var(i, c, k) for i, c in old.items()])
    while not s.solve(assumptions=[var(i, c, k) for i, c in fixed.items()]):
        core = set(s.get_core())
        fixed = {i: c for i, c in fixed.items() if var(i, c, k) not in core}
    new = colouring(s.get_model(), 26, k)
assert check(new, 26) and all(new[i] == c for i, c in fixed.items())

# At 27 no witness exists; MaxSAT reports the fewest monochromatic progressions.
w = WCNF()
for cl in hard(27, k):
    w.append(cl)
for cl in ap(27):
    w.append(cl, weight=1)
with RC2(w) as rc2:
    near = colouring(rc2.compute(), 27, k)
    assert rc2.cost == 1 and not check(near, 27)
```

## When exact search stalls

- **Local search on the violation count.** Simulated annealing or tabu search over complete objects scores the number of violated constraints with incremental updates ([finite search](finite-search.md) gives the bookkeeping). Restart from published witnesses and from MaxSAT near-witnesses, not only from random objects. Tabu tenure and temperature are tuned on instances whose answer is known.
- **Large neighbourhood search.** Alternate between local search and an exact solve of a freed window: positions named by cores, positions where local search keeps violating, or a contiguous block. Grow the window when solves are fast and shrink it when they time out.
- **Scale.** Run several solver seeds and configurations in parallel (a portfolio) before splitting the instance. Cube-and-conquer (`march_cu` producing cubes in iCNF for an incremental solver) splits hard instances. It was not installed in the lab used for this file, so treat its flags as documentation-only. Keep every run's encoding revision, seed and assumptions, as [finite search](finite-search.md) requires.

## Propagate and claim

- A record at one parameter often yields records at others through product, blow-up or template constructions. Recompute every derived bound, check the construction's hypotheses on your object, and build at least the first derived object explicitly. Run the checker on it as well: an arithmetic recurrence is not a witness.
- A claim of a new record needs:
  - the explicit object in a plain format;
  - the checker and its output;
  - the count of inequivalent finds;
  - a dated check of the live literature, including the authors' repositories and recent arXiv listings, because records on named instances move without a journal version.

  [AI search loops](ai-search-loops.md) owns the claim protocol for machine-found objects.
