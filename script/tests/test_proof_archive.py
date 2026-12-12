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
        self.helper = HELPER
        self.write("claim.txt", "For all x > 0, x + 1/x > 2.")
        self.write("draft.txt", "Multiplying by x gives (x-1)^2 > 0, since squares are positive.")
        self.write("finding.txt", "At x = 1 the hypotheses hold and the claimed strict inequality fails.\nEND OF REVIEW\n")
        self.write("support.txt", "Each step reconstructed; (x-1)^2 > 0 needs x != 1, checked.\nEND OF REVIEW\n")
        self.call("init", "claim.txt")

    def write(self, name, body):
        (self.work / name).write_text(body, encoding="utf-8")

    def call(self, *args, archive="work.sqlite", ok=True):
        result = subprocess.run(
            [sys.executable, "-B", str(self.helper), archive, *args],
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
            return self.call("review", draft, "A", "supported", "support.txt")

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

    def verdict(self, archive="work.sqlite"):
        report = json.loads(self.call("report", archive=archive))
        return report["verdict"], report["reason"]

    def test_settled_needs_two_distinct_reviewers_of_the_newest_candidate(self):
        self.assertEqual(self.verdict()[0], "OPEN")
        draft = self.call("submit", "draft.txt")
        self.call("review", draft, "referee-A", "supported", "support.txt")
        self.write("again.txt", "Rechecked the same steps a second time.\nEND OF REVIEW\n")
        self.call("review", draft, "Referee-A ", "supported", "again.txt")
        verdict, reason = self.verdict()
        self.assertEqual(verdict, "OPEN")
        self.assertIn("1 distinct", reason)
        self.call("review", draft, "referee-B", "supported", "support.txt")
        self.assertEqual(self.verdict()[0], "SETTLED")
        report = json.loads(self.call("report"))
        self.assertEqual(report["newest"], draft)

        self.write("repair.txt", "Restrict to x != 1; then (x-1)^2 > 0.")
        repair = self.call("submit", "repair.txt")
        verdict, reason = self.verdict()
        self.assertEqual(verdict, "OPEN")
        self.assertIn(repair[:12], reason)
        self.call("submit", "draft.txt")  # resubmitting old text does not make it newest
        self.assertEqual(json.loads(self.call("report"))["newest"], repair)

    def test_a_defect_blocks_until_its_author_withdraws_it(self):
        draft = self.call("submit", "draft.txt")
        for reviewer in ("A", "B"):
            self.call("review", draft, reviewer, "supported", "support.txt")
        self.call("review", draft, "C", "defect", "finding.txt")
        verdict, reason = self.verdict()
        self.assertEqual(verdict, "OPEN")
        self.assertIn("C", reason)
        self.call("review", draft, "C", "supported", "support.txt")
        self.assertEqual(self.verdict()[0], "OPEN")
        self.call("review", draft, "A", "withdrawn", "finding.txt")
        self.assertEqual(self.verdict()[0], "OPEN")
        self.call("review", draft, "C", "withdrawn", "finding.txt")
        self.call("review", draft, "C", "supported", "support.txt")
        self.call("review", draft, "A", "supported", "support.txt")
        self.assertEqual(self.verdict(), ("SETTLED", "supported by A, B, C; no unwithdrawn defect"))

    def test_truncated_review_is_rejected(self):
        draft = self.call("submit", "draft.txt")
        self.write("cut.txt", "Each step reconstructed; (x-1)^2 > 0 needs")
        result = subprocess.run(
            [sys.executable, "-B", str(HELPER), "work.sqlite", "review", draft, "A", "supported", "cut.txt"],
            cwd=self.work, text=True, capture_output=True, timeout=30,
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn("END OF REVIEW", result.stderr)
        self.write("bare.txt", "END OF REVIEW\n")
        self.call("review", draft, "A", "supported", "bare.txt", ok=False)
        self.assertEqual(json.loads(self.call("report", draft))["reviews"], [])

    def test_archives_written_before_the_sentinel_still_open(self):
        draft = self.call("submit", "draft.txt")
        with closing(sqlite3.connect(self.work / "work.sqlite")) as db, db:
            for reviewer in ("A", "B"):
                db.execute("INSERT INTO review (draft_id, reviewer, verdict, finding) VALUES (?, ?, ?, ?)",
                           (draft, reviewer, "supported", "Looks fine."))
        report = json.loads(self.call("report", draft))
        self.assertEqual(len(report["reviews"]), 2)
        verdict, reason = self.verdict()
        self.assertEqual(verdict, "OPEN")
        self.assertIn("without the end sentinel", reason)

    def settle(self, archive):
        draft = self.call("submit", "draft.txt", archive=archive)
        for reviewer in ("A", "B"):
            self.call("review", draft, reviewer, "supported", "support.txt", archive=archive)

    def test_a_reviewer_can_reopen_a_withdrawn_defect_under_an_alias(self):
        self.settle("work.sqlite")
        draft = self.call("submit", "draft.txt")
        self.call("review", draft, "Straße", "defect", "finding.txt")
        self.call("review", draft, "STRASSE", "withdrawn", "finding.txt")
        self.assertEqual(self.verdict()[0], "SETTLED")
        seq = self.call("review", draft, "Straße", "defect", "finding.txt")
        self.assertEqual(self.verdict()[0], "OPEN")
        self.assertEqual(self.call("review", draft, "strasse", "defect", "finding.txt"), seq)
        current = json.loads(self.call("report", draft))["latest_by_reviewer"]
        self.assertEqual(current, {"A": 1, "B": 2, "Straße": 5})

    def test_circular_implications_cannot_settle_a_claim(self):
        destination = self.work / "export"
        subprocess.run([sys.executable, HELPER.with_name("export_skills.py"), destination, "math-proof-siege"],
                       cwd=self.work, check=True, capture_output=True)
        self.helper = destination / "math-proof-siege" / "script" / "proof_archive.py"
        # Both implications are valid. k=1 refutes both conclusions.
        a = "Every positive integer k has even square."
        b = "Every positive integer k is even."
        for name, claim, proof in (("a", a, "By B, write k = 2m. Then k^2 = 4m^2."),
                                   ("b", b, "By A, k^2 is even. An odd k would have odd square.")):
            self.write(name + ".txt", claim)
            self.write("draft.txt", proof)
            self.call("init", name + ".txt", archive=name)
            self.settle(name)
        self.call("depends", "b", archive="a")
        self.call("depends", "a", archive="b", ok=False)
        self.assertEqual(json.loads(self.call("report", archive="b"))["depends_on"], [])

        # A cycle can predate validation or appear when a missing archive is restored.
        (self.work / "a").rename(self.work / "original")
        self.call("init", "a.txt", archive="a")
        self.call("depends", "a", archive="b")
        (self.work / "a").rename(self.work / "other")
        (self.work / "original").rename(self.work / "a")
        for args in (("report",), ("impact", "b")):
            result = json.loads(self.call(*args, archive="a"))
            self.assertEqual(result["verdict"], "OPEN")
            chain = result["dependency_cycle"]
            self.assertEqual(set(chain), {a, b})
            self.assertEqual(chain[0], chain[-1])
            self.assertIn(b, result["conditional_on"])

    def test_all_branches_blocked_by_cycles_but_not_their_independent_premises(self):
        for name in "abcdefg":
            self.write(name + ".txt", name)
            self.call("init", name + ".txt", archive=name)
            self.settle(name)
        # f uses two independent branches. The g premise is shared and has its own proof.
        edges = [("f", "a"), ("f", "d"), ("a", "b"), ("b", "c"), ("d", "e"), ("a", "g"), ("d", "g")]
        for name, used in edges:
            self.call("depends", used, archive=name)
        for name, used in [("c", "a"), ("e", "d")]:
            (self.work / used).rename(self.work / "saved")
            self.call("init", used + ".txt", archive=used)
            self.call("depends", used, archive=name)
            (self.work / used).rename(self.work / (used + "-other"))
            (self.work / "saved").rename(self.work / used)
            edges.append((name, used))
        result = json.loads(self.call("report", archive="f"))
        self.assertEqual(result["verdict"], "OPEN")
        chain = result["dependency_cycle"]
        self.assertEqual(chain[0], chain[-1])
        self.assertTrue(all(edge in edges for edge in zip(chain, chain[1:])))
        self.assertCountEqual(result["conditional_on"], list("abcde"))

    def test_shared_lemma_is_not_a_cycle_and_a_second_copy_cannot_hide_a_gap(self):
        for name in ("left", "right", "shared", "copy"):
            self.write("statement.txt", "Shared" if name == "copy" else name.title())
            self.call("init", "statement.txt", archive=name)
            if name != "copy":
                self.settle(name)
        for name in ("left", "right"):
            self.call("depends", "shared", archive=name)
            self.call("depends", name)
        self.settle("work.sqlite")
        result = json.loads(self.call("report"))
        self.assertEqual(result["verdict"], "SETTLED")
        self.assertEqual(result["dependency_cycle"], [])
        self.assertEqual(result["conditional_on"], [])
        self.assertEqual(len(result["depends_on"]), 3)
        self.call("depends", "copy", archive="right")
        result = json.loads(self.call("report"))
        self.assertEqual(result["conditional_on"], ["Shared"])
        self.assertEqual(len(result["depends_on"]), 4)

        # A scan must identify both archives even if their statement is identical.
        self.write("left.txt", "Left")
        self.call("init", "left.txt", archive="second")
        self.call("depends", "shared", archive="second")
        scan = json.loads(self.call("impact", "left", "second", "work.sqlite", archive="shared"))
        self.assertEqual([x["archive"] for x in scan["dependents"]], ["left", "second", "work.sqlite"])

    def test_depends_and_impact_propagate_conditional_support(self):
        for name, text in (("lemma", "Lemma: (x-1)^2 >= 0."), ("main", "Theorem: x + 1/x >= 2 for x > 0."),
                           ("cor", "Corollary: x^2 + 1 >= 2x."), ("other", "Unrelated: 2 is prime.")):
            self.write(f"{name}.txt", text)
            self.call("init", f"{name}.txt", archive=f"{name}.sqlite")
        self.call("depends", "main.sqlite", archive="cor.sqlite")
        self.call("depends", "lemma.sqlite", archive="main.sqlite")
        self.call("depends", "lemma.sqlite", archive="main.sqlite")  # idempotent
        self.call("depends", "main.sqlite", archive="main.sqlite", ok=False)
        self.call("depends", "nothing.sqlite", archive="main.sqlite", ok=False)

        impact = json.loads(self.call("impact", "main.sqlite", "cor.sqlite", "other.sqlite", archive="lemma.sqlite"))
        self.assertEqual(impact["verdict"], "OPEN")
        self.assertEqual([(item["archive"], item["via"]) for item in impact["dependents"]],
                         [("main.sqlite", []), ("cor.sqlite", ["main.sqlite"])])

        self.settle("cor.sqlite")
        report = json.loads(self.call("report", archive="cor.sqlite"))
        self.assertEqual(report["verdict"], "SETTLED")
        self.assertEqual(sorted(report["conditional_on"]), sorted(["Lemma: (x-1)^2 >= 0.",
                                                                  "Theorem: x + 1/x >= 2 for x > 0."]))
        self.settle("main.sqlite")
        self.settle("lemma.sqlite")
        report = json.loads(self.call("report", archive="cor.sqlite"))
        self.assertEqual(report["conditional_on"], [])
        self.assertEqual(report["depends_on"][0]["verdict"], "SETTLED")
        self.assertEqual(json.loads(self.call("impact", "cor.sqlite", archive="other.sqlite"))["dependents"], [])
