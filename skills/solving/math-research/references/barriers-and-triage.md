# Triage hardness and barriers before investing

Before investing in an approach, check whether the target implies a named hard problem and whether the planned method is already known not to reach it.

## Triage, cheapest check first

1. **Specialise the target until it says something recognisable.** Put the parameters at their extremes, apply the statement to the best-known member of the object class, and derive two or three corollaries. Search each one, in plain words and by small-case data, with the novelty protocol in `math-research-conduct`. A corollary that is a named open problem makes the target at least that hard.
2. **Compare with the conditional record.** Find what is known unconditionally, what is known under GRH or the field's standard conjectures, and what is conjectured to be the truth. A stronger unconditional claim does not contradict a weaker conditional bound. Check whether the quoted bound is a theorem, a barrier for the method, or a conjectured sharp value. A claim stronger than the conjectured truth is a counterexample claim: test it as one.
3. **Look for a reduction from a hard problem.** If a fast algorithm, a decision procedure or a uniform bound for your problem would solve a problem believed or proved hard, you have a lower bound on difficulty.
   - An exact O(n^(2−δ)) edit-distance algorithm for two length-n strings over a seven-symbol alphabet, for any fixed δ > 0, would refute the Strong Exponential Time Hypothesis. [Backurs and Indyk, §1 and Theorem 5](https://arxiv.org/abs/1412.0348)
   - Deciding universal validity of integer linear combinations of graph homomorphism densities is undecidable. Some valid ones have no certificate as a finite sum of squares of labelled quantum graphs. [Hatami and Norine, Theorems 2.4 and 2.12](https://arxiv.org/abs/1005.2382)
   - Generalised Collatz maps include undecidable reachability problems. This rules out a decision procedure for the whole class, not a proof for 3x+1; identify which property of the specific map the argument uses. [Lagarias, overview, §6.2](https://arxiv.org/abs/2111.02635)
4. **Abstract the method and look for an impostor.** Write the method as "uses only properties P₁,…,Pₖ of the object". A barrier is a second object with the same properties for which the conclusion fails. Try to build one: a relativised world, a weighted set the sieve cannot tell from the primes, an averaged equation with the same conservation law, an extremal graph. If an impostor exists, the method needs an input the impostor lacks; name it before continuing.
5. **Explain the record.** Find the current best result, its year and method, and the reason its authors give for stopping there. If your method is theirs and yields more, locate the new ingredient. If none can be named, the extra strength is probably an error; run the failure-mode tests in `math-research-conduct`.
6. **Decide.** Proceed with the named new ingredient; or re-scope to a partial result below; or switch to the nearest target not covered by the barrier. Record the triage in the handoff so the next session does not repeat it.

## Ideal-ceiling gate before attacking a bound

- **Fix the target twice.** Obtain the record from two independent routes, the latest survey and the primary paper, or the stated value and a recomputation from the published witness, and attack only when they agree. Search authors' pages too (`math-research-conduct`, novelty protocol).
- **Compute the ceiling.** Before launching a route, compute the best its method class could deliver under the most favourable assumptions: perfect cancellation, the conjectured exponent for every input, optimal free parameters, a union bound with no loss. If that ceiling misses the needed value, drop the route without running it. A kill resting on a published theorem (a proved limit of the method, an exact value) is final; a ceiling that hinges on an unsettled judgement is not a kill until settled. One multi-agent campaign found about a quarter of its attack runs were settled by a one-line or ten-minute check, an ideal ceiling below the need being one of its four such items ([ceiling gate, Phase 7](https://github.com/OctopusTide/claude-math-research-skill/blob/main/references/routes_and_attack.md), MIT; idea only).

Discriminating example. As of 2026, 43 ≤ R(5,5) ≤ 46: Exoo's 1989 colouring of K₄₂, re-verified with proofs in [arXiv:2212.12630](https://arxiv.org/abs/2212.12630), and [Angeltveit and McKay 2024](https://arxiv.org/abs/2409.15709), whose computations both authors implemented independently. Raising the lower bound needs a 2-colouring of K₄₃ with no monochromatic K₅. A uniformly random colouring has expected C(n,5)·2⁻⁹ monochromatic K₅, below 1 only for n ≤ 11, and deleting one vertex per bad K₅ does no better: the first-moment route tops out near 11 vertices against 43 needed.

```python
from fractions import Fraction
from math import comb

union = max(n for n in range(5, 100) if comb(n, 5) < 2**9)
deletion = max(n - Fraction(comb(n, 5), 2**9) for n in range(5, 100))
assert union == 11 and deletion < 11 < 43
```

## Five barriers and what each redirects

Each row is a statement about a class of methods, with its own hypotheses. Read the source before asserting that a barrier applies to, or is evaded by, a specific argument.

| Field | Barrier | What it excludes | What still gets through |
|---|---|---|---|
| Complexity theory | Relativization, natural proofs, algebrization | Oracle worlds give both P = NP and P ≠ NP [Baker–Gill–Solovay 1975](https://doi.org/10.1137/0204037). Under the stated pseudorandomness hypothesis, P/poly-natural properties cannot prove superpolynomial Boolean circuit lower bounds [Razborov–Rudich, Theorem 4.1](https://mit6875.github.io/PAPERS/natural_proofs.pdf). IP = PSPACE algebrizes, but P vs NP, P vs RP (separation) and NEXP ⊄ P/poly require non-algebrizing techniques [Aaronson–Wigderson, Theorems 3.7, 5.1, 5.3, 5.6](https://doi.org/10.1145/1490270.1490272). | Test oracle access separately: C ⊆ D algebrizes if `C^A ⊆ D^Ã` for every oracle A and allowed low-degree extension Ã; C ⊄ D algebrizes if `C^Ã ⊄ D^A` for every such pair. Arithmetization alone is not evidence that the argument is non-algebrizing. |
| Analytic number theory | Parity problem of sieve theory | Sieve axioms alone are "largely (but not completely) unable to distinguish numbers with an odd number of prime factors from numbers with an even number", even assuming Elliott–Halberstam. Within that sieve model there is no nontrivial lower bound for twin primes; parity-only upper bounds in Tao's formulation miss by a factor of at least two. [Tao 2007](https://terrytao.wordpress.com/2007/06/05/open-question-the-parity-problem-in-sieve-theory/) | Results for almost primes, such as Chen's theorem. Arguments that add bilinear (Type II) information beyond the sieve, as for primes of the form a²+b⁴ (same post). |
| PDE | Supercriticality of 3D Navier–Stokes | Tao constructs an averaged nonlinearity satisfying the energy cancellation and the harmonic-analysis bounds specified in his paper, with smooth divergence-free data whose solution blows up in finite time. This rules out a regularity proof using only properties retained by that averaged system, not regularity for the original equation. [Tao 2007](https://terrytao.wordpress.com/2007/03/18/why-global-regularity-for-navier-stokes-is-hard/) · [Tao 2014](https://arxiv.org/abs/1402.0290) | Perturbative results (small data, data near a special solution), exact solutions from symmetric data, and blow-up constructions for modified equations. |
| Extremal combinatorics | Tower-type bounds in the regularity lemma | For summed irregularity ≤ ε|V|², the worst-case minimum number of parts is a tower of twos of height Θ(ε⁻²). [Fox and Lovász 2014, Theorems 1.1–1.2](https://arxiv.org/abs/1403.1768) | To beat this dependence in a bound that uses the partition size, exploit special structure or use weaker regularity with only the guarantees the application needs. |
| Algebraic complexity | Limits of the laser method on Coppersmith–Winograd | Analysing higher tensor powers of the Coppersmith–Winograd identity "cannot result in an algorithm with running time O(n^2.3725)", and a wide class of variants cannot reach O(n^2.3078). ω = 2 is out of reach this way. [Ambainis, Filmus and Le Gall 2014](https://arxiv.org/abs/1411.5414) | A different starting tensor or a different method. Check the current record and its method before choosing either. |

Using a barrier:

- It constrains proofs of a stated type. It is not evidence that the conjecture is false or the problem unsolvable.
- "My argument is new" does not evade it. Show the step that fails for the impostor: the non-relativizing step, the bilinear estimate, the use of the specific nonlinearity.
- Barriers move. Before relying on one, search for later work that breaks or sharpens it, and date the statement in your notes.
- A result that appears to cross a barrier with standard tools triggers the escalation rule for famous problems in `math-research-conduct`.

## Scope a partial result that is still true

Choose the strongest statement that every step actually supports, then say what it leaves open.

| Form | State exactly | Typical loss |
|---|---|---|
| Conditional theorem | The hypothesis by name and scope: GRH for which L-functions, which conjecture, which unproved lemma | Unconditional status. Still useful if the hypothesis is standard or checkable in cases. |
| Restricted class or range | The class, the parameter range, and the first case where the argument fails and why | Generality. Report the obstruction as a result. |
| Quantitative weakening | The exponent or constant obtained, and the conjectured one | Sharpness. |
| Almost all | The density used (natural, logarithmic, measure) and the size of the exceptional set | Every individual case. Tao's Collatz paper is titled for what it proves, "Almost all orbits of the Collatz map attain almost bounded values", and its abstract says the density is logarithmic where Korec's earlier, weaker bound held in natural density. [Tao 2019](https://arxiv.org/abs/1909.03562) |
| Finite verification | N, the certificate and its checker, and what N implies for the general statement, often nothing | The infinite statement. |
| Reduction | "Target follows from Lemma X", with X stated, tested on instances and searched in the literature | X itself. Worth recording only if X is strictly easier or more natural. |
| No-go result | The impostor object and the class of arguments it defeats | A positive answer; gains a map of where not to look. |
| Explicit construction | The object, its exact verified value, and the previous record with its source and date | Optimality. |

Wording rules:

- The first sentence of the summary must be true as read by an expert who sees nothing else. "We prove X for n ≤ 12 and reduce the general case to Lemma 3" passes; "towards a proof of X" and "we essentially prove X" do not.
- Say which barrier remains uncrossed and why the partial result does not contradict it. A theorem about almost primes does not cross the parity barrier, and should say so.
- Give each claim its status label from `math-research-conduct`, and keep heuristic and numerical support in separate sentences from proved statements.
- Run the novelty protocol on the partial result too. Restricted and conditional versions of famous problems are the most likely to exist already.
