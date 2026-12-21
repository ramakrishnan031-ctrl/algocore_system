"""Check that section 2.5's table names every ISSUE record and that every ID it names exists with the right kind."""
import re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from records import parse
D = sys.argv[1]
recs = parse([os.path.join(D, f) for f in ["part_AM.md", "part_EQ.md", "part_AR.md", "part_EJ.md"]])
issue = {r["id"] for r in recs if r["fields"]["Result and classification"].startswith("ISSUE")}
unk = {r["id"] for r in recs if r["id"] not in issue}
match = set()
for f in ["part_AM.md", "part_EQ.md", "part_AR.md", "part_EJ.md"]:
    sec = None
    for line in open(os.path.join(D, f), encoding="utf-8"):
        if line.startswith("### "): sec = line.split()[1]
        if sec and sec.endswith(".4") and re.match(r"^\| [A-Z]{2}-\d\d \|", line):
            match.add(line.split("|")[1].strip())
text = open(os.path.join(D, "front.md"), encoding="utf-8").read()
block = text.split("### 2.5")[1].split("### 2.6")[0]
named_i, named_m = set(), set()
for line in block.splitlines():
    if line.startswith("| ") and not line.startswith("| #"):
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(c) >= 4:
            named_i |= set(re.findall(r"\b[A-Z]{2}-\d\d\b", c[2])); named_m |= set(re.findall(r"\b[A-Z]{2}-\d\d\b", c[3]))
print("ISSUE", len(issue), "UNKNOWN", len(unk), "MATCH", len(match))
print("ISSUE records not named:", sorted(issue - named_i))
print("ISSUE column IDs that are not ISSUE/UNKNOWN:", sorted(named_i - issue - unk))
print("MATCH column IDs that are not MATCH:", sorted(named_m - match))
print("MATCH rows not named (fine):", len(match - named_m))
