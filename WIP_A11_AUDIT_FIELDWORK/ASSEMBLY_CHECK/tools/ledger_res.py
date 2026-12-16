"""Section D: RES rows. (a) each listed operation's reference names the RESOLUTION item; (b) each operation whose
reference names a RESOLUTION item of sections 2 to 12 is listed in that item's RES row. Usage: python3 -I -B ledger_res.py"""
import json, re
FW = "/home/user/a11_audit_fieldwork"
L = [l.rstrip("\n").split("\t") for l in open(FW + "/ASSEMBLY/ASSEMBLY_LEDGER.tsv", encoding="utf-8")][1:]
ops = [json.loads(l) for l in open(FW + "/ASSEMBLY/ASSEMBLY_OPERATIONS.jsonl", encoding="utf-8")]
OPS = {o["op_id"]: o for o in ops}
ORDER = [o["op_id"] for o in ops]


def expand(s):
    if s.strip() in ("-", ""):
        return []
    out = []
    for p in [p.strip() for p in s.split(",")]:
        m = re.match(r"^(AU\d-OP-\d{3}) to (AU\d-OP-\d{3})$", p)
        out += ORDER[ORDER.index(m.group(1)):ORDER.index(m.group(2)) + 1] if m else [p]
    return out


def items(ref):
    """RESOLUTION items named in a reference: 'RESOLUTION 2.1, 8.6', 'RESOLUTION 6 (AU1)', 'RESOLUTION 4 (LC-25), 13', '12 item 2'"""
    out = set()
    for seg in re.findall(r"RESOLUTION ([^;]*)", ref):
        toks = re.findall(r"(\d{1,2}(?:\.\d)?)(?: \((AU\d)\))?(?: item (\d))?", seg)
        for t, au, it in toks:
            if t == "6" and au:
                out.add("6 (%s)" % au)
            elif t == "12" and it:
                out.add("12.%s" % it)
            elif t == "10" and it:
                out.add("10.%s" % it)
            else:
                out.add(t)
    return out


res = {r[1]: (n, r) for n, r in enumerate(L, 1) if r[0] == "RES"}
print("(a) listed operations whose reference does not name the item:")
for it, (n, r) in res.items():
    for o in expand(r[5]):
        its = items(OPS[o]["reference"])
        # an op naming "6" with its part is the per-part item
        if it not in its and not (it.startswith("6 (") and ("6 (%s)" % OPS[o]["part"]) in its and it == "6 (%s)" % OPS[o]["part"]):
            print("   LR-%03d RES %s lists %s (ref: %s)" % (n, it, o, OPS[o]["reference"][:140]))
print("(b) operations naming an item whose RES row does not list them:")
for o in ORDER:
    for it in sorted(items(OPS[o]["reference"])):
        if it in res and o not in expand(res[it][1][5]):
            print("   %s names RESOLUTION %s; LR-%03d does not list it (kind %s, target %s)" % (o, it, res[it][0], OPS[o]["kind"], OPS[o]["target"][:50]))
