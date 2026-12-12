# Search for a construction at research scale

Use this when a named instance needs an object beyond the published record: a colouring, a packing, a code, a design, a set avoiding a pattern. No skill lists the record for every instance. Take the frontier from the live literature (`math-research-conduct`, source-check reference) and the method from here. [Finite search](finite-search.md) owns what a run establishes, pruning and resuming; this file owns the tools that find the object.

## Start from the published witnesses

- Download the record's explicit witnesses: the paper's appendix, supplementary files, the authors' repository. Run your own checker on each one, written from the definition and not from the authors' encoding, before building on it. For a rejected witness, check indexing, repeated variables, modulus and endpoints before attributing the error.
- Count the published witnesses up to the problem's symmetry group, then measure what they share. Look for a fixed point of an involution, invariance under a cyclic shift or modular reduction, the same block at the same position, the same partial frame. Shared structure is the cheapest ansatz for the next size. Compute the agreement between witnesses position by position: positions where all witnesses agree are where a large-neighbourhood search can start fixed.
- Deduplicate new finds by a canonical form: the lexicographically least image under the group (permutations of colours or symbols, the problem's automorphisms), or nauty's canonical labelling when the object is a graph or can be encoded as one (`math-graph-theory`). Report counts of inequivalent objects, not raw solver hits.

## Impose an ansatz and know what it buys

| Ansatz | Shrinks the search by | Check before trusting it |
|---|---|---|
| Invariance under an involution (reflection x ↦ N − x, complement) | About half the variables | It can make the next size infeasible outright (below) |
| Cyclic symmetry or modular avoidance | Symmetry ties orbit variables. Modular constraints can add forbidden patterns | Prove every forbidden integer configuration maps to a forbidden modular one. Check collisions, especially if residues must be distinct |
| Prescribed automorphism group (Kramer–Mesner, orbit variables) | The number of orbits | Requires G ≤ Aut(object), allowing strictly larger automorphism groups |
| Fixed frame copied from known witnesses | The fixed positions | The frame may be the obstruction; free it when cores keep naming it |
| Block or template structure from a smaller object | Everything inside the blocks | The template's hypotheses on the base object must hold, and the assembled object still needs the checker |

Three trust flags follow.

- A witness found under an ansatz is a witness only after the checker accepts it against the original definition.
- An infeasible ansatz excludes the ansatz, never the instance. Say "no reflection-invariant solution exists at n", not "no solution exists".
- Feasibility under an ansatz tied to n is not monotone in n, while the unrestricted problem usually is: restricting a witness for n to its first n − 1 positions keeps it a witness. Restricting it does not keep reflection invariance. Scan every n, or every residue class of n, separately. Increasing n until the first failure, or bisecting, misses the record.

Colour 1..n with 3 colours avoiding monochromatic 3-term progressions. A reflection-invariant witness exists at 26 even though the first failure is at 13. At odd n every reflected pair must avoid the centre colour. At 13 that leaves 2⁶ half-words to refute. Each larger odd instance contains the same centred interval.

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
assert [n for n in range(1, 27) if feasible(n, 3, reflect=True)] == list(range(1,13)) + list(range(14,27,2))
from itertools import product
for half in product(range(2), repeat=6):
    w = half + (2,) + half[::-1]
    assert any(w[i] == w[j] == w[2*j-i] for i in range(13) for j in range(i+1,13) if 2*j-i < 13)
```

## Exact solvers as construction engines

- **SAT through PySAT**. Keep the formula alive and pass temporary decisions as `assumptions`. After UNSAT, release positions named in [`get_core()`](https://pysathq.github.io/docs/html/api/solvers.html#pysat.solvers.Solver.get_core). A core need not be minimal. If it is empty or unavailable, solve once without assumptions. This separates failure of the fixed window from failure of the base encoding.
- **Seed the solver with a known object.** `set_phases(literals)` makes the solver try the old witness's values first without forcing them. It changes the search order, never the answer.
- **Cardinality**. With [`CardEnc.atmost`](https://pysathq.github.io/docs/html/api/card.html#pysat.card.CardEnc.atmost) allocate decisions and auxiliaries in one `IDPool` passed as `vpool`, or pass the maximum allocated `top_id` and update it after each encoding. For counting see [finite search](finite-search.md).
- **Symmetry**. If colours are interchangeable, require first appearances in colour order. Comparisons x ≤lex g(x) for generators retain the orbit minimum but can leave duplicates. With left rotation, 010 ≤ 100 survives even though the second rotation gives 001. Existence and orbit counting need different arguments.
- **Near-witnesses by MaxSAT**. Make the domain hard and each forbidden pattern soft with weight 1. Recompute the cost in the original problem. A certified positive optimum excludes witnesses only for the encoded domain, which in a repair step can be a single window. Use residual violations to choose the next window.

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

def violations(col, n, k):
    if set(col) != set(range(1,n+1)) or any(c not in range(k) for c in col.values()):
        raise ValueError("invalid colouring")
    # Independent endpoint enumeration, without the encoder's progressions().
    return sum(col[a] == col[(a+b)//2] == col[b]
               for a in range(1,n+1) for b in range(a+2,n+1,2))

k = 3
ap = lambda n: [[-var(a + j * d, c, k) for j in range(3)] for a, d in progressions(n) for c in range(k)]
with Solver(name="cadical195", bootstrap_with=hard(20, k) + ap(20)) as s:
    assert s.solve()
    old = colouring(s.get_model(), 20, k)

def extend(n):
    fixed = dict(old)
    with Solver(name="cadical195", bootstrap_with=hard(n, k) + ap(n)) as s:
        s.set_phases([var(i,c,k) for i,c in old.items()])
        while not s.solve(assumptions=[var(i,c,k) for i,c in fixed.items()]):
            core = set(s.get_core() or [])
            if not core:
                fixed.clear()
                if not s.solve():
                    return None
                break
            fixed = {i:c for i,c in fixed.items() if var(i,c,k) not in core}
        new = colouring(s.get_model(), n, k)
        assert all(new[i] == c for i,c in fixed.items())
        return new

assert violations(old,20,k) == violations(extend(26),26,k) == 0
assert extend(27) is None

# At 27 no witness exists; MaxSAT reports the fewest monochromatic progressions.
w = WCNF()
for cl in hard(27, k):
    w.append(cl)
for cl in ap(27):
    w.append(cl, weight=1)
with RC2(w) as rc2:
    near = colouring(rc2.compute(), 27, k)
    assert rc2.cost == violations(near,27,k) == 1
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
  - the orbit convention and deduplication check if claiming a count,
  - a dated check of the live literature, including the authors' repositories and recent arXiv listings, because records on named instances move without a journal version.

  [AI search loops](ai-search-loops.md) owns the claim protocol for machine-found objects.
