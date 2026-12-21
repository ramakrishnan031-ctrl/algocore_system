"""Cross-reference check of the A12 STUDY folder: every EM/RC/SN/INV/HO statement ID cited is defined once.
Usage: python3 -I -B check_refs.py <folder>   (reads *.md in the folder and its evidence/ subfolder)
Defined = a line in an evidence file starting '- <ID> ' or '- <ID>:' or '- **<ID>**'. Cited = any other occurrence; 'X to Y' ranges cite
both ends. Prints counts, duplicates and undefined citations.
"""
import glob
import os
import re
import sys

ID = r"(?:EM|RC|SN|INV|HO)-[SUP]\d{2,3}"
root = sys.argv[1]
files = sorted(glob.glob(os.path.join(root, "*.md")) + glob.glob(os.path.join(root, "evidence", "*.md")))
defs, cites = {}, {}
for f in files:
    name = os.path.basename(f)
    for n, line in enumerate(open(f, encoding="utf-8"), 1):
        m = re.match(r"^- (?:\*\*)?(" + ID + r")(?:\*\*)?[ :]", line)
        if m and os.sep + "evidence" + os.sep in f:
            defs.setdefault(m.group(1), []).append(f"{name}:{n}")
        for c in re.findall(ID, line):
            cites.setdefault(c, set()).add(name)
dups = {k: v for k, v in defs.items() if len(v) > 1}
undef = sorted(k for k in cites if k not in defs)
print(f"FILES {len(files)}; DEFINED {len(defs)}; CITED DISTINCT {len(cites)}; DUPLICATE DEFS {len(dups)}; UNDEFINED {len(undef)}")
for k, v in sorted(dups.items()):
    print("DUP", k, v)
for k in undef:
    print("UNDEF", k, sorted(cites[k]))
