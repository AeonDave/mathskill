#!/usr/bin/env python3
"""Build a trusted LaTeX source into a checked PDF, natively or through WSL when Windows has no TeX engine."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import time


ENGINES = ("pdflatex", "lualatex", "xelatex")
FLAGS = ["-no-shell-escape", "-halt-on-error", "-interaction=nonstopmode", "-file-line-error"]
LATEXMK_MODE = {"pdflatex": "-pdf", "lualatex": "-pdflua", "xelatex": "-pdfxe"}
TOOLS = ("latexmk",) + ENGINES + ("bibtex", "biber")
INSTALL = ("Install TeX Live (https://tug.org/texlive/; Debian/Ubuntu: apt install texlive-latex-extra "
           "texlive-bibtex-extra latexmk biber) or MiKTeX; on Windows, TeX Live inside WSL also works.")
WSL_STARTUP = 120  # seconds allowed on top of --timeout for WSL to start and Python to load
# Files a pass writes that the next pass does not read; they may differ between identical passes.
VOLATILE = {".log", ".pdf", ".blg", ".fls", ".fdb_latexmk", ".gz", ".xdv"}

ERROR = re.compile(r'^"?((?:[A-Za-z]:)?[^:"\n]*\.[A-Za-z0-9]+)"?:(\d+): (.*)$', re.M)
BANG = re.compile(r"^! (.*)$", re.M)
REFERENCE = re.compile(r"Reference [`']([^']+)' on page \d+ undefined")
CITATION = re.compile(r"Citation [`']([^']+)'(?: on page \d+)? undefined")
DUPLICATE = re.compile(r"Label [`']([^']+)' multiply defined")
OVERFULL = re.compile(r"^Overfull \\hbox \((\d+(?:\.\d+)?)pt too wide\)", re.M)
MISSING = re.compile(r"Missing character: There is no (.+?) in font (.+?)!")
PAGES = re.compile(r"Output written on .*\((\d+) pages?, \d+ bytes\)")
# Requests only: hyperref loads rerunfilecheck, whose banner says "Rerun checks" in every log.
RERUN = re.compile(r"Rerun to get|Rerun LaTeX|Label\(s\) may have changed|Please \(re\)run|Please rerun"
                   r"|rerunfilecheck Warning")
BIBTEX_WARNING = re.compile(r"^Warning--(.*)$", re.M)
BIBTEX_ERROR = re.compile(r"^(.*---line \d+ of file .*|I couldn't open .*|I found no .*)$", re.M)
BIBER = re.compile(r"\b(WARN|ERROR) - (.*)$", re.M)
UNICODE_FONTS = re.compile(r"\\usepackage\s*(?:\[[^\]]*\])?\s*\{[^}]*\b(?:fontspec|unicode-math)\b")


def unique(items):
    return list(dict.fromkeys(items))


def parse_log(text, overfull=5.0):
    """Diagnostics of one engine pass; `rerun` tells whether the log asks for another pass."""
    found = [(m.start(), {"file": m[1], "line": int(m[2]), "message": m[3].strip()}) for m in ERROR.finditer(text)]
    found += [(m.start(), {"file": None, "line": None, "message": m[1].strip()}) for m in BANG.finditer(text)]
    errors = []
    for _, error in sorted(found, key=lambda pair: pair[0]):
        # halt-on-error appends "==> Fatal error occurred" to the real error.
        if error not in errors and not error["message"].startswith("==> Fatal error"):
            errors.append(error)
    wide = [float(width) for width in OVERFULL.findall(text) if float(width) > overfull]
    pages = PAGES.findall(text)
    return {
        "errors": errors,
        "undefined_references": unique(REFERENCE.findall(text)),
        "undefined_citations": unique(CITATION.findall(text)),
        "duplicate_labels": unique(DUPLICATE.findall(text)),
        "overfull": {"count": len(wide), "worst_pt": max(wide, default=0.0)},
        "missing_characters": unique(f"{char} in font {font}" for char, font in MISSING.findall(text)),
        "pages": int(pages[-1]) if pages else None,
        "rerun": bool(RERUN.search(text)),
    }


def parse_blg(text):
    """(warnings, errors) of a BibTeX or Biber log."""
    warnings = BIBTEX_WARNING.findall(text) + [message for kind, message in BIBER.findall(text) if kind == "WARN"]
    errors = BIBTEX_ERROR.findall(text) + [message for kind, message in BIBER.findall(text) if kind == "ERROR"]
    return unique(item.strip() for item in warnings), unique(item.strip() for item in errors)


def wsl_path(path):
    text = str(path).replace("\\", "/")
    share = re.match(r"(?i)^//(?:wsl\$|wsl\.localhost)/[^/]+(/.*)?$", text)
    if share:
        return share[1] or "/"
    drive = re.match(r"^([A-Za-z]):(/.*)?$", text)
    if not drive:
        raise ValueError(f"cannot translate {path} for WSL: give an absolute path on a drive")
    return f"/mnt/{drive[1].lower()}{drive[2] or ''}"


def windows_path(path):
    drive = re.match(r"^/mnt/([a-z])(/.*)?$", path or "")
    if not drive:
        return path
    return f"{drive[1].upper()}:" + ((drive[2] or "").replace("/", "\\") or "\\")


def bib_tool(build, stem, requested):
    if requested == "none":
        return None
    if requested != "auto":
        return requested
    aux = build / f"{stem}.aux"
    if aux.is_file() and "\\bibdata{" in aux.read_text(encoding="utf-8", errors="replace"):
        return "bibtex"
    return "biber" if (build / f"{stem}.bcf").is_file() else None


def bib_inputs(build, stem, tool):
    """Fingerprint of what the bibliography tool reads: rerun it only when this changes."""
    digest = hashlib.sha256()
    if tool == "biber":
        bcf = build / f"{stem}.bcf"
        digest.update(bcf.read_bytes() if bcf.is_file() else b"")
    else:
        for aux in sorted(build.rglob("*.aux")):
            for line in aux.read_text(encoding="utf-8", errors="replace").splitlines():
                if line.startswith(("\\citation", "\\bibdata", "\\bibstyle")):
                    digest.update(line.encode("utf-8") + b"\n")
    return digest.hexdigest()


def snapshot(build):
    return {path.relative_to(build).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
            for path in build.rglob("*") if path.is_file() and path.suffix not in VOLATILE}


def engine_command(engine, source):
    return [engine, *FLAGS, str(source)]


def latexmk_command(latexmk, engine, source, bib, max_passes):
    # -norc: an rc file could re-enable shell escape or change the engine.
    return [latexmk, "-norc", LATEXMK_MODE[engine], *FLAGS, "-bibtex-" if bib == "none" else "-bibtex",
            "-e", f"$max_repeat={max_passes}", str(source)]


def bib_command(tool, stem):
    return [tool, stem]


def run(command, cwd, env, deadline):
    remaining = deadline - time.monotonic()
    if remaining <= 0:
        raise subprocess.TimeoutExpired(command, 0)
    return subprocess.run(command, cwd=cwd, env=env, stdin=subprocess.DEVNULL, capture_output=True,
                          timeout=remaining)


def probe_wsl():
    """Names of the tools found inside the default WSL distribution."""
    wsl = shutil.which("wsl")
    if not wsl:
        return set()
    names = ("python3",) + TOOLS
    script = f"for t in {' '.join(names)}; do command -v $t >/dev/null 2>&1 && echo $t; done"
    try:
        done = subprocess.run([wsl, "--exec", "sh", "-c", script], stdin=subprocess.DEVNULL,
                              capture_output=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired):
        return set()
    return set(done.stdout.decode("utf-8", "replace").split()) & set(names)


def locate(engine, wsl, which=shutil.which, probe=None, windows=None):
    """("native", {tool: path}), ("wsl", {tool: name}) or (None, what is missing and what to install)."""
    windows = os.name == "nt" if windows is None else windows
    wanted = ENGINES if engine == "auto" else (engine,)
    names = " or ".join(wanted)
    if wsl != "always":
        tools = {name: which(name) for name in TOOLS if which(name)}
        if any(name in tools for name in wanted):
            return "native", tools
        if wsl == "never" or not windows:
            return None, f"no {names} on PATH. {INSTALL}"
    elif not windows:
        return None, "--wsl always works only on Windows."
    found = (probe or probe_wsl)()
    if not any(name in found for name in wanted):
        return None, f"no {names} on PATH or in WSL. {INSTALL}"
    if "python3" not in found:
        return None, "WSL has TeX but no python3: install it there (apt install python3)."
    return "wsl", {name: name for name in found}


def choose_engine(requested, available, text):
    if requested != "auto":
        return requested
    order = ("lualatex", "xelatex", "pdflatex") if UNICODE_FONTS.search(text) else ENGINES
    return next(name for name in order if name in available)


def mirror(source_dir, build, limit=200):
    # \include{dir/x} writes dir/x.aux relative to the build directory, which must then exist.
    made = 0
    for top, dirs, _ in os.walk(source_dir):
        dirs[:] = sorted(name for name in dirs if not name.startswith("."))
        for name in dirs:
            if made >= limit:
                return
            (build / Path(top).relative_to(source_dir) / name).mkdir(parents=True, exist_ok=True)
            made += 1


def publish(data, destination):
    """Replace destination only by a complete file."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    handle, temporary = tempfile.mkstemp(dir=destination.parent, prefix=f".{destination.name}.", suffix=".tmp")
    try:
        with os.fdopen(handle, "wb") as out:
            out.write(data)
            out.flush()
            os.fsync(out.fileno())
        os.replace(temporary, destination)
    except BaseException:
        if os.path.exists(temporary):
            os.unlink(temporary)
        raise


def blank_report():
    return {"ok": False, "pdf": None, "log": None, "host": "native", "engine": None, "bib": "none", "passes": 0,
            "pages": None, "errors": [], "undefined_references": [], "undefined_citations": [],
            "duplicate_labels": [], "overfull": {"count": 0, "worst_pt": 0.0}, "missing_characters": [],
            "bib_warnings": []}


def read(path):
    return path.read_text(encoding="utf-8", errors="replace") if path.is_file() else ""


def build(args, tools, source, output):
    deadline = time.monotonic() + args.timeout
    engine = choose_engine(args.engine, tools, read(source))
    stem = source.stem
    report = blank_report()
    report["engine"] = engine
    failures, transcript = [], []
    env = dict(os.environ, max_print_line="1000")
    for variable in ("TEXINPUTS", "BIBINPUTS", "BSTINPUTS"):
        # The trailing separator left by an unset variable keeps the default search path.
        env[variable] = os.pathsep.join([".", str(source.parent), os.environ.get(variable, "")])

    with tempfile.TemporaryDirectory(prefix="tex-build-") as work:
        work = Path(work)
        mirror(source.parent, work)
        log = work / f"{stem}.log"

        def bibliography(tool):
            if tool not in tools:
                failures.append(f"{tool} is needed for the bibliography but was not found: install {tool}")
                return
            done = run(bib_command(tools[tool], stem), work, env, deadline)
            blg = read(work / f"{stem}.blg")
            transcript.append(f"===== {tool} {stem}.blg =====\n{blg or done.stdout.decode('utf-8', 'replace')}")
            warnings, errors = parse_blg(blg)
            report["bib_warnings"] = warnings
            failures.extend(f"{tool}: {message}" for message in errors)
            if done.returncode >= (2 if tool == "bibtex" else 1) and not errors:
                failures.append(f"{tool} exited with status {done.returncode}")

        try:
            if "latexmk" in tools:
                done = run(latexmk_command(tools["latexmk"], engine, source, args.bib, args.max_passes),
                           work, env, deadline)
                output_text = done.stdout.decode("utf-8", "replace")
                transcript.append(f"===== latexmk output =====\n{output_text}")
                report["passes"] = len(re.findall(r"Run number \d+ of rule '(?:pdf|lua|xe)?latex", output_text))
                tool = bib_tool(work, stem, args.bib)
                report["bib"] = tool or "none"
                if tool:
                    warnings, errors = parse_blg(read(work / f"{stem}.blg"))
                    report["bib_warnings"] = warnings
                    failures.extend(f"{tool}: {message}" for message in errors)
                if done.returncode:
                    failures.append(f"latexmk exited with status {done.returncode}")
            else:
                tool, fingerprint, before = None, None, snapshot(work)
                for number in range(1, args.max_passes + 1):
                    done = run(engine_command(tools[engine], source), work, env, deadline)
                    report["passes"] = number
                    if done.returncode:
                        failures.append(f"{engine} exited with status {done.returncode}")
                        if not log.is_file():
                            failures.append(done.stdout.decode("utf-8", "replace").strip()[-2000:])
                        break
                    after = snapshot(work)
                    settled = after == before and not parse_log(read(log))["rerun"]
                    if number == 1:
                        tool = bib_tool(work, stem, args.bib)
                        report["bib"] = tool or "none"
                    if tool and bib_inputs(work, stem, tool) != fingerprint:
                        fingerprint = bib_inputs(work, stem, tool)
                        bibliography(tool)
                        settled = False
                    if settled:
                        break
                    before = snapshot(work)
                else:
                    print(f"note: auxiliary files still changing after {args.max_passes} passes", file=sys.stderr)
        except subprocess.TimeoutExpired:
            failures.append(f"no result within --timeout {args.timeout} s")
        except OSError as error:
            failures.append(f"cannot run the TeX tools: {error}")

        text = read(log)
        parsed = parse_log(text, args.overfull)
        parsed.pop("rerun")
        report.update(parsed)
        if failures and report["errors"]:
            # The engine status line repeats what the log already says.
            failures = [item for item in failures if " exited with status " not in item]
        report["errors"] += [{"file": None, "line": None, "message": item} for item in failures if item]
        pdf = work / f"{stem}.pdf"
        if not report["errors"] and not pdf.is_file():
            report["errors"].append({"file": None, "line": None, "message": "no PDF produced (empty document?)"})
        strict = report["undefined_references"] or report["undefined_citations"] or report["duplicate_labels"]
        build_log = output.with_suffix(".build.log")
        if not report["errors"] and (args.draft or not strict):
            try:
                publish(pdf.read_bytes(), output)
                report["ok"], report["pdf"] = True, str(output)
            except OSError as error:
                report["errors"].append({"file": None, "line": None, "message": f"cannot write {output}: {error}"})
        if args.keep_build:
            shutil.copytree(work, args.keep_build, dirs_exist_ok=True)
        publish("\n".join([text] + transcript).encode("utf-8"), build_log)
        report["log"] = str(build_log)
    return report


def summary(report, threshold):
    status = "OK" if report["ok"] else "FAILED"
    tools = report["engine"] + ("" if report["bib"] == "none" else f"+{report['bib']}")
    pages = "" if report["pages"] is None else f"{report['pages']} page{'' if report['pages'] == 1 else 's'}, "
    lines = [f"{status}: {report['pdf'] or 'no PDF published'} ({pages}{tools}, {report['passes']} pass{'' if report['passes'] == 1 else 'es'}, "
             f"{report['host']})"]
    for error in report["errors"]:
        place = f"{error['file']}:{error['line']}: " if error["file"] else ""
        lines.append(f"error: {place}{error['message']}")
    for key in ("undefined_references", "undefined_citations", "duplicate_labels", "missing_characters",
                "bib_warnings"):
        if report[key]:
            lines.append(f"{key.replace('_', ' ')}: {', '.join(report[key])}")
    if report["overfull"]["count"]:
        lines.append(f"overfull hboxes over {threshold:g}pt: {report['overfull']['count']} "
                     f"(worst {report['overfull']['worst_pt']:g}pt)")
    lines.append(f"log: {report['log']}")
    return "\n".join(lines)


def wsl_command(args, wsl, script):
    command = [wsl, "--exec", "python3", wsl_path(script), wsl_path(args.source)]
    if args.output:
        command += ["-o", wsl_path(args.output)]
    if args.keep_build:
        command += ["--keep-build", wsl_path(args.keep_build)]
    command += ["--engine", args.engine, "--bib", args.bib, "--max-passes", str(args.max_passes),
                "--timeout", str(args.timeout), "--overfull", str(args.overfull), "--wsl", "never", "--json"]
    return command + (["--draft"] if args.draft else [])


def rerun_in_wsl(args, wsl):
    # wsl --exec runs python3 without a shell, so no path is reparsed; the inner call always answers in JSON
    # and its paths are translated back before printing.
    try:
        done = subprocess.run(wsl_command(args, wsl, Path(__file__).resolve()), stdin=subprocess.DEVNULL,
                              capture_output=True, timeout=args.timeout + WSL_STARTUP)
    except subprocess.TimeoutExpired:
        print(f"WSL build gave no result within {args.timeout + WSL_STARTUP} s", file=sys.stderr)
        return 1
    output, errors = (stream.decode("utf-8", "replace") for stream in (done.stdout, done.stderr))
    try:
        report = json.loads(output)
    except ValueError:
        sys.stdout.write(output)
        sys.stderr.write(errors)
        return done.returncode
    sys.stderr.write(errors)
    report.update(host="wsl", pdf=windows_path(report["pdf"]), log=windows_path(report["log"]))
    for error in report["errors"]:
        error["file"] = windows_path(error["file"])
    print(json.dumps(report) if args.json else summary(report, args.overfull))
    return done.returncode


def parser():
    result = argparse.ArgumentParser(description=__doc__)
    result.add_argument("source", help="the .tex file")
    result.add_argument("-o", "--output", help="PDF to publish (default: next to the source)")
    result.add_argument("--engine", choices=("auto",) + ENGINES, default="auto")
    result.add_argument("--bib", choices=("auto", "bibtex", "biber", "none"), default="auto")
    result.add_argument("--max-passes", type=int, default=6)
    result.add_argument("--timeout", type=int, default=180, help="seconds for the whole build")
    result.add_argument("--keep-build", help="copy the auxiliary files (.aux, .bbl, ...) to this directory")
    result.add_argument("--wsl", choices=("auto", "always", "never"), default="auto")
    result.add_argument("--draft", action="store_true", help="publish despite undefined or duplicate labels")
    result.add_argument("--overfull", type=float, default=5.0, help="report overfull hboxes wider than this (pt)")
    result.add_argument("--json", action="store_true", help="print one JSON object")
    return result


def main(argv=None, which=shutil.which, probe=None):
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="backslashreplace")
    args = parser().parse_args(argv)
    source = Path(args.source).resolve()
    if not source.is_file():
        print(f"Source not found: {source}", file=sys.stderr)
        return 2
    if args.max_passes < 1 or args.timeout < 1:
        print("--max-passes and --timeout must be positive", file=sys.stderr)
        return 2
    host, tools = locate(args.engine, args.wsl, which, probe)
    if host is None:
        print(f"No TeX engine reachable: {tools}", file=sys.stderr)
        return 2
    output = Path(args.output).resolve() if args.output else source.with_suffix(".pdf")
    args.source, args.output = str(source), str(output)
    if args.keep_build:
        args.keep_build = str(Path(args.keep_build).resolve())
    if host == "wsl":
        return rerun_in_wsl(args, which("wsl") or "wsl")
    if args.bib in ("bibtex", "biber") and args.bib not in tools and "latexmk" not in tools:
        print(f"--bib {args.bib} requested but {args.bib} is not on PATH: install it", file=sys.stderr)
        return 2
    report = build(args, tools, source, output)
    print(json.dumps(report) if args.json else summary(report, args.overfull))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
