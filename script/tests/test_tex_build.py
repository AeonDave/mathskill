import contextlib
import importlib.util
import io
import json
import subprocess
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path
from unittest import mock


SCRIPT = Path(__file__).resolve().parents[1] / "tex_build.py"
spec = importlib.util.spec_from_file_location("tex_build", SCRIPT)
builder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(builder)

KEYS = {"ok", "pdf", "log", "host", "engine", "bib", "passes", "pages", "errors", "undefined_references",
        "undefined_citations", "duplicate_labels", "overfull", "missing_characters", "bib_warnings"}
LOG = textwrap.dedent("""\
    This is pdfTeX, Version 3.141592653-2.6-1.40.25 (TeX Live 2023/Debian) (preloaded format=pdflatex)
    LaTeX Warning: Reference `thm:main' on page 1 undefined on input line 12.
    LaTeX Warning: Citation `knuth84' on page 1 undefined on input line 14.
    Package natbib Warning: Citation `lamport94' on page 2 undefined on input line 20.
    LaTeX Warning: Label `eq:one' multiply defined.
    Overfull \\hbox (12.3pt too wide) in paragraph at lines 30--31
    Overfull \\hbox (2.0pt too wide) in paragraph at lines 40--41
    Overfull \\hbox (7.5pt too wide) detected at line 50
    Missing character: There is no ^^c3 in font cmr10!
    Missing character: There is no ^^c3 in font cmr10!
    LaTeX Warning: Label(s) may have changed. Rerun to get cross-references right.
    Output written on paper.pdf (3 pages, 123456 bytes).
    """)


class LogParsingTests(unittest.TestCase):
    def test_references_and_citations_are_kept_apart(self):
        report = builder.parse_log(LOG)
        self.assertEqual(report["undefined_references"], ["thm:main"])
        self.assertEqual(report["undefined_citations"], ["knuth84", "lamport94"])
        self.assertEqual(report["duplicate_labels"], ["eq:one"])

    def test_overfull_boxes_count_only_above_the_threshold(self):
        self.assertEqual(builder.parse_log(LOG, overfull=5)["overfull"], {"count": 2, "worst_pt": 12.3})
        self.assertEqual(builder.parse_log(LOG, overfull=20)["overfull"], {"count": 0, "worst_pt": 0.0})

    def test_missing_characters_pages_and_rerun_request(self):
        report = builder.parse_log(LOG)
        self.assertEqual(report["missing_characters"], ["^^c3 in font cmr10"])
        self.assertEqual(report["pages"], 3)
        self.assertTrue(report["rerun"])
        single = builder.parse_log("Output written on /tmp/a b/x.pdf (1 page, 999 bytes).\n")
        self.assertEqual((single["pages"], single["rerun"]), (1, False))

    def test_package_banners_that_mention_rerun_do_not_ask_for_a_pass(self):
        # hyperref loads rerunfilecheck, whose banner and info lines appear in every settled log.
        settled = ("Package: rerunfilecheck 2022-07-10 v1.10 Rerun checks for auxiliary files (HO)\n"
                   "Package uniquecounter Info: New unique counter `rerunfilecheck' on input line 2\n"
                   "Package rerunfilecheck Info: File `paper.out' has not changed.\n")
        self.assertFalse(builder.parse_log(settled)["rerun"])
        for request in ("Package rerunfilecheck Warning: File `paper.out' has changed.\n"
                        "(rerunfilecheck)                Rerun to get outlines right\n",
                        "LaTeX Warning: Label(s) may have changed. Rerun to get cross-references right.\n",
                        "Package biblatex Warning: Please (re)run Biber on the file:\n",
                        "Package longtable Warning: Table widths have changed. Rerun LaTeX.\n"):
            self.assertTrue(builder.parse_log(request)["rerun"], request)

    def test_errors_carry_file_and_line(self):
        log = ("/mnt/d/My Papers/paper.tex:17: Undefined control sequence.\n"
               "l.17 \\foo\n"
               "! Emergency stop.\n"
               "/mnt/d/My Papers/paper.tex:17:  ==> Fatal error occurred, no output PDF file produced!\n"
               "Package hyperref Warning: Token not allowed on input line 3.\n")
        self.assertEqual(builder.parse_log(log)["errors"], [
            {"file": "/mnt/d/My Papers/paper.tex", "line": 17, "message": "Undefined control sequence."},
            {"file": None, "line": None, "message": "Emergency stop."},
        ])

    def test_bibliography_logs(self):
        bibtex = ("Warning--I didn't find a database entry for \"ghost\"\n"
                  "I was expecting a `,' or a `}'---line 5 of file refs.bib\n"
                  "(There was 1 error message)\n")
        self.assertEqual(builder.parse_blg(bibtex), (
            ["I didn't find a database entry for \"ghost\""],
            ["I was expecting a `,' or a `}'---line 5 of file refs.bib"]))
        biber = ("[1] Utils.pm:410> WARN - Duplicate entry key 'a'\n"
                 "[2] Biber.pm:120> ERROR - Cannot find 'refs.bib'!\n")
        self.assertEqual(builder.parse_blg(biber), (["Duplicate entry key 'a'"], ["Cannot find 'refs.bib'!"]))


class PathTests(unittest.TestCase):
    def test_windows_paths_translate_to_wsl(self):
        self.assertEqual(builder.wsl_path(r"D:\x\y.tex"), "/mnt/d/x/y.tex")
        self.assertEqual(builder.wsl_path("C:\\"), "/mnt/c/")
        self.assertEqual(builder.wsl_path("E:"), "/mnt/e")
        self.assertEqual(builder.wsl_path(r"D:\My Papers\draft one.tex"), "/mnt/d/My Papers/draft one.tex")
        self.assertEqual(builder.wsl_path("d:/x/y.tex"), "/mnt/d/x/y.tex")
        self.assertEqual(builder.wsl_path(r"\\wsl$\Ubuntu\home\u\p.tex"), "/home/u/p.tex")
        with self.assertRaises(ValueError):
            builder.wsl_path(r"relative\p.tex")

    def test_wsl_paths_translate_back(self):
        self.assertEqual(builder.windows_path("/mnt/d/My Papers/a.pdf"), r"D:\My Papers\a.pdf")
        self.assertEqual(builder.windows_path("/mnt/c"), "C:\\")
        self.assertEqual(builder.windows_path("/tmp/x.tex"), "/tmp/x.tex")


class BibliographyChoiceTests(unittest.TestCase):
    def test_tool_follows_the_auxiliary_files(self):
        with tempfile.TemporaryDirectory() as work:
            build = Path(work)
            (build / "paper.aux").write_text("\\relax\n\\citation{a}\n", encoding="utf-8")
            self.assertIsNone(builder.bib_tool(build, "paper", "auto"))
            (build / "paper.aux").write_text("\\citation{a}\n\\bibstyle{plain}\n\\bibdata{refs}\n", encoding="utf-8")
            self.assertEqual(builder.bib_tool(build, "paper", "auto"), "bibtex")
            (build / "paper.bcf").write_text("<bcf:controlfile/>", encoding="utf-8")
            # biblatex with backend=bibtex writes \bibdata; with biber it writes only the .bcf.
            self.assertEqual(builder.bib_tool(build, "paper", "auto"), "bibtex")
            (build / "paper.aux").write_text("\\abx@aux@cite{0}{a}\n", encoding="utf-8")
            self.assertEqual(builder.bib_tool(build, "paper", "auto"), "biber")
            self.assertIsNone(builder.bib_tool(build, "paper", "none"))
            self.assertEqual(builder.bib_tool(build, "paper", "bibtex"), "bibtex")


class CommandTests(unittest.TestCase):
    def test_engine_and_latexmk_commands_forbid_shell_escape(self):
        engine = builder.engine_command("/usr/bin/lualatex", "/src/paper.tex")
        self.assertEqual(engine, ["/usr/bin/lualatex", "-no-shell-escape", "-halt-on-error",
                                  "-interaction=nonstopmode", "-file-line-error", "/src/paper.tex"])
        latexmk = builder.latexmk_command("latexmk", "xelatex", "/src/paper.tex", "none", 4)
        self.assertEqual(latexmk[0], "latexmk")
        for flag in ("-pdfxe", "-norc", "-bibtex-", "-no-shell-escape", "-halt-on-error",
                     "-interaction=nonstopmode", "-file-line-error"):
            self.assertIn(flag, latexmk)
        self.assertEqual(latexmk[-1], "/src/paper.tex")
        self.assertIn("-pdf", builder.latexmk_command("latexmk", "pdflatex", "p.tex", "auto", 6))
        for command in (engine, latexmk):
            self.assertFalse(any("shell-escape" in item and "no-shell" not in item for item in command))

    def test_bibliography_commands(self):
        self.assertEqual(builder.bib_command("/usr/bin/biber", "paper"), ["/usr/bin/biber", "paper"])
        self.assertEqual(builder.bib_command("bibtex", "paper"), ["bibtex", "paper"])

    def test_children_get_empty_stdin_a_timeout_and_no_shell(self):
        done = subprocess.CompletedProcess([], 0, b"", b"")
        with mock.patch.object(builder.subprocess, "run", return_value=done) as run, \
                mock.patch.object(builder.time, "monotonic", return_value=1000.0):
            # A frozen clock: (t + 30) - t can round above 30 for a large real t.
            builder.run(["pdflatex", "x.tex"], cwd=".", env={}, deadline=1030.0)
        options = run.call_args.kwargs
        self.assertIs(options["stdin"], subprocess.DEVNULL)
        self.assertTrue(0 < options["timeout"] <= 30)
        self.assertFalse(options.get("shell", False))

    def test_wsl_rerun_forwards_translated_options(self):
        args = builder.parser().parse_args([r"D:\My Papers\p.tex", "-o", r"D:\out\p.pdf", "--draft",
                                            "--keep-build", r"C:\keep", "--engine", "lualatex", "--wsl", "always",
                                            "--overfull", "3"])
        command = builder.wsl_command(args, "wsl.exe", r"D:\repo\script\tex_build.py")
        self.assertEqual(command[:4], ["wsl.exe", "--exec", "python3", "/mnt/d/repo/script/tex_build.py"])
        self.assertIn("/mnt/d/My Papers/p.tex", command)
        joined = " ".join(command)
        for fragment in ("-o /mnt/d/out/p.pdf", "--keep-build /mnt/c/keep", "--engine lualatex",
                         "--wsl never", "--overfull 3.0", "--draft", "--json"):
            self.assertIn(fragment, joined)
        self.assertNotIn("always", command)


class EngineDiscoveryTests(unittest.TestCase):
    def test_native_wsl_or_nothing(self):
        native = builder.locate("auto", "auto", which=lambda name: "/bin/" + name, probe=lambda: set(), windows=True)
        self.assertEqual(native[0], "native")
        wsl = builder.locate("auto", "auto", which=lambda name: None, probe=lambda: {"python3", "pdflatex"},
                             windows=True)
        self.assertEqual(wsl[0], "wsl")
        never = builder.locate("auto", "never", which=lambda name: None, probe=lambda: {"python3", "pdflatex"},
                               windows=True)
        self.assertIsNone(never[0])
        forced = builder.locate("auto", "always", which=lambda name: "/bin/" + name,
                                probe=lambda: {"python3", "pdflatex"}, windows=True)
        self.assertEqual(forced[0], "wsl")
        no_python = builder.locate("auto", "auto", which=lambda name: None, probe=lambda: {"pdflatex"}, windows=True)
        self.assertIsNone(no_python[0])
        self.assertIn("python3", no_python[1])

    def test_no_engine_exits_2_and_says_what_to_install(self):
        with tempfile.TemporaryDirectory() as work:
            source = Path(work) / "paper.tex"
            source.write_text("\\documentclass{article}\\begin{document}x\\end{document}\n", encoding="utf-8")
            stderr = io.StringIO()
            with contextlib.redirect_stderr(stderr), contextlib.redirect_stdout(io.StringIO()):
                status = builder.main([str(source)], which=lambda name: None, probe=lambda: set())
            self.assertEqual(status, 2)
            self.assertIn("TeX Live", stderr.getvalue())
            self.assertEqual(sorted(item.name for item in Path(work).iterdir()), ["paper.tex"])

    def test_missing_source_is_a_usage_error(self):
        stderr = io.StringIO()
        with contextlib.redirect_stderr(stderr):
            status = builder.main(["/nonexistent/paper.tex"], which=lambda name: None, probe=lambda: set())
        self.assertEqual(status, 2)


PAPER = textwrap.dedent(r"""
    \documentclass{amsart}
    \newtheorem{theorem}{Theorem}
    \title{A test}
    \author{Nobody}
    \begin{document}
    \maketitle
    \begin{theorem}\label{thm:main}
    Every finite integral domain is a field.
    \end{theorem}
    \newpage
    Theorem~\ref{thm:main} is classical~\cite{knuth84}. MISSINGREF
    \bibliographystyle{plain}
    \bibliography{refs}
    \end{document}
    """)
BIB = "@book{knuth84, author={Donald E. Knuth}, title={The {\\TeX}book}, publisher={Addison-Wesley}, year={1984}}\n"


class IntegrationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.host, cls.reason = builder.locate("auto", "auto")

    def setUp(self):
        if self.host is None:
            self.skipTest(f"no TeX engine reachable: {self.reason}")
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.work = Path(work.name) / "paper dir"
        self.work.mkdir()
        (self.work / "refs.bib").write_text(BIB, encoding="utf-8")

    def build(self, body, *options, name="paper"):
        source = self.work / f"{name}.tex"
        source.write_text(body, encoding="utf-8")
        done = subprocess.run([sys.executable, str(SCRIPT), str(source), "--json", *options],
                              stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding="utf-8",
                              timeout=600)
        return done, source.with_suffix(".pdf")

    def test_paper_builds_with_reference_and_citation(self):
        done, pdf = self.build(PAPER.replace("MISSINGREF", ""))
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        report = json.loads(done.stdout)
        self.assertEqual(set(report), KEYS)
        self.assertEqual(pdf.read_bytes()[:5], b"%PDF-")
        self.assertEqual((report["ok"], report["pages"], report["bib"]), (True, 2, "bibtex"))
        self.assertEqual(report["undefined_references"] + report["undefined_citations"], [])
        self.assertEqual(Path(report["pdf"]).resolve(), pdf.resolve())
        self.assertTrue((self.work / "paper.build.log").is_file())
        self.assertEqual(sorted(item.name for item in self.work.iterdir()),
                         ["paper.build.log", "paper.pdf", "paper.tex", "refs.bib"])

    def test_undefined_reference_is_strict_unless_draft(self):
        body = PAPER.replace("MISSINGREF", r"See~\ref{nowhere}.")
        pdf = self.work / "paper.pdf"
        pdf.write_bytes(b"%PDF-1.5 previous build")
        done, _ = self.build(body)
        self.assertEqual(done.returncode, 1, done.stdout + done.stderr)
        self.assertEqual(json.loads(done.stdout)["undefined_references"], ["nowhere"])
        self.assertIsNone(json.loads(done.stdout)["pdf"])
        self.assertEqual(pdf.read_bytes(), b"%PDF-1.5 previous build")
        draft, _ = self.build(body, "--draft")
        self.assertEqual(draft.returncode, 0, draft.stdout + draft.stderr)
        self.assertEqual(json.loads(draft.stdout)["undefined_references"], ["nowhere"])
        self.assertEqual(pdf.read_bytes()[:5], b"%PDF-")
        self.assertNotEqual(pdf.read_bytes(), b"%PDF-1.5 previous build")

    def test_tex_error_reports_file_and_line(self):
        body = "\\documentclass{article}\n\\begin{document}\nfine\n\\undefinedmacro\n\\end{document}\n"
        source = self.work / "broken.tex"
        source.write_text(body, encoding="utf-8")
        done = subprocess.run([sys.executable, str(SCRIPT), str(source)], stdin=subprocess.DEVNULL,
                              capture_output=True, text=True, encoding="utf-8", timeout=600)
        self.assertEqual(done.returncode, 1, done.stdout + done.stderr)
        self.assertIn("broken.tex:4: Undefined control sequence", done.stdout)
        self.assertFalse((self.work / "broken.pdf").exists())
        report = json.loads(self.build(body, name="broken")[0].stdout)
        self.assertEqual(report["errors"][0]["line"], 4)
        self.assertTrue(report["errors"][0]["file"].endswith("broken.tex"))


if __name__ == "__main__":
    unittest.main()
