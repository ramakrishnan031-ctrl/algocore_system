"""Section J: the assembler's progress log (read only). Lists every backup result line (SAVED AND VERIFIED or FAIL)
with its IST time, the gaps between consecutive SAVED lines, the largest gap, the lines that name a git grep, an
exclusion, D-07 or the legacy clone, and every "done" step line that no backup line follows before the next step line.
Usage: python3 -I -B j_gaps.py
"""
import re

import sys
OK = ("/home/user/a11_audit_fieldwork/ASSEMBLY/PROGRESS_LOG.md", "/home/user/a11_audit_fieldwork/ASSEMBLY_CHECK/PROGRESS_LOG.md")
P = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] in OK else OK[0]
lines = open(P, encoding="utf-8").read().rstrip("\n").split("\n")


def tmin(l):
    m = re.match(r"^\d\d-\w{3}-\d{4} (\d\d):(\d\d) IST", l)
    return int(m.group(1)) * 60 + int(m.group(2)) if m else None


saved = []
for i, l in enumerate(lines):
    if "backup" in l and ("SAVED AND VERIFIED" in l or "FAIL" in l):
        kind = "SAVED" if "SAVED AND VERIFIED" in l and "FAIL" not in l.split("SAVED AND VERIFIED")[0][-60:] else "FAIL"
        if "SAVED AND VERIFIED" in l:
            kind = "SAVED"
        print("L%-3d %s %s %s" % (i + 1, l[12:21], kind, re.sub(r".*?(backup[^:]*):.*", r"\1", l)[:70]))
        if kind == "SAVED":
            saved.append((tmin(l), i + 1))
gaps = [(b[0] - a[0], a[1], b[1]) for a, b in zip(saved, saved[1:])]
print("SAVED lines:", len(saved), "; largest gap (min):", max(gaps)[0] if gaps else None,
      "; gaps over 15 min:", [g for g in gaps if g[0] > 15] or "none")
print("gaps (min, from line, to line):", gaps)
for i, l in enumerate(lines):
    if re.search(r"git grep|exclude|D-07|legacy clone|970aabf|trading-system", l):
        print("GREP/LEGACY L%d: %s" % (i + 1, l[:240]))
# step lines ("done", "written", "rebuilt", "regenerated") with no backup line before the next such step line
steps = [i for i, l in enumerate(lines) if re.search(r"\b(done|rebuilt|regenerated|tightened|written)\b", l) and "backup" not in l
         and "CONTEXT COMPACTION" not in l and "resumed" not in l]
for a, b in zip(steps, steps[1:] + [len(lines)]):
    between = lines[a + 1:b]
    if not any("backup" in x and "SAVED AND VERIFIED" in x for x in between):
        print("STEP WITHOUT OWN BACKUP L%d: %s" % (a + 1, lines[a][:200]))
