"""Both installers run against this repository: helpers are bundled and reinstalling replaces a copy."""

import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[2]
GIT_BASH = Path("C:/Program Files/Git/bin/bash.exe")
BASH = str(GIT_BASH) if os.name == "nt" and GIT_BASH.exists() else shutil.which("bash")
PWSH = shutil.which("pwsh")


class RepositoryInstallTests(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory(prefix="mathskill install ")
        self.addCleanup(work.cleanup)
        self.work = Path(work.name)

    def run_bash(self, destination, *arguments):
        return subprocess.run([BASH, (ROOT / "install.sh").as_posix(), "--destination", destination.as_posix(),
                               *arguments], cwd=self.work, text=True, encoding="utf-8", errors="replace",
                              stdin=subprocess.DEVNULL, capture_output=True, timeout=120)

    def run_pwsh(self, destination, *arguments):
        return subprocess.run([PWSH, "-NoProfile", "-File", str(ROOT / "install.ps1"), "-Destination", str(destination),
                               *arguments], cwd=self.work, text=True, encoding="utf-8", errors="replace",
                              stdin=subprocess.DEVNULL, capture_output=True, timeout=120)

    def check_bundle(self, skill):
        # Compare text: a working tree may hold CRLF copies of the license.
        self.assertEqual((skill / "LICENSE").read_text(encoding="utf-8").replace("\r\n", "\n"),
                         (ROOT / "LICENSE").read_text(encoding="utf-8").replace("\r\n", "\n"))
        for helper in ("tex_build.py", "bib_check.py"):
            self.assertEqual((skill / "script" / helper).read_bytes(), (ROOT / "script" / helper).read_bytes())

    @unittest.skipUnless(BASH, "Bash is unavailable")
    def test_bash_bundles_helpers_and_replaces_an_edited_copy(self):
        destination = self.work / "agent skills"
        refs = "math-research-paper,understanding/math-dependency-map"
        result = self.run_bash(destination, "--skills", refs, "--format", "folder", "--layout", "flat")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        paper = destination / "math-research-paper"
        self.check_bundle(paper)
        (paper / "SKILL.md").write_text("local edit", encoding="utf-8")
        (paper / "stale.txt").write_text("old", encoding="utf-8")
        again = self.run_bash(destination, "--skills", "math-research-paper", "--format", "folder", "--layout", "flat")
        self.assertEqual(again.returncode, 0, again.stdout + again.stderr)
        self.assertEqual((paper / "SKILL.md").read_bytes(),
                         (ROOT / "skills/writing/math-research-paper/SKILL.md").read_bytes())
        self.assertFalse((paper / "stale.txt").exists())
        self.assertTrue((destination / "math-dependency-map/script/check_map.py").is_file())

    @unittest.skipUnless(BASH, "Bash is unavailable")
    def test_bash_archive_contains_helpers(self):
        destination = self.work / "archives"
        result = self.run_bash(destination, "--skills", "solving/math-proof-siege", "--format", "zip", "--layout", "group")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        with ZipFile(destination / "solving/math-proof-siege.zip") as archive:
            self.assertEqual(archive.read("math-proof-siege/script/proof_archive.py"),
                             (ROOT / "script/proof_archive.py").read_bytes())

    @unittest.skipUnless(PWSH, "PowerShell 7 is unavailable")
    def test_powershell_bundles_helpers_and_splits_comma_refs(self):
        destination = self.work / "ps skills"
        result = self.run_pwsh(destination, "-SkillRefs", "math-research-paper,math-proof-siege",
                               "-Format", "folder", "-Layout", "flat")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.check_bundle(destination / "math-research-paper")
        (destination / "math-proof-siege/SKILL.md").write_text("local edit", encoding="utf-8")
        again = self.run_pwsh(destination, "-SkillRefs", "math-proof-siege", "-Format", "folder", "-Layout", "flat")
        self.assertEqual(again.returncode, 0, again.stdout + again.stderr)
        self.assertTrue((destination / "math-proof-siege/script/proof_archive.py").is_file())
        self.assertNotEqual((destination / "math-proof-siege/SKILL.md").read_text(encoding="utf-8"), "local edit")

    @unittest.skipUnless(PWSH, "PowerShell 7 is unavailable")
    def test_powershell_installer_suite(self):
        result = subprocess.run([PWSH, "-NoProfile", "-File", str(ROOT / "script/tests/test_install_ps1.ps1")],
                                text=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL,
                                capture_output=True, timeout=600)
        self.assertEqual(result.returncode, 0, result.stdout[-3000:] + result.stderr[-3000:])
        self.assertIn("PASS:", result.stdout)


if __name__ == "__main__":
    unittest.main()
