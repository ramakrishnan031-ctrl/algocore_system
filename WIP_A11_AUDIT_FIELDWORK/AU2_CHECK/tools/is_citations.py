"""Compare each AU2-IS-nnn 'Cited in' column (draft section 9) with the records that cite it (read-only)."""
import re
DRAFT = ("/home/user/a11_audit_fieldwork/AU2/"
         "A11_AU2_PROTECTION_FAILURE_RETRIES_EMERGENCY_EXIT_AUDIT_DRAFT.md")
lines = open(DRAFT, encoding="utf-8").read().split("\n")
# record spans: from a heading or table row naming RQ-nn
rec_of_line = {}
cur = None
for n, line in enumerate(lines, 1):
    if n >= 1378:
        cur = None
    m = re.match(r"^#+ RQ-(\d\d) ", line)
    if m:
        cur = "RQ-" + m.group(1)
    t = re.match(r"^\| RQ-(\d\d) \|", line)
    if t and 1349 <= n < 1378:
        rec_of_line[n] = "RQ-" + t.group(1)
        continue
    if cur and 310 <= n < 1378:
        rec_of_line[n] = cur
cites = {}
for n, rec in rec_of_line.items():
    for i in re.findall(r"AU2-IS-(\d{3})", lines[n - 1]):
        cites.setdefault(i, set()).add(rec)
for n, line in enumerate(lines, 1):
    m = re.match(r"^\| AU2-IS-(\d{3}) \|", line)
    if not m:
        continue
    i = m.group(1)
    col = line.rstrip().rstrip("|").split("|")[-1]
    listed = set("RQ-" + x for x in re.findall(r"RQ-(\d\d)", col))
    found = cites.get(i, set())
    if listed != found:
        print("AU2-IS-" + i, "listed-only:", sorted(listed - found), "records-only:", sorted(found - listed))
print("done")
