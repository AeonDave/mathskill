#!/usr/bin/env python3
"""Export standalone Agent Skills into a new directory outside the checkout."""

import argparse
import os
from pathlib import Path
import re
import shutil
import tempfile


ROOT = Path(__file__).resolve().parents[1]
HELPERS = {
    "math-dependency-map": "check_map.py",
    "math-lean-formalization": "lean_targets.py",
    "math-proof-siege": "proof_archive.py",
    "math-research-paper": ["tex_build.py", "bib_check.py"],
}


def helper_files(name):
    """The helper scripts shipped with a skill: one filename or a list of them."""
    files = HELPERS.get(name, ())
    return (files,) if isinstance(files, str) else tuple(files)


def publish(staged, destination):
    """Reserve a fresh name and publish all files in a single rename."""
    if os.name == "nt":
        staged.rename(destination)
        return
    # POSIX rename can overwrite an unrelated empty directory. Reserve our own.
    destination.mkdir()
    try:
        staged.replace(destination)
    except OSError:
        try:
            destination.rmdir()  # Removes only an empty reservation.
        except OSError:
            pass
        raise


def discover(root=ROOT):
    catalog = {}
    for entry in sorted((root / "skills").glob("*/*/SKILL.md")):
        name = entry.parent.name
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or len(name) > 64:
            raise ValueError(f"Invalid skill directory name: {name}")
        if name in catalog:
            raise ValueError(f"Duplicate skill name: {name}")
        catalog[name] = entry.parent
    return catalog


def export(destination, names, root=ROOT):
    root = root.resolve()
    destination = destination.expanduser()
    if os.path.lexists(destination):
        raise FileExistsError(f"Destination already exists: {destination}")
    destination = destination.resolve()
    if destination.is_relative_to(root):
        raise ValueError("Choose a destination outside the repository")

    catalog = discover(root)
    selected = list(names) or list(catalog)
    if not selected:
        raise ValueError("No skills found in this checkout")
    if len(set(selected)) != len(selected):
        raise ValueError("Each selected skill name must appear once")
    for name in selected:
        if name not in catalog:
            raise ValueError(f"Unknown skill: {name}")

    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=destination.parent, prefix=".mathskill-") as work:
        staged = Path(work) / "export"
        staged.mkdir()
        for name in selected:
            source = catalog[name]
            output = staged / name
            output.mkdir()
            for filename in ("SKILL.md", "LICENSE"):
                shutil.copyfile(source / filename, output / filename)
            for data in ("references", "assets"):
                if (source / data).is_dir():
                    shutil.copytree(source / data, output / data)
            for filename in helper_files(name):
                (output / "script").mkdir(exist_ok=True)
                shutil.copy2(root / "script" / filename, output / "script" / filename)
        publish(staged, destination)
    return len(selected)


def stage(destination, skill_dirs, root=ROOT):
    """Copy the i-th skill directory to destination/i/<name>, adding the helper scripts it ships.

    Numbered slots keep two skills with the same folder name apart (allowed in a grouped install)."""
    destination = Path(destination)
    if os.path.lexists(destination):
        raise FileExistsError(f"Destination already exists: {destination}")
    destination.mkdir(parents=True)
    skill_dirs = [Path(path) for path in skill_dirs]
    for index, skill_dir in enumerate(skill_dirs):
        name = skill_dir.name
        if not (skill_dir / "SKILL.md").is_file():
            raise ValueError(f"Not a skill directory: {skill_dir}")
        output = destination / str(index) / name
        shutil.copytree(skill_dir, output, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        for filename in helper_files(name):
            (output / "script").mkdir(exist_ok=True)
            shutil.copy2(root / "script" / filename, output / "script" / filename)
    return len(skill_dirs)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    parser.add_argument("name", nargs="*", help="skill names (default: all); skill directories with --stage")
    parser.add_argument("--stage", action="store_true",
                        help="copy the given skill directories with their helpers (used by the installers)")
    args = parser.parse_args()
    try:
        if args.stage:
            stage(args.destination, args.name)
            return
        count = export(args.destination, args.name)
    except (OSError, ValueError) as error:
        parser.exit(1, f"Export failed: {error}\n")
    print(f"Exported {count} skills to {args.destination}")


if __name__ == "__main__":
    main()
