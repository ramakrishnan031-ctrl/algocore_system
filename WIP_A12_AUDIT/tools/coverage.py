"""Coverage check of the A12 AUDIT drafts: every STUDY point, UNKNOWN item and inherited A item
has a disposition row; every record ID named in a disposition exists. Prints counts by part."""
import re, sys, json, os
D = sys.argv[1]
parts = {"AM": "part_AM.md", "EQ": "part_EQ.md", "AR": "part_AR.md", "EJ": "part_EJ.md"}
rec_ids, match_ids = set(), set()
for p, f in parts.items():
    sec = None
    for line in open(os.path.join(D, f), encoding="utf-8"):
        m = re.match(r"^##### ([A-Z]{2}-\d\d) — ", line)
        if m: rec_ids.add(m.group(1))
        if line.startswith("### "): sec = line[4:8]
        if sec and sec.endswith(".4 ") and re.match(r"^\| [A-Z]{2}-\d\d \|", line):
            match_ids.add(line.split("|")[1].strip())
allrec = rec_ids | match_ids
expected_p = [f"EM-P{i:02d}" for i in range(1, 27)] + [f"RC-P{i:02d}" for i in range(1, 26)] + \
             [f"SN-P{i:02d}" for i in range(1, 18)] + [f"HO-P{i:02d}" for i in range(1, 5)]
expected_u = [f"EM-U{i:02d}" for i in range(1, 10)] + [f"RC-U{i:02d}" for i in range(1, 9)] + \
             [f"SN-U{i:02d}" for i in range(1, 7)] + [f"HO-U{i:02d}" for i in range(1, 3)]
disp = {}  # item -> list of (part, records)
cited = set()
for p, f in list(parts.items()) + [("S4", "part_S4.md"), ("S9", None)]:
    if f is None: continue
    for line in open(os.path.join(D, f), encoding="utf-8"):
        if not line.startswith("| "): continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        m = re.match(r"^((?:EM|RC|SN|HO)-[PU]\d\d)", cells[0])
        if m:
            disp.setdefault(m.group(1), []).append(p)
        for c in cells[1:]:
            for rid in re.findall(r"\b(AM|EQ|AR|EJ)-(\d\d)\b", c):
                cited.add("-".join(rid))
# HO-P01 is disposed of in section 9 (records observation); HO-P02 in EJ 8.2.3; HO-P03/P04 in S4 text
txt = {k: open(os.path.join(D, v), encoding="utf-8").read() for k, v in list(parts.items()) + [("S4", "part_S4.md")]}
for hp in ["HO-P01", "HO-P02", "HO-P03", "HO-P04"]:
    if hp not in disp:
        where = [k for k, t in txt.items() if hp in t]
        disp[hp] = ["text:" + ",".join(where) if where else "MISSING"]
miss_p = [x for x in expected_p if x not in disp]
miss_u = [x for x in expected_u if x not in disp]
print("records: ISSUE/UNKNOWN blocks", len(rec_ids), "MATCH rows", len(match_ids))
print("points expected", len(expected_p), "missing", miss_p)
print("unknowns expected", len(expected_u), "missing", miss_u)
bad = sorted(c for c in cited if c not in allrec)
print("record IDs cited in tables but not defined:", bad)
from collections import Counter
cp = Counter(); cu = Counter()
for x in expected_p:
    for p in sorted(set(disp[x])): cp[(x[:2], p)] += 1
for x in expected_u:
    for p in sorted(set(disp[x])): cu[(x[:2], p)] += 1
print("points by (file, part):", dict(cp))
print("unknowns by (file, part):", dict(cu))
multi = {x: sorted(set(v)) for x, v in disp.items() if len(set(v)) > 1}
print("items disposed in more than one part:", multi)
json.dump({k: sorted(set(v)) for k, v in disp.items()}, open("/home/user/a12_work/audit/tools/disp.json", "w"), indent=0)
