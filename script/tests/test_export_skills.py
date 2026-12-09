import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "export_skills.py"
spec = importlib.util.spec_from_file_location("export_skills", SCRIPT)
exporter = importlib.util.module_from_spec(spec)
spec.loader.exec_module(exporter)


class SkillExportTests(unittest.TestCase):
    def test_every_helper_mapping_names_a_script(self):
        for name in exporter.HELPERS:
            for filename in exporter.helper_files(name):
                self.assertTrue((SCRIPT.parent / filename).is_file(), f"{name}: {filename}")

    def test_a_skill_can_ship_several_helpers(self):
        self.assertEqual(exporter.helper_files("math-research-paper"), ("tex_build.py", "bib_check.py"))
        self.assertEqual(exporter.helper_files("math-proof-siege"), ("proof_archive.py",))
        self.assertEqual(exporter.helper_files("math-number-theory"), ())
        with tempfile.TemporaryDirectory() as work:
            destination = Path(work) / "export"
            subprocess.run([sys.executable, SCRIPT, destination, "math-research-paper"], check=True,
                           capture_output=True)
            helpers = destination / "math-research-paper" / "script"
            self.assertEqual(sorted(item.name for item in helpers.iterdir()), ["bib_check.py", "tex_build.py"])
            subprocess.run([sys.executable, "-I", helpers / "bib_check.py", "--help"], cwd=work, check=True,
                           capture_output=True)

    def test_selected_skill_runs_with_its_own_helper(self):
        with tempfile.TemporaryDirectory() as work:
            destination = Path(work) / "export"
            subprocess.run([sys.executable, SCRIPT, destination, "math-dependency-map"], check=True,
                           capture_output=True)
            self.assertEqual([item.name for item in destination.iterdir()], ["math-dependency-map"])
            skill = destination / "math-dependency-map"
            self.assertTrue((skill / "LICENSE").is_file())
            self.assertTrue((skill / "references" / "graph-format.md").is_file())
            helper = skill / "script" / "check_map.py"
            self.assertEqual(helper.read_bytes(), (SCRIPT.parent / "check_map.py").read_bytes())
            subprocess.run([sys.executable, "-I", helper, "--help"], cwd=work, check=True,
                           capture_output=True)

    def test_copy_failure_leaves_no_export_or_staging_files(self):
        with tempfile.TemporaryDirectory() as work:
            root = Path(work) / "source"
            for name in ("ordinary", "math-proof-siege"):
                skill = root / "skills" / "unit" / name
                skill.mkdir(parents=True)
                (skill / "SKILL.md").write_text(name, encoding="utf-8")
                (skill / "LICENSE").write_text("MIT", encoding="utf-8")
            with self.assertRaises(FileNotFoundError):
                exporter.export(Path(work) / "result", ["ordinary", "math-proof-siege"], root)
            self.assertEqual([item.name for item in Path(work).iterdir()], ["source"])

    def test_publish_refuses_even_an_empty_existing_directory(self):
        with tempfile.TemporaryDirectory() as work:
            staged = Path(work) / "staged"
            destination = Path(work) / "racing-export"
            staged.mkdir()
            (staged / "ready").touch()
            destination.mkdir()
            with self.assertRaises(OSError):
                exporter.publish(staged, destination)
            self.assertEqual(list(destination.iterdir()), [])
            self.assertTrue((staged / "ready").is_file())
