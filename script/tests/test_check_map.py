import unittest

from script.check_map import check


class DependencyMapTests(unittest.TestCase):
    def test_missing_prerequisite_and_circular_justification(self):
        lemma = {"status": "lemma", "statement": "A", "needs": {"b": "Use B here."}}
        data = {"target": "a", "claims": {"a": lemma}}
        with self.assertRaisesRegex(ValueError, "a: 'b' must name a claim"):
            check(data)
        data["claims"]["b"] = {"status": "lemma", "statement": "B", "needs": {"a": "Use A here."}}
        with self.assertRaisesRegex(ValueError, "dependency cycle"):
            check(data)
