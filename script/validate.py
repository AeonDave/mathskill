#!/usr/bin/env python3
"""Check skill discovery, standalone resources, authorship and local documentation links."""

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml


ROOT = Path(__file__).resolve().parents[1]
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
LINK = re.compile(r"\[[^\]\n]*\]\((<[^>]+>|[^)\s]+)\)")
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
