import json
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from pathlib import Path


HELPER = Path(__file__).resolve().parents[1] / "proof_archive.py"


class ProofArchiveTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.work = Path(temporary.name)
        self.write("claim.txt", "For all x > 0, x + 1/x > 2.")
        self.write("draft.txt", "Multiplying by x gives (x-1)^2 > 0, since squares are positive.")
        self.write("finding.txt", "At x = 1 the hypotheses hold and the claimed strict inequality fails.")
        self.call("init", "claim.txt")

    def write(self, name, body):
        (self.work / name).write_text(body, encoding="utf-8")

    def call(self, *args, archive="work.sqlite", ok=True):
        result = subprocess.run(
            [sys.executable, "-B", str(HELPER), archive, *args],
            cwd=self.work, text=True, capture_output=True, timeout=30,
        )
        self.assertEqual(result.returncode == 0, ok, result.stderr)
        return result.stdout.strip()

    def test_repairs_and_changed_targets_cannot_inherit_a_review(self):
        draft = self.call("submit", "draft.txt")
        self.call("review", draft, "reviewer", "defect", "finding.txt")
        self.write("repair.txt", "Take x = 1. Then x + 1/x = 2, disproving the statement.")
        repair = self.call("submit", "repair.txt")
        self.assertEqual(json.loads(self.call("report", repair))["reviews"], [])
        self.assertEqual(json.loads(self.call("report", draft))["reviews"][0]["verdict"], "defect")

        self.write("other.txt", "For all x > 0, x + 1/x >= 2.")
        self.call("init", "other.txt", ok=False)
        self.call("init", "other.txt", archive="other.sqlite")
        self.assertNotEqual(draft, self.call("submit", "draft.txt", archive="other.sqlite"))
        self.call("review", draft, "reviewer", "defect", "finding.txt", archive="other.sqlite", ok=False)

    def test_concurrent_retries_and_retraction_preserve_the_history(self):
        def submit(_):
            return self.call("submit", "draft.txt")

        with ThreadPoolExecutor(4) as pool:
            versions = list(pool.map(submit, range(4)))
        self.assertEqual(len(set(versions)), 1)
        draft = versions[0]

        def review(_):
            return self.call("review", draft, "A", "supported", "draft.txt")

        with ThreadPoolExecutor(4) as pool:
            entries = list(pool.map(review, range(4)))
        self.assertEqual(len(set(entries)), 1)
        self.call("review", draft, "B", "defect", "finding.txt")
        withdrawn = self.call("review", draft, "A", "withdrawn", "finding.txt")
        report = json.loads(self.call("report", draft))
        self.assertEqual([entry["verdict"] for entry in report["reviews"]], ["supported", "defect", "withdrawn"])
        self.assertEqual(report["latest_by_reviewer"]["A"], int(withdrawn))

    def test_empty_evidence_and_unrelated_databases(self):
        revision = self.call("submit", "draft.txt")
        self.write("blank.txt", "  \n")
        self.call("review", revision, "A", "supported", "blank.txt", ok=False)
        self.assertEqual(json.loads(self.call("report", revision))["reviews"], [])
        with closing(sqlite3.connect(self.work / "other.sqlite")) as db, db:
            db.execute("CREATE TABLE unrelated (marker INTEGER)")
        self.call("init", "claim.txt", archive="other.sqlite", ok=False)
        with closing(sqlite3.connect(self.work / "other.sqlite")) as db:
            self.assertEqual(db.execute("SELECT name FROM sqlite_master").fetchall(), [("unrelated",)])
