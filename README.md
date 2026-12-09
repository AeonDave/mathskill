# Mathskill

Agent skills for mathematical research, by AeonDave. Use them to improve a construction, find the first unsupported step of a proof, or decide which experiment deserves another week of compute. Each skill gives the agent a method and a way to check what it found.

## Where to start

| What you have | Start here | What to bring back |
|---|---|---|
| An unfamiliar question, partial construction or promising pattern | [Mathematical research](skills/solving/math-research/SKILL.md) | A new witness, a proved bound, a counterexample or the precise implication that remains open |
| Months of notes, conflicting results or a search that keeps restarting | [Research conduct](skills/behaviours/math-research-conduct/SKILL.md) | The last result that survives inspection, what depended on the failed step, and an experiment that could change the decision |
| A fixed statement or proposed proof | [Single-session proof](skills/solving/math-proof-solo/SKILL.md) or [independent proof review](skills/solving/math-proof-siege/SKILL.md) | A proof tied to the exact statement, or a reproducible objection tied to the exact revision |
| A finite search, solver result or candidate formula | [Finite search](skills/solving/math-research/references/finite-search.md), [computational tools](skills/solving/math-research/references/computational-tools.md) or [discovery from data](skills/solving/math-research/references/discovery-from-data.md) | A checked object, a replayable exclusion or a derivation connecting the observations to a theorem |
| An exact calculation or a competition problem | [Math tools](skills/computation/math-tools/SKILL.md) or [competition mathematics](skills/solving/math-olympiad/SKILL.md) | A calculation with its domain restrictions, or a self-contained solution |

For example, if every attempt to extend a design fails with the original choices fixed, keep the design and record what the run actually excluded. The finite-search workflow helps choose which choices to free, preserve constraints across the boundary, and compare the repair with a fresh construction at equal cost. An independent checker tests each new object against the original definition.

The [domain skills](skills/domains) cover algebra, number theory, logic, discrete mathematics, geometry, topology, knot theory, analysis, differential equations, probability, modeling, optimization and numerical methods. Load the field whose assumptions control the disputed step. The [learning skills](skills/learning) help reconstruct a concept, audit dependencies, compare methods, generalize a theorem or design a study sequence around a concrete problem.

## Use the skills

Clone the repository and run either installer with Python 3.10+ available:

```sh
git clone https://github.com/AeonDave/mathskill.git
cd mathskill
./install.sh                 # Bash
pwsh -File ./install.ps1     # PowerShell 7+
```

Use the arrow keys to navigate, Space to select, and C to continue. Choose a destination, format and layout. For an unattended install into an existing skills directory, select names explicitly:

```sh
./install.sh --skills math-research,math-tools --destination ~/.agents/skills
```

```powershell
./install.ps1 -SkillRefs math-research,math-tools -Destination "$HOME/.agents/skills"
```

The default writes one folder per skill. Use `--format skill` or `--format zip` for archives and `--layout group` to preserve categories. PowerShell accepts `-Format` and `-Layout`. Each installed skill carries its MIT notice. The installer also bundles the calculator for `math-tools`, the graph checker for `dependency-map` and the proof archive for `math-proof-siege`.

Run `./install.sh --list` or `./install.ps1 -List` to see the available names. Reinstalling an identical selection skips it. If an installed copy differs, the installer reports its path before writing any selected package. Move that copy aside and rerun to install the new version while retaining local edits.

For the [Skills CLI](https://github.com/vercel-labs/skills), install a text-only skill directly or export a standalone collection first to include its helpers. The exporter takes a new directory outside the checkout:

```sh
npx skills add AeonDave/mathskill --skill math-research
python script/export_skills.py ../mathskill-export math-tools dependency-map math-proof-siege
npx skills add ../mathskill-export --skill math-tools
```

Omit the skill names from the export command to create a standalone copy of every skill.

In the checkout, run a helper directly:

```sh
python -m pip install sympy
python script/math_calculator.py solve "(x**2-1)/(x-1)=2" x
```

The solution set is empty: substituting the only candidate into the original expression gives a zero denominator. The graph checker and proof archive use the Python standard library. Tools such as SageMath, Lean and OR-Tools are optional and have their own installation requirements.

## Contributing

Start with a decision an agent gets wrong and an example that can tell whether the proposed change fixes it. The [contributor instructions](AGENTS.md) cover skill ownership, validation and testing. Mathematical sources are linked at the point where a method uses them. All Mathskill skills and project helpers are released under the [MIT license](LICENSE).
