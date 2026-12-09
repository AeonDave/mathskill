# Mathskill

Agent skills for research mathematics and cryptography, by AeonDave. They give a capable agent what it lacks at the frontier of a problem: the machinery that fits the problem's shape, the exact hypotheses of the theorem it wants to cite, whether a tool's answer is proved, conditional on GRH, probabilistic or heuristic, the dated state of the art, and the certificate that lets someone else check the result.

The collection has 63 skills in seven groups. Every name starts with `math-`, so the skills stay together and cannot collide with another pack's `topology` or `optimization` once installed into a flat skills directory.

Every skill is written for a reader that already knows graduate mathematics. Textbook content is left out. What stays:

- **Triage by problem shape.** A table from the question in front of you to the method, the tool call, what the answer certifies and where the method stops.
- **Trust flags.** For each tool call, the strength of its default answer and the call that upgrades it. For example, PARI `bnfinit` is GRH-conditional until `bnfcertify` returns 1, and a nonempty `nfcertify` means unproved, not wrong.
- **Dated frontier.** Records, open cases and the status of standards, each with year and primary source, worded so the reader checks them again.
- **Verified recipes.** Examples that run. Every Python block executes in CI and asserts the fact it shows. Blocks for PARI/GP, SageMath, GAP, Macaulay2, Singular and Lean carry output pasted from real runs, and the snippet checker executes them wherever the system is installed.

## Where to start

| You have | Start with |
|---|---|
| An open question, a partial construction or a promising pattern | [`math-research`](skills/solving/math-research/SKILL.md) |
| Old notes, conflicting claims, a borrowed theorem or a proof to sanity-check | [`math-research-conduct`](skills/behaviours/math-research-conduct/SKILL.md) |
| A fixed statement to prove or a proof to review | [`math-proof-solo`](skills/solving/math-proof-solo/SKILL.md), [`math-proof-siege`](skills/solving/math-proof-siege/SKILL.md) |
| A question inside one field | The domain skill below whose machinery controls the disputed step |
| A cryptographic construction, parameter set or claimed attack | The [cryptography](#cryptography) skills |
| A computation whose output has to be trusted | [`math-computer-algebra-systems`](skills/computation/math-computer-algebra-systems/SKILL.md), [`math-rigorous-numerics`](skills/computation/math-rigorous-numerics/SKILL.md), [`math-lean-formalization`](skills/computation/math-lean-formalization/SKILL.md) |
| A paper to read, a theorem to dissect, generalize or carry to another field | The [understanding](#understanding-and-extending-results) skills |
| Results to write up | [`math-research-paper`](skills/writing/math-research-paper/SKILL.md): LaTeX source plus the built and checked PDF |

## Catalog

### Method and conduct

| Skill | Use it to |
|---|---|
| [`math-research`](skills/solving/math-research/SKILL.md) | Find the next decision in an investigation: proof strategies, discovery from data, finite and extremal search, AI-driven program search, barrier triage, the bridge from computation to proof |
| [`math-research-conduct`](skills/behaviours/math-research-conduct/SKILL.md) | Audit a working state, test a proof for the defects it is likely to have, check a source and the novelty of a result against live databases, record claim status |
| [`math-proof-solo`](skills/solving/math-proof-solo/SKILL.md) | Prove or disprove a stated claim in one session |
| [`math-proof-siege`](skills/solving/math-proof-siege/SKILL.md) | Coordinate independent attempts and reviews on a hard claim, with a versioned proof archive |

### Number theory and arithmetic geometry

| Skill | Use it to |
|---|---|
| [`math-number-theory`](skills/domains/math-number-theory/SKILL.md) | Solve or rule out Diophantine equations, certify primality, factor, compute discrete logs, with proof-grade PARI/GP |
| [`math-analytic-number-theory`](skills/domains/math-analytic-number-theory/SKILL.md) | Choose a sieve, the circle method or L-function tools, know their barriers, certify explicit prime-counting inequalities |
| [`math-algebraic-number-theory`](skills/domains/math-algebraic-number-theory/SKILL.md) | Compute class groups, units and class fields with the call that makes each answer unconditional |
| [`math-arithmetic-geometry`](skills/domains/math-arithmetic-geometry/SKILL.md) | Ranks, torsion, Sha, rational and integral points, modular forms and L-functions, LMFDB |

### Algebra and geometry of equations

| Skill | Use it to |
|---|---|
| [`math-group-theory`](skills/domains/math-group-theory/SKILL.md) | Identify and compute with groups in GAP or Magma; databases, decidability, extensions and cohomology |
| [`math-fields-and-galois-theory`](skills/domains/math-fields-and-galois-theory/SKILL.md) | Certify Galois groups, irreducibility and factorizations, finite-field computations, transcendence claims |
| [`math-representation-theory`](skills/domains/math-representation-theory/SKILL.md) | Character tables, Lie-theoretic branching, symmetric-function coefficients, status of the local-global conjectures |
| [`math-homological-algebra`](skills/domains/math-homological-algebra/SKILL.md) | Spectral sequences, derived functors and categories, the exactness and size errors that break arguments |
| [`math-commutative-algebra`](skills/domains/math-commutative-algebra/SKILL.md) | Dimension, depth and Cohen-Macaulayness, free resolutions and local cohomology, characteristic p methods |
| [`math-category-theory`](skills/domains/math-category-theory/SKILL.md) | Universal constructions and adjunctions in practice, monads, Kan extensions, higher categories and toposes, formal checks |
| [`math-algebraic-geometry`](skills/domains/math-algebraic-geometry/SKILL.md) | Groebner bases, real algebraic geometry and SOS certificates, certified numerical solving, scheme-theoretic traps |
| [`math-linear-algebra`](skills/domains/math-linear-algebra/SKILL.md) | Exact and integer certificates, perturbation bounds, numerical rank, random matrices |

### Discrete mathematics, logic and complexity

| Skill | Use it to |
|---|---|
| [`math-combinatorics`](skills/domains/math-combinatorics/SKILL.md) | Exact and asymptotic enumeration, classifying generating functions, algebraic combinatorics |
| [`math-graph-theory`](skills/domains/math-graph-theory/SKILL.md) | Generate and search graphs with nauty, structure theorems, colouring and spectral certificates, dated records |
| [`math-extremal-and-probabilistic-combinatorics`](skills/domains/math-extremal-and-probabilistic-combinatorics/SKILL.md) | Probabilistic method, regularity, flag algebras, the Turán and Ramsey frontier |
| [`math-additive-combinatorics`](skills/domains/math-additive-combinatorics/SKILL.md) | Density theorems, sumsets, higher-order Fourier analysis, verified extremal sets |
| [`math-combinatorial-designs`](skills/domains/math-combinatorial-designs/SKILL.md) | Designs, Latin squares, Hadamard matrices and finite geometries, with independent verification |
| [`math-coding-theory`](skills/domains/math-coding-theory/SKILL.md) | Bounds and code tables, families and decoding, information-theoretic limits |
| [`math-computational-complexity`](skills/domains/math-computational-complexity/SKILL.md) | Reductions, class inclusions, lower bounds against their barriers, fine-grained and proof complexity |
| [`math-logic`](skills/domains/math-logic/SKILL.md) | Decidability, independence and absoluteness, model theory and proof theory as tools |

### Geometry and topology

| Skill | Use it to |
|---|---|
| [`math-euclidean-geometry`](skills/domains/math-euclidean-geometry/SKILL.md) | Prove configuration claims by exact algebra or provers, exact predicates, projective and non-Euclidean geometry |
| [`math-discrete-geometry`](skills/domains/math-discrete-geometry/SKILL.md) | Polytopes and lattice points, packing and covering, incidences, convexity |
| [`math-differential-geometry`](skills/domains/math-differential-geometry/SKILL.md) | Comparison theorems and flows with exact hypotheses, symbolic curvature |
| [`math-topology`](skills/domains/math-topology/SKILL.md) | Homology and homotopy computations, point-set counterexamples, persistent homology |
| [`math-geometric-group-theory`](skills/domains/math-geometric-group-theory/SKILL.md) | Groups through their actions: hyperbolicity and cubulation, quasi-isometry invariants, growth, amenability and property (T) |
| [`math-low-dimensional-topology`](skills/domains/math-low-dimensional-topology/SKILL.md) | Knots, 3- and 4-manifolds with SnapPy, Regina and KnotInfo |

### Analysis, probability and applied mathematics

| Skill | Use it to |
|---|---|
| [`math-calculus-of-variations`](skills/domains/math-calculus-of-variations/SKILL.md) | Existence and regularity of minimizers, relaxation and Gamma-convergence, geometric measure theory |
| [`math-real-analysis`](skills/domains/math-real-analysis/SKILL.md) | Limit interchanges, measure and integration, sharp inequalities, counterexamples |
| [`math-complex-analysis`](skills/domains/math-complex-analysis/SKILL.md) | Contours and certified zero counts, conformal maps, value distribution, branch conventions |
| [`math-functional-analysis`](skills/domains/math-functional-analysis/SKILL.md) | Banach and Hilbert space machinery, spectra, operator algebras, fixed points |
| [`math-harmonic-analysis`](skills/domains/math-harmonic-analysis/SKILL.md) | Singular integrals, restriction, Kakeya and decoupling, Fourier on groups, time-frequency |
| [`math-partial-differential-equations`](skills/domains/math-partial-differential-equations/SKILL.md) | Well-posedness, regularity, blow-up, dispersive equations, discretizations that can be trusted |
| [`math-differential-equations`](skills/domains/math-differential-equations/SKILL.md) | ODE existence, closed-form solvability, reliable numerical integration |
| [`math-dynamical-systems`](skills/domains/math-dynamical-systems/SKILL.md) | Bifurcations and chaos, ergodic theory, complex and arithmetic dynamics, certified orbits |
| [`math-asymptotics-and-special-functions`](skills/domains/math-asymptotics-and-special-functions/SKILL.md) | Prove identities, derive asymptotic expansions, compute with special functions under the right convention |
| [`math-probability-theory`](skills/domains/math-probability-theory/SKILL.md) | Limit theorems with rates, concentration, processes, random structures, trustworthy simulation |
| [`math-numerical-methods`](skills/domains/math-numerical-methods/SKILL.md) | Floating-point error, approximation and quadrature, root finding, method selection |
| [`math-optimization`](skills/domains/math-optimization/SKILL.md) | LP and SDP certificates, integer programming, global optimization, first-order complexity |
| [`math-modeling`](skills/domains/math-modeling/SKILL.md) | Identifiability and calibration, scaling and model classes, validation and uncertainty |
| [`math-statistics`](skills/domains/math-statistics/SKILL.md) | What an inference procedure guarantees: optimality and lower bounds, multiple testing, high-dimensional and nonparametric rates, bootstrap, Bayes, causal identification |
| [`math-game-theory`](skills/domains/math-game-theory/SKILL.md) | Equilibria and their computation, mechanism design and auctions, combinatorial and evolutionary games |
| [`math-quantum-computation`](skills/domains/math-quantum-computation/SKILL.md) | Quantum algorithms and their exact speedups, dequantization, error correction and resource estimates |

### Cryptography

| Skill | Use it to |
|---|---|
| [`math-public-key-cryptanalysis`](skills/cryptography/math-public-key-cryptanalysis/SKILL.md) | Match an RSA, Diffie-Hellman or DSA structure or leak to its published attack, hypothesis and cost; turn a key size into a dated attack cost |
| [`math-lattice-cryptanalysis`](skills/cryptography/math-lattice-cryptanalysis/SKILL.md) | Coppersmith, hidden number problems, reduction in practice, concrete security of LWE, NTRU and SIS |
| [`math-elliptic-curve-cryptography`](skills/cryptography/math-elliptic-curve-cryptography/SKILL.md) | Assess a curve, the ECDLP and pairing attacks that apply, isogeny problems |
| [`math-symmetric-cryptanalysis`](skills/cryptography/math-symmetric-cryptanalysis/SKILL.md) | Statistical, structural and algebraic attacks, automated trail search, hash functions |
| [`math-post-quantum-cryptography`](skills/cryptography/math-post-quantum-cryptography/SKILL.md) | Code-based, multivariate and hash-based schemes against their best attacks; NIST status |
| [`math-provable-security`](skills/cryptography/math-provable-security/SKILL.md) | Definitions, reductions and their loss, proofs that failed, interactive proofs and proof tools |

### Computation, formal proof and writing

| Skill | Use it to |
|---|---|
| [`math-computer-algebra-systems`](skills/computation/math-computer-algebra-systems/SKILL.md) | Choose and script SageMath, PARI/GP, GAP, Singular, Macaulay2 and others, and classify how far each answer can be trusted |
| [`math-experimental`](skills/computation/math-experimental/SKILL.md) | Compute to trusted digits, find integer relations, guess recurrences, use mathematical databases |
| [`math-rigorous-numerics`](skills/computation/math-rigorous-numerics/SKILL.md) | Interval and ball arithmetic, validated solvers, the structure of computer-assisted proofs |
| [`math-lean-formalization`](skills/computation/math-lean-formalization/SKILL.md) | Formalize in Lean 4 with mathlib; audit statement fidelity, compilation and axioms |
| [`math-research-paper`](skills/writing/math-research-paper/SKILL.md) | Write a paper as LaTeX with a built, checked PDF; bibliography; arXiv and journal submission |

### Understanding and extending results

| Skill | Use it to |
|---|---|
| [`math-concept-reconstruction`](skills/understanding/math-concept-reconstruction/SKILL.md) | Reconstruct why a definition or construction is the way it is, repair one opaque step, translate between concrete and abstract descriptions |
| [`math-dependency-map`](skills/understanding/math-dependency-map/SKILL.md) | Extract and audit the dependency graph of a proof, paper or Lean blueprint; find the weakest link and circular justifications |
| [`math-generalization-ladder`](skills/understanding/math-generalization-ladder/SKILL.md) | Choose a generalization move, predict which part of the proof survives, find the witness that refutes a naive extension |
| [`math-method-transfer`](skills/understanding/math-method-transfer/SKILL.md) | Extract a technique from a proof and test whether it carries over to another problem, with documented transfers as templates |
| [`math-study-plan`](skills/understanding/math-study-plan/SKILL.md) | Enter a research area or a target paper: reading order, the prerequisites actually needed, checkpoints with checkable answers |
| [`math-theorem-dissection`](skills/understanding/math-theorem-dissection/SKILL.md) | Dissect a theorem: what each hypothesis does, where the key estimate sits, how the formal, quantitative and sharp versions differ |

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
./install.sh --skills math-research,math-number-theory,math-research-paper --destination ~/.agents/skills
```

```powershell
./install.ps1 -SkillRefs math-research,math-number-theory,math-research-paper -Destination "$HOME/.agents/skills"
```

The default writes one folder per skill. Use `--format skill` or `--format zip` for archives and `--layout group` to keep the categories; PowerShell accepts `-Format` and `-Layout`. Run `./install.sh --list` to see every name. Reinstalling an identical selection skips it; if an installed copy differs, the installer reports its path before writing anything.

Upgrading from the first release: the skills were renamed with the `math-` prefix and several course-level skills were retired, so delete the old unprefixed folders before installing.

Three skills ship helpers, bundled by the installer and the exporter:

| Skill | Helper | Needs |
|---|---|---|
| `math-dependency-map` | `script/check_map.py` | Python standard library |
| `math-proof-siege` | `script/proof_archive.py` | Python standard library |
| `math-research-paper` | `script/tex_build.py`, `script/bib_check.py` | A TeX distribution; on Windows without TeX it builds through WSL |

For the [Skills CLI](https://github.com/vercel-labs/skills), install a text-only skill directly or export a standalone copy that includes the helpers:

```sh
npx skills add AeonDave/mathskill --skill math-research
python script/export_skills.py ../mathskill-export math-research-paper math-proof-siege
npx skills add ../mathskill-export --skill math-research-paper
```

## Software the skills use

The skills name the tool for each job and say how far to trust it. None is required to read a skill. The examples were run with SageMath 10.10, PARI/GP 2.17, GAP 4.15, Singular, Macaulay2 1.26, msolve, fpylll, the lattice-estimator, nauty, CaDiCaL, Kissat and drat-trim, Normaliz, OR-Tools, SnapPy 3.3, Regina 7.4, Lean 4 with mathlib, and TeX Live, alongside Python with SymPy, mpmath, python-flint, NumPy and SciPy. Commercial systems (Magma, Mathematica, Maple) are documented from their manuals and marked as such.

## Checks

```sh
python -m pip install -r script/requirements.txt
python script/validate.py          # frontmatter, licences, links, routing, size ceilings
python script/check_snippets.py    # runs every Python example, and GP, GAP, M2, Singular, Sage, Lean blocks whose tool is on PATH
python -m unittest discover -s script/tests
```

CI runs the Python examples. Blocks for other systems run where the system is installed; pass `--lean-project` with a mathlib project for Lean, and `--backends` to narrow the set. The checker counts as not run a block whose tool is absent, a `fragment` that needs earlier context and a `session` that fails on purpose, so its summary separates what that run verified from what it did not. On 2026-12-09 every block ran without error with SageMath 10.10, PARI/GP 2.17, GAP 4.15, Singular, Macaulay2 1.26 and Lean 4 with mathlib.

## Contributing

Start from a decision an agent gets wrong and an example that shows whether the change fixes it. The [contributor instructions](AGENTS.md) define what earns a place in a skill, which group owns what, the evidence standard and the checks. A skill carries knowledge and method; the agent and the project that use it decide what is permitted. All skills and helpers are released under the [MIT license](LICENSE).
