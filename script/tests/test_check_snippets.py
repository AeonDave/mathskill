import importlib.util
import subprocess
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path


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


if __name__ == "__main__":
    unittest.main()
