# Mathskill

Agent skills for research mathematics and cryptography, by AeonDave. They give a capable agent what it lacks at the frontier of a problem: the machinery that fits the problem's shape, the exact hypotheses of the theorem it wants to cite, whether a tool's answer is proved, conditional on GRH, probabilistic or heuristic, the dated state of the art, and the certificate that lets someone else check the result.

Every skill is written for a reader that already knows graduate mathematics. Textbook content is left out. What stays:

- **Triage by problem shape.** A table from the question in front of you to the method, the tool call, what the answer certifies and where the method stops.
- **Trust flags.** For each tool call, the strength of its default answer and the call that upgrades it. For example, PARI `bnfinit` is GRH-conditional until `bnfcertify` returns 1, and a nonempty `nfcertify` means unproved, not wrong.
- **Dated frontier.** Records, open cases and the status of standards, each with year and primary source, worded so the reader checks them again.
- **Verified recipes.** Examples that run. Every Python block executes in CI and asserts the fact it shows. Blocks for PARI/GP, SageMath, GAP, Macaulay2, Singular, SnapPy and Lean carry output pasted from real runs.

## Where to start

| You have | Start with |
|---|---|
| An open question, a partial construction or a promising pattern | [`math-research`](skills/solving/math-research/SKILL.md) |
| Old notes, conflicting claims, a borrowed theorem or a proof to sanity-check | [`math-research-conduct`](skills/behaviours/math-research-conduct/SKILL.md) |
| A fixed statement to prove or a proof to review | [`math-proof-solo`](skills/solving/math-proof-solo/SKILL.md), [`math-proof-siege`](skills/solving/math-proof-siege/SKILL.md) |
| A question inside one field | The domain skill below whose machinery controls the disputed step |
| A cryptographic construction, parameter set or claimed attack | The [cryptography](#cryptography) skills |
| A computation whose output has to be trusted | [`computer-algebra-systems`](skills/computation/computer-algebra-systems/SKILL.md), [`rigorous-numerics`](skills/computation/rigorous-numerics/SKILL.md), [`lean-formalization`](skills/computation/lean-formalization/SKILL.md) |
| Results to write up | [`research-paper`](skills/writing/research-paper/SKILL.md): LaTeX source plus the built and checked PDF |

## Catalog

### Method and conduct

| Skill | Use it to |
|---|---|
| [`math-research`](skills/solving/math-research/SKILL.md) | Find the next decision in an investigation: proof strategies, discovery from data, finite and extremal search, AI-driven program search, barrier triage, the bridge from computation to proof |
| [`math-research-conduct`](skills/behaviours/math-research-conduct/SKILL.md) | Audit a working state, test a proof for the defects it is likely to have, check a source and the novelty of a result against live databases, record claim status |
| [`math-proof-solo`](skills/solving/math-proof-solo/SKILL.md) | Prove or disprove a stated claim in one session |
| [`math-proof-siege`](skills/solving/math-proof-siege/SKILL.md) | Coordinate independent attempts and reviews on a hard claim, with a versioned proof archive |
| [`math-olympiad`](skills/solving/math-olympiad/SKILL.md) | Solve or review a contest problem under its restrictions |

### Number theory and arithmetic geometry

| Skill | Use it to |
|---|---|
| [`number-theory`](skills/domains/number-theory/SKILL.md) | Solve or rule out Diophantine equations, certify primality, factor, compute discrete logs, with proof-grade PARI/GP |
| [`analytic-number-theory`](skills/domains/analytic-number-theory/SKILL.md) | Choose a sieve, the circle method or L-function tools, know their barriers, certify explicit prime-counting inequalities |
| [`algebraic-number-theory`](skills/domains/algebraic-number-theory/SKILL.md) | Compute class groups, units and class fields with the call that makes each answer unconditional |
| [`arithmetic-geometry`](skills/domains/arithmetic-geometry/SKILL.md) | Ranks, torsion, Sha, rational and integral points, modular forms and L-functions, LMFDB |

### Algebra and geometry of equations

| Skill | Use it to |
|---|---|
| [`group-theory`](skills/domains/group-theory/SKILL.md) | Identify and compute with groups in GAP or Magma; databases, decidability, extensions and cohomology |
| [`fields-and-galois-theory`](skills/domains/fields-and-galois-theory/SKILL.md) | Certify Galois groups, irreducibility and factorizations, finite-field computations, transcendence claims |
| [`representation-theory`](skills/domains/representation-theory/SKILL.md) | Character tables, Lie-theoretic branching, symmetric-function coefficients, status of the local-global conjectures |
| [`homological-algebra`](skills/domains/homological-algebra/SKILL.md) | Spectral sequences, derived functors and categories, the exactness and size errors that break arguments |
| [`algebraic-geometry`](skills/domains/algebraic-geometry/SKILL.md) | Groebner bases, real algebraic geometry and SOS certificates, certified numerical solving, scheme-theoretic traps |
| [`linear-algebra`](skills/domains/linear-algebra/SKILL.md) | Exact and integer certificates, perturbation bounds, numerical rank, random matrices |

### Discrete mathematics, logic and complexity

| Skill | Use it to |
|---|---|
| [`combinatorics`](skills/domains/combinatorics/SKILL.md) | Exact and asymptotic enumeration, classifying generating functions, algebraic combinatorics |
| [`graph-theory`](skills/domains/graph-theory/SKILL.md) | Generate and search graphs with nauty, structure theorems, colouring and spectral certificates, dated records |
| [`extremal-and-probabilistic-combinatorics`](skills/domains/extremal-and-probabilistic-combinatorics/SKILL.md) | Probabilistic method, regularity, flag algebras, the Turán and Ramsey frontier |
| [`additive-combinatorics`](skills/domains/additive-combinatorics/SKILL.md) | Density theorems, sumsets, higher-order Fourier analysis, verified extremal sets |
| [`combinatorial-designs`](skills/domains/combinatorial-designs/SKILL.md) | Designs, Latin squares, Hadamard matrices and finite geometries, with independent verification |
| [`coding-theory`](skills/domains/coding-theory/SKILL.md) | Bounds and code tables, families and decoding, information-theoretic limits |
| [`computational-complexity`](skills/domains/computational-complexity/SKILL.md) | Reductions, class inclusions, lower bounds against their barriers, fine-grained and proof complexity |
| [`mathematical-logic`](skills/domains/mathematical-logic/SKILL.md) | Decidability, independence and absoluteness, model theory and proof theory as tools |

### Geometry and topology

| Skill | Use it to |
|---|---|
| [`euclidean-geometry`](skills/domains/euclidean-geometry/SKILL.md) | Prove configuration claims by exact algebra or provers, exact predicates, projective and non-Euclidean geometry |
| [`discrete-geometry`](skills/domains/discrete-geometry/SKILL.md) | Polytopes and lattice points, packing and covering, incidences, convexity |
| [`differential-geometry`](skills/domains/differential-geometry/SKILL.md) | Comparison theorems and flows with exact hypotheses, symbolic curvature |
| [`topology`](skills/domains/topology/SKILL.md) | Homology and homotopy computations, point-set counterexamples, persistent homology |
| [`low-dimensional-topology`](skills/domains/low-dimensional-topology/SKILL.md) | Knots, 3- and 4-manifolds with SnapPy, Regina and KnotInfo |

### Analysis, probability and applied mathematics

| Skill | Use it to |
|---|---|
| [`real-analysis`](skills/domains/real-analysis/SKILL.md) | Limit interchanges, measure and integration, sharp inequalities, counterexamples |
| [`complex-analysis`](skills/domains/complex-analysis/SKILL.md) | Contours and certified zero counts, conformal maps, value distribution, branch conventions |
| [`functional-analysis`](skills/domains/functional-analysis/SKILL.md) | Banach and Hilbert space machinery, spectra, operator algebras, fixed points |
| [`harmonic-analysis`](skills/domains/harmonic-analysis/SKILL.md) | Singular integrals, restriction, Kakeya and decoupling, Fourier on groups, time-frequency |
| [`partial-differential-equations`](skills/domains/partial-differential-equations/SKILL.md) | Well-posedness, regularity, blow-up, dispersive equations, discretizations that can be trusted |
| [`differential-equations`](skills/domains/differential-equations/SKILL.md) | ODE existence, closed-form solvability, reliable numerical integration |
| [`dynamical-systems`](skills/domains/dynamical-systems/SKILL.md) | Bifurcations and chaos, ergodic theory, complex and arithmetic dynamics, certified orbits |
| [`asymptotics-and-special-functions`](skills/domains/asymptotics-and-special-functions/SKILL.md) | Prove identities, derive asymptotic expansions, compute with special functions under the right convention |
| [`probability-theory`](skills/domains/probability-theory/SKILL.md) | Limit theorems with rates, concentration, processes, random structures, trustworthy simulation |
| [`numerical-methods`](skills/domains/numerical-methods/SKILL.md) | Floating-point error, approximation and quadrature, root finding, method selection |
| [`optimization`](skills/domains/optimization/SKILL.md) | LP and SDP certificates, integer programming, global optimization, first-order complexity |
| [`mathematical-modeling`](skills/domains/mathematical-modeling/SKILL.md) | Identifiability and calibration, scaling and model classes, validation and uncertainty |
| [`mathematical-statistics`](skills/domains/mathematical-statistics/SKILL.md) | What an inference procedure guarantees: optimality and lower bounds, multiple testing, high-dimensional and nonparametric rates, bootstrap, Bayes, causal identification |
| [`game-theory`](skills/domains/game-theory/SKILL.md) | Equilibria and their computation, mechanism design and auctions, combinatorial and evolutionary games |
| [`quantum-computation`](skills/domains/quantum-computation/SKILL.md) | Quantum algorithms and their exact speedups, dequantization, error correction and resource estimates |

### Cryptography

| Skill | Use it to |
|---|---|
| [`public-key-cryptanalysis`](skills/cryptography/public-key-cryptanalysis/SKILL.md) | Match an RSA, Diffie-Hellman or DSA structure or leak to its published attack, hypothesis and cost; turn a key size into a dated attack cost |
| [`lattice-cryptanalysis`](skills/cryptography/lattice-cryptanalysis/SKILL.md) | Coppersmith, hidden number problems, reduction in practice, concrete security of LWE, NTRU and SIS |
| [`elliptic-curve-cryptography`](skills/cryptography/elliptic-curve-cryptography/SKILL.md) | Assess a curve, the ECDLP and pairing attacks that apply, isogeny problems |
| [`symmetric-cryptanalysis`](skills/cryptography/symmetric-cryptanalysis/SKILL.md) | Statistical, structural and algebraic attacks, automated trail search, hash functions |
| [`post-quantum-cryptography`](skills/cryptography/post-quantum-cryptography/SKILL.md) | Code-based, multivariate and hash-based schemes against their best attacks; NIST status |
| [`provable-security`](skills/cryptography/provable-security/SKILL.md) | Definitions, reductions and their loss, proofs that failed, interactive proofs and proof tools |

### Computation, formal proof and writing

| Skill | Use it to |
|---|---|
| [`computer-algebra-systems`](skills/computation/computer-algebra-systems/SKILL.md) | Choose and script SageMath, PARI/GP, GAP, Singular, Macaulay2 and others, and classify how far each answer can be trusted |
| [`experimental-mathematics`](skills/computation/experimental-mathematics/SKILL.md) | Compute to trusted digits, find integer relations, guess recurrences, use mathematical databases |
| [`rigorous-numerics`](skills/computation/rigorous-numerics/SKILL.md) | Interval and ball arithmetic, validated solvers, the structure of computer-assisted proofs |
| [`lean-formalization`](skills/computation/lean-formalization/SKILL.md) | Formalize in Lean 4 with mathlib; audit statement fidelity, compilation and axioms |
| [`math-tools`](skills/computation/math-tools/SKILL.md) | Run a quick exact calculation through a JSON SymPy calculator |
| [`research-paper`](skills/writing/research-paper/SKILL.md) | Write a paper as LaTeX with a built, checked PDF; bibliography; arXiv and journal submission |

The [learning skills](skills/learning) reconstruct a concept, map dependencies, transfer a method, generalize a theorem, dissect a theorem or plan study around a concrete problem.

## Install

Clone the repository and run either installer with Python 3.10+:

```sh
git clone https://github.com/AeonDave/mathskill.git
cd mathskill
./install.sh                 # Bash
pwsh -File ./install.ps1     # PowerShell 7+
```

Use the arrow keys to navigate, Space to select, and C to continue. For an unattended install, name the skills and the destination:

```sh
./install.sh --skills math-research,number-theory,research-paper --destination ~/.agents/skills
```

```powershell
./install.ps1 -SkillRefs math-research,number-theory,research-paper -Destination "$HOME/.agents/skills"
```

The default writes one folder per skill. Use `--format skill` or `--format zip` for archives and `--layout group` to keep the categories; PowerShell accepts `-Format` and `-Layout`. Run `./install.sh --list` to see every name. Reinstalling an identical selection skips it; if an installed copy differs, the installer reports its path before writing anything.

Four skills ship a helper, bundled by the installer and the exporter:

| Skill | Helper | Needs |
|---|---|---|
| `math-tools` | `script/math_calculator.py` | Python 3 with SymPy |
| `dependency-map` | `script/check_map.py` | Python standard library |
| `math-proof-siege` | `script/proof_archive.py` | Python standard library |
| `research-paper` | `script/tex_build.py` | A TeX distribution; on Windows without TeX it builds through WSL |

For the [Skills CLI](https://github.com/vercel-labs/skills), install a text-only skill directly or export a standalone copy that includes the helpers:

```sh
npx skills add AeonDave/mathskill --skill math-research
python script/export_skills.py ../mathskill-export research-paper math-tools
npx skills add ../mathskill-export --skill research-paper
```

## Software the skills use

The skills name the tool for each job and say how far to trust it. None is required to read a skill. The examples were run with SageMath 10.10, PARI/GP 2.17, GAP 4.15, Singular, Macaulay2 1.26, msolve, fpylll, the lattice-estimator, nauty, CaDiCaL, Kissat and drat-trim, Normaliz, OR-Tools, SnapPy 3.3, Regina 7.4, Lean 4 with mathlib, and TeX Live, alongside Python with SymPy, mpmath, python-flint, NumPy and SciPy. Commercial systems (Magma, Mathematica, Maple) are documented from their manuals and marked as such.

## Checks

```sh
python -m pip install -r script/requirements.txt
python script/validate.py          # frontmatter, licences, links, routing, size ceilings
python script/check_snippets.py    # runs every Python example; lists skipped and non-Python blocks
python -m unittest discover -s script/tests
```

A skipped example and a block in another language are reported as not verified by that command. Their output was checked when the skill was written, in the system named on the fence.

## Contributing

Start from a decision an agent gets wrong and an example that shows whether the change fixes it. The [contributor instructions](AGENTS.md) define what earns a place in a skill, which group owns what, the evidence standard and the checks. A skill carries knowledge and method; the agent and the project that use it decide what is permitted. All skills and helpers are released under the [MIT license](LICENSE).
