import importlib.util
import os
import subprocess
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path
from unittest.mock import patch


SCRIPT = Path(__file__).resolve().parents[1] / "check_snippets.py"
spec = importlib.util.spec_from_file_location("check_snippets", SCRIPT)
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)

DOCUMENT = textwrap.dedent("""\
    # Example

    ```python
    assert 2 + 2 == 4
    ```

    - An indented example belongs to its list item.

      ```python
      total = sum(range(4))
      assert total == 6
      ```

    ```python
    import module_absent_from_every_environment
    ```

    ```python fragment
    solver.add(constraint)
    ```

    ```sh
    exit 3
    ```
    """)
REFUTED = "\n```python\nassert 2 + 2 == 5, 'refuted'\n```\n"


class SnippetCheckTests(unittest.TestCase):
    def write(self, work, text):
        path = Path(work) / "reference.md"
        path.write_text(text, encoding="utf-8")
        return path

    def test_a_refuted_example_fails_and_unexecuted_ones_are_not_reported_as_passed(self):
        with tempfile.TemporaryDirectory() as work:
            results = checker.check([self.write(work, DOCUMENT + REFUTED)])
            self.assertEqual([(item.line, item.status) for item in results], [
                (3, "passed"), (9, "passed"), (14, "skipped"), (18, "not run"), (22, "not run"),
                (26, "failed"),
            ])
            self.assertEqual(results[2].detail, "missing module_absent_from_every_environment")
            self.assertIn("refuted", results[5].detail)

    def test_a_missing_baseline_module_fails_instead_of_skipping(self):
        with tempfile.TemporaryDirectory() as work:
            path = self.write(work, DOCUMENT)
            results = checker.check([path], baseline={"module_absent_from_every_environment"})
            self.assertEqual(results[2].status, "failed")

    def test_requirements_cannot_be_skipped_as_optional_imports(self):
        names = {"python-flint": "flint", "python-sat": "pysat", "pyyaml": "yaml", "z3-solver": "z3"}
        requirements = SCRIPT.with_name("requirements.txt").read_text(encoding="utf-8").lower().splitlines()
        for package in requirements:
            with self.subTest(package=package):
                self.assertIn(names.get(package, package), checker.BASELINE)

    def test_environment_cannot_disable_mathematical_assertions(self):
        with patch.dict(os.environ, {"PYTHONOPTIMIZE": "1"}), tempfile.TemporaryDirectory() as work:
            result, = checker.check([self.write(work, REFUTED)])
            self.assertEqual(result.status, "failed")
            self.assertIn("refuted", result.detail)
            self.assertEqual(os.environ["PYTHONOPTIMIZE"], "1")

    def test_exit_status_follows_the_examples(self):
        with tempfile.TemporaryDirectory() as work:
            path = self.write(work, DOCUMENT)
            clean = subprocess.run([sys.executable, SCRIPT, path], capture_output=True, text=True)
            self.assertEqual(clean.returncode, 0, clean.stderr)
            self.assertIn("2 passed, 0 failed, 1 skipped, 2 not run", clean.stdout)
            path.write_text(DOCUMENT + REFUTED, encoding="utf-8")
            broken = subprocess.run([sys.executable, SCRIPT, path], capture_output=True, text=True)
            self.assertEqual(broken.returncode, 1)
            self.assertIn("reference.md:26", broken.stderr)

    def test_an_example_that_does_not_finish_fails(self):
        with tempfile.TemporaryDirectory() as work:
            path = self.write(work, "```python\nwhile True:\n    pass\n```\n")
            results = checker.check([path], timeout=2)
            self.assertEqual((results[0].status, results[0].detail), ("failed", "no result after 2 s"))


# A stand-in for every computer algebra system: it reads the file named by its last argument and
# reacts to markers in it, so the tests need no real tool.
FAKE_TOOL = textwrap.dedent("""\
    import os, sys, time
    tool = os.path.splitext(os.path.basename(sys.argv[1]))[0]
    text = open(sys.argv[-1], encoding="utf-8").read()
    if "OUTPUT" in text:
        sys.exit("pasted output was executed")
    if "SLEEP" in text:
        time.sleep(60)
    if tool == "lake" and not (os.path.exists("lakefile.toml") and text.startswith("import Mathlib")):
        sys.exit("lean ran outside its project or without Mathlib")
    if tool == "M2" and text.split()[-2:] != ["exit", "0"]:
        sys.exit("Macaulay2 input does not end in exit 0")
    if "FAIL_EXIT" in text:
        print("Traceback: boom", file=sys.stderr)
        sys.exit(3)
    if "WARN" in text:
        print("  *** primecert: Warning: increasing stack size to 16000000.", file=sys.stderr)
    if "FAIL_SPLIT" in text:
        print("f.lean:2:35: error:\\nFound a counter-example!")
    if "FAIL_MARK" in text:
        print({"gp": "  *** foo: oops.", "gap": "Error, oops", "Singular": "   ? oops",
               "M2": "f.m2:1:1:(3): error: oops", "lake": "f.lean:1:0: error: oops"}[tool])
    """)


class ForeignBlockTests(unittest.TestCase):
    """Blocks for other systems run through their tool when it is on the search path."""

    def setUp(self):
        self.work = tempfile.TemporaryDirectory()
        self.root = Path(self.work.name)
        self.bin = self.root / "bin"
        self.bin.mkdir()
        (self.bin / "fake_tool.py").write_text(FAKE_TOOL, encoding="utf-8")

    def tearDown(self):
        self.work.cleanup()

    def install(self, *tools):
        for tool in tools:
            if os.name == "nt":
                launcher = self.bin / f"{tool}.cmd"
                launcher.write_text(f'@"{sys.executable}" "{self.bin / "fake_tool.py"}" "%~f0" %*\n', encoding="utf-8")
            else:
                launcher = self.bin / tool
                launcher.write_text(f'#!/bin/sh\nexec "{sys.executable}" "{self.bin / "fake_tool.py"}" "$0" "$@"\n',
                                    encoding="utf-8")
                launcher.chmod(0o755)

    def run_check(self, text, names=None, lean_project=None, timeout=60):
        path = self.root / "reference.md"
        path.write_text(text, encoding="utf-8")
        backends = checker.find_backends(names, lean_project, path=str(self.bin))
        return checker.check([path], timeout=timeout, backends=backends)

    def test_a_tool_failure_is_caught_by_exit_status_or_by_its_error_marker(self):
        self.install("gp", "gap", "Singular", "M2")
        text = ("```gp\nprint(1)\n```\n\n```gp\nFAIL_MARK\n```\n\n```gap\nFAIL_EXIT\n```\n\n"
                "```singular\nFAIL_MARK\n```\n\n```macaulay2\nFAIL_MARK\n```\n\n```m2\n1+1\n```\n\n"
                "```gp\nWARN\n```\n")
        results = self.run_check(text)
        self.assertEqual([item.status for item in results],
                         ["passed", "failed", "failed", "failed", "failed", "passed", "passed"])
        self.assertEqual(results[1].detail, "*** foo: oops.")
        self.assertIn("boom", results[2].detail)
        self.assertEqual(results[3].detail, "? oops")
        self.assertIn("error: oops", results[4].detail)

    def test_output_and_qualified_fences_never_run(self):
        self.install("gp", "gap", "sage")
        text = ("```text\nOUTPUT\n```\n\n```gp output\nOUTPUT\n```\n\n```sage fragment\nOUTPUT\n```\n\n"
                "```gap\ngap> Size(G);\n60 OUTPUT\ngap> List([1,2],\n> x -> x);\n[ 1, 2 ] OUTPUT\n```\n\n"
                "```sage\nsage: factor(6)\n2 * 3 OUTPUT\nsage: for i in [1]:\n....:     print(i)\n1 OUTPUT\n```\n\n"
                "```gp\n? 1+1\n2 OUTPUT\n```\n")
        results = self.run_check(text)
        self.assertEqual([item.status for item in results],
                         ["not run", "not run", "not run", "passed", "passed", "passed"])

    def test_an_absent_or_deselected_tool_leaves_its_blocks_not_run(self):
        self.install("gp")
        text = "```gp\nFAIL_MARK\n```\n\n```gap\nFAIL_MARK\n```\n"
        results = self.run_check(text, names=["gap"])
        self.assertEqual([(item.status, item.detail) for item in results],
                         [("not run", "gp not selected"), ("not run", "gap not found")])
        with self.assertRaises(ValueError):
            checker.find_backends(["maple"], path=str(self.bin))

    def test_lean_runs_inside_the_given_project_with_mathlib_imported(self):
        self.install("lake")
        project = self.root / "leanproj"
        project.mkdir()
        (project / "lakefile.toml").write_text("", encoding="utf-8")
        text = ("```lean\nexample : 1 = 1 := rfl\n```\n\n```lean\nimport Mathlib\nFAIL_MARK\n```\n\n"
                "```lean\nFAIL_SPLIT\n```\n")
        self.assertEqual({(item.status, item.detail) for item in self.run_check(text)},
                         {("not run", "lean needs --lean-project")})
        results = self.run_check(text, lean_project=project)
        self.assertEqual([(item.status, item.detail) for item in results],
                         [("passed", ""), ("failed", "f.lean:1:0: error: oops"),
                          ("failed", "f.lean:2:35: error: Found a counter-example!")])

    def test_a_tool_that_does_not_finish_fails(self):
        self.install("gp")
        results = self.run_check("```gp\nSLEEP\n```\n", timeout=2)
        self.assertEqual((results[0].status, results[0].detail), ("failed", "no result after 2 s"))

    def test_the_command_line_selects_backends_and_counts_each_language(self):
        self.install("gp", "gap")
        path = self.root / "reference.md"
        path.write_text("```gp\nprint(1)\n```\n\n```gap\nFAIL_MARK\n```\n", encoding="utf-8")
        env = dict(os.environ, PATH=str(self.bin) + os.pathsep + os.environ.get("PATH", ""))
        chosen = subprocess.run([sys.executable, SCRIPT, "--backends", "gp", path], capture_output=True,
                                text=True, env=env)
        self.assertEqual(chosen.returncode, 0, chosen.stderr)
        self.assertIn("1 passed, 0 failed, 0 skipped, 1 not run", chosen.stdout)
        self.assertIn("gp: 1 passed", chosen.stdout)
        every = subprocess.run([sys.executable, SCRIPT, path], capture_output=True, text=True, env=env)
        self.assertEqual(every.returncode, 1)
        self.assertIn("reference.md:5: Error, oops", every.stderr)
        unknown = subprocess.run([sys.executable, SCRIPT, "--backends", "maple", path], capture_output=True,
                                 text=True, env=env)
        self.assertEqual(unknown.returncode, 2)


if __name__ == "__main__":
    unittest.main()
