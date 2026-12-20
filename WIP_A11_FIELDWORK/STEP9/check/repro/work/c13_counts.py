"""C13 Counts and the Topic Completion Register entry (A11 step 9, drafting helper) - part A, the stated values.

Reads at 35a0516 (git show): the Topic Completion Register entry A11 (its field rows), the Audit Findings Register
A11 header lines ("Source", "Entries", "How this section is built") and its "A11 counts" table, the Open Issues
Register A11 "Source" line and "Discussion" note, and Decision Register D-52 to D-56 (their rows).
Writes raw/C13_stated.txt: every sentence of these texts that holds a number which may be a count (dates, times,
IDs, section, step, round, line, item and row numbers left out by the rules below), each such number marked [[n]];
and every sentence with wording that may be stale ("pending", "provisional", "until step", "not yet", "to be",
"will", "next", "awaiting", "planned", "proposed", "IN PROGRESS", "not started", "for ChatGPT's review",
"for review", "at step", "after step", "before step"). Deterministic; no timestamps.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

out = lib.Out("C13_stated.txt")
W = out.w


def sentences(text):
    res = []
    start = 0
    depth = 0
    inq = False
    n = len(text)
    for i, ch in enumerate(text):
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth = max(0, depth - 1)
        elif ch == '"':
            inq = not inq
        elif ch in ".;" and depth == 0 and not inq and i + 2 < n and text[i + 1] == " " and \
                re.match(r"[A-Z(\"'`«]", text[i + 2]):
            res.append(text[start:i + 1])
            start = i + 2
    res.append(text[start:])
    return [s for s in res if s.strip()]


def lines_of(path):
    ls = lib.show_lines(path)
    if ls and ls[-1] == "":
        ls = ls[:-1]
    return ls


tcr = lines_of(lib.TCR)
afr = lines_of(lib.AFR)
oir = lines_of(lib.OIR)
dr = lines_of(lib.DR)

units = []  # (label, line, text)
ts, te = lib.section_range(tcr, "## A11 ")
for i in range(ts, te):
    c = lib.split_row(tcr[i])
    if c and len(c) >= 2 and c[0] not in ("Field", "---") and not set(c[0]) <= set("-:"):
        units.append(("TCR %s" % c[0], i + 1, " | ".join(c[1:])))
fs, fe = lib.section_range(afr, "## A11 ")
for i in range(fs, fe):
    ln = afr[i]
    m = re.match(r"^\*\*(Source|Entries|How this section is built):\*\* (.*)$", ln)
    if m:
        units.append(("AFR %s" % m.group(1), i + 1, m.group(2)))
cs, ce = lib.section_range(afr, "### A11 counts")
for i in range(cs, ce):
    c = lib.split_row(afr[i])
    if c and c[0] not in ("Result",) and not set(c[0]) <= set("-:"):
        units.append(("AFR A11 counts", i + 1, " | ".join(c)))
os_, oe = lib.section_range(oir, "## A11 ")
for i in range(os_, oe):
    m = re.match(r"^\*\*(Source|Discussion):\*\* (.*)$", oir[i])
    if m:
        units.append(("OIR %s" % m.group(1), i + 1, m.group(2)))
d52 = lib.section_range(dr, "## D-52 ")[0]
d56e = lib.section_range(dr, "## D-56 ")[1]
cur = None
for i in range(d52, d56e):
    ln = dr[i]
    m = re.match(r"^## (D-5[2-6]) ", ln)
    if m:
        cur = m.group(1)
        units.append(("DR %s heading" % cur, i + 1, ln[3:]))
        continue
    c = lib.split_row(ln)
    if c and len(c) >= 2 and c[0] not in ("Field", "---") and not set(c[0]) <= set("-:"):
        units.append(("DR %s %s" % (cur, c[0]), i + 1, " | ".join(c[1:])))
    elif ln.strip() and not c:
        units.append(("DR %s text" % cur, i + 1, ln))

NUM = re.compile(r"(?<![\w.:/#-])(\d{1,3}(?:,\d{3})+|\d+)(?![\w:/-]|\.\d)")
NOT_BEFORE = re.compile(
    r"(?:\bD-\d\d \(|\b(?:[Ss]ections?|[Ss]teps?|Rounds?|lines?|L|Document|Revision|Table|rule|Q|R|P|S|M|C|F|E|H|"
    r"item|items|row|rows)\s?|[-–]\s?|\bto\s(?=$)|\bitems? \d+ to\s|\brows? \d+ to\s|\brows? \d+(?:, \d+)*,? and\s)$")
STALE = re.compile(r"\b(pending|provisional(?:ly)?|until step \d+|not yet|to be|will|next|awaiting|planned|proposed|"
                   r"IN PROGRESS|not started|for ChatGPT's review|for review|at step \d+|after step \d+|"
                   r"before step \d+)\b", re.I)

W("C13 STATED VALUES AND WORDING (raw output of work/c13_counts.py, part A; files at %s)" % lib.COMMIT_FULL)
W("Units read: %d (TCR entry A11 rows %d-%d; AFR A11 header lines and 'A11 counts'; OIR A11 Source and Discussion; "
  "DR D-52 to D-56 lines %d-%d)" % (len(units), ts + 1, te, d52 + 1, d56e))
W("")
W("A. SENTENCES WITH A NUMBER THAT MAY BE A COUNT (number marked [[n]])")
total_c = 0
for label, lno, text in units:
    sents = sentences(text)
    for k, s in enumerate(sents):
        marks = []
        for m in NUM.finditer(s):
            pre = s[max(0, m.start() - 14):m.start()]
            if NOT_BEFORE.search(pre):
                continue
            post = s[m.end():m.end() + 6]
            if re.match(r"^-(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)", post) or \
                    re.match(r"^\s?(?:IST|am|pm)\b", post):
                continue
            if re.match(r"^(?:19|20)\d\d$", m.group(1)):
                continue
            marks.append(m)
        if not marks:
            continue
        total_c += len(marks)
        t = s
        for m in reversed(marks):
            t = t[:m.start()] + "[[" + m.group(1) + "]]" + t[m.end():]
        W("%s (line %d, sentence %d): %s" % (label, lno, k + 1, lib.norm_ws(t)))
W("Numbers marked: %d" % total_c)
W("")
W("B. WORDING THAT MAY BE STALE")
total_s = 0
for label, lno, text in units:
    for k, s in enumerate(sentences(text)):
        hits = sorted(set(m.group(1) for m in STALE.finditer(s)))
        if hits:
            total_s += 1
            W("%s (line %d, sentence %d) %s: %s" % (label, lno, k + 1, hits, lib.norm_ws(s)))
W("Sentences: %d" % total_s)
p = out.close()
print("wrote", p)
