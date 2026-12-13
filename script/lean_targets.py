#!/usr/bin/env python3
"""Locate Lean theorems in Comparator JSON and optionally emit a solution probe."""

import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import re


USUAL = {"propext", "Classical.choice", "Quot.sound"}
PLAIN_NAME = re.compile(r"[A-Za-z_][A-Za-z_0-9']*(?:\.[A-Za-z_][A-Za-z_0-9']*)*")


def unique_keys(items):
    result = {}
    for key, value in items:
        if key in result:
            raise ValueError(f"duplicate JSON key {key!r}")
        result[key] = value
    return result


def field(record, key):
    value = record.get(key) if isinstance(record, dict) else None
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"expected a nonempty string for {key}")
    return value


def names(record, key):
    values = record.get(key, [])
    if not isinstance(values, list) or not all(isinstance(s, str) and s.strip() for s in values):
        raise ValueError(f"expected a list of names for {key}")
    if len(set(values)) != len(values):
        raise ValueError(f"duplicate entry in {key}")
    return values


def read_config(path):
    try:
        data = json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_keys)
        for key in ("challenge_module", "solution_module"):
            field(data, key)
        if "theorem_names" not in data:
            raise ValueError("missing theorem_names")
        for key in ("theorem_names", "permitted_axioms"):
            names(data, key)
        if data.get("definition_names") is not None:
            names(data, "definition_names")
        return data
    except ValueError as exc:
        raise ValueError(f"{path}: {exc}") from exc


def index_manifest(path):
    try:
        import yaml
    except ImportError as exc:
        raise ValueError("--manifest requires PyYAML") from exc
    try:
        rows = yaml.safe_load(path.read_text(encoding="utf-8"))["status"]["main_results"]
    except (yaml.YAMLError, KeyError, TypeError) as exc:
        raise ValueError(f"{path}: expected status.main_results") from exc
    if not isinstance(rows, list):
        raise ValueError("expected a list of main results")
    files = defaultdict(list)
    for row in rows:
        key = (field(row, "comparator_config"), field(row, "declaration"))
        files[key].append(field(row, "file"))
    return files


def inventory(source, manifest=None, find=None):
    paths = sorted(source.rglob("*.json")) if source.is_dir() else [source]
    if not paths:
        raise ValueError(f"no Comparator JSON in {source}")
    base = manifest.parent if manifest else (source if source.is_dir() else source.parent)
    files = index_manifest(manifest) if manifest else {}
    configs = {p.relative_to(base).as_posix(): read_config(p) for p in paths}
    pairs = {(p, t) for p, c in configs.items() for t in c["theorem_names"]}
    counts = Counter(t for p, t in pairs)
    report = {
        "configurations": len(configs),
        "theorem_entries": len(pairs),
        "distinct_names": len(counts),
        "repeated_names": sorted(t for t, n in counts.items() if n > 1),
        "definition_holes": {p: c["definition_names"] for p, c in configs.items() if c.get("definition_names")},
        "empty_theorem_lists": [p for p, c in configs.items() if not c["theorem_names"]],
        "extra_permitted_axioms": {p: sorted(set(c.get("permitted_axioms", [])) - USUAL)
                                   for p, c in configs.items() if set(c.get("permitted_axioms", [])) - USUAL},
        "unspecified_axiom_lists": [p for p, c in configs.items() if "permitted_axioms" not in c],
    }
    if manifest:
        report["manifest"] = {
            "rows": sum(map(len, files.values())),
            "targets_without_row": len(pairs - files.keys()),
            "rows_outside_scan_or_unmatched": sorted(files.keys() - pairs),
            "different_file_rows": sum(f != configs[p]["solution_module"].replace(".", "/") + ".lean"
                                       for p, t in pairs for f in files.get((p, t), ())),
        }
    if find is not None:
        report["matches"] = []
        query = find.casefold()
        for p, t in sorted(pairs):
            c = configs[p]
            fields = (p, t, c["challenge_module"], c["solution_module"], *(c.get("definition_names") or []))
            if any(query in item.casefold() for item in fields):
                match = {k: v for k, v in c.items() if k not in ("theorem_names", "manifest_files")}
                match.update(config=p, theorem=t)
                if manifest:
                    match["manifest_files"] = files.get((p, t), [])
                report["matches"].append(match)
    return report


def probe(source, theorem):
    matches = [r for r in inventory(source, find=theorem)["matches"] if r["theorem"] == theorem]
    if len(matches) != 1:
        raise ValueError(f"{len(matches)} exact targets for {theorem!r}, select one config and full name")
    module = matches[0]["solution_module"]
    holes = matches[0].get("definition_names") or []
    if not all(PLAIN_NAME.fullmatch(s) for s in (module, theorem, *holes)):
        raise ValueError("probe supports plain dotted ASCII identifiers only")
    lines = [f"import {module}", "", "set_option pp.fullNames true", "set_option pp.universes true",
             f"#check @{theorem}", f"#print axioms {theorem}"]
    for hole in holes:
        lines.extend([f"#check @{hole}", f"#print axioms {hole}",
                      "set_option pp.proofs false in", f"#print {hole}"])
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="one config or a directory of Comparator configs")
    parser.add_argument("--manifest", type=Path, help="join status.main_results in formalization.yaml (PyYAML)")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--find", help="match targets by config, module, theorem or definition hole (substring)")
    group.add_argument("--probe", help="probe one exact theorem and its config’s definition holes")
    args = parser.parse_args()
    if args.probe is not None and args.manifest:
        parser.error("--probe uses only the Comparator config")
    try:
        source = args.source.resolve()
        if args.probe is not None:
            print(probe(source, args.probe))
        else:
            report = inventory(source, args.manifest.resolve() if args.manifest else None, args.find)
            print(json.dumps(report, indent=2))
    except (OSError, ValueError) as exc:
        parser.exit(1, f"{exc}\n")


if __name__ == "__main__":
    main()
