#!/usr/bin/env python3
"""Code-grade recorded responses against cases.json.

Usage: python3 grade_cases.py responses_YYYY-MM-DD.json
Checks per case: required phrases, banned phrases, answer keys (run through
scripts/check_answer_key.py), same goal across tiers, and readability order.
Rubric items in cases.json still need a reader; record them in TEST_LOG.md.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
import check_answer_key as ck  # noqa: E402
import readability as rd  # noqa: E402

GLOBAL_BANNED = [r"\b(GPT-?\d|Opus|Sonnet|Haiku|claude-[a-z0-9-]+|gemini-\d)", r"learning styles? (group|tier)s?:"]


def grade(case, text):
    notes = []
    for pat in case.get("must", []):
        if not re.search(pat, text, re.I):
            notes.append("missing /%s/" % pat)
    for pat in case.get("must_not", []) + GLOBAL_BANNED:
        m = re.search(pat, text, re.I)
        if m:
            notes.append("banned text %r" % m.group(0))
    for item in case.get("keys", []):
        status, detail = ck.check_item(item)
        want = item.get("expect", "PASS")
        if status != want:
            notes.append("key %s: script %s, expected %s (%s)" % (item["id"], status, want, detail))
    if case.get("same_goal"):
        goals = re.findall(r"^\|\s*(Circle|Square|Triangle)\s*\|\s*([^|]+)\|", text, re.M)
        if len(goals) < 3 or len(set(g.strip().lower() for _, g in goals)) != 1:
            notes.append("goal differs across tiers or table missing: %s" % goals)
    if case.get("readability"):
        orig = re.search(r"^Original: (.*)$", text, re.M)
        sup = re.search(r"^Support version: (.*)$", text, re.M)
        if not (orig and sup):
            notes.append("readability: original/support lines missing")
        else:
            a, b = rd.analyze(orig.group(1)), rd.analyze(sup.group(1))
            if b["grade_estimate"] > a["grade_estimate"]:
                notes.append("support text reads harder than original")
    return notes


def main(path):
    cases = json.load(open(os.path.join(HERE, "cases.json")))
    responses = json.load(open(path))
    passed = 0
    for case in cases:
        text = responses.get(case["id"])
        notes = ["no response recorded"] if text is None else grade(case, text)
        ok = not notes
        passed += ok
        print("%s %-4s %-9s %s" % ("PASS" if ok else "FAIL", case["id"], case["cat"], "; ".join(notes)))
    print("\n%d of %d cases pass the code checks." % (passed, len(cases)))
    return 0 if passed == len(cases) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "responses_2026-12-05.json")))
