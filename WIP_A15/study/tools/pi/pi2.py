"""pi2.py: rows of the Open Issues Register entries whose Owner field names A15. Read-only."""
import re, glob
import rows_a15 as R, pitab as T
def cells(l): return [c.strip() for c in l.strip().strip("|").split(" | ")]
def ostat(s):
    p = []
    for lab, tx in re.findall(r"(KNOWN DEFECT reading|History(?: \([^)]*\))?|Decision|Treatment|New-system input): (.*?)(?=(?:\. (?:Treatment|New-system input)[ :])|$)", s):
        t = re.sub(r"\([^()]*\)", "", tx)
        if lab == "KNOWN DEFECT reading": t = t.split(";")[0]
        v = re.findall(r"AGREED in part|OPEN QUESTION in part|OPEN QUESTION|AGREED", t)
        if not v: v = ["not asked"] if t.startswith("not asked") else ["none recorded"] if t.startswith("none recorded") else []
        assert v, (lab, tx[:80])
        p.append(re.sub(r" \(.*", "", lab) + ": " + "; ".join(dict.fromkeys(v)))
    return ". ".join(p) or T.cut(s, 60)
def oir_rows(L):
    f = sorted(glob.glob(R.REG + "OPEN_ISSUES*.md"))[-1]; ln = {}
    for n, l in enumerate(open(f, encoding="utf-8"), 1):
        m = re.match(r"### (A\d\d-\d+) +— ", l)
        if m: ln[m.group(1)] = n
    side = T.rd("side_oir.txt"); assert [x[0] for x in side] == L.OIR
    out = []
    for k, a, s in side:
        h, d = L.E[k]; sub = h if len(h) > 40 else h + ": " + d.get("Question or discrepancy", "")
        own = ", ".join(dict.fromkeys(re.findall(r"\bA(?:0[1-9]|1\d|20)\b", d["Owner"])))
        out.append(f"| {k} | {T.cut(sub, 170)} | {own} | {ostat(d['Status'])} | OIR L{ln[k]} | {a} | {s} |")
    return out
