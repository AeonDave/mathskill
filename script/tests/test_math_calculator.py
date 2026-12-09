import importlib.util
import json
import subprocess
import sys
import unittest
from pathlib import Path


CALCULATOR = Path(__file__).resolve().parents[1] / "math_calculator.py"


@unittest.skipUnless(importlib.util.find_spec("sympy"), "calculator requires SymPy")
class CalculatorEvidenceTests(unittest.TestCase):
    def run_operation(self, *args, success=True):
        run = subprocess.run([sys.executable, str(CALCULATOR), *args], capture_output=True, text=True)
        payload = json.loads(run.stdout)
        self.assertEqual(run.returncode == 0, success, payload)
        self.assertIs(payload["success"], success)
        return payload

    def test_poles_survive_cancellation_in_single_and_simultaneous_equations(self):
        equation = "(x**2-1)/(x-1)=2"
        self.assertEqual(self.run_operation("solve", equation)["solution_set"], "EmptySet")
        system = json.dumps({"equations": [equation, "y=x"], "variables": ["x", "y"]})
        self.assertEqual(self.run_operation("solve_system", system)["solutions"], "[]")
        self.run_operation("substitute", "x/x", '{"x":0}', success=False)

    def test_undecided_zero_and_parameter_specialization(self):
        self.assertIsNone(self.run_operation("compare", "sin(x)", "0")["equal"])
        generic = self.run_operation("solve", "a*x=0", "x")
        self.assertEqual(generic["parameters"], ["a"])
        self.assertIsNone(generic["count"])

    def test_finite_point_one_sided_limits_can_disagree(self):
        self.assertEqual(self.run_operation("limit", "1/x", "x", "0", "-")["result"], "-oo")
        self.run_operation("limit", "1/x", "x", "0", "+-", success=False)
