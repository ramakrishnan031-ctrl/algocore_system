#!/usr/bin/env python3
"""C13 Counts and the Topic Completion Register entry (step9-checker's own script, written before reading the
drafting helper's C13).

Sources (35a0516): the Topic Completion Register entry A11; the Audit Findings Register A11 header lines (the lines
between the section heading and "### A11 treatment decisions"); the Open Issues Register A11 "Source" and
"Discussion" lines; the Decision Register entries D-52 to D-56.
A. Every number in those lines (digits and number words), with its place and a short context; numbers that belong to
   identifiers, dates, times, section, step, round, revision, item and similar labels are left out by rule (listed).
B. Stale wording: "pending", "provisional", "until step", "not yet", "none yet", "not started", "to be", "will",
   "proposed", "IN PROGRESS", "when", and the last 400 characters of each status-like field.
Output: raw/V13_counts.txt.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

OUT = []


def w(s=""):
    OUT.append(s)


WORDS = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve",
         "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen", "twenty", "thirty",
         "forty", "fifty", "sixty", "seventy", "eighty", "ninety", "hundred"]
NUM_RE = re.compile(r"(?<![\w.\-/:`#])(\d{1,3}(?:,\d{3})+|\d+)(?![\w\-:/`]|\.\d)|\b((?:" + "|".join(WORDS) +
                    r")(?:-(?:" + "|".join(WORDS) + r"))?)\b", re.I)
LABEL_WORDS = ("section|sections|step|steps|round|rounds|revision|revisions|document|documents|item|items|line|lines|"
               "run|runs|appendix|rule|rules|option|options|phase|batch|batches|part|event|events|group|version|"
               "chapter|paragraph|paragraphs|row|rows|column|question|point|points|condition|conditions|entry|"
               "decision|decisions|check|checks|commit|layer|annex|note|stage")
LABEL_BEFORE = re.compile(r"(?i)\b(?:" + LABEL_WORDS + r")\s+(?:\d+(?:\.\d+)*\s*(?:,\s*|\s+(?:to|and|or)\s+))*$")
DATE_RANGE_AFTER = re.compile(r"^\s+(?:to|and)\s+\d{1,2}-[A-Z][a-z]{2}-\d{4}")


def segments():
    """List of (register, line, field, text)."""
    segs = []
    ls = lib.lines(lib.TCR)
    s, e = lib.section_bounds(ls, "## A11 — ")
    for i in range(s, e + 1):
        t = ls[i - 1]
        m = re.match(r"^\| ([^|]+?) \| (.*) \|$", t)
        if m and m.group(1) not in ("Field", "---"):
            segs.append(("TCR", i, m.group(1), m.group(2)))
    ls = lib.lines(lib.AFR)
    s, e = lib.section_bounds(ls, "## A11 — ")
    for i in range(s + 1, e + 1):
        t = ls[i - 1]
        if t.startswith("### "):
            break
        m = re.match(r"^\*\*([^*]+?):\*\* (.*)$", t)
        if m:
            segs.append(("AFR", i, m.group(1), m.group(2)))
    ls = lib.lines(lib.OIR)
    s, e = lib.section_bounds(ls, "## A11 — ")
    for i in range(s + 1, e + 1):
        t = ls[i - 1]
        m = re.match(r"^\*\*(Source|Discussion):\*\* (.*)$", t)
        if m:
            segs.append(("OIR", i, m.group(1), m.group(2)))
    ls = lib.lines(lib.DR)
    s = next(i for i, t in enumerate(ls, 1) if t.startswith("## D-52 —"))
    cur = None
    for i in range(s, len(ls) + 1):
        t = ls[i - 1]
        h = re.match(r"^## (D-\d+) —", t)
        if h:
            cur = h.group(1)
            if cur == "D-57":
                break
            segs.append(("DR", i, cur + " heading", t[3:]))
            continue
        if t.startswith("**Related documents:**"):
            break
        m = re.match(r"^\| ([^|]+?) \| (.*) \|$", t)
        if m and m.group(1) not in ("Field", "---"):
            segs.append(("DR", i, cur + " " + m.group(1), m.group(2)))
    return segs


def numbers(text):
    res = []
    for m in NUM_RE.finditer(text):
        a, b = m.span()
        tok = m.group(0)
        if m.group(1):
            if a > 0 and b < len(text) and text[a - 1] == "(" and text[b] == ")":
                continue
            if LABEL_BEFORE.search(text[max(0, a - 80):a]):
                continue
            if DATE_RANGE_AFTER.match(text[b:b + 30]):
                continue
        res.append((a, b, tok))
    return res


def ctx(text, a, b, before=48, after=72):
    s = text[max(0, a - before):a]
    t = text[b:b + after]
    return lib.norm(s) + " [" + text[a:b] + "] " + lib.norm(t)


STALE = [r"\bpending\b", r"\bprovisional(?:ly)?\b", r"\buntil step\b", r"\bnot yet\b", r"\bnone yet\b",
         r"\bnot started\b", r"\bto be\b", r"\bwill\b", r"\bproposed\b", r"\bIN PROGRESS\b", r"\bwhen\b",
         r"\bawait\w*\b", r"\bnext\b", r"\blater\b", r"\bbefore step\b", r"\buntil\b"]


def main():
    segs = segments()
    w("V13 — C13 counts and the Topic Completion Register entry (step9-checker, 35a0516)")
    w("")
    w("SEGMENTS (register, line, field, characters)")
    for r, i, f, t in segs:
        w("  %s L%d %s: %d" % (r, i, f, len(t)))
    w("")
    w("A. NUMBERS (register L<line> field @offset token | context)")
    total = 0
    for r, i, f, t in segs:
        for a, b, tok in numbers(t):
            total += 1
            w("  %s L%d %s @%d %s | %s" % (r, i, f, a, tok, ctx(t, a, b)))
    w("  total numbers: %d" % total)
    w("")
    w("B. STALE WORDING CANDIDATES (register L<line> field @offset word | context)")
    for r, i, f, t in segs:
        for rx in STALE:
            for m in re.finditer(rx, t, re.I if rx not in (r"\bIN PROGRESS\b",) else 0):
                w("  %s L%d %s @%d %s | %s" % (r, i, f, m.start(), m.group(0), ctx(t, m.start(), m.end(), 90, 110)))
    w("")
    w("B2. LAST 400 CHARACTERS OF EACH STATUS-LIKE FIELD")
    for r, i, f, t in segs:
        if f.endswith("Status") or f in ("Source", "Discussion", "Approval", "Closure date", "RECONCILED TOPIC RECORD",
                                         "AUDIT", "Issues raised with Rama", "Open issues", "STUDY"):
            w("  %s L%d %s: ...%s" % (r, i, f, lib.norm(t[-400:])))
    lib.write_raw("V13_counts.txt", OUT)


if __name__ == "__main__":
    main()
