"""Section D completeness aid: for each ANNEX A row whose verdict is CORRECTED (or NOT SUPPORTED) and whose resolution
is UPHELD (or partial), print the change markers "(1)".. found in the check row (by ANNEX A's check_file_line) and the
ledger row's operations with the change markers their references name. Usage: python3 -I -B ledger_cov.py [part]"""
import json, re, sys
FW = "/home/user/a11_audit_fieldwork"
AN = [l.rstrip("\n").split("\t") for l in open(FW + "/inputs/assembly/A11_AUDIT_RESOLUTION_ANNEX_A_VERDICT_INDEX_2026-12-15.tsv", encoding="utf-8")][1:]
L = [l.rstrip("\n").split("\t") for l in open(FW + "/ASSEMBLY/ASSEMBLY_LEDGER.tsv", encoding="utf-8")][1:]
ops = [json.loads(l) for l in open(FW + "/ASSEMBLY/ASSEMBLY_OPERATIONS.jsonl", encoding="utf-8")]
OPS = {o["op_id"]: o for o in ops}
ORDER = [o["op_id"] for o in ops]
CH = {k: open(FW + "/AU%d_CHECK/A11_AU%d_AUDIT_CHECK.md" % (k, k), encoding="utf-8").read().split("\n") for k in range(1, 8)}
only = sys.argv[1] if len(sys.argv) > 1 else None


def expand(s):
    if s.strip() in ("-", ""):
        return []
    out = []
    for p in [p.strip() for p in s.split(",")]:
        m = re.match(r"^(AU\d-OP-\d{3}) to (AU\d-OP-\d{3})$", p)
        out += ORDER[ORDER.index(m.group(1)):ORDER.index(m.group(2)) + 1] if m else [p]
    return out


for n, (a, l) in enumerate(zip(AN, L[:340]), 1):
    part, id_, row, ver, line, res = a
    if only and part != only:
        continue
    if not (ver.startswith("CORRECTED") or ver.startswith("NOT SUPPORTED") or row == "proposed"):
        continue
    k = int(part[2])
    txt = CH[k][int(line) - 1] if line.strip().isdigit() else ""
    marks = sorted(set(re.findall(r"\((\d{1,2})\)", txt)), key=int)
    ex = expand(l[5])
    print("LR-%03d %s %s %s | %s | res: %s | check L%s marks %s | len %d" % (n, part, id_, row, l[4], res[:50], line, marks, len(txt)))
    for o in ex:
        r = OPS[o]["reference"]
        print("     %s %s | %s | %s" % (o, OPS[o]["kind"], OPS[o]["target"][:40], r[:150]))

print("=" * 20, "GAPS (check-row change markers not named by any listed operation's reference, where some operation names markers)")
for n, (a, l) in enumerate(zip(AN, L[:340]), 1):
    part, id_, row, ver, line, res = a
    if not (ver.startswith("CORRECTED") or ver.startswith("NOT SUPPORTED")):
        continue
    k = int(part[2])
    txt = CH[k][int(line) - 1] if line.strip().isdigit() else ""
    marks = set(re.findall(r"\((\d{1,2})\)", txt))
    ex = expand(l[5])
    if not ex:
        print("LR-%03d %s %s %s: NO OPS (res %s; status %s; note %s)" % (n, part, id_, row, res[:60], l[4], l[7][:100]))
        continue
    named = set()
    whole = False
    for o in ex:
        r = OPS[o]["reference"]
        seg = r.split("RESOLUTION")[0]
        if id_ in seg:
            after = seg[seg.find(id_):]
            mm = re.findall(r"\((\d{1,2})\)", after)
            rng = re.findall(r"\((\d{1,2})\) to \((\d{1,2})\)", after)
            for x, y in rng:
                mm += [str(i) for i in range(int(x), int(y) + 1)]
            if not mm:
                whole = True
            named |= set(mm)
        else:
            whole = True
    if marks and not whole and not marks <= named:
        print("LR-%03d %s %s %s: check marks %s, ops name %s" % (n, part, id_, row, sorted(marks, key=int), sorted(named, key=int)))
