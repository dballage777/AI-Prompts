"""Unit tests for the two scripts. Run: python3 -m unittest discover -s tests -v"""
import datetime as dt
import json
import os
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.join(HERE, "..", "scripts")
sys.path.insert(0, SCRIPTS)

import check_answer_key as ck  # noqa: E402
import spaced_review as sr  # noqa: E402

D = dt.date


class SpacedReview(unittest.TestCase):
    def test_default_gaps(self):
        plan = [d for d, _ in sr.schedule(D(2026, 12, 5))]
        self.assertEqual(plan, [D(2026, 12, 6), D(2026, 12, 8), D(2026, 12, 12), D(2026, 12, 19), D(2027, 1, 4)])

    def test_test_date_cuts_late_reviews_and_adds_day_before(self):
        plan = sr.schedule(D(2026, 12, 5), test_date=D(2026, 12, 15))
        days = [d for d, _ in plan]
        self.assertEqual(days, [D(2026, 12, 6), D(2026, 12, 8), D(2026, 12, 12), D(2026, 12, 14)])
        self.assertIn("day before the test", plan[-1][1])
        self.assertTrue(all(d < D(2026, 12, 15) for d in days))

    def test_skip_weekends(self):
        days = [d for d, _ in sr.schedule(D(2026, 12, 5), skip_weekends=True)]
        self.assertTrue(all(d.weekday() < 5 for d in days), days)
        self.assertEqual(days[0], D(2026, 12, 7))            # Sunday -> Monday

    def test_weekend_before_test_moves_to_friday(self):
        # Test on Monday 12-14: the Saturday review can't move to Monday, so it moves to Friday.
        days = [d for d, _ in sr.schedule(D(2026, 12, 7), gaps=[5], test_date=D(2026, 12, 14), skip_weekends=True)]
        self.assertIn(D(2026, 12, 11), days)
        self.assertTrue(all(d.weekday() < 5 and d < D(2026, 12, 14) for d in days), days)

    def test_no_duplicates_and_sorted(self):
        days = [d for d, _ in sr.schedule(D(2026, 12, 5), gaps=[1, 1, 2], skip_weekends=True)]
        self.assertEqual(days, sorted(set(days)))

    def test_bad_input(self):
        with self.assertRaises(ValueError):
            sr.schedule(D(2026, 12, 5), test_date=D(2026, 12, 5))
        r = subprocess.run([sys.executable, os.path.join(SCRIPTS, "spaced_review.py"), "--start", "12/05/2026"],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 2)

    def test_cli_json(self):
        r = subprocess.run([sys.executable, os.path.join(SCRIPTS, "spaced_review.py"), "--start", "2026-12-05",
                            "--gaps", "7", "--format", "json"], capture_output=True, text=True)
        self.assertEqual(json.loads(r.stdout)[0]["date"], "2026-12-12")


class AnswerChecker(unittest.TestCase):
    def status(self, kind, problem, answer):
        return ck.check_item({"type": kind, "problem": problem, "answer": answer})[0]

    def test_student_attempts(self):
        self.assertEqual(self.status("equation", "2(x + 3) = 14", "4"), "PASS")
        self.assertEqual(self.status("equation", "2(x + 3) = 14", "7"), "FAIL")
        self.assertEqual(self.status("equation", "20 + 15m = 110", "6"), "PASS")
        self.assertEqual(self.status("expression", "-3^2", "9"), "FAIL")
        self.assertEqual(self.status("system", "2x + 3y = 12; x - y = 1", "x=3, y=2"), "PASS")

    def test_unhandled_goes_to_check(self):
        self.assertEqual(self.status("proof", "triangle ABC", "SAS"), "CHECK")


if __name__ == "__main__":
    unittest.main()
