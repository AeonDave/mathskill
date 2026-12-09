import importlib.util
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "validate.py"
spec = importlib.util.spec_from_file_location("validate", SCRIPT)
validate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validate)


class PackageShapeTests(unittest.TestCase):
    def build(self, work, entry, references):
        skill = Path(work) / "sample"
        (skill / "references").mkdir(parents=True)
        (skill / "SKILL.md").write_text(entry, encoding="utf-8")
        for name, text in references.items():
            (skill / "references" / name).write_text(text, encoding="utf-8")
        return skill

    def test_a_reference_the_entry_point_never_routes_to_is_reported(self):
        with tempfile.TemporaryDirectory() as work:
            skill = self.build(work, "Load [sieves](references/sieves.md) when counting primes.\n",
                               {"sieves.md": "See [the other file](orphan.md).\n", "orphan.md": "Unreachable.\n"})
            self.assertEqual(validate.check_package(skill),
                             ["references/orphan.md: not linked from SKILL.md"])

    def test_oversized_files_are_reported_with_their_size(self):
        with tempfile.TemporaryDirectory() as work:
            skill = self.build(work, "[a](references/a.md)\n" + "x" * validate.ENTRY_LIMIT,
                               {"a.md": "y" * (validate.REFERENCE_LIMIT + 1)})
            issues = validate.check_package(skill)
            self.assertEqual(len(issues), 2)
            self.assertIn(f"SKILL.md: {validate.ENTRY_LIMIT + 21} bytes", issues[0])
            self.assertIn("references/a.md", issues[1])

    def test_a_permission_section_is_reported_but_mathematical_wording_is_not(self):
        with tempfile.TemporaryDirectory() as work:
            skill = self.build(work, "[a](references/a.md)\n\n## Scope and authorization\n\nOnly on systems you own.\n",
                               {"a.md": "## Scope of the theorem\n\nThe permission of a swap of limits needs a majorant.\n"})
            self.assertEqual(validate.check_package(skill),
                             ["SKILL.md: section 'Scope and authorization' decides what the reader may do"])


if __name__ == "__main__":
    unittest.main()
