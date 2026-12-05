#!/usr/bin/env python3
"""Check a Gmail mail-merge letter against its spreadsheet layout.

Standard library only. Prints PASS / WARN / FAIL lines and an overall result.
Exit code 0 = no FAIL, 1 = at least one FAIL, 2 = could not read the input.

What it checks (rules from Google's Gmail Help page "Send personalized emails
with mail merge", as summarized in this project's knowledge base):
  FAIL  a letter tag (@Tag) has no matching column header on the FIRST tab
  FAIL  a header uses anything but letters and numbers (Gmail turns those
        into position tags like @A), or is blank
  FAIL  two headers are the same (ignoring capitals)
  FAIL  the first tab has no email column, or the email column is on a later tab
  FAIL  {{Tag}} or <<Tag>> placeholders (Gmail uses @Tag)
  FAIL  a cell in the layout starts with "=" (contacts must be text only)
  FAIL  (--template) an example email is not on a reserved example domain,
        which suggests real family data in a template
  FAIL  a defaults table lists an optional tag with no default value
  WARN  no defaults table, or a used tag missing from it
  WARN  the letter mentions an attachment (link a Drive file instead)
  WARN  link text like "click here" (use descriptive link text)
  INFO  headers no tag uses

Inputs
  python3 check_merge_template.py draft.md            # whole draft (letter + layout + defaults)
  python3 check_merge_template.py --template draft.md # template mode: example data must be made up
  python3 check_merge_template.py --letter letter.txt --sheet layout.csv [--defaults defaults.csv]
  python3 check_merge_template.py --letter letter.txt --sheet families.xlsx

Draft format (what the skill writes): Markdown headings. Any heading with
"Letter", "Subject" or "Message" holds letter text. A heading with "Tab 1",
"Tab 2" ... is followed by that tab's table. A heading with "Default" is
followed by a table: Tag | Required? | Default if blank.
A .csv sheet is treated as the first tab. An .xlsx sheet is read in real tab order.
"""
import csv
import io
import re
import sys
import zipfile
import xml.etree.ElementTree as ET

TAG = re.compile(r"(?<![\w.@])@([A-Za-z0-9]+)")
BAD_PLACEHOLDER = re.compile(r"\{\{[^}]*\}\}|<<[^>]*>>")
HEADER_OK = re.compile(r"^[A-Za-z0-9]+$")
EMAIL = re.compile(r"^[^@\s]+@([^@\s]+\.[A-Za-z]{2,})$")
EXAMPLE_DOMAIN = re.compile(r"(^|\.)example\.(com|org|net)$|\.example$|\.test$", re.I)
VAGUE_LINK = re.compile(r"\[(click here|here|link|this link|read more)\]|\bclick here\b", re.I)
ATTACH = re.compile(r"\battach(ed|ment|ing)?\b", re.I)


# ---------- parsing ----------

def parse_table(lines):
    rows = []
    for ln in lines:
        s = ln.strip()
        if not s.startswith("|"):
            if rows:
                break
            continue
        cells = [c.strip().strip("`").strip() for c in s.strip("|").split("|")]
        if all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
            continue
        rows.append(cells)
    return rows


def split_sections(text):
    sections, name, buf = [], "", []
    for ln in text.splitlines():
        m = re.match(r"^\s*#{1,6}\s+(.*)$", ln) or re.match(r"^\s*\*\*([^*]+)\*\*\s*:?\s*$", ln)
        if m:
            sections.append((name, buf))
            name, buf = m.group(1).strip(), []
        else:
            buf.append(ln)
    sections.append((name, buf))
    return sections


def parse_draft(text):
    """Return (letter_text, tabs, defaults). tabs = {n: (name, rows)}; defaults = rows or None."""
    letter, tabs, defaults = [], {}, None
    for name, buf in split_sections(text):
        low = name.lower()
        tab = re.search(r"tab\s*(\d+)", low)
        if tab:
            rows = parse_table(buf)
            if rows:
                tabs[int(tab.group(1))] = (name, rows)
        elif "default" in low:
            defaults = parse_table(buf) or None
        elif re.search(r"letter|subject|message", low) and "check" not in low:
            letter.extend(buf)
    if not tabs:
        for name, buf in split_sections(text):
            if "layout" in name.lower() or "spreadsheet" in name.lower():
                rows = parse_table(buf)
                if rows:
                    tabs[1] = (name, rows)
                    break
    return "\n".join(letter), tabs, defaults


def read_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return [r for r in csv.reader(f)]


def read_xlsx(path):
    ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
          "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}
    z = zipfile.ZipFile(path)
    shared = []
    if "xl/sharedStrings.xml" in z.namelist():
        for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("m:si", ns):
            shared.append("".join(t.text or "" for t in si.iter("{%s}t" % ns["m"])))
    rels = {}
    for rel in ET.fromstring(z.read("xl/_rels/workbook.xml.rels")):
        rels[rel.get("Id")] = rel.get("Target")
    tabs = {}
    sheets = ET.fromstring(z.read("xl/workbook.xml")).find("m:sheets", ns)
    for i, sh in enumerate(sheets, start=1):
        target = rels[sh.get("{%s}id" % ns["r"])].lstrip("/")
        target = target if target.startswith("xl/") else "xl/" + target
        rows = []
        for row in ET.fromstring(z.read(target)).iter("{%s}row" % ns["m"]):
            cells = []
            for c in row.findall("m:c", ns):
                col = re.match(r"[A-Z]+", c.get("r", "A")).group(0)
                idx = 0
                for ch in col:
                    idx = idx * 26 + ord(ch) - 64
                while len(cells) < idx - 1:
                    cells.append("")
                f, v = c.find("m:f", ns), c.find("m:v", ns)
                if f is not None:
                    val = "=" + (f.text or "")
                elif c.get("t") == "s" and v is not None:
                    val = shared[int(v.text)]
                elif c.get("t") == "inlineStr":
                    val = "".join(t.text or "" for t in c.iter("{%s}t" % ns["m"]))
                else:
                    val = v.text if v is not None else ""
                cells.append(val)
            rows.append(cells)
        tabs[i] = (sh.get("name"), rows)
    return tabs


# ---------- checks ----------

def check(letter, tabs, defaults=None, template=False):
    """Return list of (status, message)."""
    out = []
    add = lambda s, m: out.append((s, m))
    if not tabs or 1 not in tabs:
        add("FAIL", "No first tab found. Put the families' contact columns on the first tab.")
        return out
    first_name, first_rows = tabs[1]
    headers = [h.strip() for h in first_rows[0]] if first_rows else []
    data = first_rows[1:]

    # header format and uniqueness
    seen = {}
    for i, h in enumerate(headers, start=1):
        if not h:
            add("FAIL", "Column %d on the first tab has no header." % i)
        elif not HEADER_OK.match(h):
            add("FAIL", "Header %r uses spaces or symbols. Use letters and numbers only (for example %r); "
                        "otherwise Gmail turns it into a position tag." % (h, re.sub(r"[^A-Za-z0-9]", "", h) or "Column%d" % i))
        key = h.lower()
        if h and key in seen:
            add("FAIL", "Header %r appears twice (columns %d and %d). Each header must be unique." % (h, seen[key], i))
        seen.setdefault(key, i)
    if headers and all(HEADER_OK.match(h) for h in headers if h) and len(seen) == len([h for h in headers if h]):
        add("PASS", "First-tab headers (%d) are unique and use letters and numbers only." % len(headers))

    # email column on the first tab
    email_cols = [h for h in headers if "email" in h.lower()]
    later = [n for k, (n, rows) in tabs.items() if k != 1 and rows and any("email" in c.lower() for c in rows[0])]
    if email_cols:
        add("PASS", "Email column on the first tab: %s." % ", ".join(email_cols))
    elif later:
        add("FAIL", "The email column is on a later tab (%s). Gmail reads contacts from the first tab only; move it to tab 1." % ", ".join(later))
    else:
        add("FAIL", "No email column on the first tab. Add one (for example 'Email').")

    # cells: text only, example emails
    for r, row in enumerate(data, start=2):
        for c, val in enumerate(row):
            if val.startswith("="):
                add("FAIL", "Row %d, column %d holds a formula (%s). Contacts must be plain text." % (r, c + 1, val[:30]))
        for c, h in enumerate(headers):
            if "email" in h.lower() and c < len(row) and row[c]:
                for addr in re.split(r"[;,\s]+", row[c].strip()):
                    if not addr:
                        continue
                    m = EMAIL.match(addr)
                    if not m:
                        add("FAIL", "Row %d: %r is not a valid single email address." % (r, addr))
                    elif template and not EXAMPLE_DOMAIN.search(m.group(1)):
                        add("FAIL", "Row %d: example email %r is not on example.com. In template mode, example rows "
                                    "must use made-up data." % (r, addr))

    # letter tags
    bad = BAD_PLACEHOLDER.findall(letter)
    if bad:
        add("FAIL", "Placeholders in the wrong format: %s. Gmail mail merge uses @Tag (for example @FirstName)." % ", ".join(sorted(set(bad))))
    used = []
    for t in TAG.findall(letter):
        if t not in used:
            used.append(t)
    if not used:
        add("WARN", "The letter has no @tags, so every family gets the same text.")
    lower_map = {h.lower(): h for h in headers}
    missing = []
    for t in used:
        if t in headers:
            continue
        if t.lower() in lower_map:
            missing.append(t)
            add("FAIL", "Tag @%s differs from header %r only in capitals. Make them match exactly." % (t, lower_map[t.lower()]))
        else:
            missing.append(t)
            add("FAIL", "Tag @%s has no matching header on the first tab." % t)
    if used and not missing:
        add("PASS", "All %d letter tags match a first-tab header: %s." % (len(used), ", ".join("@" + t for t in used)))
    unused = [h for h in headers if h and h not in used and "email" not in h.lower()]
    if unused:
        add("INFO", "Headers no tag uses (fine if intended): %s." % ", ".join(unused))

    # defaults
    if defaults is None:
        if used:
            add("WARN", "No defaults table. Set a default in Gmail for every optional tag; a blank value stops the merge.")
    else:
        drow = defaults[1:] if defaults and defaults[0] and defaults[0][0].lower().lstrip("@") in ("tag", "column", "field") else defaults
        dmap = {}
        for row in drow:
            if not row or not row[0]:
                continue
            tag = row[0].lstrip("@").strip()
            req = row[1].strip().lower() if len(row) > 1 else ""
            dflt = row[2].strip() if len(row) > 2 else ""
            dmap[tag] = (req, dflt)
        problems = 0
        for t in used:
            if t not in dmap:
                problems += 1
                add("WARN", "Tag @%s is not in the defaults table. Say whether it is required or give a default." % t)
            else:
                req, dflt = dmap[t]
                optional = req.startswith("n") or "optional" in req
                if optional and (not dflt or dflt in ("-", "–", "—")):
                    problems += 1
                    add("FAIL", "Optional tag @%s has no default value. A blank cell would stop Gmail's merge." % t)
        if used and not problems:
            add("PASS", "Every tag is marked required or has a default.")

    # letter wording
    if ATTACH.search(letter):
        add("WARN", "The letter mentions an attachment. Link a Drive file instead; attachments are copied to every recipient.")
    if VAGUE_LINK.search(letter):
        add("WARN", "Link text like 'click here' isn't descriptive. Name what the link opens.")
    return out


def summarize(results):
    fails = sum(1 for s, _ in results if s == "FAIL")
    warns = sum(1 for s, _ in results if s == "WARN")
    overall = "FAIL" if fails else ("PASS with warnings" if warns else "PASS")
    return overall, fails, warns


def main(argv):
    args = argv[1:]
    template = "--template" in args
    args = [a for a in args if a != "--template"]
    opts, pos = {}, []
    i = 0
    while i < len(args):
        if args[i] in ("--letter", "--sheet", "--defaults") and i + 1 < len(args):
            opts[args[i]] = args[i + 1]
            i += 2
        else:
            pos.append(args[i])
            i += 1
    try:
        if pos and not opts:
            text = sys.stdin.read() if pos[0] == "-" else open(pos[0], encoding="utf-8").read()
            letter, tabs, defaults = parse_draft(text)
        elif "--letter" in opts and "--sheet" in opts:
            letter = open(opts["--letter"], encoding="utf-8").read()
            sheet = opts["--sheet"]
            tabs = read_xlsx(sheet) if sheet.lower().endswith(".xlsx") else {1: ("CSV file", read_csv(sheet))}
            defaults = read_csv(opts["--defaults"]) if "--defaults" in opts else None
        else:
            print(__doc__)
            return 2
    except (OSError, KeyError, zipfile.BadZipFile, ET.ParseError) as e:
        print("Could not read the input: %s" % e)
        return 2
    results = check(letter, tabs, defaults, template)
    for s, m in results:
        print("%-4s %s" % (s, m))
    overall, fails, warns = summarize(results)
    print("\nOverall: %s (%d fail, %d warning)." % (overall, fails, warns))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
