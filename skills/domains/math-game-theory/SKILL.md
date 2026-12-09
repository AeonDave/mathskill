---
name: math-game-theory
description: "Decide existence of, compute and certify equilibria (Nash, correlated, evolutionary), design or analyse mechanisms, auctions, voting, fair division and matching, and solve combinatorial games, with the complexity results that limit each computation."
license: MIT
metadata:
  author: AeonDave
---

# Game Theory

Route: question -> solution concept -> existence theorem (exact hypotheses) -> algorithm and its complexity -> tool -> certificate.

## Triage by problem shape

| Shape | Concept and machinery | Hypotheses / complexity / barrier | Load |
|---|---|---|---|
| Finite two-player zero-sum | Minimax value by one LP | Polynomial; exact with a rational LP (Sage `solver='PPL'`) | equilibria |
| Finite bimatrix, one equilibrium | Lemke–Howson / LCP (`pygambit.nash.lcp_solve`) | PPAD-complete (Chen–Deng–Teng 2009); LH exponential even in the best case on Savani–von Stengel games | equilibria |
| Finite bimatrix, all equilibria | Vertex/support enumeration, `enummixed_solve`, lrsnash | Exponential; returns extreme equilibria only; degenerate games have continua | equilibria |
| n ≥ 3 players, finite | Nash exists; equilibria can be irrational; homotopy, `simpdiv`, `logit`, `enumpoly` | PPAD for ε-NE, FIXP for exact; output is approximate | equilibria |
| Infinite strategy sets | Glicksberg (mixed), Debreu–Fan–Glicksberg (pure) | Continuity and compactness are load-bearing; discontinuous games need Reny-type conditions | equilibria |
| Correlated / coarse correlated equilibrium | LP over joint distributions; no-regret dynamics | Polynomial for explicit games; optimal CE NP-hard for many succinct classes | equilibria |
| Learning in games | Hedge, regret matching, optimistic Hedge | Empirical play converges to CCE / CE sets, not to Nash; last iterate may cycle | equilibria |
| Design: truthful allocation | Revelation principle, VCG, Myerson | VCG needs exact welfare maximisation; Myerson needs independent private values | mechanism |
| Voting, social choice | Arrow, Gibbard–Satterthwaite | ≥3 alternatives in range, unrestricted domain; escape via restricted domain; randomisation does not escape (Gibbard 1977) | mechanism |
| Efficiency loss | Price of anarchy, smoothness | (λ,μ)-smooth bounds extend to CCE and no-regret play | mechanism |
| Fair division, matching | Cake cutting, EFX, Gale–Shapley, Irving | EFX for goods open at n ≥ 4 (as of 2026); stable roommates can be empty | mechanism |
| Impartial / partisan combinatorial game | Sprague–Grundy, CGT values, CGSuite | Generalised games PSPACE- or EXPTIME-complete | combinatorial |
| Population dynamics | ESS, replicator dynamics | ESS ⇒ asymptotically stable, not conversely | combinatorial |

Siblings, optional: `math-optimization` (LP/convex solvers and duality), `math-computational-complexity` (PPAD, PLS, FIXP, PSPACE definitions), `math-probability-theory` (Bayesian games, distributions), `math-combinatorics` (counting positions), `math-graph-theory`.

## Trust flags

- **Floating equilibria are ε-equilibria, not equilibria.** nashpy returns NumPy floats; `pygambit` with `rational=False`, `simpdiv_solve`, `logit_solve`, `enumpoly_solve`, `gnm_solve`, `ipa_solve`, `liap_solve` return approximations. Report the measured ε = max over players of (best pure deviation payoff − equilibrium payoff), or re-solve the indifference system on the support in exact rationals and check every pure deviation (recipe in [equilibria-and-computation.md](references/equilibria-and-computation.md)).
- **Support enumeration is exhaustive only for non-degenerate games.** On a degenerate game it returns finitely many vertices of an infinite set. nashpy 0.0.43 only warns ("An even number of (2) equilibria was returned. This indicates that the game is degenerate"); Sage `g.is_degenerate()` tests it. Odd count of equilibria is guaranteed only for non-degenerate games.
- **Lemke–Howson finds one equilibrium per dropped label**, not all; `lcp_solve` with `stop_after`/`max_depth` may miss accessible ones by design.
- **Sage `obtain_nash()` default on a zero-sum game returned floats** in Sage 10.10 (lab run); pass `algorithm='lp', solver='PPL'` or `algorithm='enumeration'` for exact output. `algorithm='lrs'` and `'LCP'` need lrsnash and Gambit, absent in the lab.
- **No-regret averages approximate CCE**, with ε decaying like the regret bound divided by T; they say nothing about Nash in general-sum games.
- **A price-of-anarchy bound is a worst case over the equilibrium set** stated for a concept (pure NE, mixed, CE, CCE); a bound for pure NE does not transfer unless proved via smoothness.
- **Solved-game claims** differ: weakly solved (value from the start plus a strategy) vs strongly solved (every position). Checkers (2007) and Othello (2023) are weakly solved draws; re-check sources.
- **Fair-division and EFX status moved in 2024–2026** (chores counterexamples, four-agent partial results): re-check arXiv before calling anything open.

## Load on demand

- Load [equilibria-and-computation.md](references/equilibria-and-computation.md) when proving existence of an equilibrium, computing or certifying Nash/CE/CCE, judging an algorithm's complexity, running Gambit/nashpy/Sage, or analysing no-regret dynamics.
- Load [mechanism-design-and-auctions.md](references/mechanism-design-and-auctions.md) when designing or analysing a mechanism, auction, voting rule, price-of-anarchy bound, fair-division protocol or matching market.
- Load [combinatorial-and-evolutionary-games.md](references/combinatorial-and-evolutionary-games.md) when computing nimbers or CGT values, proving hardness of a generalised game, citing a solved game, or analysing ESS and replicator dynamics.
