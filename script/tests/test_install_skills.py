import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[2]
INSTALL = ROOT / "script/install_skills.py"


class SkillInstallTests(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory(prefix="mathskill install ")
        self.addCleanup(work.cleanup)
        self.work = Path(work.name)
        self.destination = self.work / "agent skills"

    def run_install(self, *args, check=True):
        return subprocess.run([sys.executable, INSTALL, "--destination", self.destination, *args],
                              cwd=self.work, text=True, capture_output=True, check=check)

    def test_existing_directory_keeps_unrelated_and_changed_files(self):
        self.destination.mkdir()
        other = self.destination / "other-skill"
        other.mkdir()
        (other / "notes").write_text("keep", encoding="utf-8")
        args = ("--skills", "math-dependency-map,math-proof-siege")
        self.run_install(*args)
        again = self.run_install(*args)
        self.assertIn("already current 2", again.stdout)
        helper = self.destination / "math-dependency-map/script/check_map.py"
        subprocess.run([sys.executable, "-I", helper, "--help"], cwd=self.work, check=True, capture_output=True)
        edited = self.destination / "math-proof-siege/SKILL.md"
        edited.write_text("local changes", encoding="utf-8")
        rejected = self.run_install("--skills", "math-research-paper", "math-proof-siege", check=False)
        self.assertNotEqual(rejected.returncode, 0)
        self.assertFalse((self.destination / "math-research-paper").exists())
        self.assertEqual(edited.read_text(), "local changes")
        self.assertEqual((other / "notes").read_text(), "keep")

    def test_archives_match_export_and_are_idempotent(self):
        for extension in ("zip", "skill"):
            with self.subTest(extension=extension):
                args = ("--skills", "solving/math-proof-siege", "--format", extension, "--layout", "group")
                self.run_install(*args)
                archive = self.destination / f"solving/math-proof-siege.{extension}"
                with ZipFile(archive) as data:
                    self.assertEqual(data.read("math-proof-siege/script/proof_archive.py"),
                                     (ROOT / "script/proof_archive.py").read_bytes())
                    self.assertEqual(data.read("math-proof-siege/LICENSE"), (ROOT / "LICENSE").read_bytes())
                self.assertIn("already current 1", self.run_install(*args).stdout)

    def test_group_link_cannot_redirect_installation(self):
        self.destination.mkdir()
        elsewhere = self.work / "elsewhere"
        elsewhere.mkdir()
        try:
            (self.destination / "understanding").symlink_to(elsewhere, target_is_directory=True)
        except OSError as error:
            self.skipTest(f"Directory symlink unavailable: {error}")
        result = self.run_install("--skills", "math-dependency-map", "--layout", "group", check=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(list(elsewhere.iterdir()), [])

    def test_shell_entrypoints_forward_paths_from_outside_checkout(self):
        launchers = []
        if os.name == "nt":
            git = shutil.which("git")
            roots = list(Path(git).resolve().parents) if git else []
            if "ProgramFiles" in os.environ:
                roots.append(Path(os.environ["ProgramFiles"]) / "Git")
            bash = next((root / "bin/bash.exe" for root in roots if (root / "bin/bash.exe").is_file()), None)
        else:
            bash = shutil.which("bash")
        if bash and Path(bash).is_file():
            launchers.append([str(bash), (ROOT / "install.sh").as_posix(), "--skills", "math-dependency-map", "--destination"])
        if shutil.which("pwsh"):
            launchers.append(["pwsh", "-NoProfile", "-File", ROOT / "install.ps1",
                              "-SkillRefs", "math-dependency-map", "-Destination"])
        if not launchers:
            self.skipTest("No supported shell installed")
        for command in launchers:
            with self.subTest(shell=command[0]):
                dest = self.destination / Path(command[0]).stem
                result = subprocess.run([*command, dest.as_posix()], cwd=self.work, capture_output=True, text=True)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertTrue((dest / "math-dependency-map/script/check_map.py").is_file())
