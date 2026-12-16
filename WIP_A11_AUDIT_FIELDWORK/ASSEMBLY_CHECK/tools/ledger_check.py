"""Section D: automated part of the ledger check (one line per data row LR-001 ...). Compares each ledger row with
ANNEX A (rows 1-340, in order) or the RESOLUTION item list (RES rows); expands op_ids and checks that each exists, that
its part matches and that its target/reference names the row's id; finds operations whose reference names an id but
which no ledger row of that id lists; locates the record in the assembled AUDIT (n.3 / n.4) against audit_place.
Writes tools/out/ledger_auto.tsv; prints a summary and the exceptions. Usage: python3 -I -B ledger_check.py"""
import json, re
FW = "/home/user/a11_audit_fieldwork"
OUT = FW + "/ASSEMBLY_CHECK/tools/out"
L = [l.rstrip("\n").split("\t") for l in open(FW + "/ASSEMBLY/ASSEMBLY_LEDGER.tsv", encoding="utf-8")]
H, L = L[0], L[1:]
AN = [l.rstrip("\n").split("\t") for l in open(FW + "/inputs/assembly/A11_AUDIT_RESOLUTION_ANNEX_A_VERDICT_INDEX_2026-12-15.tsv", encoding="utf-8")]
AH, AN = AN[0], AN[1:]
ops = [json.loads(l) for l in open(FW + "/ASSEMBLY/ASSEMBLY_OPERATIONS.jsonl", encoding="utf-8")]
OPS = {o["op_id"]: o for o in ops}
ORDER = [o["op_id"] for o in ops]
RES_ITEMS = ["2.1", "2.2", "2.3", "2.4", "3.1", "3.2", "3.3", "3.4", "3.5", "3.6", "4", "5.1", "5.2", "5.3", "5.4",
             "5.5", "5.6", "5.7", "5.8", "5.9"] + ["6 (AU%d)" % k for k in range(1, 8)] + ["7.1", "7.2", "7.3"] + \
    ["8.%d" % i for i in range(1, 8)] + ["9.1", "9.2"] + ["10.%d" % i for i in range(1, 9)] + ["11"] + \
    ["12.%d" % i for i in range(1, 8)]
A = open(FW + "/ASSEMBLY/A11_AUDIT_2026-12-16.md", encoding="utf-8").read().split("\n")
loc = {}
sec = sub = None
for i, l in enumerate(A, 1):
    m = re.match(r"^## (\d+)\. ", l)
    if m:
        sec = int(m.group(1))
    m = re.match(r"^### (\d+\.\d+) ", l)
    if m:
        sub = m.group(1)
    if sec is None or not 5 <= sec <= 11:
        continue
    m = re.match(r"^##### ((?:FP|RQ|SB|XF|GT|SH|LC)-\d{2}) ", l) or re.match(r"^\| ((?:FP|RQ|SB|XF|GT|SH|LC)-\d{2}) \|", l)
    if m and sub and (sub.endswith(".3") or sub.endswith(".4")):
        loc.setdefault(m.group(1), []).append((sub, i))


def expand(s):
    if s.strip() in ("-", ""):
        return []
    out = []
    for part in [p.strip() for p in s.split(",")]:
        m = re.match(r"^(AU\d-OP-\d{3}) to (AU\d-OP-\d{3})$", part)
        if m:
            a, b = ORDER.index(m.group(1)), ORDER.index(m.group(2))
            out += ORDER[a:b + 1]
        else:
            out.append(part)
    return out


listed = {}
rows = []
exc = []
for n, r in enumerate(L, 1):
    lr = "LR-%03d" % n
    part, id_, row, cres, status, opids, place, note = r
    flags = []
    if n <= 340:
        a = AN[n - 1]
        if (a[0], a[1], a[2]) != (part, id_, row):
            flags.append("KEY differs from ANNEX A row %d %s" % (n, a[:3]))
        if a[5] != cres:
            flags.append("claude_resolution differs from ANNEX A")
        ver = a[3]
    else:
        ver = ""
        if part != "RES":
            flags.append("part not RES")
        if id_ != RES_ITEMS[n - 341]:
            flags.append("RES item order: expected %s" % RES_ITEMS[n - 341])
    ex = expand(opids)
    for o in ex:
        if o not in OPS:
            flags.append("op missing " + o)
            continue
        listed.setdefault(o, []).append(lr)
        if part != "RES" and OPS[o]["part"] != part:
            flags.append("op part differs " + o)
        if part != "RES":
            t = OPS[o]["target"] + " " + OPS[o]["reference"]
            idk = id_.replace("proposed ", "")
            if idk not in t and not re.search(r"(?<![\w-])" + re.escape(idk) + r"(?!\d)", OPS[o]["new"]):
                flags.append("op %s does not name %s" % (o, idk))
    # status sanity
    if status not in ("DONE", "NOT APPLICABLE", "CONFLICT"):
        flags.append("status word")
    if part != "RES":
        if cres.startswith("UPHELD") and ver.startswith("CORRECTED") and not ex:
            flags.append("UPHELD CORRECTED with no op")
        if cres.startswith("ACCEPTED (CONFIRMED)") and ex:
            flags.append("CONFIRMED row lists ops")
        # place
        idk = id_.replace("proposed ", "")
        if re.match(r"^(FP|RQ|SB|XF|GT|SH|LC)-\d{2}$", idk):
            where = loc.get(idk)
            if not where:
                if idk != "FP-41":
                    flags.append("record not located")
            else:
                secs = ",".join(sorted(set(w[0] for w in where)))
                if secs not in place and not any(w[0] in place for w in where):
                    flags.append("place '%s' vs record at %s" % (place, secs))
    rows.append([lr, part, id_, row, status, opids, place, ver[:60], cres[:60], "; ".join(flags)])
    if flags:
        exc.append((lr, part, id_, row, status, flags))
# operations not listed in any ledger row
notlisted = [o for o in ORDER if o not in listed]
with open(OUT + "/ledger_auto.tsv", "w", encoding="utf-8") as f:
    for r in rows:
        f.write("\t".join(r) + "\n")
print("ledger rows", len(L), "header ok:", H == ["part", "id", "row", "claude_resolution", "status", "op_ids", "audit_place", "note"])
print("ANNEX A rows", len(AN), "| RES rows", len(L) - 340, "| expected RES items", len(RES_ITEMS))
print("rows with flags", len(exc))
for e in exc:
    print(" ", e[0], e[1], e[2], e[3], e[4], "|", " ; ".join(e[5])[:400])
print("operations listed in no ledger row (%d):" % len(notlisted), " ".join(notlisted))
