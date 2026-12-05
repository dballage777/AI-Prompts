"""Unit tests for the two scripts. Run: python3 -m unittest discover -s tests -v"""
import os
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.join(HERE, "..", "scripts")
sys.path.insert(0, SCRIPTS)

import check_answer_key as ck  # noqa: E402
import readability as rd  # noqa: E402


class AnswerKeyChecker(unittest.TestCase):
    def status(self, kind, problem, answer):
        return ck.check_item({"type": kind, "problem": problem, "answer": answer})[0]

    def test_linear_correct_and_wrong(self):
        self.assertEqual(self.status("equation", "3x + 5 = 20", "5"), "PASS")
        self.assertEqual(self.status("equation", "3x + 5 = 20", "6"), "FAIL")

    def test_distribution_and_fractions(self):
        self.assertEqual(self.status("equation", "2(x - 3) = 4x + 8", "-7"), "PASS")
        self.assertEqual(self.status("equation", "x/4 + 1 = 3", "8"), "PASS")
        self.assertEqual(self.status("equation", "x/4 + 1 = 3", "2"), "FAIL")

    def test_quadratic_needs_all_roots(self):
        self.assertEqual(self.status("equation", "x^2 - 5x + 6 = 0", "2, 3"), "PASS")
        self.assertEqual(self.status("equation", "x^2 - 5x + 6 = 0", "2"), "FAIL")
        self.assertEqual(self.status("equation", "x^2 - 4x + 4 = 0", "2"), "PASS")
        self.assertEqual(self.status("equation", "x^2 + 1 = 0", "none"), "PASS")

    def test_expressions(self):
        self.assertEqual(self.status("expression", "3/4 + 2/3", "17/12"), "PASS")
        self.assertEqual(self.status("expression", "-3^2", "9"), "FAIL")
        self.assertEqual(self.status("expression", "-3^2", "-9"), "PASS")
        self.assertEqual(self.status("expression", "sqrt(3^2 + 4^2)", "5"), "PASS")

    def test_systems(self):
        self.assertEqual(self.status("system", "x + y = 10; x - y = 2", "x=6, y=4"), "PASS")
        self.assertEqual(self.status("system", "x + y = 10; x - y = 2", "x=4, y=6"), "FAIL")
        self.assertEqual(self.status("system", "2x + 3y = 12; x - y = 1", "x=3, y=2"), "PASS")

    def test_unhandled_is_check_not_pass(self):
        self.assertEqual(self.status("equation", "2x = 2x", "1"), "CHECK")
        self.assertEqual(self.status("proof", "Prove triangles congruent", "SAS"), "CHECK")
        self.assertEqual(self.status("equation", "x + y = 3", "1"), "CHECK")

    def test_cli_exit_code(self):
        ok = subprocess.run([sys.executable, os.path.join(SCRIPTS, "check_answer_key.py"),
                             "--item", "equation", "2x - 4 = 10", "7"], capture_output=True, text=True)
        bad = subprocess.run([sys.executable, os.path.join(SCRIPTS, "check_answer_key.py"),
                              "--item", "equation", "2x - 4 = 10", "3"], capture_output=True, text=True)
        self.assertEqual(ok.returncode, 0)
        self.assertEqual(bad.returncode, 1)
        self.assertIn("PASS", ok.stdout)


class Readability(unittest.TestCase):
    def test_simple_text_scores_lower_than_complex(self):
        easy = rd.analyze("The cat sat on the mat. It was a big cat.")
        hard = rd.analyze("Consequently, multidimensional characteristics necessitate sophisticated "
                          "analytical methodologies. Interpretation requires considerable sophistication.")
        self.assertLess(easy["grade_estimate"], hard["grade_estimate"])

    def test_math_is_stripped(self):
        r = rd.analyze("Solve 3x + 5 = 20. Show your steps.")
        self.assertIsNotNone(r)
        self.assertLessEqual(r["words"], 6)

    def test_output_says_rough_signal(self):
        out = subprocess.run([sys.executable, os.path.join(SCRIPTS, "readability.py"), "-"],
                             input="A short test sentence. Another one here.", capture_output=True, text=True).stdout
        self.assertIn("rough signal", out)

    def test_empty_text(self):
        self.assertIsNone(rd.analyze("123 = 456"))


if __name__ == "__main__":
    unittest.main()
