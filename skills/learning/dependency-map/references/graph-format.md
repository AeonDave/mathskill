# Dependency graph input and output

Save UTF-8 JSON with a target and a table of statements. Keys are stable IDs starting with an ASCII letter, followed by letters, digits, underscores or hyphens. Each entry has a `statement`, one of the three `status` values shown below, and optionally a `needs` map from prerequisite ID to the mathematical reason. A premise has no prerequisites within this map.

```json
{
  "target": "total",
  "claims": {
    "local": {"status": "premise", "statement": "Each admissible piece contributes at most B, with B nonnegative."},
    "add": {"status": "premise", "statement": "For every admissible split, the contributions sum to the object's weight."},
    "cover": {"status": "gap", "statement": "There exists an admissible split into at most m pieces."},
    "total": {
      "status": "lemma",
      "statement": "The object's weight is at most mB.",
      "needs": {"local": "Bound each summand and multiply by a nonnegative B.", "add": "Identify the sum with the weight.", "cover": "Choose a split with at most m summands."}
    }
  }
}
```

Here the weight estimate is conditional on finding the split. Deleting its edge would hide that obligation from the checker. Audit the inputs against the mathematical derivation as well as running the structural check.

From the root of the Mathskill checkout or the exported skill, run:

```sh
python script/check_map.py map.json
python script/check_map.py map.json --html map.html
```

The JSON output gives the prerequisites of the target in dependency order, followed by the target itself, the gap IDs in that slice, and claims outside it. A map containing a gap is structurally valid. Unknown IDs, empty edge explanations, duplicate JSON keys, malformed fields or a cycle anywhere in the input give a nonzero exit code.

The optional HTML file contains the same statements and reasons and links each claim to its prerequisites and direct users. Open it locally. When revising a map, fix the source JSON and regenerate the viewer after a successful check.
