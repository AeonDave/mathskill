# Finite construction and extremal search

## Decide what a run can establish

Write the finite domain, admissibility predicate and objective in the original mathematical notation. At a fixed parameter, a checked object of value v gives a lower bound for a maximum. To prove optimality, exclude every admissible object of value greater than v. Reverse the inequalities for a minimum. To transfer an exclusion to larger sizes, prove that a witness at any such size would yield one at the excluded size. Establish the direction of monotonicity before using binary search over sizes.

Decode a candidate into a standalone witness. Have a separate checker reconstruct constraints directly from the definition, check all indices and multiplicities, and recompute the objective. Before scaling an encoding, compare its decoded feasible set with direct enumeration on tiny instances. Project away auxiliary variables first. For counting, account for multiple encodings of one object.

## Choose the next construction

- **A smaller witness exists.** Try extending it with the old decisions fixed. If that fails, free the decisions involved in conflicts and solve the remaining subproblem exactly. Check that the residual model includes constraints crossing the fixed/free boundary. Label the result with what was fixed. If an incremental search uses temporary assumptions, clear or rebuild them when changing neighborhoods.
- **Repeated starts give the same obstruction.** Keep representatives from different construction families. Recombine compatible pieces and repair their interface, or widen the set of changeable decisions. Verify every completed object from scratch. For a recursive construction, derive the inequalities at the interface that would make the extension valid for an entire family.
- **A neighborhood is exhausted.** Record its center, distance on the original decisions and radius. An exhaustive failure here gives a local exclusion. For example, among independent sets of a star with three leaves, the center alone admits no improvement within two membership flips. Removing the center and adding two leaves takes three flips. [Local branching](https://arxiv.org/abs/2112.02195)

If scoring small changes dominates runtime, index constraints by the decisions they depend on. Recompute just the affected constraints, counting each once. Check the incremental score against full recomputation across sequences of edits and undos, then use the independent checker for each claimed improvement. If many partial objects have the same possible continuations, cache a boundary state only after showing that it determines future feasibility and the remaining objective. Two partial objects with the same current score can admit different continuations.

## Justify pruning and resume a search

- Prove that each pruning rule preserves the claim. With symmetry, preserve the constraints, the objective and any distinguished data. A fixed neighborhood center can break a symmetry of the unrestricted problem. Existence needs at least one reachable representative of every relevant orbit. Counting labeled objects also needs orbit sizes or another multiplicity argument. In recursive generation, canonicalizing completed objects alone does not justify pruning a partial parent. [McKay's canonical construction paths](https://users.cecs.anu.edu.au/~bdm/papers/orderly.pdf)
- For a global exclusion, keep the covering split and a checkable exclusion for each leaf. Overlap is harmless for exclusion and needs accounting for counts. Bind each result to the exact instance and branch assumptions. A timeout, duplicate job or unverified solver result cannot close a missing leaf. On resume, recheck the best witness and restore outstanding branches from the same model version. [Verified search partitions](https://doi.org/10.4230/LIPIcs.SAT.2025.3)
- For an expensive run, save the actual witness or certificate, the input and encoding revision, solver settings and the command that checks it. A seed alone may replay differently under parallel scheduling. Keep unfinished branches identifiable so a rerun can complete them without counting earlier results twice.

## Decide which method deserves more compute

Compare methods on the same starts and target sizes with matched compute, including restarts and preprocessing. Keep sibling starts and relabelings together when holding out construction families. Separate starts derived from known target solutions from blind attempts. Freeze the configuration before evaluation. Track verified successes per start, time or work to success, and the budget used by unsuccessful attempts. Report results by family and size before aggregating with weights appropriate to the target population. [Algorithm configuration experiments](https://jair.org/index.php/jair/article/view/11420)

For a learned cut, keep its derivation, source parameter and branch assumptions. Before pruning at another parameter, prove that the target model implies the cut, either everywhere or on branches satisfying an explicit guard. A cut mentioning only shared variables can still depend on source-only constraints. Without that implication, use it only to order the search.

If a pipeline generates candidates and then extends them, test the extension on identical inputs to isolate its contribution. Also test each full pipeline on its own generated candidates, charging both stages. A method chosen for the next run should improve the final verified target or answer a stated question about the obstruction.
