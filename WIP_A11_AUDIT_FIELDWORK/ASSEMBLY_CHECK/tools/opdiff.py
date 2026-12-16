"""Word-level diff between two operations' texts (old or new of each).
Usage: python3 -I -B opdiff.py <op_a> <old|new> <op_b> <old|new> [width]"""
import json, sys, difflib, re
FW = "/home/user/a11_audit_fieldwork"
ops = {}
for l in open(FW + "/ASSEMBLY/ASSEMBLY_OPERATIONS.jsonl", encoding="utf-8"):
    o = json.loads(l)
    ops[o["op_id"]] = o
a = re.findall(r"\S+", ops[sys.argv[1]][sys.argv[2]])
b = re.findall(r"\S+", ops[sys.argv[3]][sys.argv[4]])
W = int(sys.argv[5]) if len(sys.argv) > 5 else 900
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
print("words %d / %d ratio %.3f" % (len(a), len(b), sm.ratio()))
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal":
        continue
    print("%s | A: %s | B: %s" % (tag, " ".join(a[i1:i2])[:W], " ".join(b[j1:j2])[:W]))
