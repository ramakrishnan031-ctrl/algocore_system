"""Word-level diff between an operation's new text and a passage of a check or draft file.
Usage: python3 -I -B propdiff.py <op_id> <file> <start_marker> [<end_marker>]
Prints only the differing segments."""
import json, sys, difflib, re
FW = "/home/user/a11_audit_fieldwork"
op = None
for l in open(FW + "/ASSEMBLY/ASSEMBLY_OPERATIONS.jsonl", encoding="utf-8"):
    o = json.loads(l)
    if o["op_id"] == sys.argv[1]:
        op = o
src = open(sys.argv[2], encoding="utf-8").read()
i = src.find(sys.argv[3])
if i < 0:
    sys.exit("start marker not found")
j = src.find(sys.argv[4], i + len(sys.argv[3])) if len(sys.argv) > 4 else len(src)
passage = src[i:j if j > 0 else len(src)]
a = re.findall(r"\S+", passage)
b = re.findall(r"\S+", op["new"])
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
print("words: source %d, new %d, ratio %.3f" % (len(a), len(b), sm.ratio()))
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal":
        continue
    print("%s | SRC: %s | NEW: %s" % (tag, " ".join(a[i1:i2])[:700], " ".join(b[j1:j2])[:700]))
