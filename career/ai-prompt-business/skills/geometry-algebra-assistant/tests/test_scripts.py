"""Unit tests for scripts/check_answer_key.py. Run: python3 -m unittest discover -s tests -v"""
import os
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "..", "scripts", "check_answer_key.py")
sys.path.insert(0, os.path.dirname(SCRIPT))

import check_answer_key as ck  # noqa: E402


def status(kind, problem, answer):
    return ck.check_item({"type": kind, "problem": problem, "answer": answer})[0]


class Checker(unittest.TestCase):
    def test_linear(self):
        self.assertEqual(status("equation", "3x + 5 = 20", "5"), "PASS")
        self.assertEqual(status("equation", "2(x - 3) = 10", "3.5"), "FAIL")
        self.assertEqual(status("equation", "2(x - 3) = 10", "8"), "PASS")

    def test_number_swapped_versions(self):
        # Same answer, new numbers: the old answer must fail on the new problem.
        self.assertEqual(status("equation", "3x + 5 = 20", "5"), "PASS")
        self.assertEqual(status("equation", "3x + 8 = 20", "5"), "FAIL")
        self.assertEqual(status("equation", "3x + 8 = 20", "4"), "PASS")

    def test_extra_clause_versions(self):
        # The irrelevant fact (age 16) must not enter the equation.
        self.assertEqual(status("equation", "25 + 15m = 130", "7"), "PASS")
        self.assertEqual(status("equation", "25 + 15m = 130", "5.93"), "FAIL")
        self.assertEqual(status("equation", "20 + 15m = 140", "8"), "PASS")

    def test_geometry_expressions(self):
        self.assertEqual(status("expression", "180 - 47 - 68", "65"), "PASS")
        self.assertEqual(status("expression", "180 - 47 - 68", "75"), "FAIL")
        self.assertEqual(status("expression", "sqrt(13^2 - 5^2)", "12"), "PASS")
        self.assertEqual(status("expression", "(11 - 3)/(6 - 2)", "2"), "PASS")
        self.assertEqual(status("equation", "x + 2x + 3x = 180", "30"), "PASS")

    def test_quadratics_need_all_roots(self):
        self.assertEqual(status("equation", "x^2 - 5x + 6 = 0", "2, 3"), "PASS")
        self.assertEqual(status("equation", "x^2 - 5x + 6 = 0", "2"), "FAIL")
        self.assertEqual(status("equation", "x^2 + 7x + 10 = 0", "-2, -5"), "PASS")

    def test_inequalities(self):
        self.assertEqual(status("inequality", "-2x > 6", "x < -3"), "PASS")
        self.assertEqual(status("inequality", "-2x > 6", "x > -3"), "FAIL")
        self.assertEqual(status("inequality", "3x - 4 <= 11", "x <= 5"), "PASS")
        self.assertEqual(status("inequality", "3x - 4 <= 11", "x < 5"), "FAIL")
        self.assertEqual(status("inequality", "3x - 4 ≤ 11", "5 >= x"), "PASS")

    def test_systems(self):
        self.assertEqual(status("system", "2x + y = 16; x - y = 2", "x=6, y=4"), "PASS")
        self.assertEqual(status("system", "2x + y = 16; x - y = 2", "x=4, y=6"), "FAIL")

    def test_unhandled_is_check_not_pass(self):
        self.assertEqual(status("proof", "anything", "x"), "CHECK")
        self.assertEqual(status("equation", "x + y = 3", "1"), "CHECK")

    def test_solve_mode(self):
        self.assertEqual(ck.solve("equation", "3x + 8 = 20"), "4")
        self.assertEqual(ck.solve("equation", "x/3 + 1 = 2.5"), "9/2")
        self.assertEqual(ck.solve("inequality", "-2x > 6"), "x < -3")
        self.assertEqual(ck.solve("system", "2x + y = 16; x - y = 2"), "x=6, y=4")
        self.assertEqual(ck.solve("expression", "180 - 47 - 68"), "65")

    def test_command_line(self):
        ok = subprocess.run([sys.executable, SCRIPT, "--item", "equation", "3x + 8 = 20", "4"], capture_output=True, text=True)
        bad = subprocess.run([sys.executable, SCRIPT, "--item", "equation", "3x + 8 = 20", "5"], capture_output=True, text=True)
        self.assertEqual(ok.returncode, 0)
        self.assertIn("[PASS]", ok.stdout)
        self.assertEqual(bad.returncode, 1)
        self.assertIn("[FAIL]", bad.stdout)


if __name__ == "__main__":
    unittest.main()
