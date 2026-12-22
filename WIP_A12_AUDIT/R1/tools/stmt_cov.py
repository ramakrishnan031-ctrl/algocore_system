"""Which STUDY statements (EM/RC/SN/INV/HO-Snnn) the AUDIT cites, ranges 'X to Y' expanded within one prefix."""
import re, sys, glob, os
audit, folder = sys.argv[1], sys.argv[2]
defs = []
for f in sorted(glob.glob(os.path.join(folder, "evidence", "A12_*_2026-12-21.md"))):
    for line in open(f, encoding="utf-8"):
        m = re.match(r"^- (?:\*\*)?((?:EM|RC|SN|INV|HO)-S\d{3})", line)
        if m: defs.append(m.group(1))
order = {d: i for i, d in enumerate(defs)}
T = open(audit, encoding="utf-8").read()
cited = set(re.findall(r"\b(?:EM|RC|SN|INV|HO)-S\d{3}\b", T))
for a, b in re.findall(r"\b((?:EM|RC|SN|INV|HO)-S\d{3}) to ((?:EM|RC|SN|INV|HO)-S\d{3})\b", T):
    if a[:3] == b[:3] and a in order and b in order:
        for d in defs[order[a]:order[b] + 1]: cited.add(d)
by = {}
for d in defs:
    by.setdefault(d.split("-")[0], [0, 0, []])
    by[d.split("-")[0]][0] += 1
    if d in cited: by[d.split("-")[0]][1] += 1
    else: by[d.split("-")[0]][2].append(d)
for k, (n, c, miss) in by.items(): print(k, "defined", n, "cited", c, "not cited:", " ".join(miss))
