#!/usr/bin/env python3
"""C14 probe (step9-checker): how the AFR rows, the AFR treatment-decision lines, the OIR summary rows and entries and
the TCR entry name a few records and questions. Prints to standard output only (no file written)."""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

want = sys.argv[1:] or ["FP-01", "FP-16", "SB-04", "SB-32", "RQ-06", "XF-22", "SH-29", "LC-25"]
afr = lib.lines(lib.AFR)
rows, s, e = lib.afr_a11_rows(afr)
for ln, c in rows:
    if c[0] in want:
        print("AFR row L%d %s | Classification: %s | Raised: %s | Treatment: %s | Status: %s" % (
            ln, c[0], lib.norm(c[10])[:90], lib.norm(c[12])[:160], lib.norm(c[13])[:160], c[14]))
a0, a1 = lib.section_bounds(afr, "## A11 — ")
for i in range(a0, s):
    t = afr[i - 1]
    for x in want:
        if re.search(r"\b%s\b" % re.escape(x), t):
            k = t.find(x)
            print("AFR L%d (%s): ...%s..." % (i, x, lib.norm(t[max(0, k - 150):k + 250])))
oir = lib.lines(lib.OIR)
ent, summ, (o0, o1) = lib.oir_a11_entries(oir)
for k in sorted(summ):
    ln, c = summ[k]
    hit = [x for x in want if re.search(r"\b%s\b" % re.escape(x), " ".join(c))]
    if hit:
        print("OIR summary %s L%d (%s): %s" % (k, ln, ",".join(hit), lib.norm(" | ".join(c))[:400]))
tcr = lib.lines(lib.TCR)
t0, t1 = lib.section_bounds(tcr, "## A11 — ")
for i in range(t0, t1 + 1):
    t = tcr[i - 1]
    for x in want:
        for m in re.finditer(r"\b%s\b" % re.escape(x), t):
            print("TCR L%d (%s): ...%s..." % (i, x, lib.norm(t[max(0, m.start() - 160):m.start() + 120])))
