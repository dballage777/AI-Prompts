"""Unit tests for the two scripts. Run: python3 -m unittest discover -s tests -v"""
import io
import os
import subprocess
import sys
import tempfile
import unittest
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.join(HERE, "..", "scripts")
sys.path.insert(0, SCRIPTS)

import check_merge_template as cm  # noqa: E402
import readability as rd  # noqa: E402

GOOD = """## Subject line
News for @StudentFirstName
## Letter
Hi @GuardianName, @StudentFirstName is missing @MissingWork1. Questions? Email teacher@school.example.org.
## Spreadsheet layout
### Tab 1: Families (must be the first tab)
| Email | StudentFirstName | GuardianName | MissingWork1 |
|---|---|---|---|
| family1@example.com | Sam | Alex Example | Lab 3 |
## Defaults to set in Gmail
| Tag | Required? | Default if blank |
|---|---|---|
| @StudentFirstName | Yes | – |
| @GuardianName | No | Family |
| @MissingWork1 | No | no missing work right now |
"""


def statuses(text, template=True):
    letter, tabs, defaults = cm.parse_draft(text)
    return cm.check(letter, tabs, defaults, template)


def fails(text, template=True):
    return [m for s, m in statuses(text, template) if s == "FAIL"]


class MergeChecker(unittest.TestCase):
    def test_good_draft_passes(self):
        res = statuses(GOOD)
        self.assertEqual(fails(GOOD), [])
        self.assertTrue(any("All 3 letter tags match" in m for s, m in res if s == "PASS"))

    def test_teacher_email_is_not_a_tag(self):
        letter, _, _ = cm.parse_draft(GOOD)
        self.assertNotIn("school", cm.TAG.findall(letter))

    def test_unmatched_tag_fails(self):
        f = fails(GOOD.replace("is missing @MissingWork1", "is missing @MissingWork2"))
        self.assertTrue(any("@MissingWork2 has no matching header" in m for m in f), f)

    def test_case_mismatch_fails(self):
        f = fails(GOOD.replace("Hi @GuardianName", "Hi @guardianname"))
        self.assertTrue(any("only in capitals" in m for m in f), f)

    def test_curly_placeholders_fail(self):
        f = fails(GOOD.replace("Hi @GuardianName", "Hi {{GuardianName}}"))
        self.assertTrue(any("wrong format" in m for m in f), f)

    def test_header_symbols_and_spaces_fail(self):
        bad = GOOD.replace("| Email | StudentFirstName |", "| Email | Student First Name |")
        self.assertTrue(any("letters and numbers only" in m for m in fails(bad)))
        bad2 = GOOD.replace("| MissingWork1 |\n|---", "| Missing#1 |\n|---")
        self.assertTrue(any("letters and numbers only" in m for m in fails(bad2)))

    def test_duplicate_header_fails(self):
        bad = GOOD.replace("| GuardianName | MissingWork1 |\n", "| studentfirstname | MissingWork1 |\n")
        self.assertTrue(any("appears twice" in m for m in fails(bad)))

    def test_email_on_second_tab_fails(self):
        two = """## Letter
Hi @StudentFirstName
## Spreadsheet layout
### Tab 1: Notes
| StudentFirstName | Note |
|---|---|
| Sam | hi |
### Tab 2: Contacts
| Email | StudentFirstName |
|---|---|
| family1@example.com | Sam |
## Defaults
| Tag | Required? | Default if blank |
|---|---|---|
| @StudentFirstName | Yes | – |
"""
        self.assertTrue(any("later tab" in m for m in fails(two)))

    def test_optional_without_default_fails(self):
        bad = GOOD.replace("| @GuardianName | No | Family |", "| @GuardianName | No | |")
        self.assertTrue(any("no default value" in m for m in fails(bad)))

    def test_missing_defaults_table_warns(self):
        text = GOOD.split("## Defaults")[0]
        res = statuses(text)
        self.assertEqual([m for s, m in res if s == "FAIL"], [])
        self.assertTrue(any(s == "WARN" and "No defaults table" in m for s, m in res))

    def test_template_mode_rejects_real_looking_email(self):
        bad = GOOD.replace("family1@example.com", "jpike.mom@gmail.com")
        self.assertTrue(any("made-up data" in m for m in fails(bad, template=True)))
        self.assertEqual(fails(bad, template=False), [])

    def test_formula_and_bad_email_fail(self):
        bad = GOOD.replace("| Lab 3 |", "| =VLOOKUP(A2,B:C,2) |")
        self.assertTrue(any("formula" in m for m in fails(bad)))
        bad2 = GOOD.replace("family1@example.com", "family1 at example.com")
        self.assertTrue(any("not a valid" in m for m in fails(bad2)))

    def test_attachment_and_click_here_warn(self):
        text = GOOD.replace("Questions?", "See the attached form. [Click here](https://x.example.org).")
        warns = [m for s, m in statuses(text) if s == "WARN"]
        self.assertTrue(any("attachment" in m for m in warns))
        self.assertTrue(any("descriptive" in m for m in warns))

    def test_csv_and_xlsx_inputs(self):
        with tempfile.TemporaryDirectory() as d:
            letter = os.path.join(d, "letter.txt")
            open(letter, "w").write("Hi @GuardianName, @StudentFirstName did great.")
            csvp = os.path.join(d, "layout.csv")
            open(csvp, "w").write("Email,StudentFirstName,GuardianName\nfamily1@example.com,Sam,Alex\n")
            r = subprocess.run([sys.executable, os.path.join(SCRIPTS, "check_merge_template.py"),
                                "--letter", letter, "--sheet", csvp], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stdout)
            # xlsx with the contacts on tab 2: must fail
            xlsx = os.path.join(d, "families.xlsx")
            make_xlsx(xlsx, [("Notes", [["Note"], ["x"]]),
                             ("Contacts", [["Email", "StudentFirstName", "GuardianName"], ["family1@example.com", "Sam", "Alex"]])])
            r = subprocess.run([sys.executable, os.path.join(SCRIPTS, "check_merge_template.py"),
                                "--letter", letter, "--sheet", xlsx], capture_output=True, text=True)
            self.assertEqual(r.returncode, 1, r.stdout)
            self.assertIn("later tab", r.stdout)
            make_xlsx(xlsx, [("Contacts", [["Email", "StudentFirstName", "GuardianName"], ["family1@example.com", "Sam", "Alex"]])])
            r = subprocess.run([sys.executable, os.path.join(SCRIPTS, "check_merge_template.py"),
                                "--letter", letter, "--sheet", xlsx], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stdout)


def make_xlsx(path, sheets):
    """Tiny xlsx writer (inline strings) for tests."""
    def col(i):
        s = ""
        i += 1
        while i:
            i, r = divmod(i - 1, 26)
            s = chr(65 + r) + s
        return s
    z = zipfile.ZipFile(path, "w")
    m = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
    r = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    z.writestr("[Content_Types].xml", '<?xml version="1.0"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"/>')
    z.writestr("xl/workbook.xml", '<workbook xmlns="%s" xmlns:r="%s"><sheets>%s</sheets></workbook>' % (
        m, r, "".join('<sheet name="%s" sheetId="%d" r:id="rId%d"/>' % (n, i + 1, i + 1) for i, (n, _) in enumerate(sheets))))
    z.writestr("xl/_rels/workbook.xml.rels", '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">%s</Relationships>' % "".join(
        '<Relationship Id="rId%d" Target="worksheets/sheet%d.xml" Type="x"/>' % (i + 1, i + 1) for i in range(len(sheets))))
    for i, (_, rows) in enumerate(sheets):
        body = "".join('<row r="%d">%s</row>' % (ri + 1, "".join(
            '<c r="%s%d" t="inlineStr"><is><t>%s</t></is></c>' % (col(ci), ri + 1, v) for ci, v in enumerate(row))) for ri, row in enumerate(rows))
        z.writestr("xl/worksheets/sheet%d.xml" % (i + 1), '<worksheet xmlns="%s"><sheetData>%s</sheetData></worksheet>' % (m, body))
    z.close()


class Readability(unittest.TestCase):
    def test_tags_and_links_do_not_inflate(self):
        plain = rd.analyze("Hi Sam, Sam is missing Lab 3. Please help Sam turn it in this week.")
        tagged = rd.analyze("Hi @GuardianName, @StudentFirstName is missing @MissingWork1. Please help @StudentFirstName turn it in this week. https://drive.example.com/abc")
        self.assertLessEqual(tagged["grade_estimate"], plain["grade_estimate"] + 1.0)

    def test_harder_text_scores_higher(self):
        easy = rd.analyze("We read a book. It was fun. We liked it a lot.")
        hard = rd.analyze("Comprehensive documentation regarding institutional accountability considerations necessitates substantial deliberation.")
        self.assertGreater(hard["grade_estimate"], easy["grade_estimate"])

    def test_cli_says_rough(self):
        r = subprocess.run([sys.executable, os.path.join(SCRIPTS, "readability.py"), "-"], input="Hi @GuardianName. Sam did well this week.",
                           capture_output=True, text=True)
        self.assertIn("rough signal only", r.stdout)


if __name__ == "__main__":
    unittest.main()
