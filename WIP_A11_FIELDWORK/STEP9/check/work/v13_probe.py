#!/usr/bin/env python3
"""C13 probe (step9-checker): the 'Depends on' fields of the records that name P7-S129, P7-S130 or P7-S132, and the
statements of AUDIT section 12 and 15.4 rows 2 and 3 about them. Prints to standard output only (no file written)."""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

als = lib.lines(lib.AUDIT)
_s, _subs, blocks, mrows = lib.audit_structure(als)
want = ["FP-40", "LC-16", "LC-25", "RQ-06", "XF-09", "XF-61", "XF-48", "GT-43", "GT-47", "GT-03", "FP-02"]
for b in blocks:
    if b.id in want:
        ln, txt = b.field("Depends on")
        print("%s (%s, block L%d) Depends on L%s: %s" % (b.id, lib.result_word(b), b.line, ln,
                                                         lib.norm(txt or "-")[:260]))
for rid, ln, cells, sb in mrows:
    if rid in want:
        print("%s MATCH row L%d (%s): %s" % (rid, ln, sb, lib.norm(" | ".join(cells))[:200]))
s12 = next(i for i, t in enumerate(als, 1) if t.startswith("## 12. "))
s13 = next(i for i, t in enumerate(als, 1) if t.startswith("## 13. "))
for i in range(s12, s13):
    t = als[i - 1]
    if re.search(r"\b(?:20|twenty)\b|depend", t, re.I):
        print("S12 L%d: %s" % (i, lib.norm(t)[:300]))
i154 = next(i for i, t in enumerate(als, 1) if t.startswith("### 15.4"))
for i in range(i154, i154 + 8):
    t = als[i - 1]
    if re.match(r"^\| [23] \|", t):
        print("15.4 L%d: %s" % (i, lib.norm(t)[:900]))
