#!/usr/bin/env python3
"""C14 probe 3 (step9-checker): formats needed for the checks of the drafting helper's C14 numbers. Prints to standard
output only (no file written)."""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

afr = lib.lines(lib.AFR)
a0, a1 = lib.section_bounds(afr, "## A11 — ")
for i in range(a0, a1 + 1):
    t = afr[i - 1]
    if re.match(r"^(Batch B\d\d|Part AU\d) of A11's issue discussion", t):
        print("AFR L%d: %s" % (i, lib.norm(t)[:230]))
oir = lib.lines(lib.OIR)
ent, summ, (o0, o1) = lib.oir_a11_entries(oir)
n = 0
for i in range(o0, o1 + 1):
    t = oir[i - 1]
    for m in re.finditer(r"Record IDs covered", t):
        n += 1
        if n <= 4:
            print("OIR L%d: ...%s..." % (i, lib.norm(t[max(0, m.start() - 60):m.end() + 160])))
print("OIR 'Record IDs covered' occurrences: %d" % n)
for k in ("A11-01", "A11-62", "A11-77", "A11-81", "A11-82", "A11-83", "A11-84"):
    print("OIR summary %s: %s" % (k, lib.norm(" | ".join(summ[k][1]))[:420]))
    print("   heading: %s" % ent[k]["title"][:200])
heads = [(i, oir[i - 1]) for i in range(1, len(oir) + 1) if re.match(r"^### A(0[1-9]|10)-\d\d — ", oir[i - 1])]
print("earlier topics' entry headings in the OIR: %d; first: %s" % (len(heads), heads[0][1][:100] if heads else "-"))
