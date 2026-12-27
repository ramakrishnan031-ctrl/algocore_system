"""lists15.py: the ordered lists of A15's inherited items, taken from the registers and records with the opening's parsers (read-only)."""
import sys, re, glob
sys.argv = ["x"]
import common15 as K, rows_a15 as R, owntext
A = R.afr(); ROWS = K.owner_rows()
OWNER = [(t, x) for t, (ln, c, ids) in ROWS.items() for x in ids]
A11 = [("A11", x) for _, _, r in K.A11H for x in r]
D, W = K.group_d()
TEXT = [(t, x) for t, v in D.items() for x in v]
P = re.compile(r"\bA15\b")
AFR = [k for k, c in A.items() if P.search(" | ".join(c))]
def oir():
    f = sorted(glob.glob(R.REG + "OPEN_ISSUES*.md"))[-1]; E = {}
    cells = lambda l: [c.strip() for c in l.strip().strip("|").split(" | ")]
    for bl in re.split(r"(?m)^(?=### |## )", open(f, encoding="utf-8").read()):
        h = re.match(r"### (A\d\d-\d+) +— (.*)", bl)
        if h: E[h.group(1)] = (h.group(2), {c[0]: " | ".join(c[1:]) for c in (cells(l) for l in bl.splitlines() if l.startswith("|")) if len(c) >= 2})
    return E
E = oir(); OIR = [k for k, v in E.items() if P.search(v[1].get("Owner", ""))]
def audit_title(t, x):
    """heading or table row of an AUDIT record"""
    f = sorted(glob.glob(R.TW + f"{t}_*/{t}_AUDIT_20*.md"))[-1]
    for l in open(f, encoding="utf-8"):
        m = re.match(r"#{2,6} +(?:\d[\d.]* +)?[`*]*" + re.escape(x) + r"\b[`*]*(.*)", l)
        if m: return m.group(1).strip(" —-:\n"), "heading"
    for l in open(f, encoding="utf-8"):
        if l.startswith("|"):
            c = R.cells(l)
            if c and re.match(r"[`*]*" + re.escape(x) + r"\b", c[0]): return " | ".join(c[1:]), "row"
    return None, None
if __name__ == "__main__":
    print("OWNER", len(OWNER), "distinct", len(set(OWNER)), "A11", len(A11), "TEXT", len(TEXT), "AFR", len(AFR), "OIR", len(OIR))
    for nm, l in (("OWNER", OWNER), ("A11", A11), ("TEXT", TEXT)):
        no = [k for k in l if k not in A]; print(nm, "without AFR row", len(no), no)
    from collections import Counter
    c = Counter(OWNER); print("twice", [k for k, v in c.items() if v > 1])
    per = {}
    for t, x in OWNER: per.setdefault(t, []).append(x)
    for t, v in per.items(): print(t, len(v), " ".join(v))
    per = {}
    for t, x in TEXT: per.setdefault(t, []).append(x)
    for t, v in per.items(): print("TEXT", t, len(v), " ".join(v))
    print("OIR", OIR)
    print("AFR", AFR)
