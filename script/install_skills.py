#!/usr/bin/env python3
"""Install standalone Mathskill packages with their licenses and runtime helpers."""

import argparse
import filecmp
import os
from pathlib import Path
import stat
import sys
import tempfile
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from export_skills import ROOT, discover, export, publish
from skill_selector import TerminalError, build_tree, run_selector


def linked(path):
    info = path.lstat()
    return stat.S_ISLNK(info.st_mode) or bool(
        getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
    )


def identical(source, existing):
    if linked(existing):
        return False
    if source.is_file():
        return existing.is_file() and filecmp.cmp(source, existing, shallow=False)
    if not existing.is_dir():
        return False
    entries = {item.name for item in source.iterdir()}
    return entries == {item.name for item in existing.iterdir()} and all(
        identical(source / name, existing / name) for name in entries
    )


def archive(bundle, target):
    # Stable ZIP metadata makes an unchanged package recognizable on reinstall.
    with ZipFile(target, "x") as output:
        for path in sorted(bundle.rglob("*")):
            if path.is_file():
                info = ZipInfo(path.relative_to(bundle.parent).as_posix())
                info.create_system = 3
                info.external_attr = (stat.S_IFREG | 0o644) << 16
                output.writestr(info, path.read_bytes(), compress_type=ZIP_DEFLATED)


def install(catalog, names, destination, output_format, layout, root=ROOT):
    destination = destination.expanduser().resolve()
    root = root.resolve()
    if destination.is_relative_to(root):
        raise ValueError("Choose a destination outside the checkout")
    targets = {}
    for name in names:
        parent = destination / catalog[name].parent.name if layout == "group" else destination
        if parent != destination and os.path.lexists(parent) and (linked(parent) or not parent.is_dir()):
            raise ValueError(f"Expected a group directory at {parent}")
        target = parent / (name if output_format == "folder" else f"{name}.{output_format}")
        if root.is_relative_to(target) or target.is_relative_to(root):
            raise ValueError(f"Install target overlaps the checkout: {target}")
        targets[name] = target

    destination.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".mathskill-install-", dir=destination) as work:
        bundles = Path(work) / "bundles"
        export(bundles, names, root)
        pending = []
        for name, target in targets.items():
            source = bundles / name
            if output_format != "folder":
                packaged = Path(work) / target.name
                archive(source, packaged)
                source = packaged
            if os.path.lexists(target):
                if not identical(source, target):
                    raise FileExistsError(f"Existing contents differ at {target}. Move them aside to install this version.")
            else:
                pending.append((source, target))

        for source, target in pending:
            target.parent.mkdir(exist_ok=True)
            if source.is_dir():
                publish(source, target)
            else:
                # Reserve the name exclusively, including on filesystems without hard links.
                with target.open("xb"):
                    pass
                try:
                    source.replace(target)
                except OSError:
                    target.unlink()
                    raise
    return len(pending)


def prompt_choice(label, options):
    choice = input(f"{label} ({'/'.join(options)}) [{options[0]}]: ").strip() or options[0]
    if choice not in options:
        raise ValueError(f"Invalid {label.lower()}: {choice}")
    return choice


def prompt_destination():
    home = Path.home()
    options = [home / ".agents/skills"]
    for location in (".claude/skills", ".pi/agent/skills", ".codex/skills", ".copilot/skills"):
        candidate = home / location
        if candidate.is_dir():
            options.append(candidate)
    for index, option in enumerate(options, 1):
        print(f"[{index}] {option}")
    choice = input("Destination (number or custom path) [1]: ").strip()
    if not choice:
        return options[0]
    if choice.isdecimal():
        if 1 <= int(choice) <= len(options):
            return options[int(choice) - 1]
        raise ValueError(f"Unknown destination number: {choice}")
    return Path(choice)


def resolve_names(refs, catalog):
    names = []
    for group in refs:
        for value in group.split(","):
            ref = value.strip().replace("\\", "/")
            name = ref.rsplit("/", 1)[-1]
            source = catalog.get(name)
            if source is None or ref not in (name, f"{source.parent.name}/{name}", f"skills/{source.parent.name}/{name}"):
                raise ValueError(f"Unknown skill: {value}")
            names.append(name)
    return names


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument("-a", "--all", action="store_true", help="install every skill")
    selection.add_argument("-k", "--skills", nargs="+", help="names or group/name paths, separated by commas or spaces")
    selection.add_argument("--list", action="store_true", help="list available skills by group")
    parser.add_argument("-d", "--destination", type=Path, help="host's skills directory outside the checkout")
    parser.add_argument("-f", "--format", choices=("folder", "skill", "zip"))
    parser.add_argument("-l", "--layout", choices=("flat", "group"))
    args = parser.parse_args(argv)
    try:
        catalog = discover()
        if not catalog:
            raise ValueError("No skills found in this checkout")
        records = [{"name": name, "path": f"{path.parent.name}/{name}"} for name, path in catalog.items()]
        if args.list:
            for record in records:
                print(record["path"])
            return 0
        interactive = not (args.skills or args.all)
        if interactive:
            refs = run_selector(build_tree(records), "Mathskill - Choose skills")
            if not refs:
                print("Selection cancelled.", file=sys.stderr)
                return 1
            names = resolve_names(refs, catalog)
        else:
            names = list(catalog) if args.all else resolve_names(args.skills, catalog)
        output_format = args.format or (prompt_choice("Format", ("folder", "skill", "zip")) if interactive else "folder")
        layout = args.layout or (prompt_choice("Layout", ("flat", "group")) if interactive else "flat")
        destination = args.destination
        if destination is None:
            if not interactive:
                parser.error("--destination is required with --all or --skills")
            destination = prompt_destination()
        count = install(catalog, names, destination, output_format, layout)
        print(f"Installed {count}, already current {len(names) - count}: {destination.expanduser().resolve()}")
        return 0
    except (OSError, ValueError, TerminalError, EOFError) as error:
        print(f"Install failed: {error}", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        return 130


if __name__ == "__main__":
    sys.exit(main())
