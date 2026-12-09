# Classes, reductions and hardness proofs

## The class map: what is actually known

Chain: L ⊆ NL ⊆ P ⊆ NP ⊆ PH ⊆ PSPACE ⊆ EXP ⊆ NEXP ⊆ EXPSPACE. Every individual inclusion in this chain is open except where a hierarchy theorem bites:

| Unconditional separation | Source |
|---|---|
| DTIME(f) ⊊ DTIME(g) when f log f = o(g), g time-constructible; so P ⊊ EXP | time hierarchy (Hartmanis–Stearns, Hennie–Stearns) |
| NTIME(f) ⊊ NTIME(g) when f(n+1) = o(g(n)); so NP ⊊ NEXP | Cook; Seiferas–Fischer–Meyer; Žák |
| SPACE(f) ⊊ SPACE(g) when f = o(g), space-constructible; so NL ⊊ PSPACE ⊊ EXPSPACE | space hierarchy |
| TIME[t] ⊆ SPACE[O(√(t log t))] for multitape TMs, t ≥ n; hence linear-space problems needing n^{2−ε} multitape time | Williams 2025, [arXiv:2502.17779](https://arxiv.org/abs/2502.17779) (STOC 2025), via Cook–Mertz tree evaluation |

Consequences used constantly: at least one of P ≠ NP, NP ≠ PH, …, PSPACE ≠ EXP holds, but no single one is known. Do not write "P ⊊ PSPACE" as known.

Randomized and quantum, from the [Complexity Zoo, page B](https://complexityzoo.net/Complexity_Zoo:B) (each entry cites its paper):
- BPP ⊆ Σ₂P ∩ Π₂P (Lautemann 1983), indeed BPP ⊆ ZPP^NP. If E needs 2^{Ω(n)}-size circuits then BPP = P (Impagliazzo–Wigderson 1997). Proving BPP = P requires NEXP ⊄ P/poly or superpolynomial arithmetic-circuit lower bounds for the permanent (Kabanets–Impagliazzo). So "BPP = P" is conjectured, conditional, and would itself imply lower bounds.
- BPP ⊆ BQP ⊆ PP ⊆ P^{#P} ⊆ PSPACE (Bernstein–Vazirani; Adleman–DeMarrais–Huang). There is an oracle with BQP ⊄ PH (Raz–Tal, [JACM 69 (2022)](https://doi.org/10.1145/3530258)); unrelativized BQP vs NP and BQP vs PH are open.
- Interactive proofs: IP = PSPACE (Shamir 1992), MIP = NEXP (Babai–Fortnow–Lund 1991). MIP* = RE (Ji–Natarajan–Vidick–Wright–Yuen, [arXiv:2001.04383](https://arxiv.org/abs/2001.04383)): v4 of 2026-10-16 says "accepted to Annals of Mathematics", with multiple corrections and a link to a Lean formalisation of the main result. It implies a negative answer to Tsirelson's problem and refutes Connes' embedding conjecture. Cite v4 (it lists multiple corrections over earlier versions) and check whether the Annals version has appeared.
- Counting: PH ⊆ P^{#P} (Toda 1991); computing the 0/1 permanent is #P-complete (Valiant 1979) although perfect-matching decision is in P. #P-hardness of counting does not follow from NP-hardness of deciding.

## Reduction types and what each preserves

| Reduction | Preserves | Use it for | Trap |
|---|---|---|---|
| Karp (many-one, poly time) | Membership; closure of NP, coNP | NP-completeness | The default meaning of "NP-complete" |
| Logspace / AC0 many-one | Same, plus P-, NL-completeness | Hardness inside P | Poly-time reductions make every nontrivial P problem P-complete |
| Turing / Cook (oracle) | Polynomial solvability only | "NP-hard" in the broad sense | Under Turing reductions NP- and coNP-hardness coincide; do not deduce coNP ≠ NP consequences |
| Randomized (RP/BPP) | Solvability by randomized algorithms | Valiant–Vazirani (Unique-SAT), lattice problems such as SVP | Hardness only "unless NP ⊆ RP" or "NP ⊆ BPP" |
| Parsimonious | Number of solutions | #P-completeness | Gadgets with variable solution counts break it; weakly parsimonious (fixed multiplier) suffices for #P-hardness |
| Approximation preserving (L-, AP-, PTAS-) | Approximation ratios, APX-membership | APX-hardness, inapproximability transfer | A Karp reduction transfers no ratio; check the linear relation of optima and of solution values |
| Fine-grained (t₁, t₂) | Exponent of polynomial running time | SETH/3SUM/APSP lower bounds | Total time of the reduction must be below the target bound |

## Writing an NP-hardness proof that survives review

1. Choose a source that matches the structure: 3-SAT for logic gadgets, 3-Dimensional Matching or X3C for exact covers, 3-Partition for numeric problems that must be strongly hard, Planar 3-SAT for planar targets.
2. Give the map and its running time; the output size must be polynomial in the input bit length, including the bit length of every number you create.
3. Prove both directions: yes-instance ⇒ yes-instance, and yes-instance of the target ⇒ yes-instance of the source (equivalently no ⇒ no). Most broken reductions fail the second direction, because the target has solutions that do not decode.
4. For numeric targets, state which hardness you get. Strong NP-hardness: NP-hard even when numbers are bounded by a polynomial in the input length (equivalently in unary). Weak: only with binary numbers. A reduction from Partition or Subset Sum gives only weak hardness; a reduction from 3-Partition with polynomially bounded numbers gives strong hardness. Weak hardness is compatible with a pseudo-polynomial algorithm (Knapsack in O(nW)); strong hardness excludes it and excludes an FPTAS (for integer-valued objectives bounded polynomially in input length and magnitude), unless P = NP.
5. Membership in NP needs a certificate of polynomial size. For real-valued or geometric problems this can fail (sums of square roots, Euclidean TSP is not known to be in NP); the right class can be ∃R.
6. Brute-force the gadget on every small instance, both directions, before writing the proof. The check catches the broken direction; it does not replace the proof.

```python
import itertools, random
def sat(n, cnf):
    return any(all(any((l > 0) == a[abs(l) - 1] for l in c) for c in cnf)
               for a in itertools.product([False, True], repeat=n))
def reduce_3sat_is(cnf, conflict_edges=True):
    V = [(i, l) for i, c in enumerate(cnf) for l in c]      # one vertex per literal occurrence
    E = {(u, v) for u in V for v in V if u < v and (u[0] == v[0] or (conflict_edges and u[1] == -v[1]))}
    return V, E, len(cnf)                                   # ask for an independent set of size m
def has_is(V, E, k):
    return any(all((u, v) not in E and (v, u) not in E for u, v in itertools.combinations(S, 2))
               for S in itertools.combinations(V, k))
random.seed(1)
tests = [[tuple(random.choice([-1, 1]) * v for v in random.sample(range(1, 5), 3)) for _ in range(5)]
         for _ in range(60)]
tests.append([tuple(s * v for s, v in zip(signs, (1, 2, 3))) for signs in itertools.product([-1, 1], repeat=3)])
for cnf in tests:
    assert sat(4, cnf) == has_is(*reduce_3sat_is(cnf))          # both directions hold
unsat = tests[-1]
assert not sat(4, unsat) and has_is(*reduce_3sat_is(unsat, conflict_edges=False))  # broken gadget: yes on a no-instance
```

Random 3-CNFs with few clauses are almost all satisfiable; include an unsatisfiable instance (here all eight sign patterns on three variables) or the test only exercises one direction.

## Standard mistakes

- **Pseudo-polynomial ≠ polynomial.** O(nW) for Knapsack is exponential in the bit length of W. Conversely an NP-hardness proof that creates numbers of value 2^n is fine for weak hardness but proves nothing about the unary version.
- **Encoding.** Graphs given by succinct circuits, numbers in unary, or integers given as products change the class (succinct versions of many NP-complete graph problems are NEXP-complete). State the encoding in the theorem.
- **Promise problems.** Gap problems (Gap-3SAT, GapSVP, Unique-SAT) are promise problems; a "reduction" to a language can fail outside the promise, and "NP-hard promise problem in coNP" does not imply NP = coNP the way it would for languages (Even–Selman–Yacobi). Say "promise-NP-hard".
- **Fixed parameters.** "NP-hard for every fixed k ≥ 3" (k-Colouring) differs from "NP-hard when k is part of the input" and from W[1]-hardness; see `fine-grained-and-approximation.md`.
- **Average case.** NP-hardness is worst case. Random instances (random k-SAT below threshold, planted cliques) need separate hypotheses.
- **Real arithmetic.** Problems over the reals (existential theory of the reals, art gallery, Nash equilibria with three or more players in exact form) often belong to ∃R or need a different model (BSS); claiming NP membership requires bounding bit sizes of witnesses.
- **Search vs decision.** TFNP problems (Nash in PPAD, factoring, pigeon-type problems in PPP, local optima in PLS) always have solutions: NP-hardness under Karp reductions would give NP = coNP. Use the right class.

## Complexity Zoo as a lookup

[complexityzoo.net](https://complexityzoo.net/Complexity_Zoo) lists 500+ classes with inclusions and oracle results, each followed by bracketed citations ([Lau83], [RT18], [GLV24]). It is a wiki maintained by volunteers: entries are updated irregularly (page B cites 2024 work), relations can be missing or outdated, and an "oracle relative to which" line is easy to misread as an unconditional separation. Use it to find the paper, then cite the paper's theorem. For inclusions of quantum, interactive and counting classes it is the fastest index available.
