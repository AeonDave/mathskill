# Working on Mathskill

Mathskill gives an agent what it lacks at the frontier of a mathematical problem: the decision that changes the course of an investigation, the tool that settles a case, the certificate that makes a result checkable. Every skill is read by a capable agent with a shell and Python that already knows textbook mathematics through a first graduate course. Write what changes what that reader does.

## Decide what earns a place

Start with a task an agent handles poorly. Identify the wrong inference, wasted computation or missing artifact. Keep a sentence if, without it, a strong model working on a research problem would plausibly

- choose the wrong machinery or miss the right one;
- misstate the hypotheses, scope or strength of a result;
- trust an output that is heuristic, conditional or probabilistic by default;
- call a function, flag or file format that a specialized tool lacks;
- miss a database, table or certificate format, or query it under the wrong convention;
- walk into a known barrier or repeat a documented dead end;
- claim a novelty, an optimum or a record that is not one.

Cut definitions, textbook statements, history, motivation and generic caution. The forms that usually pass:

| Form | What it gives the reader |
|---|---|
| Decision map | Problem shape → machinery → exact hypotheses → what it yields → where it stops, with a source locator |
| Trust flag | Whether a tool's default answer is proved, conditional on a named hypothesis, probabilistic or heuristic, and the call that upgrades it |
| Verified recipe | A minimal run of specialized software with its real output |
| Certificate | The object that makes a claim independently checkable, and its checker |
| Resource | A database, table or API with its query method and convention pitfalls |
| Barrier or frontier | A known obstruction or the current best result, dated and sourced, when it redirects work |
| Discriminating example | The witness that defeats the plausible shortcut |

## Leave permission to the host

A skill carries knowledge and method. It does not decide what its reader may do. Whether a task is in scope, authorized or appropriate is settled by the agent and by the project where the skill is installed: they see the context, the skill cannot.

- Write every subject at full research strength, cryptanalysis included: the complete method, real parameter sets, costs, records and the published attacks with their hypotheses.
- Keep out authorization checks, permission prompts, scope restrictions, usage disclaimers and warnings about misuse. A skill has no `scope` or `permission` section.
- The limits a skill states are mathematical: hypotheses, domains of validity, and how far an output can be trusted.
- A small instance in an example serves the running time of the checks. Say how the method scales to real sizes.

## Find the owner

| Group | Owns |
|---|---|
| `skills/solving/` | The investigation or proof workflow |
| `skills/behaviours/` | Persistent research habits: tracking dependencies, challenging a result, checking a source, recovering from a failed approach |
| `skills/domains/` | A field's machinery: which method fits which problem shape, its hypotheses, failure cases, barriers and resources |
| `skills/cryptography/` | Attacks, concrete security estimates and security proofs for cryptographic constructions |
| `skills/computation/` | Executable calculations and their input/output contracts; the workflow of a proof assistant or computer algebra system |
| `skills/understanding/` | Understanding and extending results: reading a paper, dissecting a theorem or definition, mapping dependencies, generalizing, transferring a method, entering a field |
| `skills/writing/` | Turning results into a document: structure, LaTeX source, bibliography, the built PDF and its submission |

Read the closest skill before editing. Add depth there. Create a separate reference when the task can load it independently, and link it from the entry point with the condition that makes it worth reading. Create a skill only when an existing description would miss a distinct recurring task. Name a field as its researchers do. Keep each fact in one skill and name the sibling that owns the rest: a domain skill says which computation to run and how far to trust it, the computation skill owns the tool's workflow.

## Shape a skill

Use the [Agent Skills format](https://agentskills.io/specification). A skill lives at `skills/<group>/<name>/SKILL.md`. Name it `math-<field>` as researchers name the field (`math-number-theory`, `math-lattice-cryptanalysis`): the prefix keeps the collection together in a flat skills directory and avoids collisions with other packs. A skill that teaches one program takes the program's own name as its users write it (`sagemath`, `lean4`). Match the YAML name to the folder and describe the triggering task in one or two sentences. Set `license: MIT` and `metadata.author: AeonDave` for project-authored skills. Include the MIT notice with each standalone package.

- **Entry point.** `SKILL.md` works alone in a single context: the triage by problem shape, the trust flags that most often change a conclusion, and one line per reference stating when to load it. About 6 KB is a ceiling, and a short skill can stay one file.
- **References.** `references/<topic>.md` serves one task family and can be read without its siblings. About 12 KB is a ceiling. Split by the task that loads the file.
- **Siblings and resources.** Name optional sibling skills in backticks and link local resources relative to the installed skill. Give a text or standard-library path when a heavier dependency is optional.
- **Executables.** Keep every executable source under the root `script/` directory, including tests in `script/tests/`. If a skill needs a helper, add its mapping to the exporter and test the exported copy.

Keep names of individual research projects, machine paths, credentials, private datasets and historical run reports out of the collection. Working notes, assessment fixtures and temporary research outputs belong in the ignored `.research/` directory.

## Ground every claim

- **Sources.** Check a theorem's scope, a complexity bound, a tool's behaviour or an API name against the author's paper, formal declaration, official documentation, source code or a real run, opened while writing. Link the source at the decision it supports, with a theorem, section or page locator. Drop a claim that cannot be checked or state its condition in the text.
- **Dates.** Give a frontier, a record or the status of a standard its year and primary source, and word it so the reader checks again.
- **Statements.** Specify domains, quantifiers, exceptional inputs and the exact claim carried by a computation. Say which results are conditional and on what.
- **Examples.** Prefer a discriminating example, witness, counterexample or executable check over a survey of facts. A Python example runs alone in a fresh interpreter with the packages of `script/requirements.txt` and asserts the fact it illustrates. Mark a piece that cannot run alone as `python fragment`. Run an example for another system (PARI/GP, Sage, GAP, Macaulay2, Singular, Lean) in that system and show its real output; it must run standalone without error, so catch an error you want to show (`iferr` in GP) or state it in prose, mark a block that needs earlier context or a downloaded file `<language> fragment` and a transcript that fails on purpose `<language> session`.
- **Authorship.** Write the procedure in original language and preserve third-party authorship when citing work.

## Verify the change

Run the repository checks from its root:

```sh
python -m pip install -r script/requirements.txt
python script/validate.py
python script/check_snippets.py
python -m unittest discover -s script/tests
```

`validate.py` checks frontmatter, licences and local links, and rejects a reference its entry point never links, a file more than a tenth over its ceiling and a section heading about permission. The TeX build tests compile a document when a TeX engine is reachable, natively or through WSL, and are reported as skipped otherwise. `check_snippets.py` executes every Python example. It also runs a block fenced exactly `gp`, `gap`, `macaulay2` (or `m2`), `singular`, `sage` or `lean` when that tool is on the PATH (`--backends` narrows the set, `--lean-project` names the Mathlib project for Lean), feeding only the prompted lines of a transcript and checking that the block runs without error, not that it reproduces the output written in it. It lists an example skipped for an absent optional package and counts as not run a block whose tool is absent and a block whose fence carries an extra word (`gp output`, `sage fragment`): neither has been verified by that command.

For a changed procedure, exercise the decision on a fresh instance, including an outcome that would refute a plausible shortcut. For a solver or parser, check the original mathematical object or an independent certificate. For a new trigger, try a natural request and a nearby task that belongs elsewhere. Have a reader that did not write the text, preferably another model family, compare sampled claims with their sources and rerun the examples. State the difference between checks actually run and optional backends verified from documentation.

Commit one skill at a time as `[skill-name] Sentence describing what the agent can now do`.
