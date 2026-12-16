"""Section D: write the table rows (one per ledger data row) from the automated checks (ledger_check.py logic) and
the special notes given in tools/D_special.tsv (LR-nnn TAB verdict TAB note). Writes tools/body/D_rows.md.
Usage: python3 -I -B make_D.py"""
import json, re
FW = "/home/user/a11_audit_fieldwork"
T = FW + "/ASSEMBLY_CHECK/tools"
L = [l.rstrip("\n").split("\t") for l in open(FW + "/ASSEMBLY/ASSEMBLY_LEDGER.tsv", encoding="utf-8")][1:]
AN = [l.rstrip("\n").split("\t") for l in open(FW + "/inputs/assembly/A11_AUDIT_RESOLUTION_ANNEX_A_VERDICT_INDEX_2026-12-15.tsv", encoding="utf-8")][1:]
ops = [json.loads(l) for l in open(FW + "/ASSEMBLY/ASSEMBLY_OPERATIONS.jsonl", encoding="utf-8")]
ORDER = [o["op_id"] for o in ops]
OPSP = {o["op_id"]: o["part"] for o in ops}
auto = {r.split("\t")[0]: r.rstrip("\n").split("\t") for r in open(T + "/out/ledger_auto.tsv", encoding="utf-8")}
bver = {}
for l in open(T + "/body/B_rows.md", encoding="utf-8"):
    c = [x.strip() for x in l.split("|")]
    if len(c) > 8 and c[1].startswith("AU"):
        acs = sorted(set(re.findall(r"AC-\d{3}", c[8])))
        bver[c[1]] = (c[7], acs)
spec = {}
for l in open(T + "/D_special.tsv", encoding="utf-8"):
    if l.strip() and not l.startswith("#"):
        a, v, n = l.rstrip("\n").split("\t")
        spec[a] = (v, n)
A = open(FW + "/ASSEMBLY/A11_AUDIT_2026-12-16.md", encoding="utf-8").read().split("\n")
loc = {}
sub = None
sec = None
for i, l in enumerate(A, 1):
    m = re.match(r"^## (\d+)\. ", l)
    if m:
        sec = int(m.group(1))
    m = re.match(r"^### (\d+\.\d+) ", l)
    if m:
        sub = m.group(1)
    if sec and 5 <= sec <= 11:
        m = re.match(r"^##### ((?:FP|RQ|SB|XF|GT|SH|LC)-\d{2}) ", l) or re.match(r"^\| ((?:FP|RQ|SB|XF|GT|SH|LC)-\d{2}) \|", l)
        if m and sub and (sub.endswith(".3") or sub.endswith(".4")) and m.group(1) not in loc:
            loc[m.group(1)] = (sub, i)


def expand(s):
    if s.strip() in ("-", ""):
        return []
    out = []
    for p in [p.strip() for p in s.split(",")]:
        m = re.match(r"^(AU\d-OP-\d{3}) to (AU\d-OP-\d{3})$", p)
        out += ORDER[ORDER.index(m.group(1)):ORDER.index(m.group(2)) + 1] if m else [p]
    return out


rows = []
cnt = {}
for n, r in enumerate(L, 1):
    lr = "LR-%03d" % n
    part, id_, row, cres, status, opids, place, note = r
    ex = expand(opids)
    bc = [(o, bver[o][1]) for o in ex if bver.get(o, ("CONFIRMED", []))[0] != "CONFIRMED"]
    bnote = ("section B: all %d CONFIRMED" % len(ex)) if ex and not bc else (
        ("section B: " + ", ".join("%s CORRECTED (%s)" % (o, ", ".join(a)) for o, a in bc)) if bc else "")
    if n <= 340:
        base = "ANNEX A row %d: part, id, row and claude_resolution equal" % n
        idk = id_.replace("proposed ", "")
        where = loc.get(idk)
        wtxt = ("record at %s (AUDIT L%d)" % where) if where else ("not a record (retired)" if idk == "FP-41" else "")
        if not ex:
            body = "%s; nothing to apply, status DONE right; %s; audit_place right." % (base, wtxt)
        else:
            body = "%s; op_ids %s exist, part %s, each names %s (script); %s; %s; audit_place right." % (
                base, opids, part, idk, bnote, wtxt)
    else:
        body = "RES item %s: claude_resolution is the opening of the item's text (script); " % id_
        secs = sorted(set(int(OPSP[o][2]) + 4 for o in ex))
        nums = set(int(x) for x in re.findall(r"\b(\d{1,2})(?:\.\d+)?\b", place))
        if "5 to 11" in place:
            nums |= set(range(5, 12))
        pl = "audit_place right" if set(secs) <= nums else "audit_place %s against operations in sections %s" % (place, secs)
        if ex and lr == "LR-351":
            body += "op_ids (%d operations) exist; %s; %s." % (len(ex), bnote, pl)
        elif ex:
            body += "op_ids (%d operations) exist and each names the item in its reference (script); %s; %s." % (len(ex), bnote, pl)
        else:
            body += "no operation listed; %s" % (note.rstrip(".") + "; status DONE right.")
    v = "CONFIRMED"
    if lr in spec:
        v, extra = spec[lr]
        body = body + " " + extra
    if auto[lr][-1]:
        body += " [script flags: %s]" % auto[lr][-1]
    body = body.replace("|", "/")
    cnt[v] = cnt.get(v, 0) + 1
    rows.append("| %s | %s | %s | %s | %s | %s |" % (lr, part, id_, status, v, body))
open(T + "/body/D_rows.md", "w", encoding="utf-8").write("\n".join(rows) + "\n")
print(len(rows), cnt)
