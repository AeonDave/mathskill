---
name: math-experimental
description: "Run the instruments of experimental mathematics: evaluate a constant, sum, integral or limit to many verified digits, find integer relations and minimal polynomials, guess recurrences, differential equations or closed forms from terms, and query sequence and constant databases, knowing what each answer certifies."
license: MIT
metadata:
  author: AeonDave
---

# Experimental Mathematics

The method (how data misleads, late-failing patterns, a first PSLQ/LLL/nullspace recipe) is owned by `math-research`, reference `discovery-from-data.md`; API endpoints of OEIS, LMFDB, arXiv and zbMATH by `math-research-conduct`, reference `source-check.md`. This skill owns the instruments: their calls, their failure modes and the trust level of each answer. Tested with mpmath 1.3.0, python-flint 0.9.0, PARI/GP 2.17.4, Sage 10.10 on 2026-12-09.

## Triage by problem shape

| Shape | Machinery | Tool call | What the answer certifies, or the barrier | Load |
|---|---|---|---|---|
| Integral to N digits | Tanh-sinh, Gauss–Legendre, oscillatory rules | `mpmath.quad(f,[a,c,b])`, `quadosc`; GP `intnum(x=[0,α],[oo,-k*I],f)`; flint `acb.integral` | mpmath/PARI: heuristic digits. Arb: a proved ball, or nan | precision |
| Slowly convergent sum or limit | Richardson, Levin, Shanks, Euler–Maclaurin, Lagrange–Zagier, Cohen–Villegas–Zagier | `nsum(...,method=)`, GP `sumnum`, `sumalt`, `sumpos`, `limitnum`, `asympnum` | Heuristic; accelerators return finite values for divergent series | precision |
| Is x a rational combination of known constants | PSLQ, LLL | `mpmath.pslq`, GP `lindep`, flint `fmpz_mat.lll` | A candidate; a PSLQ failure gives a norm bound | relations |
| Is x algebraic of degree ≤ d | PSLQ/LLL on powers | `findpoly`, GP `algdep` | A candidate polynomial; prove by exact arithmetic | relations |
| Name a decimal | ISC-type tables, OEIS `cons` entries, RIES | OEIS digit search; `identify(x, [...])` | A lead only | relations, databases |
| Terms → recurrence / ODE / algebraic equation | Hermite–Padé, ore_algebra `guess`, gfun, FriCAS `guessPRec`, Berlekamp–Massey mod p | GP `bestapprPade`, `seralgdep`; flint `fmpz_mod_poly_ctx(p).minpoly` | A guess, credible only with spare equations | guessing |
| Terms → growth constant and exponent | Ratio method, Richardson, differential approximants, `asympnum` | GP `asympnum(n->u(n)/main(n))` | Heuristic exponents; rational coefficients are guesses | guessing |
| Has this sequence/constant/object been seen | OEIS, LMFDB, FindStat, KnotInfo, House of Graphs, Atlas, CY operators, MZV data mine | Search by data, then read the coverage statement | Agreement on listed data only | databases |

Siblings, optional: `math-rigorous-numerics` (turning digits into a theorem: interval Newton, validated quadrature and ODEs), `math-asymptotics-and-special-functions` (proving a guessed identity: creative telescoping, symbolic integration, DLMF), `math-computer-algebra-systems` (running Sage, PARI, Maple, Mathematica), `math-combinatorics` (generating-function classes), `math-number-theory` (PARI trust flags outside numerics).

## Trust flags

- `mpmath.quad`, `quadosc`, `nsum`, `findroot`, `identify`: heuristic. `quad(..., error=True)` returns an estimate, not a bound; `nsum` with the default `'r+s'` returned 10.92 for Σ1/k. Upgrade: a second method at doubled `mp.dps`, then an Arb enclosure or an explicit tail bound.
- PARI `intnum`, `sumnum`, `sumalt`, `sumpos`, `limitnum`, `asympnum`: heuristic by the manual's own wording; `intnum` silently loses digits with a wrong endpoint exponent. Upgrade as above.
- python-flint `arb`/`acb` and `acb.integral`: rigorous enclosures, provided the integrand honours the `analytic` flag. Omitting it for `sqrt` gave a wrong ball (4.6694 for 14/3). `nan` means failure, not a value.
- `pslq`, `findpoly`: a returned vector is a candidate; `None` with `verbose=True` prints a norm bound that excludes smaller relations only if the inputs are correct to working precision. Defaults `maxcoeff=1000, maxsteps=100` are small. GP `lindep`/`algdep` always return a vector: judge coefficient size against the precision.
- Guessers (`bestapprPade`, `guess`, `listtorec`, `FindSequenceFunction`, `find_linear_recurrence`): output fits the given terms, nothing more. `bestapprPade` fitted 30 Catalan numbers with a degree-15 rational function. Upgrade: held-out terms, then a proof (closure properties, creative telescoping, a combinatorial derivation).
- Berlekamp–Massey mod p: returns the minimal recurrence of the given window; needs 2d terms for order d plus spare terms, and a recurrence mod one prime is not one over Q.
- Database hits: agreement on the listed terms or within the stated completeness range; LMFDB completeness is per collection.

## Load on demand

- Load [high-precision-evaluation.md](references/high-precision-evaluation.md) when computing an integral, sum, limit, root or slowly converging constant to many digits and deciding which digits are correct.
- Load [integer-relations-and-recognition.md](references/integer-relations-and-recognition.md) when testing a number against a basis of constants, finding a minimal polynomial, choosing precision for PSLQ/LLL, reading a failure as an exclusion bound, or naming a decimal.
- Load [guessing-sequences.md](references/guessing-sequences.md) when turning terms into a recurrence, differential or algebraic equation, closed form or asymptotic expansion, or judging how many terms make a guess credible.
- Load [databases-and-lookup.md](references/databases-and-lookup.md) when looking up a sequence, constant, combinatorial statistic, knot, graph, group, L-function or Calabi–Yau operator, or citing or submitting a new one.
