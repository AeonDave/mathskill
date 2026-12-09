# Mathskill

Agent skills for research mathematics and cryptography, from number theory and algebraic geometry to analysis, topology and cryptanalysis. They give a capable agent what it lacks at the frontier of a problem: the machinery that fits the problem's shape, the exact hypotheses of the theorem it wants to cite, whether a tool's answer is proved, conditional on GRH, probabilistic or heuristic, the dated state of the art, and the certificate that lets someone else check the result. The Python examples run in CI and assert what they show; blocks for PARI/GP, SageMath, GAP, Macaulay2, Singular and Lean run wherever those systems are installed.

The skills are written for a reader that already knows graduate mathematics, so textbook content is left out. What a skill carries instead:

- **Triage by problem shape.** A table from the question in front of you to the method, the tool call, what the answer certifies and where the method stops.
- **Trust flags.** For each tool call, the strength of its default answer and the call that upgrades it. For example, PARI `bnfinit` is GRH-conditional until `bnfcertify` returns 1.
- **Dated frontier.** Records, open cases and the status of standards, each with its year and primary source, worded so the reader checks them again.
- **Verified recipes.** Examples that run and assert the fact they show, in Python, PARI/GP, SageMath, GAP, Macaulay2, Singular or Lean.
- **Certificates.** The object that makes a claim independently checkable, and the program that checks it.

## Coverage

- **Number theory:** elementary, analytic and algebraic number theory, arithmetic geometry.
- **Algebra:** groups, fields and Galois theory, representations, commutative and homological algebra, category theory, algebraic geometry, linear algebra.
- **Discrete mathematics:** combinatorics, graphs, extremal and additive combinatorics, designs, coding theory, complexity, logic.
- **Geometry and topology:** Euclidean, discrete and differential geometry, topology, geometric group theory, low-dimensional topology.
- **Analysis and applied mathematics:** real, complex, functional and harmonic analysis, calculus of variations, ODEs, PDEs, dynamics, asymptotics, probability, statistics, numerical methods, optimization, modelling, game theory, quantum computation.
- **Cryptography:** public-key, lattice, elliptic-curve, symmetric and post-quantum cryptanalysis, provable security.
- **Method:** investigation and proof workflows, research conduct, computer algebra, rigorous numerics, Lean, reading and extending results, writing the paper.

## Where to start

| You have | Start with |
|---|---|
| An open question, a partial construction or a promising pattern | [`math-research`](skills/solving/math-research/SKILL.md) |
| Old notes, conflicting claims, a borrowed theorem or a proof to sanity-check | [`math-research-conduct`](skills/behaviours/math-research-conduct/SKILL.md) |
| A fixed statement to prove or a proof to review | [`math-proof-solo`](skills/solving/math-proof-solo/SKILL.md), or [`math-proof-siege`](skills/solving/math-proof-siege/SKILL.md) for a hard claim attacked by several agents |
| A question inside one field | The [domain](skills/domains) skill whose machinery controls the disputed step |
| A cryptographic construction, parameter set or claimed attack | The [cryptography](skills/cryptography) skills |
| A computation whose output has to be trusted | The [computation](skills/computation) skills |
| A paper to read, a theorem to dissect, generalize or carry to another field | The [understanding](skills/understanding) skills |
| Results to write up | [`math-research-paper`](skills/writing/math-research-paper/SKILL.md): LaTeX source plus the built and checked PDF |

An agent does not need this table: each skill's description states the task that should load it.

## Layout

Each skill lives in `skills/<group>/<name>/`. Its `SKILL.md` is the entry point and works alone; files under `references/` are loaded only when the entry point says the task needs them. Field and method skills are named `math-<field>`, so they stay together and cannot collide with another pack's `topology` or `optimization` in a flat skills directory; a skill for one program carries the program's name, such as `sagemath` or `lean4`.

| Group | Owns |
|---|---|
| [`solving`](skills/solving) | The investigation and proof workflows |
| [`behaviours`](skills/behaviours) | Research habits: auditing a working state, challenging a proof, checking a source and a novelty claim |
| [`domains`](skills/domains) | One skill per research field, named as its researchers name it: which method fits which problem, its hypotheses, failure cases, barriers, databases and records |
| [`cryptography`](skills/cryptography) | Attacks, concrete security estimates and security proofs, at research strength |
| [`computation`](skills/computation) | SageMath and other computer algebra systems, Lean 4 and formalization, experimental mathematics, rigorous numerics, with how far each output can be trusted |
| [`understanding`](skills/understanding) | Reading a paper, dissecting a theorem, mapping dependencies, generalizing a result, transferring a method, entering a field |
| [`writing`](skills/writing) | Turning results into a paper: structure, LaTeX, bibliography, the built PDF and its submission |

The interactive installer shows every skill by group.

## Install

Clone the repository and run either installer with Python 3.10+:

```sh
git clone https://github.com/AeonDave/mathskill.git
cd mathskill
./install.sh                 # Bash
pwsh -File ./install.ps1     # PowerShell 7+
```

The installer asks for the skills (arrow keys, Space to select, Enter to open a group, C to continue), the format, the layout and the destination. For an unattended install, pass all four:

```sh
./install.sh --skills math-research,math-number-theory,math-research-paper --format folder --layout flat --destination ~/.agents/skills
./install.sh --all --format folder --layout flat --destination ~/.claude/skills
```

```powershell
./install.ps1 -SkillRefs math-research,math-number-theory,math-research-paper -Format folder -Layout flat -Destination "$HOME/.agents/skills"
./install.ps1 -All -Format folder -Layout flat -Destination "$HOME/.claude/skills"
```

`folder` copies each skill; `skill` and `zip` write one archive per skill. `flat` puts every skill at the destination root; `group` keeps the group folders. A skill is referenced by its name or by `group/name`. Each selected skill is validated before anything is written, and reinstalling replaces the installed copy of that skill, so local edits inside it are lost; other folders at the destination are left alone.

Some skills ship a helper script from [`script/`](script), such as the LaTeX builder of `math-research-paper` or the proof archive of `math-proof-siege`. The installer and the exporter bundle each helper with its skill; the mapping is `HELPERS` in [`script/export_skills.py`](script/export_skills.py).

For the [Skills CLI](https://github.com/vercel-labs/skills), install a skill directly, or export a standalone copy that includes its helpers:

```sh
npx skills add AeonDave/mathskill --skill math-research
python script/export_skills.py ../mathskill-export math-research-paper
npx skills add ../mathskill-export --skill math-research-paper
```

Upgrading from the first release: the skills were renamed with the `math-` prefix and the course-level skills were retired, so delete the old unprefixed folders before installing.

## Software the skills use

No software is needed to read a skill. The skills name the tool for each job and say how far to trust its answer: SageMath, PARI/GP, GAP, Singular, Macaulay2, msolve, fpylll and the lattice-estimator, nauty, SAT solvers with proof checkers, SnapPy and Regina, Lean 4 with mathlib, TeX, and Python with SymPy, mpmath, python-flint, NumPy and SciPy. Commercial systems such as Magma, Mathematica and Maple are documented from their manuals and marked as such.

## Checks

```sh
python -m pip install -r script/requirements.txt
python script/validate.py          # frontmatter, licences, links, routing, size ceilings
python script/check_snippets.py    # runs the examples
python -m unittest discover -s script/tests
```

`check_snippets.py` runs every Python example, and every PARI/GP, GAP, Macaulay2, Singular, SageMath and Lean block whose system is on the PATH; `--backends` narrows the set and `--lean-project` names a mathlib project. Its summary counts as not run a block whose system is absent, a `fragment` that needs earlier context and a `session` that fails on purpose, so it separates what the run verified from what it did not. CI runs the Python examples.

## Contributing

Start from a decision an agent gets wrong and an example that shows whether the change fixes it. The [contributor instructions](AGENTS.md) define what earns a place in a skill, which group owns what, the evidence standard and the checks. A skill carries knowledge and method; the agent and the project that use it decide what is permitted.

## License

All skills and helpers are released under the [MIT license](LICENSE).
