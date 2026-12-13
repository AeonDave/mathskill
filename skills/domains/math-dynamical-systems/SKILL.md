---
name: math-dynamical-systems
description: "Decide and certify long-time behaviour of maps and flows: bifurcations, chaos, invariant sets, ergodic and homogeneous dynamics, complex and arithmetic dynamics, Hamiltonian and celestial mechanics, with the trust level of each numerical or theoretical claim."
license: MIT
metadata:
  author: AeonDave
---

# Dynamical Systems

## Triage by problem shape

| Shape | Machinery, call or theorem | What it certifies, or the barrier | Load |
|---|---|---|---|
| Equilibrium or fixed point changes stability with a parameter | Saddle-node, Hopf (sign of l₁), pitchfork, period doubling | A bifurcation only with nondegeneracy and transversality checked; l₁ = 0 is Bautin | bif |
| Branches over a parameter | AUTO-07p, MatCont, BifurcationKit.jl | Numerical branches; detections are sign changes between steps | bif |
| "The system is chaotic" | Covering relations, Conley index, Shilnikov, entropy lower bound | A numerical positive Lyapunov exponent proves nothing | bif |
| Strange attractor of a given flow | Tucker's template: rigorous return map + normal form near the equilibrium | A theorem only with enclosure code (`math-rigorous-numerics`) | bif |
| Time averages, mixing, entropy | Check time collisions and gaps, then multiple mixing or a pointwise theorem | A positive-area hyperbolic component need not exhaust phase space | ergodic |
| Orbits on G/Γ, quadratic forms, Diophantine approximation | Ratner, Margulis (Oppenheim), Einsiedler–Katok–Lindenstrauss | Unipotent: rigid, ineffective; diagonal: needs positive entropy (Littlewood open) | ergodic |
| Szemerédi-type statement | Furstenberg correspondence + multiple recurrence | Qualitative, positive upper Banach density only | ergodic |
| Julia/Mandelbrot sets, rational maps | Hyperbolicity, Thurston's characterization | Pictures prove nothing; MLC open | complex |
| Preperiodic points, heights, orbit intersections | Sage `DynamicalSystem_projective`, Northcott, dynamical Mordell–Lang | Uniform boundedness is a conjecture | complex |
| Collatz-type iteration | Tao 2019, verification records | "Almost all" is logarithmic density | complex |
| Near-integrable Hamiltonian stability | KAM, Nekhoroshev, Arnold diffusion | KAM: a Cantor family of tori, not an open stable set | ham |
| n-body orbits, central configurations, billiards, any periodic orbit | Variational methods, BKK counts, interval Newton/Krawczyk | Separate an existence theorem from a certificate for a proposed orbit | ham |

Siblings, optional: `math-differential-equations` (existence, integration, symplectic integrators), `math-partial-differential-equations`, `math-rigorous-numerics` (enclosures, CAPD, writing a computer-assisted proof), `math-probability-theory` (Markov chains), `math-number-theory` (Collatz arithmetic), `math-complex-analysis`, `math-additive-combinatorics` (quantitative recurrence), `math-arithmetic-geometry`, `math-analytic-number-theory` (Chowla).

## Trust flags

- Numerical Lyapunov exponents (Benettin/QR, Wolf): heuristic; a long transient or round-off can produce a positive value. Upgrade: a horseshoe from covering relations with interval arithmetic, or a proved entropy lower bound.
- Continuation (AUTO `ISP=2`, BifurcationKit `continuation`, MatCont): heuristic. BifurcationKit `detect_bifurcation=2` localizes only between steps, `=3` bisects; AUTO's manual warns that Floquet multipliers of periodic orbits can be inaccurate. l₁ is a float. Upgrade: validated continuation, or enclose l₁ at an enclosed equilibrium.
- A periodic orbit from shooting or Newton: heuristic until interval Newton/Krawczyk succeeds on a box; then existence and local uniqueness there are proved. Minimal period and stability need separate checks.
- A float orbit of a chaotic map is a pseudo-orbit (double-precision doubling-map orbits all reach 0). Statistics from it need shadowing under proved hyperbolicity and the right (SRB) measure.
- Pictures of Julia sets, Mandelbrot set, attractors: heuristic. Escape of a critical orbit past max(2,\|c\|) is a proof; "inside" pixels are not.
- Sage `all_preperiodic_points()`: complete by algorithm (period bounds from good reduction, then lifting), trust modulo implementation. `canonical_height()`: a numerical value; a small height does not prove preperiodicity, an exact orbit does.
- Computer-assisted theorems (Lanford, Tucker, Kapela–Zgliczyński, Schwartz): proved as published, relative to the released code.
- For individual points check for uniform convergence (unique ergodicity and continuous data on a compact system). A full-measure conclusion alone misses prescribed initial conditions. Dated statuses (MLC, Arnold diffusion, Sarnak, Littlewood, Collatz bound, obtuse billiards, five-body finiteness) must be re-checked before quoting.

## Load on demand

- Load [bifurcations-and-chaos.md](references/bifurcations-and-chaos.md) when checking a local bifurcation and its nondegeneracy conditions, running continuation software, or proving chaos, a horseshoe or a strange attractor.
- Load [ergodic-theory.md](references/ergodic-theory.md) when invoking an ergodic theorem, repeated polynomial times, standard map entropy, homogeneous dynamics (Ratner, Oppenheim, Littlewood), multiple recurrence, or Möbius disjointness.
- Load [complex-and-arithmetic-dynamics.md](references/complex-and-arithmetic-dynamics.md) when working with Julia/Mandelbrot sets, rational maps, Thurston's theorem, canonical heights and preperiodic points, or Collatz-type iterations.
- Load [hamiltonian-and-celestial.md](references/hamiltonian-and-celestial.md) when applying KAM, Nekhoroshev or Arnold diffusion, studying n-body orbits or central configurations, testing a triangle for irrational angles from squared lengths, or certifying a periodic orbit.
