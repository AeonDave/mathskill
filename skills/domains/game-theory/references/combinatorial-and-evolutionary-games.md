# Combinatorial games and evolutionary games

## Combinatorial games: triage

| Shape | Machinery | Watch for |
|---|---|---|
| Impartial, normal play, finite, splits into independent parts | Sprague–Grundy: value of a sum is the XOR of nimbers; a position is a P-position iff its nimber is 0 | Misère play, loopy (drawn) games and partisan moves break XOR additivity |
| Octal / subtraction game on heaps | Compute the Grundy sequence; prove eventual periodicity by the Guy–Smith finite check below | Observed periodicity in a table is not a proof until the check range is covered |
| Partisan, normal play, sums | Conway values (numbers, infinitesimals, switches), canonical forms, temperature theory; CGSuite | A value being a surreal number is the exception; most positions are not numbers |
| Generalised board game on an n×n board | Hardness table below: PSPACE for polynomially bounded length, EXPTIME for unbounded | Hardness of the generalisation says nothing about the fixed 8×8 game |
| "Is game X solved?" | Solved-game table; distinguish ultra-weak, weak, strong | Records move: re-check the primary source |

Kayles (remove one pin or two adjacent pins) has Grundy sequence periodic with period 12 from n = 71 (last exception n = 70). For an octal game whose moves remove at most t tokens, if G(n + p) = G(n) for all n with n₀ ≤ n < 2n₀ + p + t, then G is periodic from n₀ on (Guy–Smith periodicity theorem, [Proc. Cambridge Philos. Soc. 52, p. 516](https://arxiv.org/abs/math/0501315), quoted in Plambeck §9; Winning Ways ch. 4), so a finite computation is a proof:

```python
def mex(s):
    m = 0
    while m in s: m += 1
    return m

def kayles(N):
    g = [0] * (N + 1)
    for n in range(1, N + 1):          # remove t in {1, 2} adjacent pins, leaving heaps a and n-t-a
        g[n] = mex({g[a] ^ g[n - t - a] for t in (1, 2) for a in range(n - t + 1)})
    return g

n0, p, t = 71, 12, 2
g = kayles(2 * n0 + 2 * p + t)              # the last pair compared is (2n0+p+t-1, 2n0+2p+t-1)
assert all(g[n + p] == g[n] for n in range(n0, 2 * n0 + p + t))      # the full Guy–Smith range [n0, 2n0+p+t)
assert g[70] != g[82]                                                 # 70 is the last exception
assert g[71:83] == [7, 4, 1, 2, 8, 1, 4, 7, 2, 1, 8, 2]
# winning move in a sum: rows of 3, 5 and 9 pins; XOR of nimbers must become 0
heaps = [3, 5, 9]; total = g[3] ^ g[5] ^ g[9]
assert total != 0                                                     # first player wins
move = next((i, t, a) for i, h in enumerate(heaps) for t in (1, 2) for a in range(h - t + 1)
            if total ^ g[h] ^ g[a] ^ g[h - t - a] == 0)
print("Kayles period 12 from 71 proved; winning move (heap, pins, left part):", move)
```

Scaling: Grundy sequences of octal games cost O(N²) per sequence by this recurrence; a period not found up to N is not evidence of aperiodicity, and several short octal games remain unresolved after long computations.

## Partisan games and CGSuite

- Represent positions as {Left options | Right options}; numbers (dyadic rationals for short games), ↑, *, switches {a | b} and their sums are computed in canonical form. Outcome of a sum is read off its value's sign/fuzziness, not from component outcomes.
- [CGSuite](https://www.cgsuite.org/) (doc-verified, not run: a Java/Scala desktop application, not in the lab): implements "the Conway algebra of partizan combinatorial games and several related systems", ships rulesets such as Clobber, Toads and Frogs, Kayles and Wythoff Nim, and is scripted in CGScript; since 2.0-beta1 it is also a Scala library described by its [README](https://github.com/aaron-siegel/cgsuite) as "very much a work in progress". Use it for canonical forms and values of positions; cite its version.
- Misère impartial games need misère quotients, not nimbers; temperature, thermographs and atomic weights are the standard tools for hot partisan games (definitions in Berlekamp–Conway–Guy, *Winning Ways*).

## Hardness of generalised games

From the survey [Demaine–Hearn, arXiv cs/0106019](https://arxiv.org/abs/cs/0106019) (§4; re-check the primary papers it cites):

| Game | Complexity of deciding the winner | Original |
|---|---|---|
| Node Kayles; Edge Geography; Snort | PSPACE-complete | Schaefer 1978 |
| Vertex Geography (directed) | PSPACE-complete; undirected vertex version polynomial, undirected edge version PSPACE-complete | Lichtenstein–Sipser 1980; Fraenkel–Scheinerman–Ullman 1993 |
| Hex on an n×n board; generalized Hex on graphs | PSPACE-complete | Reisch 1981; Even–Tarjan 1976 |
| Gobang (k-in-a-row) | PSPACE-complete | Reisch 1980 |
| Othello n×n | PSPACE-complete | Iwata–Kasai 1994 |
| Go | PSPACE-hard; EXPTIME-complete under Japanese ko rules; superko rules: PSPACE-hard, in EXPSPACE | Lichtenstein–Sipser 1980; Robson 1983 |
| Go endgames (sums of local positions) | PSPACE-hard | Wolfe 2002 |
| Chess n×n, Checkers n×n | EXPTIME-complete (checkers PSPACE-complete if the drawing rule bounds game length) | Fraenkel–Lichtenstein 1981; Robson 1984 |

Plain Kayles is polynomial by Sprague–Grundy, Node Kayles PSPACE-complete: the generalisation, not the game, carries the hardness. Bounded length (polynomially many moves) places a game in PSPACE; unbounded play is where EXPTIME-completeness appears.

## Solved games (as of 2026-12; re-check)

| Game | Result | Type | Source |
|---|---|---|---|
| Connect Four 7×6 | first player wins | weakly solved by Allen (1 Oct 1988) and Allis (15 days later); Tromp's 8-ply database evaluates any position | [Tromp's page](https://tromp.github.io/c4/c4.html), which also lists other board sizes |
| Checkers 8×8 | draw | weakly solved: computational proof plus a never-losing strategy | [Schaeffer et al., Science 317 (2007) 1518–1522](https://doi.org/10.1126/science.1144079) |
| Othello 8×8 | draw | solved by modified Edax alpha–beta search from 36-empty positions (2023 arXiv preprint; check peer-review status) | [Takizawa, arXiv 2310.19387](https://arxiv.org/abs/2310.19387) |

Hex: first-player win by strategy stealing on every n×n board is a non-constructive (ultra-weak) result; it gives no strategy.

## Evolutionary games

- ESS (Maynard Smith–Price, [Nature 246 (1973)](https://doi.org/10.1038/246015a0)): x is an ESS iff it is a symmetric NE and, for every alternative best reply y ≠ x, x·Ay > y·Ay. Strict NE ⇒ ESS ⇒ NE; neither converse holds.
- Replicator dynamics ẋᵢ = xᵢ((Ax)ᵢ − x·Ax): an ESS is asymptotically stable ([Taylor–Jonker, Math. Biosci. 40 (1978)](https://doi.org/10.1016/0025-5564(78)90077-9)); Lyapunov-stable rest points are NE and the limit of a convergent interior orbit is a NE (folk theorem; [Hofbauer–Sigmund, Bull. AMS 40 (2003)](https://doi.org/10.1090/S0273-0979-03-00988-1)). Asymptotic stability does not imply ESS for n ≥ 3 strategies.
- Discriminating example: in rock–paper–scissors with win a and loss b, the interior equilibrium is an ESS iff a > b; at a = b orbits are closed (x₁x₂x₃ is conserved) and nothing converges; at a < b orbits spiral out to the boundary. Time averages along closed orbits still equal the equilibrium.

```python
from sympy import Matrix, Rational, symbols, simplify, solve
def rps(a, b): return Matrix([[0, -b, a], [a, 0, -b], [-b, a, 0]])   # win a, lose b
def interior_ess(A):
    """Interior equilibrium x* is an ESS iff z^T A z < 0 for all z != 0 with sum z = 0."""
    E = Matrix([[1, 0], [0, 1], [-1, -1]])          # basis of the tangent space sum z = 0
    S = E.T * (A + A.T) * E / 2
    return all(ev < 0 for ev in S.eigenvals())
assert interior_ess(rps(2, 1)) and not interior_ess(rps(1, 1)) and not interior_ess(rps(1, 2))
x = Matrix(symbols("x1:4", positive=True)); A = rps(1, 1)
f = Matrix([x[i] * ((A * x)[i] - (x.T * A * x)[0]) for i in range(3)])
assert simplify(sum(f[i] / x[i] for i in range(3)).subs(x[2], 1 - x[0] - x[1])) == 0  # d/dt log(x1 x2 x3) = 0
V, C, p = Rational(2), Rational(5), symbols("p")                      # Hawk-Dove, V < C
H = Matrix([[(V - C) / 2, V], [0, V / 2]])
q = solve((H * Matrix([p, 1 - p]))[0] - (H * Matrix([p, 1 - p]))[1], p)[0]
assert q == V / C and (H[0, 0] - H[1, 0] - H[0, 1] + H[1, 1]) < 0     # mixed ESS: Hawk with prob V/C
```

Tools: nashpy 0.0.43 has `Game.replicator_dynamics`, `asymmetric_replicator_dynamics`, `moran_process`, `fixation_probabilities` (floats, ODE integration via SciPy); use them for exploration and prove stability by the quadratic-form test above or a Lyapunov function.
