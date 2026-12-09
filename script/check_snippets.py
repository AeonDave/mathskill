#!/usr/bin/env python3
"""Run the fenced Python examples of the skills and report every example that was not executed."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import textwrap


ROOT = Path(__file__).resolve().parents[1]
# Modules of script/requirements.txt. An example may rely on them, so their absence is a failure.
BASELINE = frozenset({"flint", "mpmath", "networkx", "numpy", "scipy", "sympy"})
FENCE = re.compile(r"(?ms)^( {0,3})(`{3,}|~{3,})([^\n`]*)\n(.*?)^ {0,3}\2[ \t]*$")
MISSING = re.compile(r"(?:ModuleNotFoundError|ImportError): No module named '([\w.]+)'")


@dataclass
class Result:
    path: Path
    line: int
    status: str  # "passed", "failed", "skipped" (optional module absent) or "not run"
    detail: str = ""


def blocks(path):
    """Yield (line of the opening fence, info words, source) for each fenced block."""
    text = path.read_text(encoding="utf-8")
    for match in FENCE.finditer(text):
        line = text.count("\n", 0, match.start()) + 1
        yield line, match[3].split(), textwrap.dedent(match[4])


def run(source, timeout, baseline):
    # A fresh interpreter in an empty directory: an example cannot lean on the checkout or on
    # names left behind by an earlier example.
    with tempfile.TemporaryDirectory() as work:
        script = Path(work) / "example.py"
        script.write_text(source, encoding="utf-8")
        try:
            done = subprocess.run([sys.executable, "-X", "utf8", script.name], cwd=work, timeout=timeout,
                                  capture_output=True, text=True, encoding="utf-8", errors="replace")
        except subprocess.TimeoutExpired:
            return "failed", f"no result after {timeout} s"
    if done.returncode == 0:
        return "passed", ""
    report = done.stderr.strip().splitlines() or [f"exit status {done.returncode}"]
    absent = MISSING.match(report[-1])
    if absent and absent[1].split(".")[0] not in baseline:
        return "skipped", f"missing {absent[1].split('.')[0]}"
    return "failed", report[-1]


def check(paths, timeout=120, baseline=BASELINE, jobs=1):
    found = []
    for path in paths:
        for line, info, source in blocks(path):
            runnable = info[:1] in (["python"], ["py"]) and "fragment" not in info[1:]
            found.append((Result(path, line, "not run", " ".join(info) or "no language"), source if runnable else None))

    def settle(entry):
        result, source = entry
        if source is not None:
            result.status, result.detail = run(source, timeout, baseline)
        return result

    with ThreadPoolExecutor(max_workers=jobs) as pool:
        return list(pool.map(settle, found))


def documents(targets):
    for target in targets:
        if target.is_dir():
            yield from sorted(target.rglob("*.md"))
        elif target.is_file():
            yield target
        else:
            raise FileNotFoundError(target)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", nargs="*", type=Path, default=[ROOT / "skills"],
                        help="Markdown files or directories (default: every skill)")
    parser.add_argument("--timeout", type=int, default=120, help="seconds allowed per example")
    parser.add_argument("--jobs", type=int, default=max(1, (os.cpu_count() or 2) // 2))
    args = parser.parse_args()
    try:
        results = check(list(documents(args.target)), args.timeout, jobs=args.jobs)
    except OSError as error:
        parser.exit(2, f"Cannot read {error}\n")

    def place(result):
        try:
            return f"{result.path.resolve().relative_to(ROOT).as_posix()}:{result.line}"
        except ValueError:
            return f"{result.path}:{result.line}"

    count = {status: sum(item.status == status for item in results)
             for status in ("passed", "failed", "skipped", "not run")}
    for item in results:
        if item.status == "failed":
            print(f"FAILED {place(item)}: {item.detail}", file=sys.stderr)
        elif item.status == "skipped":
            print(f"skipped {place(item)}: {item.detail}")
    # Blocks in other languages are counted, never claimed: they need their own tool to verify.
    print(", ".join(f"{number} {status}" for status, number in count.items()))
    return 1 if count["failed"] else 0


if __name__ == "__main__":
    sys.exit(main())
