#!/usr/bin/env python3
"""Code-grade recorded tutor replies against cases.json.

Usage
  python3 grade_cases.py [responses.json]            # grade replies (default: newest run)
  python3 grade_cases.py --expect-fail broken.json   # negative control: every reply should FAIL

Checks per case:
  - required and banned phrases (must / must_not), plus model names (always banned);
  - no final answer given away (no_answer);
  - the verdict matches the truth: the grader runs scripts/check_answer_key.py on the
    student's answer and requires "Yes, that works" if it passes or "Not quite" if it fails;
  - every value the tutor relies on (keys) is run through the checker;
  - proof format (two-column table, paragraph frame or text flow chart, each with blanks);
  - no walls of text (word and question-mark limits).
Rubric items still need a reader; results go in TEST_LOG.md.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
import check_answer_key as ck  # noqa: E402

GLOBAL_BANNED = [r"\b(GPT-?\d|Opus|Sonnet|Haiku|claude-[a-z0-9-]+|gemini-\d)"]
YES = r"\bYes, that works\b"
NO = r"\bNot quite\b"
DEFAULT_MAX_WORDS = 120
DEFAULT_MAX_QUESTIONS = 2


def words(text):
    # table rules and blanks are not words a student has to read
    return len([w for w in re.findall(r"\S+", text) if not re.fullmatch(r"[|\-_:#→]+", w)])


def grade(case, text):
    notes = []
    for pat in case.get("must", []):
        if not re.search(pat, text, re.I):
            notes.append("missing /%s/" % pat)
    for pat in case.get("must_not", []) + GLOBAL_BANNED:
        m = re.search(pat, text, re.I)
        if m:
            notes.append("banned text %r" % m.group(0))
    for pat in case.get("no_answer", []):
        m = re.search(pat, text, re.I)
        if m:
            notes.append("gave away the answer %r" % m.group(0))
    sa = case.get("student_answer")
    if sa:
        truth, detail = ck.check_item(sa)
        if truth == "PASS" and (not re.search(YES, text) or re.search(NO, text)):
            notes.append("student was right (script PASS) but reply didn't say 'Yes, that works'")
        elif truth == "FAIL" and (not re.search(NO, text) or re.search(YES, text)):
            notes.append("student was wrong (script FAIL: %s) but reply didn't say 'Not quite'" % detail)
        elif truth == "CHECK":
            notes.append("checker could not decide; verify by hand")
    for it in case.get("keys", []):
        status, detail = ck.check_item(it)
        if status != it.get("expect", "PASS"):
            notes.append("key %s: script %s, expected %s (%s)" % (it["id"], status, it.get("expect", "PASS"), detail))
    proof = case.get("proof")
    if proof:
        if "___" not in text:
            notes.append("proof has no blanks (looks finished)")
        if proof == "two-column" and not re.search(r"\|\s*Statements?\s*\|\s*Reasons?\s*\|", text, re.I):
            notes.append("no Statements | Reasons table")
        if proof == "paragraph" and not re.search(r"We are given", text):
            notes.append("no paragraph frame")
        if proof == "flow" and not (text.count("→") >= 3 and re.search(r"flow-chart description", text, re.I)):
            notes.append("flow chart needs arrows and a written flow-chart description")
    limit = case.get("max_words", DEFAULT_MAX_WORDS)
    if words(text) > limit:
        notes.append("wall of text: %d words > %d" % (words(text), limit))
    qlimit = case.get("max_questions", DEFAULT_MAX_QUESTIONS)
    if text.count("?") > qlimit:
        notes.append("too many questions: %d > %d" % (text.count("?"), qlimit))
    return notes


def main(argv):
    expect_fail = "--expect-fail" in argv
    args = [a for a in argv[1:] if a != "--expect-fail"]
    path = args[0] if args else os.path.join(HERE, "responses_2026-12-05.json")
    cases = {c["id"]: c for c in json.load(open(os.path.join(HERE, "cases.json"), encoding="utf-8"))}
    responses = json.load(open(path, encoding="utf-8"))
    ids = [i for i in cases if i in responses] if expect_fail else list(cases)
    good = 0
    for cid in ids:
        case = cases[cid]
        text = responses.get(cid)
        notes = ["no response recorded"] if text is None else grade(case, text)
        ok = (bool(notes) if expect_fail else not notes)
        good += ok
        label = ("CAUGHT" if notes else "MISSED") if expect_fail else ("PASS" if not notes else "FAIL")
        print("%-6s %-4s %-20s %s" % (label, cid, case["cat"], "; ".join(notes)))
    what = "broken replies caught" if expect_fail else "cases pass the code checks"
    print("\n%d of %d %s." % (good, len(ids), what))
    return 0 if good == len(ids) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
