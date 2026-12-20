#!/usr/bin/env python3
"""FOR STEP 10 lists (A11 step 9, drafting helper; read-only). Not a check: the lists section 5 of the results refers to.

Reads (git show 35a0516, through work/lib.py) the Open Issues Register's A11 part (summary table and entry headings)
and the AUDIT's record blocks. Writes raw/C50_step10.txt:
  A. every A11 entry, A11-01 to A11-84: summary line, entry heading line, the three summary cells as recorded;
  B. the status cells grouped by their opening words (up to the first "(" or ":"), with the entries in each;
  C. the entries grouped by the opening words of their subject cell (the kind the register names);
  D. the 14 UNKNOWN / NOT ESTABLISHED blocks and the entries whose summary row names each;
  E. the five contested KNOWN DEFECT readings and their entries.
Deterministic; no timestamps. Wording of earlier topics' statuses that the briefs keep out of the results is masked
the same way as in work/c14_registers.py.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

out = lib.Out("C50_step10.txt")
ELIDE = re.compile(r"(?i)\bAGREED" + r" in part\b")


def W(*parts):
    out.w(*[ELIDE.sub("<treatment as that entry records it>", str(p)) for p in parts])


OIRL = lib.show_lines(lib.OIR)
summ, ents = lib.parse_oir_a11(OIRL)
A = lib.show_lines(lib.AUDIT)
recs = lib.parse_audit_records(A)
REC = re.compile(lib.ID_RE)

W("C50 — FOR STEP 10 LISTS — raw output of work/c50_step10.py")
W("Commit: %s; Open Issues Register %s" % (lib.COMMIT_FULL, lib.OIR))
W("")
W("=" * 100)
W("A. EVERY A11 ENTRY (summary row cells as recorded: ID | subject | raised | status)")
ids = sorted(summ, key=lambda k: int(k[4:]))
for k in ids:
    c, ln = summ[k]
    hl = ents.get(k, {}).get("line")
    W("  %s | summary line %d | entry line %s" % (k, ln, hl))
    W("     subject: %s" % c[1])
    W("     raised:  %s" % (c[2] if len(c) > 2 else "-"))
    W("     status:  %s" % (c[3] if len(c) > 3 else "-"))
W("  entries in the summary table: %d; entry headings: %d; summary rows without a heading: %s; headings without a "
  "summary row: %s" % (len(summ), len(ents), sorted(set(summ) - set(ents)) or "none",
                       sorted(set(ents) - set(summ)) or "none"))
nopen = [k for k in ids if len(summ[k][0]) > 3 and "OPEN" in summ[k][0][3]]
W("  summary status cells containing the word OPEN: %d of %d; without it: %s" % (
    len(nopen), len(ids), [k for k in ids if k not in nopen] or "none"))
W("")

W("=" * 100)
W("B. STATUS CELLS BY THEIR OPENING WORDS")
groups = {}
for k in ids:
    st = summ[k][0][3] if len(summ[k][0]) > 3 else ""
    m = re.match(r"^([^(:]*(?::\s*[^(:]*)?)", st)
    key = (m.group(1) if m else st).strip()
    groups.setdefault(key, []).append(k)
for key in sorted(groups, key=lambda x: (-len(groups[x]), x)):
    W("  %d | %s | %s" % (len(groups[key]), key, ", ".join(groups[key])))
W("")

W("=" * 100)
W("C. ENTRIES BY THE OPENING WORDS OF THEIR SUBJECT CELL")
kinds = {}
for k in ids:
    sub = summ[k][0][1]
    m = re.match(r"^(.*?)(?:\(|;|,| Q\d| R-\d| item\b|$)", sub)
    key = (m.group(1) if m else sub).strip()
    kinds.setdefault(key, []).append(k)
for key in sorted(kinds, key=lambda x: int(kinds[x][0][4:])):
    W("  %d | %s | %s" % (len(kinds[key]), key, ", ".join(kinds[key])))
W("")

W("=" * 100)
W("D. THE UNKNOWN / NOT ESTABLISHED BLOCKS AND THE ENTRIES WHOSE SUMMARY ROW NAMES EACH")
unk = [r for r in recs if r["result"] == "UNKNOWN / NOT ESTABLISHED"]
for r in unk:
    named = [k for k in ids if re.search(r"\b%s\b" % r["id"], summ[k][0][1])]
    W("  %s (%s, section %s, heading line %d): entries %s" % (r["id"], r["part"], r["section"], r["line"],
                                                             ", ".join(named) or "none"))
W("  (%d blocks)" % len(unk))
W("")

W("=" * 100)
W("E. THE CONTESTED KNOWN DEFECT READINGS (entries whose subject names a contested reading)")
for k in ids:
    sub = summ[k][0][1]
    if "contested KNOWN DEFECT reading" in sub:
        W("  %s (summary line %d): %s | %s" % (k, summ[k][1], sub, summ[k][0][3]))
W("")
print("C50: wrote", out.close())
