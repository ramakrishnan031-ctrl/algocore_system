"""For every PLAIN operation: the differing segments between old and new (word level), to confirm that only a working
reference was replaced by plain words. Usage: python3 -I -B plaincheck.py [part]"""
import json, sys, difflib, re
FW = "/home/user/a11_audit_fieldwork"
part = sys.argv[1] if len(sys.argv) > 1 else None
for l in open(FW + "/ASSEMBLY/ASSEMBLY_OPERATIONS.jsonl", encoding="utf-8"):
    o = json.loads(l)
    if o["kind"] != "PLAIN" or (part and o["part"] != part):
        continue
    a = re.findall(r"\S+|\s+", o["old"])
    b = re.findall(r"\S+|\s+", o["new"])
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    segs = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag != "equal":
            segs.append("%r -> %r" % ("".join(a[i1:i2]), "".join(b[j1:j2])))
    print(o["op_id"], "| ref:", o["reference"][:60], "| len old/new %d/%d |" % (len(o["old"]), len(o["new"])), " ; ".join(segs))
