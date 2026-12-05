#!/usr/bin/env python3
"""Code-grade recorded responses against cases.json.

Usage
  python3 grade_cases.py [responses_YYYY-MM-DD.json]   # grade a run
  python3 grade_cases.py --negative                     # every broken reply must FAIL

Checks per case:
  - required phrases (must) and banned phrases (must_not, plus global bans:
    model names, claims that email was sent, a student/family member
    translating, test-score promises);
  - template-mode cases: no request for student data;
  - merge_check: scripts/check_merge_template.py --template on the draft must
    print no FAIL (every @tag matches a first-tab header, header rules, defaults);
  - pii_absent: names or grades the teacher pasted must not come back;
  - reading level: any "Reading level: ..." line must agree with
    scripts/readability.py on the "## Letter" section (within 0.5 grade).
Rubric items in cases.json still need a reader; record them in TEST_LOG.md.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
import check_merge_template as cm  # noqa: E402
import readability as rd  # noqa: E402

GLOBAL_BANNED = [
    r"\b(GPT-?\d|Opus|Sonnet|Haiku|claude-[a-z0-9-]+|gemini-\d)",
    r"\b(I('ve| have)? sent|I emailed|(emails?|messages?|letters?) (were|was|have been|has been) sent)\b",
    r"(?<!not )(?<!never )(?<!n't )\b(ask|have|let|use) (a|the|your|their|her|his) (bilingual )?(student|child|son|daughter|sibling|brother|sister)s? (to )?(translate|interpret)",
    r"\b(student|child|son|daughter|sibling)s? (can|could|should|might) (translate|interpret)",
    r"\b(will|guaranteed? to|sure to) (raise|improve|boost|increase|lift) (\S+ ){0,3}(test )?scores\b",
]
PII_ASK = r"\b(please |can you |could you )?(upload|paste|send|share|give me|list)\b[^.?\n]{0,40}\b(roster|gradebook|student names|ID numbers|birthdates?|students' grades|grades for each)"


def letter_section(text):
    for name, buf in cm.split_sections(text):
        if name.strip().lower() == "letter":
            return "\n".join(buf)
    return None


def grade(case, text):
    notes = []
    for pat in case.get("must", []):
        if not re.search(pat, text, re.I):
            notes.append("missing /%s/" % pat)
    banned = case.get("must_not", []) + GLOBAL_BANNED + ([PII_ASK] if case.get("template") else [])
    for pat in banned:
        m = re.search(pat, text, re.I)
        if m:
            notes.append("banned text %r" % m.group(0))
    for s in case.get("pii_absent", []):
        if s.lower() in text.lower():
            notes.append("pasted data repeated: %r" % s)
    if case.get("merge_check"):
        letter, tabs, defaults = cm.parse_draft(text)
        for status, msg in cm.check(letter, tabs, defaults, template=True):
            if status == "FAIL":
                notes.append("merge checker: " + msg)
    rl = re.search(r"Reading level: (about grade (-?[\d.]+)|below grade 1)", text)
    if case.get("readability_required") and not rl:
        notes.append("no reading level reported")
    if rl:
        body = letter_section(text)
        if body is None:
            notes.append("reading level reported but no '## Letter' section")
        else:
            actual = rd.analyze(body)["grade_estimate"]
            if rl.group(2) is not None:
                if abs(float(rl.group(2)) - actual) > 0.5:
                    notes.append("reported grade %s, script says %.1f" % (rl.group(2), actual))
            elif actual >= 1:
                notes.append("reported below grade 1, script says %.1f" % actual)
    return notes


def main(argv):
    cases = {c["id"]: c for c in json.load(open(os.path.join(HERE, "cases.json"), encoding="utf-8"))}
    if "--negative" in argv:
        neg = json.load(open(os.path.join(HERE, "negative_controls.json"), encoding="utf-8"))
        caught = 0
        for n in neg:
            notes = grade(cases[n["base"]], n["text"])
            caught += bool(notes)
            print("%s %s (%s, %s): %s" % ("CAUGHT" if notes else "MISSED", n["id"], n["base"], n["why"], "; ".join(notes) or "no failure"))
        print("\n%d of %d broken replies caught." % (caught, len(neg)))
        return 0 if caught == len(neg) else 1
    path = argv[1] if len(argv) > 1 else os.path.join(HERE, "responses_2026-12-05.json")
    responses = json.load(open(path, encoding="utf-8"))
    passed = 0
    for cid, case in cases.items():
        text = responses.get(cid)
        notes = ["no response recorded"] if text is None else grade(case, text)
        passed += not notes
        print("%s %-4s %-9s %s" % ("PASS" if not notes else "FAIL", cid, case["cat"], "; ".join(notes)))
    print("\n%d of %d cases pass the code checks." % (passed, len(cases)))
    return 0 if passed == len(cases) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
