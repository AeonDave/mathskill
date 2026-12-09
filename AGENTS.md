# Working on Mathskill

Mathskill teaches decisions that change the course of a mathematical investigation. Start with a task an agent handles poorly. Identify the wrong inference, wasted computation or missing artifact. Keep an addition if it gives the agent a way to do better on that task.

## Find the owner

- `skills/solving/` owns the investigation or proof workflow. `skills/behaviours/` owns persistent research habits such as tracking dependencies, challenging a result and recovering from a failed approach.
- `skills/domains/` owns a technique's mathematical hypotheses and failure cases. `skills/computation/` owns executable calculations and their input/output contracts. `skills/learning/` owns reconstruction and explanation for a particular reader.
- Read the closest skill before editing. Add depth there. Create a separate reference when the task can load it independently, and link it from the entry point with the condition that makes it worth reading. Create a skill only when an existing description would miss a distinct recurring task.

## Write for a competent agent

Use the [Agent Skills format](https://agentskills.io/specification). A skill lives at `skills/<group>/<name>/SKILL.md`. Match the YAML name to the folder and describe the triggering task in one sentence. Set `license: MIT` and `metadata.author: AeonDave` for project-authored skills. Include the MIT notice with each standalone package.

Prefer a discriminating example, witness, counterexample or executable check over a survey of facts. Specify domains, quantifiers, exceptional inputs and the exact claim carried by a computation. Make frontiers and records conditional on a primary source and date. Check an external method against the author's paper, formal declaration, official documentation or a real run. Keep source links near the decision they support. Write the procedure in original language and preserve third-party authorship when citing work.

Keep shared tooling under `script/` and tests in `script/tests/`. The root `install.sh` and `install.ps1` launch the same Python installer. If a skill needs a helper, map it in the exporter and run the installed copy from outside the checkout. Exercise installer changes on Windows, Linux and macOS, including paths with spaces.

Keep the entry point usable in a single context. Name optional sibling skills and link local resources relative to the installed skill. Give a text or standard-library path when a heavier dependency is optional. Keep names of individual research projects, machine paths, credentials, private datasets and historical run reports out of the collection.

## Verify the change

Run the repository checks from its root:

```sh
python -m pip install PyYAML sympy
python script/validate.py
python -m unittest discover -s script/tests
```

For a changed procedure, exercise the decision on a fresh instance, including an outcome that would refute a plausible shortcut. To claim improved agent behavior, define the expected decision first and compare the old and revised instructions on the same inputs and model. Report the observed difference. For a solver or parser, check the original mathematical object or an independent certificate. For a new trigger, try a natural request and a nearby task that belongs elsewhere. Execute changed snippets in the documented environment. State the difference between checks actually run and optional backends verified from documentation. Keep assessment fixtures and temporary research outputs outside published skills.
