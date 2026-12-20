#!/usr/bin/env python3
"""C14 probe 2 (step9-checker): structure facts needed to check the drafting helper's C14 numbers. Prints to standard
output only (no file written): the AFR findings-table header, the field names of the OIR A11 entries, the TCR lines
206 and 211 around the deviation numbers and AUDIT 15.4 rows, and a few OIR Status fields."""
import collections
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

afr = lib.lines(lib.AFR)
rows, f0, f1 = lib.afr_a11_rows(afr)
print("AFR table header (line %d): %s" % (f0 - 2, afr[f0 - 3][:400]))
print("AFR table header (line %d): %s" % (f0 - 1, afr[f0 - 2][:400]))
oir = lib.lines(lib.OIR)
ent, summ, (o0, o1) = lib.oir_a11_entries(oir)
cnt = collections.Counter()
for k, e in ent.items():
    for f in e["fields"]:
        cnt[f] += 1
print("OIR A11 entries: %d; field names: %s" % (len(ent), dict(sorted(cnt.items()))))
tcr = lib.lines(lib.TCR)
for ln in (206, 211):
    t = tcr[ln - 1]
    for pat in (r"C-19 to C-37", r"C-38", r"rows 10 to 15", r"neither accepted nor rejected", r"15\.4"):
        for m in re.finditer(pat, t):
            print("TCR L%d [%s]: ...%s..." % (ln, pat, lib.norm(t[max(0, m.start() - 150):m.end() + 150])))
for k in ("A11-02", "A11-30", "A11-56", "A11-71", "A11-75"):
    e = ent[k]
    for f in ("Status", "Record IDs covered by this answer", "Raised with Rama", "Resolution"):
        if f in e["fields"]:
            print("OIR %s %s (L%d): %s" % (k, f, e["fields"][f][0], lib.norm(e["fields"][f][1])[:600]))
