#!/usr/bin/env python3
"""Check skill discovery, standalone resources, authorship, package shape and local documentation links."""

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml


ROOT = Path(__file__).resolve().parents[1]
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
LINK = re.compile(r"\[[^\]\n]*\]\((<[^>]+>|[^)\s]+)\)")
# AGENTS.md gives about 6 KB for an entry point and about 12 KB for a reference; allow a tenth more.
ENTRY_LIMIT = 6600
REFERENCE_LIMIT = 13200
GATE = re.compile(r"(?im)^#{1,6}[ \t]+(.*\b(?:authoriz\w*|permissions?|disclaimers?|legal|ethic\w*|misuse|"
                  r"rules of engagement|responsible use)\b.*?)[ \t]*$")
PRIVATE_PATH = re.compile(r"(?i)(?:\b[A-Z]:[\\/](?:Users|Sources)[\\/]|/mnt/[a-z]/Users/|/(?:Users|home)/[\w.-]+/)")


class MetadataLoader(yaml.SafeLoader):
    """Reject ambiguous metadata instead of silently taking the last value."""

    def construct_mapping(self, node, deep=False):
        result = super().construct_mapping(node, deep=deep)
        if len(result) != len(node.value):
            raise ValueError("duplicate YAML key")
        return result


def check_entry(path, names):
    content = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\n(.+?)\n---\n(.+)", content, re.DOTALL)
    if not match or not match[2].strip():
        return ["expected frontmatter and an instruction body"]
    try:
        fields = yaml.load(match[1], Loader=MetadataLoader)
    except (ValueError, yaml.YAMLError) as exc:
        return [f"invalid frontmatter: {exc}"]
    if not isinstance(fields, dict):
        return ["frontmatter must be a mapping"]
    issues = []
    name = fields.get("name")
    if not isinstance(name, str) or name != path.parent.name or len(name) > 64 or not NAME.fullmatch(name):
        issues.append("invalid skill name or directory mismatch")
    elif name in names:
        issues.append(f"duplicate skill name, also at {names[name]}")
    else:
        names[name] = path.relative_to(ROOT)
    description = fields.get("description")
    if not isinstance(description, str) or not description.strip() or len(description) > 1024:
        issues.append("expected a nonempty description of at most 1024 characters")
    metadata = fields.get("metadata")
    if fields.get("license") != "MIT" or not isinstance(metadata, dict) or metadata.get("author") != "AeonDave":
        issues.append("expected MIT license and AeonDave author")
    license_path = path.parent / "LICENSE"
    if not license_path.is_file() or license_path.read_text(encoding="utf-8") != (ROOT / "LICENSE").read_text(encoding="utf-8"):
        issues.append("standalone MIT notice missing or different from root LICENSE")
    return issues


def check_markdown(path, boundary):
    content = path.read_text(encoding="utf-8")
    issues = []
    if PRIVATE_PATH.search(content):
        issues.append("workstation-specific path")
    # Examples contain illustrative filenames and strings that look like Markdown.
    prose = re.sub(r"(?ms)^(`{3,}|~{3,})[^\n]*\n.*?^\1[ \t]*$", "", content)
    prose = re.sub(r"`[^`\n]+`", "", prose)
    for raw in LINK.findall(prose):
        link = urlsplit(raw.strip("<>"))
        if link.scheme or link.netloc or not link.path:
            continue
        target = (path.parent / unquote(link.path)).resolve()
        if not target.is_relative_to(boundary) or not target.exists():
            issues.append(f"missing link or link outside package: {raw}")
    return issues


def check_package(skill):
    """Check that the entry point routes to every reference and that no file outgrows a single context."""
    entry = skill / "SKILL.md"
    documents = [entry] + sorted((skill / "references").rglob("*.md"))
    text = {path: path.read_text(encoding="utf-8") for path in documents}
    routed = set()
    for raw in LINK.findall(text[entry]):
        link = urlsplit(raw.strip("<>"))
        if not link.scheme and not link.netloc and link.path:
            routed.add((skill / unquote(link.path)).resolve())
    issues = []
    for path in documents:
        name = path.relative_to(skill).as_posix()
        size = len(text[path].encode("utf-8"))
        limit = ENTRY_LIMIT if path == entry else REFERENCE_LIMIT
        if size > limit:
            issues.append(f"{name}: {size} bytes, over the {limit} allowed; split by the task that loads it")
        if path != entry and path.resolve() not in routed:
            issues.append(f"{name}: not linked from SKILL.md")
        # A skill carries knowledge; the agent and the project using it decide what is permitted.
        for heading in GATE.findall(text[path]):
            issues.append(f"{name}: section '{heading}' decides what the reader may do")
    return issues


def main():
    names = {}
    failures = []
    skills = ROOT / "skills"
    executable_suffixes = {".py", ".sh", ".ps1", ".js", ".mjs", ".bat", ".cmd"}
    for path in skills.rglob("*"):
        if path.is_file() and path.suffix.lower() in executable_suffixes:
            failures.append(f"{path.relative_to(ROOT)}: keep executable sources under script/")
    entries = sorted(skills.rglob("SKILL.md"))
    if not entries:
        failures.append("No skills discovered")
    for entry in entries:
        if len(entry.relative_to(skills).parts) != 3:
            failures.append(f"{entry.relative_to(ROOT)}: use skills/<group>/<name>/SKILL.md")
        for issue in check_entry(entry, names):
            failures.append(f"{entry.relative_to(ROOT)}: {issue}")
        for doc in entry.parent.rglob("*.md"):
            for issue in check_markdown(doc, entry.parent):
                failures.append(f"{doc.relative_to(ROOT)}: {issue}")
        for issue in check_package(entry.parent):
            failures.append(f"{entry.parent.relative_to(ROOT)}: {issue}")
    for doc in (ROOT / "AGENTS.md", ROOT / "README.md"):
        for issue in check_markdown(doc, ROOT):
            failures.append(f"{doc.name}: {issue}")
    if failures:
        print("\n".join(failures), file=sys.stderr)
        return 1
    print(f"{len(entries)} standalone skills verified.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
