"""Read-only recount of the HO ledger's disposition columns (sections 4 to 7).
Usage: python3 -I -B recount_ho.py <HO file>"""
import sys, re
text = open(sys.argv[1], encoding="utf-8").read()
secs = re.split(r"(?m)^## ", text)
def table_rows(body):
    rows = []
    for line in body.splitlines():
        if line.startswith("| ") and re.match(r"^\| \d+ \|", line):
            rows.append([c.strip() for c in line.strip().strip("|").split("|")])
    return rows
for s in secs:
    head = s.splitlines()[0] if s else ""
    if not re.match(r"[4-7]\.", head):
        continue
    body = s
    if head.startswith("7."):
        parts = body.split("Entries that name A12 outside the Owner field")
        own, men = table_rows(parts[0]), table_rows(parts[1]) if len(parts) > 1 else []
        cnt = {k: sum(1 for r in own if r[-1] == k) for k in "RAC"}
        print(f"SECTION 7 OWNER ROWS {len(own)}; R {cnt['R']} A {cnt['A']} C {cnt['C']}; MENTION ROWS {len(men)}")
        continue
    rows = table_rows(body)
    cnt = {k: sum(1 for r in rows if r[-1] == k) for k in "RAC"}
    other = [r[0] for r in rows if r[-1] not in "RAC"]
    print(f"SECTION {head.split('.')[0]} ROWS {len(rows)}; R {cnt['R']} A {cnt['A']} C {cnt['C']}; OTHER {len(other)}")
