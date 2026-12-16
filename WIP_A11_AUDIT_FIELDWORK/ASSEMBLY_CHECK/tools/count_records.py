"""Own count of records by result per part from the assembled AUDIT (blocks in n.3/n.4 by their result field;
rows of n.4 tables). Also lists record IDs by place, checks block field completeness and KNOWN DEFECT / severity words.
Usage: python3 -I -B count_records.py"""
import re, json, collections

AUDIT = "/home/user/a11_audit_fieldwork/ASSEMBLY/A11_AUDIT_2026-12-16.md"
OUT = "/home/user/a11_audit_fieldwork/ASSEMBLY_CHECK/tools/out"
PFX = {1: "FP", 2: "RQ", 3: "SB", 4: "XF", 5: "GT", 6: "SH", 7: "LC"}
FIELDS = ["Area and flow", "Issue category", "Intended behaviour and source", "Actual code path",
          "Actual behaviour and effective value", "Evidence and reasoning", "Result and classification",
          "Severity or impact", "Owner", "Cross-reference", "Depends on", "Rama"]

lines = open(AUDIT, encoding="utf-8").read().split("\n")


def section_bounds(prefix):
    s = None
    for i, l in enumerate(lines):
        if l.startswith(prefix + " "):
            s = i
            continue
        if s is not None and i > s and re.match(r"^#{2,3} ", l):
            return s, i
    return s, len(lines)


res = {}
allrec = {}
for k in range(1, 8):
    n = k + 4
    p = PFX[k]
    out = {"blocks3": [], "blocks4": [], "rows4": []}
    for sub, key in ((3, "blocks3"), (4, "blocks4")):
        a, b = section_bounds("### %d.%d" % (n, sub))
        i = a
        while i < b:
            l = lines[i]
            m = re.match(r"^##### (%s-\d\d) — (.*)$" % p, l)
            if m:
                rid = m.group(1)
                j = i + 1
                while j < b and not lines[j].startswith("#####") and not re.match(r"^#{2,4} ", lines[j]):
                    j += 1
                blk = "\n".join(lines[i:j])
                rm = re.search(r"Result and classification:?\**:?\s*(.*)", blk)
                first = None
                if rm:
                    w = re.sub(r"^[\s*:_«\"(]+", "", rm.group(1))
                    first = w.split()[0].strip(".,;:()*") if w.split() else None
                missing = [f for f in FIELDS if f not in blk]
                out[key].append(dict(id=rid, line=i + 1, first=first, missing=missing,
                                     kd_given=bool(re.search(r"KNOWN DEFECT \(provisional\)(?! not| is NOT| NOT| \(not)", blk))))
                i = j
                continue
            if sub == 4:
                m2 = re.match(r"^\| (%s-\d\d)\b[^|]*\|" % p, l)
                if m2:
                    cells = [c.strip() for c in l.strip().strip("|").split("|")]
                    out["rows4"].append(dict(id=m2.group(1), line=i + 1, result_cell=cells[5] if len(cells) > 5 else ""))
            i += 1
    res["AU%d" % k] = out
summary = []
tot = collections.Counter()
for part, out in res.items():
    c = collections.Counter()
    for b in out["blocks3"]:
        c[b["first"]] += 1
    for b in out["blocks4"]:
        c["MATCH(block4:" + str(b["first"]) + ")"] += 1
    c["MATCH(rows)"] = len(out["rows4"])
    ids = [b["id"] for b in out["blocks3"]] + [b["id"] for b in out["blocks4"]] + [r["id"] for r in out["rows4"]]
    dups = [x for x, v in collections.Counter(ids).items() if v > 1]
    I = c.get("ISSUE", 0)
    U = c.get("UNKNOWN", 0)
    M = len(out["rows4"]) + len(out["blocks4"])
    tot.update({"I": I, "U": U, "M": M})
    summary.append("%s: blocks n.3 %d %s; blocks n.4 %d %s; rows n.4 %d; I/U/M = %d/%d/%d; total %d; duplicate IDs %s" % (
        part, len(out["blocks3"]), dict(collections.Counter(b["first"] for b in out["blocks3"])), len(out["blocks4"]),
        [b["first"] for b in out["blocks4"]], len(out["rows4"]), I, U, M, I + U + M, dups or "none"))
    miss = [(b["id"], b["missing"]) for b in out["blocks3"] + out["blocks4"] if b["missing"]]
    if miss:
        summary.append("   blocks missing fields: %s" % miss)
    rowbad = [(r["id"], r["result_cell"][:60]) for r in out["rows4"] if not r["result_cell"].upper().startswith("MATCH")]
    if rowbad:
        summary.append("   n.4 rows whose result cell does not begin with MATCH: %s" % rowbad)
summary.append("TOTAL I/U/M = %d/%d/%d = %d" % (tot["I"], tot["U"], tot["M"], tot["I"] + tot["U"] + tot["M"]))
json.dump(res, open(OUT + "/records.json", "w"), indent=0)
print("\n".join(summary))
