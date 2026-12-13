#!/usr/bin/env python3
"""Rough readability estimate for a family letter or student-facing passage.

Reports a Flesch-Kincaid grade estimate and a Flesch Reading Ease score.
Standard library only.

READ THIS FIRST: the result is a rough signal only.
- These formulas were built from adult readers (U.S. Navy enlisted
  personnel), not high school students.
- The constants match the formulas as published by Microsoft (Word's
  readability statistics: grade = .39 x words per sentence + 11.8 x
  syllables per word - 15.59) and by Florida Statute 627.4145 (reading
  ease = 206.835 - 1.015 x words per sentence - 84.6 x syllables per
  word). The original 1975 Navy report could not be opened (blocked).
- Syllables are counted with a simple rule of thumb, so expect +/- 1 grade.
- Math symbols, numbers and short labels distort the score. The script
  strips equations, links and markdown, and reads each @tag as a short
  name, but a teacher still reads the text.
- Adapted from the Differentiation & Co-Teaching skill's script.

Usage
  python3 readability.py passage.txt
  echo "Some text." | python3 readability.py -
  python3 readability.py --target 8 passage.txt   # flag if far above grade 8
"""
import re
import sys

VOWELS = "aeiouy"


def count_syllables(word):
    w = word.lower().strip("'")
    if not w:
        return 0
    if len(w) <= 3:
        return 1
    w = re.sub(r"(?:es|ed|e)$", "", w) or w  # silent endings (rough)
    groups = re.findall(r"[aeiouy]+", w)
    return max(1, len(groups))


def clean(text):
    # merge tags (@FirstName) read as a short name; links and markdown marks are dropped
    text = re.sub(r"(?<![\w.])@[A-Za-z0-9]+", "Sam", text)
    text = re.sub(r"https?://\S+", " ", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"[*_#>|`]", " ", text)
    # drop lines or spans that are mostly math so symbols don't skew counts
    text = re.sub(r"\$[^$]*\$", " ", text)
    text = re.sub(r"[A-Za-z0-9\s]*[=<>]\s*[-+*/^()A-Za-z0-9\s.]+", " . ", text)
    text = re.sub(r"[^A-Za-z.!?'\s-]", " ", text)
    return text


def analyze(text):
    body = clean(text)
    sentences = [s for s in re.split(r"[.!?]+", body) if re.search(r"[A-Za-z]", s)]
    words = re.findall(r"[A-Za-z][A-Za-z'-]*", body)
    if not sentences or not words:
        return None
    syllables = sum(count_syllables(w) for w in words)
    wps = len(words) / len(sentences)
    spw = syllables / len(words)
    grade = 0.39 * wps + 11.8 * spw - 15.59
    ease = 206.835 - 1.015 * wps - 84.6 * spw
    return {
        "sentences": len(sentences),
        "words": len(words),
        "words_per_sentence": round(wps, 1),
        "syllables_per_word": round(spw, 2),
        "grade_estimate": round(grade, 1),
        "reading_ease": round(ease, 1),
    }


def main(argv):
    args = argv[1:]
    target = None
    if len(args) >= 2 and args[0] == "--target":
        target = float(args[1])
        args = args[2:]
    if len(args) != 1:
        print(__doc__)
        return 2
    text = sys.stdin.read() if args[0] == "-" else open(args[0], encoding="utf-8").read()
    r = analyze(text)
    if r is None:
        print("Not enough text to estimate.")
        return 2
    shown = r["grade_estimate"] if r["grade_estimate"] >= 1 else "below 1"
    print("Approximate grade level: %s (rough signal only)" % shown)
    print("Reading ease: %s (higher = easier)" % r["reading_ease"])
    print("Sentences: %d, words: %d, words per sentence: %s, syllables per word: %s"
          % (r["sentences"], r["words"], r["words_per_sentence"], r["syllables_per_word"]))
    if target is not None:
        gap = r["grade_estimate"] - target
        if gap > 1.5:
            print("FLAG: about %.1f grades above the target of %g. Shorten sentences and swap in common words." % (gap, target))
        else:
            print("Within about 1.5 grades of the target (%g)." % target)
    print("A teacher should still read the text. These formulas came from adult readers.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
