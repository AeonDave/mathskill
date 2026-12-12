#!/usr/bin/env python3
"""Run the fenced examples of the skills and report every example that was not executed.

Python blocks always run. A block for another system (gp, gap, macaulay2 or m2, singular, sage, lean) runs
when its fence info is exactly the language word and the tool is on the search path; a fence with any extra
word (`gp output`, `sage fragment`) and a block whose tool is absent stay "not run", never "passed". In a
REPL transcript (`gap>`, `sage:`, `? ` prompts) only the prompted input runs; pasted output is ignored.
Foreign blocks are checked for running without error, not for matching any output written in them.
"""

import argparse
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
import os
from pathlib import Path
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import textwrap


ROOT = Path(__file__).resolve().parents[1]
# Modules of script/requirements.txt. An example may rely on them, so their absence is a failure.
BASELINE = frozenset({
    "cvxpy", "flint", "mpmath", "networkx", "numpy", "ortools", "osqp", "pysat", "scipy", "sympy", "yaml", "z3",
})
FENCE = re.compile(r"(?ms)^( {0,3})(`{3,}|~{3,})([^\n`]*)\n(.*?)^ {0,3}\2[ \t]*$")
MISSING = re.compile(r"(?:ModuleNotFoundError|ImportError): No module named '([\w.]+)'")


@dataclass(frozen=True)
class Tool:
    binary: str
    suffix: str
    arguments: tuple  # "{file}" stands for the example file
    epilogue: str = ""  # appended so that the tool exits instead of waiting for input
    error: re.Pattern = None  # a line the tool prints for an error even when its exit status is 0
    prompt: re.Pattern = None  # marks a transcript: only prompted lines are input
    continuation: re.Pattern = None


TOOLS = {
    # gp reports an error with "  *** message" and still exits 0; warnings ("  *** fn: Warning: ...") and
    # the "at top-level" context lines are not the message. parisizemax lets the stack grow past 8 MB.
    "gp": Tool("gp", ".gp", ("-q", "-f", "-D", "parisizemax=1G", "{file}"), "\nquit\n",
               re.compile(r"^\s*\*\*\* (?!\s)(?!.*\bWarning:)"), re.compile(r"^\? ")),
    # Without --quitonbreak an error opens a break loop that reads the rest of the input.
    "gap": Tool("gap", ".g", ("-q", "--quitonbreak", "{file}"), "\nQUIT;\n",
                re.compile(r"^Error, "), re.compile(r"^gap> ?"), re.compile(r"^> ?")),
    "macaulay2": Tool("M2", ".m2", ("--stop", "{file}"), "\nexit 0\n", re.compile(r"error:"),
                      re.compile(r"^i\d+ : ")),
    # Singular prints "   ? message" and continues with exit status 0.
    "singular": Tool("Singular", ".sing", ("-q", "{file}"), "\nquit;\n", re.compile(r"^\s*\? ")),
    "sage": Tool("sage", ".sage", ("{file}",), prompt=re.compile(r"^sage: ?"),
                 continuation=re.compile(r"^\.\.\.\.: ?")),
    # Run inside the project given by --lean-project; a block without imports is read against Mathlib.
    "lean": Tool("lake", ".lean", ("env", "lean", "{file}"), error=re.compile(r"\berror:")),
}
ALIASES = {"m2": "macaulay2"}


@dataclass(frozen=True)
class Backend:
    language: str
    tool: Tool
    executable: str
    project: Path = None  # working directory of a Lean run


@dataclass
class Result:
    path: Path
    line: int
    status: str  # "passed", "failed", "skipped" (optional module absent) or "not run"
    detail: str = ""
    language: str = ""


def blocks(path):
    """Yield (line of the opening fence, info words, source) for each fenced block."""
    text = path.read_text(encoding="utf-8")
    for match in FENCE.finditer(text):
        line = text.count("\n", 0, match.start()) + 1
        yield line, match[3].split(), textwrap.dedent(match[4])


def canonical(word):
    word = word.lower()
    word = ALIASES.get(word, word)
    return word if word in TOOLS else None


def find_backends(names=None, lean_project=None, path=None):
    """Map each foreign language to a runnable Backend or to the reason its blocks stay not run."""
    chosen = None
    if names is not None:
        chosen = {canonical(name) for name in names}
        if None in chosen:
            unknown = [name for name in names if canonical(name) is None]
            raise ValueError(f"unknown backend {', '.join(unknown)}; known: {', '.join([*TOOLS, *ALIASES])}")
    found = {}
    for language, tool in TOOLS.items():
        executable = shutil.which(tool.binary, path=path)
        if chosen is not None and language not in chosen:
            found[language] = f"{language} not selected"
        elif executable is None:
            found[language] = f"{language} not found"
        elif language == "lean" and lean_project is None:
            found[language] = "lean needs --lean-project"
        else:
            project = Path(lean_project).resolve() if language == "lean" else None
            found[language] = Backend(language, tool, executable, project)
    return found


def execute(command, cwd, timeout, *, env=None):
    """Return (exit status, stdout, stderr), or None when the run outlasts the timeout.

    Output goes to files and the whole process tree is killed on timeout: tools such as sage and M2 are
    wrapper scripts whose children would otherwise keep a pipe open after the wrapper dies.
    """
    group = ({"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP} if os.name == "nt"
             else {"start_new_session": True})
    with tempfile.TemporaryFile() as out, tempfile.TemporaryFile() as err:
        process = subprocess.Popen(command, cwd=cwd, env=env, stdin=subprocess.DEVNULL, stdout=out, stderr=err, **group)
        try:
            status = process.wait(timeout)
        except subprocess.TimeoutExpired:
            if os.name == "nt":
                subprocess.run(["taskkill", "/F", "/T", "/PID", str(process.pid)], capture_output=True)
            else:
                try:
                    os.killpg(process.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
            process.wait()
            return None
        out.seek(0)
        err.seek(0)
        return (status, out.read().decode("utf-8", "replace"), err.read().decode("utf-8", "replace"))


def run(source, timeout, baseline):
    # A fresh interpreter in an empty directory: an example cannot lean on the checkout or on
    # names left behind by an earlier example.
    with tempfile.TemporaryDirectory() as work:
        script = Path(work) / "example.py"
        script.write_text(source, encoding="utf-8")
        # Optimization strips the assertions that check the mathematics. Preserve backend paths.
        env = os.environ.copy()
        env.pop("PYTHONOPTIMIZE", None)
        done = execute([sys.executable, "-X", "utf8", script.name], work, timeout, env=env)
    if done is None:
        return "failed", f"no result after {timeout} s"
    status, _, stderr = done
    if status == 0:
        return "passed", ""
    report = stderr.strip().splitlines() or [f"exit status {status}"]
    absent = MISSING.match(report[-1])
    if absent and absent[1].split(".")[0] not in baseline:
        return "skipped", f"missing {absent[1].split('.')[0]}"
    return "failed", report[-1]


def program(source, backend):
    """The file a tool reads: the input lines of a transcript, completed so that the tool exits."""
    tool = backend.tool
    lines = source.splitlines()
    if tool.prompt and any(tool.prompt.match(line) for line in lines):
        kept, inside = [], False
        for line in lines:
            prompted = tool.prompt.match(line)
            continued = inside and tool.continuation and tool.continuation.match(line)
            if prompted or continued:
                kept.append(line[(prompted or continued).end():])
            inside = bool(prompted or continued)
        lines = kept
    if backend.language == "lean" and not any(line.startswith("import ") for line in lines):
        lines.insert(0, "import Mathlib")
    return "\n".join(lines) + "\n" + tool.epilogue


def run_foreign(source, backend, timeout):
    tool = backend.tool
    with tempfile.TemporaryDirectory() as work:
        example = Path(work) / f"example{tool.suffix}"
        example.write_text(program(source, backend), encoding="utf-8")
        arguments = [str(example) if item == "{file}" else item for item in tool.arguments]
        done = execute([backend.executable, *arguments], backend.project or work, timeout)
    if done is None:
        return "failed", f"no result after {timeout} s"
    status, stdout, stderr = done
    printed = [line.strip() for line in stderr.splitlines() + stdout.splitlines()]
    marked = [index for index, line in enumerate(printed) if tool.error and tool.error.search(line)]
    if status == 0 and not marked:
        return "passed", ""
    if marked:
        # Lean puts a long message on the line after "error:".
        first = printed[marked[0]]
        if first.endswith(":") and marked[0] + 1 < len(printed):
            first += " " + printed[marked[0] + 1]
        return "failed", first
    report = [line for line in printed if line]
    return "failed", report[-1] if report else f"exit status {status}"


def check(paths, timeout=120, baseline=BASELINE, jobs=1, backends=None):
    """Settle every fenced block. Foreign blocks run only through a Backend in `backends`."""
    backends = backends or {}
    found = []
    for path in paths:
        for line, info, source in blocks(path):
            language = "python" if info[:1] in (["python"], ["py"]) else canonical(info[0]) if info else None
            result = Result(path, line, "not run", " ".join(info) or "no language", language or "")
            task = None
            if language == "python" and "fragment" not in info[1:]:
                task = (run, source, timeout, baseline)
            elif language and len(info) == 1:
                backend = backends.get(language, f"{language} not selected")
                if isinstance(backend, Backend):
                    task = (run_foreign, source, backend, timeout)
                else:
                    result.detail = backend
            found.append((result, task))

    def settle(entry):
        result, task = entry
        if task is not None:
            result.status, result.detail = task[0](*task[1:])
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
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("target", nargs="*", type=Path, default=[ROOT / "skills"],
                        help="Markdown files or directories (default: every skill)")
    parser.add_argument("--timeout", type=int, default=120, help="seconds allowed per example")
    parser.add_argument("--jobs", type=int, default=max(1, (os.cpu_count() or 2) // 2))
    parser.add_argument("--backends", help="comma-separated foreign languages to run, from "
                        f"{', '.join([*TOOLS, *ALIASES])}; empty runs none (default: every tool found on PATH)")
    parser.add_argument("--lean-project", type=Path, help="Lake project with Mathlib in which lean blocks run")
    args = parser.parse_args()
    names = None if args.backends is None else [name for name in args.backends.split(",") if name.strip()]
    try:
        backends = find_backends(names and [name.strip() for name in names], args.lean_project)
    except ValueError as error:
        parser.error(str(error))
    try:
        results = check(list(documents(args.target)), args.timeout, jobs=args.jobs, backends=backends)
    except OSError as error:
        parser.exit(2, f"Cannot read {error}\n")

    def place(result):
        try:
            return f"{result.path.resolve().relative_to(ROOT).as_posix()}:{result.line}"
        except ValueError:
            return f"{result.path}:{result.line}"

    statuses = ("passed", "failed", "skipped", "not run")
    count = {status: sum(item.status == status for item in results) for status in statuses}
    for item in results:
        if item.status == "failed":
            print(f"FAILED {place(item)}: {item.detail}", file=sys.stderr)
        elif item.status == "skipped":
            print(f"skipped {place(item)}: {item.detail}")
    # A block that did not run is counted, never claimed.
    print(", ".join(f"{number} {status}" for status, number in count.items()))
    for language in TOOLS:
        mine = [item for item in results if item.language == language]
        if mine:
            reasons = sorted({item.detail for item in mine if item.status == "not run"})
            print(f"  {language}: " + ", ".join(f"{sum(item.status == status for item in mine)} {status}"
                                                for status in ("passed", "failed", "not run"))
                  + (f" ({'; '.join(reasons)})" if reasons else ""))
    return 1 if count["failed"] else 0


if __name__ == "__main__":
    sys.exit(main())
