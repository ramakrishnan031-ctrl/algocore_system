"""For each disposition row of sections n.2 and section 4 whose result column starts with MATCH, ISSUE or UNKNOWN,
check that at least one named record has that kind, and flag rows whose named records include none of that kind."""
import re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from records import parse
D = sys.argv[1]
files = ["part_AM.md", "part_EQ.md", "part_AR.md", "part_EJ.md"]
kind = {}
for r in parse([os.path.join(D, f) for f in files]):
    kind[r["id"]] = "ISSUE" if r["fields"]["Result and classification"].startswith("ISSUE") else "UNKNOWN"
for f in files:
    sec = None
    for line in open(os.path.join(D, f), encoding="utf-8"):
        if line.startswith("### "): sec = line.split()[1]
        if sec and sec.endswith(".4") and re.match(r"^\| [A-Z]{2}-\d\d \|", line):
            kind[line.split("|")[1].strip()] = "MATCH"
bad = 0
for f in files + ["part_S4.md"]:
    sec = None
    for n, line in enumerate(open(os.path.join(D, f), encoding="utf-8"), 1):
        if line.startswith("### "): sec = line.split()[1]
        if not line.startswith("| ") or not sec or not (sec.split(".")[1:2] == ["2"] or sec.startswith("4")): continue
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        res = c[-1]
        m = re.match(r"^(MATCH|ISSUE|UNKNOWN)", res)
        if not m: continue
        ids = re.findall(r"\b(?:AM|EQ|AR|EJ)-\d\d\b", " ".join(c[1:-1]))
        if not ids: continue
        # every record named inside the result's own parentheses must also exist with the kind stated before it
        kinds = {kind.get(i, "?") for i in ids}
        if m.group(1) not in kinds:
            bad += 1; print(f"{f}:{n}: result {m.group(1)} but records {ids} are {sorted(kinds)}")
        for k, rid in re.findall(r"\b(MATCH|ISSUE)\b[^;]*?\b((?:AM|EQ|AR|EJ)-\d\d)\b", res):
            if kind.get(rid) not in (k, "UNKNOWN" if k == "ISSUE" else k):
                bad += 1; print(f"{f}:{n}: '{k} ... {rid}' but {rid} is {kind.get(rid)}")
print("rows flagged", bad)
