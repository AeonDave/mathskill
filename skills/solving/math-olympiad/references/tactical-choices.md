# Choose a contest maneuver

- **A bound is plausible but seems loose.** Derive its equality conditions before choosing a chain of inequalities. If two steps require incompatible equalities, look for a sharper combined estimate. If the proposed extremum is symmetric, justify the operation that moves an arbitrary configuration toward symmetry while preserving feasibility.
- **A combinatorial bound looks numerically right.** Try an injection for one direction, or count pairs (object, marked feature) from each end. Inspect objects with larger stabilizers before dividing by the size of a permutation group. For an existence proof by averaging, specify what is sampled and how many times each configuration contributes.
- **Local moves generate many examples.** Find a quantity preserved exactly, modulo an integer, or strictly ordered. Show that every permitted move obeys the rule. An invariant can exclude unreachable states. To claim it classifies reachable states, supply a construction connecting states with equal values.
- **The arithmetic repeats.** Choose a modulus that exposes a forbidden residue or a prime valuation that forbids cancellation. If a coefficient is not invertible in that modulus, retain the gcd and track the extra residue classes. To turn a discovered pattern into descent, specify the smaller admissible instance and the positive integer measure.
- **A diagram appears rigid.** Identify the incidence or angle relation that survives a change of coordinates, and justify the normalization. Separate collinear, tangent and coincident cases if a construction would otherwise be undefined. Reconstruct the point in the required region after solving the algebraic conditions.
- **The induction step nearly works.** Track what the smaller instance must return for the larger one to close. Strengthen the induction statement only enough to retain that boundary information; recheck every base case after strengthening.

For a failed proof, distinguish the first invalid inference from a false answer. For example, obtaining a stationary point of a polynomial on a closed interval can suggest the answer; comparison with endpoints and other critical points determines the extremum.

## Build a family of examples

- **A permutation should disperse nearby indices.** Put the positions in a rectangle with u rows and v columns. For the input i=av+b, with 0≤a<u and 0≤b<v, try the output bu+a. Division with remainder recovers b and a, so the construction is a permutation of uv positions. Compute its actual separation at row boundaries. When uv exceeds the requested size, deleting positions or compressing labels needs a new separation argument.
- **Several quantities must be nonzero at once.** Parametrize the proposed objects over an infinite field. Express each forbidden coincidence by a polynomial in one parameter and prove each polynomial is nonzero. Their finite product excludes only finitely many parameter values. A parametrization entirely contained in one forbidden locus gives no construction. Over a finite field, exhibit an admissible value or prove the number of excluded values is smaller than the field.
- **A matrix must be idempotent and have prescribed rank r.** Try rectangular factors B and C with r columns and r rows respectively and CB equal to the identity of size r. Then (BC)²=BC and the image of BC equals the image of B: each vector Bv is fixed by BC. This deals with the rank and idempotence together. Solve and verify any symmetry, integrality, or pairwise compatibility requirements separately.

## Check an analytic shortcut

A generating-function identity proved coefficientwise can be used as a formal identity. Substituting a numerical boundary point may require a separate convergence theorem. Likewise, a pole in a comparison function only makes that particular upper estimate unbounded. It gives no lower bound for the quantity under study.

For a periodic summand of period q, write an interval as full periods and a remainder. A zero total over one period leaves only the explicit remainder; a nonzero total contributes once per full period. For a varying period, bound the remainder uniformly in q if the theorem requires it. A zero limiting average without periodicity does not provide a square-root cancellation rate.
