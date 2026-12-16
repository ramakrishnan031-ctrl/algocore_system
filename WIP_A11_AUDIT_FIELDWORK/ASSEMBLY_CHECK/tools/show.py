"""Show selected fields of out/ops_auto.json. Usage: python3 -I -B show.py <mode> [args]
modes: flag <substring>  | ops <op_id> ... | basis | cov <max> | range <from_op> <to_op>"""
import json, sys
FW = "/home/user/a11_audit_fieldwork"
recs = json.load(open(FW + "/ASSEMBLY_CHECK/tools/out/ops_auto.json"))
ops = {}
for l in open(FW + "/ASSEMBLY/ASSEMBLY_OPERATIONS.jsonl", encoding="utf-8"):
    o = json.loads(l)
    ops[o["op_id"]] = o
mode = sys.argv[1]
W = int(__import__("os").environ.get("W", "400"))


def full(r):
    o = ops[r["op_id"]]
    print("=" * 8, r["op_id"], r["kind"], "|", r["target"], "|", r["reference"])
    print("  flags:", r["flags"], "| cov", r["cov_check"], r["cov_res"], "| dw", r["draft_wording"], "| basis:", r["basis"])
    print("  OLD:", repr(o["old"][:W]))
    print("  NEW:", repr(o["new"][:W * 3]))


if mode == "flag":
    for r in recs:
        if any(sys.argv[2] in f for f in r["flags"]):
            full(r)
elif mode == "ops":
    for r in recs:
        if r["op_id"] in sys.argv[2:]:
            full(r)
elif mode == "basis":
    for r in recs:
        bad = [b for b in r["basis"] if "MISSING" in b or "NO ROW" in b or "NOSEC" in b or b.startswith("other")]
        if bad:
            print(r["op_id"], r["kind"], "|", r["reference"], "|", bad)
elif mode == "cov":
    mx = float(sys.argv[2])
    for r in recs:
        if r["kind"] != "PLAIN" and r["cov_check"] is not None and max(r["cov_check"], r["cov_res"] or 0) < mx:
            print(r["op_id"], r["kind"], r["cov_check"], r["cov_res"], "|", r["added"][:W])
elif mode == "range":
    ids = [r["op_id"] for r in recs]
    a, b = ids.index(sys.argv[2]), ids.index(sys.argv[3])
    for r in recs[a:b + 1]:
        full(r)
