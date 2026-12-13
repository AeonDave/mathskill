import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1]
SKILL = "math-lean-formalization"


class LeanTargets(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.root = Path(work.name)
        self.tool = SCRIPT / "lean_targets.py"
        self.path = self.root / "Challenges" / "Nested" / "main.json"
        self.path.parent.mkdir(parents=True)
        self.config = dict(challenge_module="Challenge", solution_module="Proof.Entry",
                           theorem_names=["Research.lower", "Research.lower_aux"],
                           permitted_axioms=["propext", "Classical.choice"])
        self.save()

    def save(self, **changes):
        self.path.write_text(json.dumps({**self.config, **changes}), encoding="utf-8")

    def cli(self, *args, error=False):
        isolated = [] if "--manifest" in args else ["-I"]  # PyYAML may be in the user site
        result = subprocess.run([sys.executable, *isolated, self.tool, *args],
                                cwd=self.root, capture_output=True, text=True)
        if error:
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(result.stdout, "")
            self.assertNotIn("Traceback", result.stderr)
            return result.stderr
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout

    def test_nested_inventory_deduplicates_names_only_in_summary(self):
        other = self.root / "Challenges" / "Other.json"
        other.write_text(json.dumps({**self.config, "theorem_names": ["Research.lower"],
                                     "definition_names": ["Research.object"],
                                     "permitted_axioms": ["propext", "Research.gap"]}), encoding="utf-8")
        data = json.loads(self.cli("Challenges", "--find", "RESEARCH.LOWER"))
        self.assertEqual((data["configurations"], data["theorem_entries"], data["distinct_names"]), (2, 3, 2))
        self.assertEqual(data["repeated_names"], ["Research.lower"])
        self.assertEqual(data["extra_permitted_axioms"], {"Other.json": ["Research.gap"]})
        self.assertEqual(data["matches"][-1]["definition_names"], ["Research.object"])
        self.assertIn("2 exact", self.cli("Challenges", "--probe", "Research.lower", error=True))
        self.assertIn("0 exact", self.cli("Challenges", "--probe", "lower", error=True))

    def test_search_by_definition_reports_the_target_and_empty_lists(self):
        self.save(definition_names=["Research.answer"])
        other = self.path.with_name("definitions.json")
        other.write_text(json.dumps({**self.config, "theorem_names": [],
                                     "definition_names": ["Research.orphan"]}), encoding="utf-8")
        data = json.loads(self.cli("Challenges", "--find", "RESEARCH.ANSWER"))
        self.assertEqual(data["definition_holes"], {"Nested/main.json": ["Research.answer"],
                                                    "Nested/definitions.json": ["Research.orphan"]})
        self.assertEqual(data["empty_theorem_lists"], ["Nested/definitions.json"])
        self.assertEqual([m["theorem"] for m in data["matches"]], self.config["theorem_names"])
        self.assertIn("0 exact", self.cli(self.path, "--probe", "Research.answer", error=True))
        self.save(definition_names=None)
        self.assertEqual(json.loads(self.cli(self.path))["definition_holes"], {})
        self.assertNotIn("#print Research.answer", self.cli(self.path, "--probe", "Research.lower"))

    def test_extra_config_fields_cannot_spoof_exact_match_or_provenance(self):
        self.save(config="other.json", theorem="Research", manifest_files=["Other.lean"])
        self.assertIn("0 exact", self.cli(self.path, "--probe", "Research", error=True))
        hit = json.loads(self.cli(self.path, "--find", "lower_aux"))["matches"][0]
        self.assertEqual((hit["config"], hit["theorem"]), ("main.json", "Research.lower_aux"))
        self.assertNotIn("manifest_files", hit)

    def test_manifest_joins_by_path_and_name_not_file_or_suffix(self):
        manifest = self.root / "proofs.yaml"
        manifest.write_text("""status:
  main_results:
    - {comparator_config: Challenges/Nested/main.json, declaration: Research.lower, file: Proof/Sub.lean}
    - {comparator_config: Other/main.json, declaration: Research.lower_aux, file: Proof/Entry.lean}
    - {comparator_config: Challenges/Nested/main.json, declaration: Missing, file: Proof/Entry.lean}
""", encoding="utf-8")
        data = json.loads(self.cli("Challenges", "--manifest", manifest, "--find", "Proof.Entry"))
        self.assertEqual(data["manifest"], {
            "rows": 3, "targets_without_row": 1, "different_file_rows": 1,
            "rows_outside_scan_or_unmatched": [
                ["Challenges/Nested/main.json", "Missing"], ["Other/main.json", "Research.lower_aux"]]})
        self.assertEqual([m["manifest_files"] for m in data["matches"]], [["Proof/Sub.lean"], []])
        manifest.write_text("status: {}", encoding="utf-8")
        self.assertIn("status.main_results", self.cli("Challenges", "--manifest", manifest, error=True))

    def test_does_not_infer_defaults_or_skip_invalid_configs(self):
        self.config.pop("permitted_axioms")
        self.save(definition_names=None)
        row = json.loads(self.cli(self.path, "--find", "lower"))
        self.assertEqual(row["unspecified_axiom_lists"], ["main.json"])
        self.assertNotIn("enable_nanoda", row["matches"][0])
        self.assertIsNone(row["matches"][0]["definition_names"])
        self.save(theorem_names="Research.lower")
        self.assertIn("list of names", self.cli("Challenges", error=True))
        self.path.write_text('{"k": true, "k": false}', encoding="utf-8")
        self.assertIn("duplicate JSON key", self.cli("Challenges", error=True))

    def test_exported_probe_uses_the_solution_and_requires_plain_names(self):
        subprocess.run([sys.executable, "-I", SCRIPT / "export_skills.py", "pack", SKILL],
                       cwd=self.root, check=True, capture_output=True)
        self.tool = self.root / "pack" / SKILL / "script" / "lean_targets.py"
        self.assertEqual(self.tool.read_bytes(), (SCRIPT / "lean_targets.py").read_bytes())
        out = self.cli(self.path, "--probe", "Research.lower")
        self.assertTrue(out.startswith("import Proof.Entry\n"))
        self.assertIn("#check @Research.lower\n#print axioms Research.lower\n", out)
        self.save(definition_names=["Research.answer", "Research.table"])
        out = self.cli(self.path, "--probe", "Research.lower")
        for hole in ("Research.answer", "Research.table"):
            self.assertIn(f"#check @{hole}\n#print axioms {hole}\n", out)
            self.assertIn(f"set_option pp.proofs false in\n#print {hole}\n", out)
        self.save(definition_names=["Research.ok", "Research.bad\n#check True"])
        self.assertIn("identifiers", self.cli(self.path, "--probe", "Research.lower", error=True))
        self.save(solution_module="Proof.Entry\n#check True")
        self.assertIn("identifiers", self.cli(self.path, "--probe", "Research.lower", error=True))
        self.save(theorem_names=["Research.quoted name"])
        self.assertIn("identifiers", self.cli(self.path, "--probe", "Research.quoted name", error=True))


if __name__ == "__main__":
    unittest.main()
