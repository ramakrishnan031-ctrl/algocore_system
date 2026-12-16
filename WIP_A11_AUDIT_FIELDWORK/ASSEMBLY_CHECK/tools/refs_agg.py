"""Aggregate out/refs_result.tsv per operation: quotes verified (OK/NEAR at one of their candidate references),
references verified (one quote OK/NEAR, or no quote), and the residue for reading.
Usage: python3 -I -B refs_agg.py [summary|residue|op <op_id>]"""
import sys, collections, json
FW = "/home/user/a11_audit_fieldwork/ASSEMBLY_CHECK/tools/out"
rows = [l.rstrip("\n").split("\t") for l in open(FW + "/refs_result.tsv", encoding="utf-8") if l.strip()]
by = collections.defaultdict(list)
for r in rows:
    while len(r) < 7:
        r.append("")
    by[r[0]].append(r)
res = {}
for op, rs in by.items():
    quotes = collections.defaultdict(list)
    refs = collections.defaultdict(list)
    for op_, f, a, b, st, q, extra in rs:
        key = (f, a, b)
        refs[key].append((st, q, extra))
        if q:
            quotes[q].append((st, f, a, b, extra))
    qbad = {}
    for q, lst in quotes.items():
        if not any(s in ("OK", "NEAR") for s, *_ in lst):
            qbad[q] = lst
    rbad = {}
    rinfo = {}
    for key, lst in refs.items():
        sts = [s for s, q, e in lst]
        if any(s.startswith("RANGE") for s in sts):
            rbad[key] = "RANGE " + sts[0]
        elif any(s in ("UNMAPPED", "NOFILE") for s in sts):
            rbad[key] = sts[0]
        elif any(s in ("OK", "NEAR") for s in sts):
            rinfo[key] = "quote-verified"
        elif all(s == "NOQUOTE" for s in sts):
            rinfo[key] = "noquote: " + lst[0][2]
        else:
            rinfo[key] = "quotes elsewhere"
    res[op] = dict(qbad=qbad, rbad=rbad, rinfo=rinfo)
mode = sys.argv[1] if len(sys.argv) > 1 else "summary"
if mode == "summary":
    c = collections.Counter()
    for op, d in res.items():
        c["ops with refs"] += 1
        if d["qbad"]:
            c["ops with an unverified quote"] += 1
        if d["rbad"]:
            c["ops with a RANGE/UNMAPPED/NOFILE ref"] += 1
        for k, v in d["rinfo"].items():
            c["ref " + v.split(":")[0]] += 1
        for k, v in d["rbad"].items():
            c["ref " + v.split("(")[0]] += 1
    for k, v in sorted(c.items()):
        print(v, k)
elif mode == "residue":
    for op, d in res.items():
        if d["qbad"] or d["rbad"]:
            print("==", op)
            for q, lst in d["qbad"].items():
                print("   QUOTE not at its refs:", repr(q[:90]), "->", "; ".join("%s %s L%s-%s %s" % (s, f, a, b, e) for s, f, a, b, e in lst[:3]))
            for k, v in d["rbad"].items():
                print("   REF", k, v)
elif mode == "op":
    d = res.get(sys.argv[2])
    print(json.dumps({k: {str(kk): vv for kk, vv in v.items()} for k, v in d.items()}, indent=1, ensure_ascii=False) if d else "no refs")
json.dump({op: {k: {"|".join(map(str, kk)) if isinstance(kk, tuple) else kk: vv for kk, vv in v.items()} for k, v in d.items()} for op, d in res.items()},
          open(FW + "/refs_agg.json", "w"), ensure_ascii=False)
