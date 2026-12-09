import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from script.check_map import check


class DependencyMapTests(unittest.TestCase):
    def test_viewer_rejects_another_name_for_the_source_file(self):
        helper = Path(__file__).resolve().parents[1] / "check_map.py"
        with tempfile.TemporaryDirectory() as work:
            source = Path(work) / "map.json"
            original = b'{"target":"a","claims":{"a":{"status":"premise","statement":"A"}}}'
            source.write_bytes(original)
            viewer = Path(work) / "map.html"
            viewer.hardlink_to(source)
            result = subprocess.run([sys.executable, helper, source, "--html", viewer], capture_output=True)
            self.assertEqual(source.read_bytes(), original)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(b"different", result.stderr)

    def test_missing_prerequisite_and_circular_justification(self):
        lemma = {"status": "lemma", "statement": "A", "needs": {"b": "Use B here."}}
        data = {"target": "a", "claims": {"a": lemma}}
        with self.assertRaisesRegex(ValueError, "a: 'b' must name a claim"):
            check(data)
        data["claims"]["b"] = {"status": "lemma", "statement": "B", "needs": {"a": "Use A here."}}
        with self.assertRaisesRegex(ValueError, "dependency cycle"):
            check(data)
