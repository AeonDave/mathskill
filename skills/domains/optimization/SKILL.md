---
name: optimization
description: "Formulate an optimization problem and certify feasibility, objective bounds, optimality or a remaining gap for convex, discrete and nonconvex models."
license: MIT
metadata:
  author: AeonDave
  topic-source: "https://skilldb.dev/skills/mathematics-skills/optimization"
---

# Optimization

## Produce both a candidate and a bound

- State the decision variables, their domains, objective direction and units, constraints and tolerance. First test feasibility. A bound on a relaxed problem need not be attained by a feasible original solution. For minimization, a feasible incumbent gives an upper bound and a valid dual or relaxation a lower bound. Reverse the directions for maximization.
- For an LP, compare primal and dual certificates, including signs, complementary slackness and residuals. Record units when interpreting shadow prices: a basis change or degeneracy may change the sensitivity range. Simplex pivots and interior-point iterations compute candidates. An independently checked exact certificate can settle the mathematical claim.
- For convex objectives and convex inequality constraints with affine equalities, feasible KKT conditions are sufficient with valid multipliers and stationarity. Constraint qualifications such as Slater's condition can justify necessity and strong duality in the relevant setting. In nonconvex problems KKT points may be saddles. For equality constraints specify regularity before applying multipliers.
- For smooth unconstrained minimization, choose step size from a Lipschitz bound or line search; Newton directions may need regularization when curvature is indefinite. For a convex smooth-plus-nonsmooth objective, use a proximal step for the nonsmooth term. For penalties and barriers verify the original constraints as well as the surrogate objective.
- For integer programs compare the incumbent with the global bound, the integrality gap of the relaxation and the solver's stopping tolerance. A branch-and-bound certificate needs valid bounds for every pruned subtree. Rounding a fractional solution can violate constraints. For annealing, genetic search or a local heuristic give a feasible witness and its score. A multistart plateau does not supply an optimality certificate. [Boyd and Vandenberghe, duality and optimality](https://web.stanford.edu/~boyd/cvxbook/)
- For budgeted selection with additive nonnegative values, relaxing binary choices to fractions gives a maximization upper bound. An integral feasible selection matching that bound certifies the optimum. For bipartite assignment with additive edge costs use matching structure before escalating to general integer optimization. Acceleration claims for smooth convex objectives depend on both smoothness and the step-size rule. Adaptive gradient settings alone provide no bound.

Load [worked checks](references/worked-checks.md) when comparing a feasible witness with a relaxation or solver bound.
