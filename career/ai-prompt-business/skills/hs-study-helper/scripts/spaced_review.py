#!/usr/bin/env python3
"""Spaced-review schedule: the dates a student should re-check a topic.

Why: practice works better spread out (days apart for new material, then
weeks), and a delayed check shows what a student really remembers better
than "I get it" right after studying. The default gaps (1, 3, 7, 14 and 30
days) are a simple starting plan, not a research-fixed rule.

Usage
  python3 spaced_review.py --start 2026-12-05
  python3 spaced_review.py --start 2026-12-05 --test-date 2026-12-15 --skip-weekends
  python3 spaced_review.py --start 2026-12-05 --gaps 2,5,12 --format json

Options
  --start YYYY-MM-DD     day the student studied (default: today)
  --gaps 1,3,7,14,30     days after --start for each review
  --test-date YYYY-MM-DD drop reviews on or after the test day and make sure
                         there is a review the day before the test
  --skip-weekends        move Saturday and Sunday reviews to Monday (or to the
                         Friday before, if Monday is too late for the test)
  --format text|json

Standard library only (Python 3.8+). Exit code 0 on success, 2 on bad input.
"""
import argparse
import datetime as dt
import json
import sys

DEFAULT_GAPS = [1, 3, 7, 14, 30]


def parse_date(text):
    try:
        return dt.date.fromisoformat(text)
    except ValueError:
        raise argparse.ArgumentTypeError("dates must look like 2026-12-05, got %r" % text)


def parse_gaps(text):
    try:
        gaps = sorted({int(x) for x in text.split(",") if x.strip()})
    except ValueError:
        raise argparse.ArgumentTypeError("gaps must be whole numbers separated by commas, like 1,3,7")
    if not gaps or gaps[0] < 1:
        raise argparse.ArgumentTypeError("gaps must be 1 day or more")
    return gaps


def move_off_weekend(day, latest=None):
    """Move a weekend day to Monday, or to Friday if Monday would be after `latest`."""
    if day.weekday() < 5:
        return day
    monday = day + dt.timedelta(days=7 - day.weekday())
    if latest is None or monday <= latest:
        return monday
    return day - dt.timedelta(days=day.weekday() - 4)


def schedule(start, gaps=None, test_date=None, skip_weekends=False):
    """Return a list of (date, note) pairs, in order, with no repeats."""
    gaps = gaps or DEFAULT_GAPS
    if test_date is not None and test_date <= start:
        raise ValueError("the test date must be after the study date")
    latest = test_date - dt.timedelta(days=1) if test_date else None
    plan = {}
    for g in gaps:
        day = start + dt.timedelta(days=g)
        if latest and day > latest:
            continue
        plan.setdefault(day, "%d day%s after studying" % (g, "" if g == 1 else "s"))
    if latest and latest > start and latest not in plan:
        plan[latest] = "day before the test: mixed self-quiz, no notes"
    if skip_weekends:
        moved = {}
        for day, note in sorted(plan.items()):
            new = move_off_weekend(day, latest)
            if new <= start:
                continue
            if new != day:
                note += "; moved off the weekend"
            moved.setdefault(new, note)
        plan = moved
    return sorted(plan.items())


def main(argv=None):
    p = argparse.ArgumentParser(description="Spaced-review dates for re-checking a topic.")
    p.add_argument("--start", type=parse_date, default=dt.date.today())
    p.add_argument("--gaps", type=parse_gaps, default=DEFAULT_GAPS)
    p.add_argument("--test-date", type=parse_date)
    p.add_argument("--skip-weekends", action="store_true")
    p.add_argument("--format", choices=["text", "json"], default="text")
    args = p.parse_args(argv)
    try:
        plan = schedule(args.start, args.gaps, args.test_date, args.skip_weekends)
    except ValueError as err:
        print("Error: %s" % err, file=sys.stderr)
        return 2
    if args.format == "json":
        print(json.dumps([{"date": d.isoformat(), "weekday": d.strftime("%a"), "note": n} for d, n in plan], indent=1))
    else:
        print("Review plan (studied %s):" % args.start.isoformat())
        for i, (d, n) in enumerate(plan, 1):
            print("Review %d: %s %s (%s)" % (i, d.strftime("%a"), d.isoformat(), n))
        print("Each review: a short self-quiz without notes first, then check answers.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
