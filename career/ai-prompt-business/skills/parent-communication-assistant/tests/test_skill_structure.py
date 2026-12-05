"""Structure checks for SKILL.md and the folder. Run: python3 -m unittest discover -s tests -v"""
import os
import re
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
PORTABLE = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
USER_FACING = ["SKILL.md", "README.md"] + ["references/" + f for f in os.listdir(os.path.join(ROOT, "references"))]


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        return f.read()


def frontmatter():
    s = read("SKILL.md")
    m = re.match(r"^---\n(.*?)\n---\n", s, re.S)
    return m.group(1)


class SkillStructure(unittest.TestCase):
    def test_under_500_lines(self):
        self.assertLess(len(read("SKILL.md").splitlines()), 500)

    def test_portable_frontmatter_only(self):
        keys = set(re.findall(r"^([a-zA-Z_-]+):", frontmatter(), re.M))
        self.assertTrue(keys <= PORTABLE, keys - PORTABLE)
        self.assertIn("name", keys)
        self.assertIn("description", keys)

    def test_name_matches_folder_and_rules(self):
        name = re.search(r"^name: (.+)$", frontmatter(), re.M).group(1).strip()
        self.assertEqual(name, os.path.basename(ROOT))
        self.assertRegex(name, r"^[a-z0-9]+(-[a-z0-9]+)*$")
        self.assertLessEqual(len(name), 64)

    def test_description_what_and_when(self):
        d = re.search(r"^description: (.+)$", frontmatter(), re.M).group(1)
        self.assertLessEqual(len(d), 1024)
        self.assertIn("Use when", d)

    def test_referenced_files_exist(self):
        for rel in set(re.findall(r"`((?:references|scripts)/[\w.-]+)`", read("SKILL.md"))):
            self.assertTrue(os.path.exists(os.path.join(ROOT, rel)), rel)

    def test_must_pass_rules_present(self):
        s = read("SKILL.md")
        for phrase in ["Template-only is the default", "Data mode is opt-in", "check_merge_template.py", "first tab", "Never suggest that a student", "No test-score promises", "Never send",
                       "Education Fundamentals", "PreferredLanguage", "unsubscribe", "Check before you use", "rough signal"]:
            self.assertIn(phrase, s)

    def test_no_model_names_or_school_names(self):
        for rel in USER_FACING:
            if not os.path.exists(os.path.join(ROOT, rel)):
                continue
            text = read(rel)
            self.assertNotRegex(text, r"\b(GPT-?\d|Opus|Sonnet|Haiku|claude-\w+)", rel)
            self.assertNotRegex(text, r"\bNAHS\b|New Albany|Floyds Knobs|NAFCS", rel)


if __name__ == "__main__":
    unittest.main()
