"""Print one field of operations. Usage: python3 -I -B opfield.py <field> <op_id> [<op_id> ...] [--tail N] [--head N]"""
import json, sys
FW = "/home/user/a11_audit_fieldwork"
args = sys.argv[1:]
tail = head = None
if "--tail" in args:
    i = args.index("--tail"); tail = int(args[i + 1]); del args[i:i + 2]
if "--head" in args:
    i = args.index("--head"); head = int(args[i + 1]); del args[i:i + 2]
field, ids = args[0], set(args[1:])
for l in open(FW + "/ASSEMBLY/ASSEMBLY_OPERATIONS.jsonl", encoding="utf-8"):
    o = json.loads(l)
    if o["op_id"] in ids:
        v = o[field]
        if tail:
            v = v[-tail:]
        if head:
            v = v[:head]
        print("==", o["op_id"], field, len(o[field]))
        print(v)
