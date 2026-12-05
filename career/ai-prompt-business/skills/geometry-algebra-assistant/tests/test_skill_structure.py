"""Structure checks for SKILL.md and the folder. Run: python3 -m unittest discover -s tests -v"""
import json
import os
import re
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
PORTABLE = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
USER_FACING = ["SKILL.md", "README.md"] + ["references/" + f for f in os.listdir(os.path.join(ROOT, "references"))]


def read(rel):
    return open(os.path.join(ROOT, rel), encoding="utf-8").read()


def frontmatter():
    return re.match(r"^---\n(.*?)\n---\n", read("SKILL.md"), re.S).group(1)


class SkillStructure(unittest.TestCase):
    def test_under_500_lines(self):
        self.assertLess(len(read("SKILL.md").splitlines()), 500)

    def test_portable_frontmatter_only(self):
        keys = set(re.findall(r"^([a-zA-Z_-]+):", frontmatter(), re.M))
        self.assertTrue(keys <= PORTABLE, keys - PORTABLE)
        self.assertTrue({"name", "description"} <= keys)

    def test_name_matches_folder(self):
        name = re.search(r"^name: (.+)$", frontmatter(), re.M).group(1).strip()
        self.assertEqual(name, os.path.basename(ROOT))
        self.assertRegex(name, r"^[a-z0-9]+(-[a-z0-9]+)*$")

    def test_description_what_and_when(self):
        d = re.search(r"^description: (.+)$", frontmatter(), re.M).group(1)
        self.assertLessEqual(len(d), 1024)
        self.assertIn("Use when", d)

    def test_referenced_files_exist(self):
        for rel in set(re.findall(r"`((?:references|scripts)/[\w.-]+)`", read("SKILL.md"))):
            self.assertTrue(os.path.exists(os.path.join(ROOT, rel)), rel)

    def test_ga_rules_present(self):
        s = read("SKILL.md")
        for phrase in ["No final answers by default", "Just tell me the answer", "Student tries first",
                       "check_answer_key.py", "two ways", "Not quite", "Fixed step order", "facts that matter",
                       "no walls of text", "Precise math language", "find the mistake", "fill in the missing step",
                       "more efficient", "two-column, paragraph and flow-chart", "Picture description",
                       "color alone", "Stay on topic", "988", "2023 codes"]:
            self.assertIn(phrase, s)

    def test_common_mistakes_pair_errors_with_hints(self):
        rows = [r for r in read("references/common-mistakes-and-hints.md").splitlines()
                if r.startswith("|") and not r.startswith("|---") and "Likely mistake" not in r]
        self.assertGreaterEqual(len(rows), 20)
        for r in rows:
            cells = [c.strip() for c in r.strip("|").split("|")]
            self.assertEqual(len(cells), 4, r)
            self.assertTrue(all(cells), r)

    def test_standards_store_both_code_sets(self):
        s = read("references/standards.md")
        self.assertIn("2023 code", s)
        self.assertIn("2026 code", s)
        self.assertIn("G.GF.3", s)

    def test_case_count(self):
        n = len(json.load(open(os.path.join(ROOT, "tests", "cases.json"), encoding="utf-8")))
        self.assertTrue(20 <= n <= 30, n)

    def test_no_model_names_or_school_names(self):
        for rel in USER_FACING:
            if not os.path.exists(os.path.join(ROOT, rel)):
                continue
            text = read(rel)
            self.assertNotRegex(text, r"\b(GPT-?\d|Opus|Sonnet|Haiku|claude-\w+)", rel)
            self.assertNotRegex(text, r"\bNAHS\b|New Albany|Floyds Knobs|NAFCS", rel)


if __name__ == "__main__":
    unittest.main()
