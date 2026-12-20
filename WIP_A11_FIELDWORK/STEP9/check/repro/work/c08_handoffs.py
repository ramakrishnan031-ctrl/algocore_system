"""C08: cross-topic handoffs and the boundary map.

Reads (git show 35a0516): the AUDIT (each part's section n.5 table; section 13.1; section 12 opening and 12.1), the
Open Issues Register (A11 summary rows and entries A11-01 to A11-05).
Writes raw/C08_handoffs.txt.

Reading rules:
- An n.5 data row is a table row of the part's section n.5 that is neither the header nor a separator.
- Owner topics named by a row: every token A01 to A20 in its first cell (A11 included, as AUDIT 13.1 lists it);
  other A11 parts named: every token AU1 to AU7 in its first cell.
- AUDIT 13.1 (line 11985) lists each n.5 row "grouped by the owner topic(s) the row's first cell names; a row naming
  two topics is listed under each", with "its cells after the first separated by ' ‖ '". The expected 13.1 rows are
  built from the n.5 rows by that rule (topics under "Owner topic Axx", parts under "Other part of this AUDIT:
  AUk") and compared with the 13.1 rows (subsection, part and place, first cell, the rest; whitespace normalised).
"""
import os
import re
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

out = lib.Out("C08_handoffs.txt")
A = lib.show_lines(lib.AUDIT)
TOP = re.compile(r"\bA(0[1-9]|1[0-9]|20)\b")
PRT = re.compile(r"\bAU([1-7])\b")

out.w("# C08 cross-topic handoffs and the boundary map (AUDIT and OIR at 35a0516)")
out.w("")
out.w("## A. Rows of each part's section n.5")
n5 = []
for part in lib.PARTS:
    sec = lib.PART_SECTION[part]
    s, e = lib.section_range(A, "### %d.5 " % sec)
    rows = lib.table_rows(A, s, e)
    out.w(part, "section %d.5 (lines %d-%d): rows %d" % (sec, s + 1, e, len(rows)))
    for ln, c in rows:
        tops = []
        for t in TOP.findall(c[0]):
            if "A" + t not in tops:
                tops.append("A" + t)
        prts = []
        for p in PRT.findall(c[0]):
            if "AU" + p not in prts:
                prts.append("AU" + p)
        n5.append({"part": part, "place": "%s, %d.5" % (part, sec), "line": ln, "first": c[0], "cells": c,
                   "topics": tops, "parts": prts})
        kind = ("names another topic" if [t for t in tops if t != "A11"] else
                ("names A11 or other A11 parts only" if (tops or prts) else "NAMES NO TOPIC"))
        out.w("   line", ln, "|", c[0][:70], "| topics:", ",".join(tops) or "-", "| parts:", ",".join(prts) or "-",
              "|", kind)
k = Counter()
for r in n5:
    k[("names another topic" if [t for t in r["topics"] if t != "A11"] else
       ("names A11 or other A11 parts only" if (r["topics"] or r["parts"]) else "NAMES NO TOPIC"))] += 1
out.w("n.5 rows in all:", len(n5), "|", dict(k))
noname = [(r["place"], r["line"]) for r in n5 if not r["topics"] and not r["parts"]]
out.w("rows naming no owner topic and no A11 part:", noname or "none")

# ---------------------------------------------------------------- B. 13.1
s131, e131 = lib.section_range(A, "### 13.1 ")
got = []
cur = None
for i in range(s131, e131):
    ln = A[i]
    m = re.match(r"^#### (Owner topic A\d\d|Other part of this AUDIT: AU\d)\s*$", ln)
    if m:
        cur = m.group(1)
        continue
    if cur is None:
        continue
    c = lib.split_row(ln)
    if not c or c[0].startswith("Owner topic (row") or all(set(x) <= set("-: ") and x for x in c):
        continue
    got.append((cur, lib.norm_ws(c[1]), lib.norm_ws(c[0]), lib.norm_ws(" | ".join(c[2:])), i + 1))
subs = []
for i in range(s131, e131):
    m = re.match(r"^#### (Owner topic A\d\d|Other part of this AUDIT: AU\d)\s*$", A[i])
    if m:
        subs.append(m.group(1))
out.w("")
out.w("## B. AUDIT 13.1 (lines %d-%d): subsections %d, rows %d" % (s131 + 1, e131, len(subs), len(got)))
exp = []
for r in n5:
    rest = lib.norm_ws(" ‖ ".join(r["cells"][1:]))
    for t in r["topics"]:
        exp.append(("Owner topic " + t, r["place"], lib.norm_ws(r["first"]), rest))
    for p in r["parts"]:
        exp.append(("Other part of this AUDIT: " + p, r["place"], lib.norm_ws(r["first"]), rest))
ce = Counter(exp)
cg = Counter(x[:4] for x in got)
missing = list((ce - cg).elements())
extra = list((cg - ce).elements())
out.w("expected 13.1 rows from the n.5 rows by 13.1's rule:", len(exp))
out.w("13.1 rows equal to an expected row (subsection, part and place, first cell, rest):",
      sum((ce & cg).values()))
out.w("expected but not in 13.1:", len(missing))
for x in missing:
    out.w("   ", x[0], "|", x[1], "|", x[2][:60], "|", x[3][:80])
out.w("in 13.1 but not expected:", len(extra))
for x in extra:
    ln = [g[4] for g in got if g[:4] == x]
    out.w("   ", x[0], "|", x[1], "|", x[2][:60], "| line", ln[:3], "|", x[3][:80])

# ---------------------------------------------------------------- C. counts by owner topic
out.w("")
out.w("## C. Handoff rows by owner topic: n.5 rows naming the topic, per part | 13.1 rows under the topic")
names = ["A%02d" % i for i in range(1, 21)] + ["AU%d" % i for i in range(1, 8)]
for t in names:
    per = Counter(r["part"] for r in n5 if t in r["topics"] or t in r["parts"])
    lab = ("Owner topic " + t) if t.startswith("A") and not t.startswith("AU") else ("Other part of this AUDIT: " + t)
    g = sum(1 for x in got if x[0] == lab)
    out.w(t, "| n.5 rows:", sum(per.values()), "|", ", ".join("%s %d" % (p, per[p]) for p in lib.PARTS if per[p])
          or "-", "| 13.1 rows:", g, "| subsection present:", lab in subs)
other = sorted(set(t for r in n5 for t in r["topics"] if t != "A11"))
out.w("other topics named by at least one n.5 row (%d):" % len(other), ", ".join(other))

# ---------------------------------------------------------------- D. section 12 and OIR A11-01 to A11-05
out.w("")
out.w("## D. The three items OPEN FOR RAMA")
s12, e12 = lib.section_range(A, "## 12. ")
intro = lib.find_line(A, "stay OPEN FOR RAMA: nothing here answers", s12, e12)
out.w("AUDIT 12 opening (line %s):" % intro, A[intro - 1][A[intro - 1].find("P7-S129, P7-S130 and P7-S132 stay"):][:160]
      if intro else "NOT FOUND")
s121, e121 = lib.section_range(A, "### 12.1 ")
for sid in ["P7-S129", "P7-S130", "P7-S132"]:
    fl = lib.find_line(A, "> - %s OPEN QUESTION" % sid, s121, e121)
    txt = A[fl - 1] if fl else ""
    out.w("12.1", sid, "| line", fl, "| 'OPEN FOR RAMA' in its quoted text:", "OPEN FOR RAMA" in txt)
O = lib.show_lines(lib.OIR)
summ, ents = lib.parse_oir_a11(O)
for eid in ["A11-01", "A11-02", "A11-03", "A11-04", "A11-05"]:
    srow = summ.get(eid)
    en = ents.get(eid)
    st = en["fields"].get("Status") if en else None
    q = en["fields"].get("Question or discrepancy") if en else None
    item = re.search(r"P7-S1\d\d(?: SQ\d)?", q[1]).group(0) if q and re.search(r"P7-S1\d\d", q[1]) else "?"
    out.w(eid, "| summary line", srow[1] if srow else "-", "| summary status:", srow[0][3][:70] if srow else "-")
    out.w("      entry line", en["line"] if en else "-", "| item:", item, "| Status (line %s):" % (st[0] if st else "-"),
          st[1][:110] if st else "-")
out.close()
print("n5 rows", len(n5), dict(k), "13.1 rows", len(got), "expected", len(exp), "missing", len(missing), "extra",
      len(extra))
