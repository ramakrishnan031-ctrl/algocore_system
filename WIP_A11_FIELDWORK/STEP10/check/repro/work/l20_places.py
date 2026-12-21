#!/usr/bin/env python3
"""A11 step 10, drafting helper, l20: every place in the record that quotes or counts one of the five AUDIT
correction candidates N1 to N5 (record section 23.1).
Run: python3 -I -B /home/user/a11_step10_fieldwork/draft/work/l20_places.py
Input: the record draft/A11_RECONCILED_TOPIC_RECORD_2026-12-20.md (its own text; subsection 23.1 itself, from its
heading to the heading of 23.2, is left out, because it states the five).
Method: each record line is matched against fixed patterns:
- N1: "5.2.2 UNKNOWN items allocated to AU1" (the committed row of AUDIT line 434); N2: "7.2.2 UNKNOWN items allocated
  to AU3" (line 436); N3: "A-097"; N4: "CONFIRMED 130", "answered 1" (as a whole number), "14.3 row A", "14.3, row A";
  N5: "L1-1735";
- an AUDIT line citation ("AUDIT line" or "AUDIT lines" followed by numbers joined by ", " or " and ") naming 305,
  434, 436, 9560 or 12783 (ranges "a to b" are not expanded);
- the labels N1 to N5 (whole words).
Units: record lines (one row per matching line, in record order; a line is listed once with every cell it matches).
Output: raw/L20_places.txt with table L20_PLACES and the counts per cell.
"""
import os
import re
import sys

sys.path.insert(0, "/home/user/a11_step10_fieldwork/check/repro/work")
import lib  # noqa: E402

REC = os.path.join(lib.F, "draft", "A11_RECONCILED_TOPIC_RECORD_2026-12-20.md")
LINES = {305: "N3", 434: "N1", 436: "N2", 9560: "N5", 12783: "N4"}
TEXT = [("N1", re.compile(re.escape("5.2.2 UNKNOWN items allocated to AU1"))),
        ("N2", re.compile(re.escape("7.2.2 UNKNOWN items allocated to AU3"))),
        ("N3", re.compile(r"\bA-097\b")),
        ("N4", re.compile(r"CONFIRMED 130\b")),
        ("N4", re.compile(r"\banswered 1\b(?![0-9])")),
        ("N4", re.compile(r"14\.3,? row A\b")),
        ("N5", re.compile(re.escape("L1-1735")))]
CIT = re.compile(r"AUDIT lines? ((?:\d+)(?:(?:, | and )\d+)*)")
LAB = re.compile(r"\b(N[1-5])\b")


def esc(s):
    return s.replace("|", "\\|")


def main():
    with open(REC, encoding="utf-8") as f:
        R = f.read().split("\n")
    out = ["L20 places: the record %s, subsection 23.1 left out" % os.path.basename(REC), ""]
    a = next(i for i, l in enumerate(R) if l.startswith("### 23.1 "))
    b = next(i for i, l in enumerate(R) if l.startswith("### 23.2 "))
    sec = "-"
    rows = []
    per = {k: 0 for k in ("N1", "N2", "N3", "N4", "N5")}
    for i, l in enumerate(R):
        if l.startswith("## ") or l.startswith("### "):
            sec = l.lstrip("#").strip()
        if a <= i < b:
            continue
        hits = []
        first = None
        for nid, rx in TEXT:
            m = rx.search(l)
            if m:
                hits.append((nid, m.group(0)))
                first = m.start() if first is None else min(first, m.start())
        for m in CIT.finditer(l):
            for n in re.split(r", | and ", m.group(1)):
                if int(n) in LINES:
                    hits.append((LINES[int(n)], "AUDIT line %s" % n))
                    first = m.start() if first is None else min(first, m.start())
        for m in LAB.finditer(l):
            hits.append((m.group(1), m.group(1)))
            first = m.start() if first is None else min(first, m.start())
        if not hits:
            continue
        cells = sorted({h[0] for h in hits})
        for c in cells:
            per[c] += 1
        words = []
        for h in hits:
            if h[1] not in words:
                words.append(h[1])
        st = max(0, first - 60)
        ex = l[st:st + 170].strip()
        rows.append("| %s | %s | %s | %s |" % (esc(sec[:70]), ", ".join(cells), esc("; ".join(words)),
                                                esc(("…" if st > 0 else "") + ex + ("…" if st + 170 < len(l) else ""))))
    out.append("BEGIN TABLE L20_PLACES")
    out.append("| Section | Cell(s) | Words matched | Excerpt of the line |")
    out.append("|---|---|---|---|")
    out.extend(rows)
    out.append("END TABLE L20_PLACES")
    out.append("matching lines outside 23.1: %d" % len(rows))
    out.append("lines per cell (a line can match several cells): " + "; ".join("%s %d" % (k, v) for k, v in
                                                                               per.items()))
    lib.write_raw("L20_places.txt", out)


if __name__ == "__main__":
    main()
