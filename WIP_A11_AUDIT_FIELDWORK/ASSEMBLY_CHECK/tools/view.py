"""Compact reading dossier for a range of operations.
Usage: python3 -I -B view.py <first_op> <last_op> [maxX]"""
import json, sys, re, os
FW = "/home/user/a11_audit_fieldwork"
T = FW + "/ASSEMBLY_CHECK/tools/out"
recs = json.load(open(T + "/ops_auto.json"))
agg = json.load(open(T + "/refs_agg.json"))
ops = {}
for l in open(FW + "/ASSEMBLY/ASSEMBLY_OPERATIONS.jsonl", encoding="utf-8"):
    o = json.loads(l)
    ops[o["op_id"]] = o
CH = {k: open(FW + "/AU%d_CHECK/A11_AU%d_AUDIT_CHECK.md" % (k, k), encoding="utf-8").read() for k in range(1, 8)}
mx = int(sys.argv[3]) if len(sys.argv) > 3 else 700


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def check_row(k, ref):
    """the check row (table line or paragraph) for the first record/slice token of the reference"""
    t = CH[k]
    m = re.search(r"check ([A-I])(?:\.(\d))?[, ]+([A-Z]{1,3}-[A-Z]?\d+[a-z]?|AU\dC?-IS-\d{3}|STUDY (?:section )?[\d.]+|proposed [A-Z]{2}-\d\d)", ref)
    if not m:
        return ""
    tok = m.group(3)
    sec = m.group(1)
    st = t.find("## Section " + sec)
    en = t.find("## Section ", st + 10)
    body = t[st:en if en > 0 else len(t)]
    if tok.startswith("proposed"):
        i = body.find(tok)
        return body[i:i + 3000] if i >= 0 else ""
    for line in body.split("\n"):
        if line.startswith("| " + tok + " ") or line.startswith("| " + tok + "|"):
            return line
    for line in body.split("\n"):
        if tok in line:
            return line
    return ""


def best_sentences(row, x, n=600):
    if not row or not x:
        return ""
    sents = re.split(r"(?<=[.;])\s+|\(\d\)\s", norm(row))
    xw = set(re.findall(r"[A-Za-z_]{4,}|L\d+", x))
    scored = sorted(((len(xw & set(re.findall(r"[A-Za-z_]{4,}|L\d+", s))), i, s) for i, s in enumerate(sents)), reverse=True)
    pick = sorted(scored[:3], key=lambda z: z[1])
    out = " / ".join(s for sc, i, s in pick if sc > 0)
    return out[:n]


ids = [r["op_id"] for r in recs]
a, b = ids.index(sys.argv[1]), ids.index(sys.argv[2])
for r in recs[a:b + 1]:
    o = ops[r["op_id"]]
    k = int(o["part"][2])
    print("=" * 6, r["op_id"], r["kind"], "|", r["target"], "|", r["reference"])
    bad = [x for x in r["basis"] if "MISSING" in x or "NO ROW" in x or "NOSEC" in x]
    ann = [x for x in r["basis"] if x.startswith("annex")]
    print("  basis:", "; ".join(ann) or "-", "| unresolved:", bad or "-", "| flags:", r["flags"] or "-", "| cov %s/%s inchk %s" % (r["cov_check"], r["cov_res"], r.get("added_in_check")))
    dw = re.findall(r"[Dd]raft wording: «(.*?)»", o["new"], re.S)
    if o["kind"] in ("CORRECT",):
        print("  Y(dw):", repr(norm(" | ".join(dw))[:300]))
    else:
        print("  OLD:", repr(norm(o["old"])[:200]))
    x = r["added"]
    print("  X[%d]:" % len(x), x[:mx] + (" ..." if len(x) > mx else ""))
    if not r.get("added_in_check"):
        row = check_row(k, o["reference"])
        bs = best_sentences(row, x)
        if bs:
            print("  CHECK:", bs)
    g = agg.get(r["op_id"])
    if g:
        qb = g.get("qbad", {})
        rb = g.get("rbad", {})
        ri = g.get("rinfo", {})
        okn = sum(1 for v in ri.values() if v == "quote-verified")
        nq = [k_ for k_, v in ri.items() if v.startswith("noquote") or v == "quotes elsewhere"]
        print("  CODE: refs quote-verified %d; to open %s; bad %s; quotes not at refs %s" % (
            okn, nq or "-", rb or "-", [q[:60] for q in qb] or "-"))
# write the references to open for this batch (screen-only peek by peek.sh)
with open(T + "/peek_list.tsv", "w", encoding="utf-8") as fh:
    for r in recs[a:b + 1]:
        g = agg.get(r["op_id"])
        if not g:
            continue
        for k_, v in g.get("rinfo", {}).items():
            if v.startswith("noquote") or v == "quotes elsewhere":
                f, x1, x2 = k_.split("|")
                fh.write("%s\t%s\t%s\t%s\n" % (r["op_id"], f, x1, x2))
