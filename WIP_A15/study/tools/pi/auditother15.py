"""auditother15.py [TOPIC…]: AUDIT lines that name A15 outside the records of the ledger. Read-only."""
import re, sys, glob, os
want = sys.argv[1:]
sys.path.insert(0, "/home/user/a15/pi"); sys.argv = ["x"]
import lists15 as B, rows_a15 as R
known = {}
for t, x in B.OWNER + B.A11 + B.TEXT + B.AFR: known.setdefault(t, set()).add(x)
P = re.compile(r"\bA15\b"); ID = r"[A-Z]{1,3}-?\d+(?:\.\d+)?[a-z]?"
def run(want=()):
    out = []
    for f in sorted(glob.glob(R.TW + "*/A*_AUDIT_20*.md")):
        t = os.path.basename(f)[:3]; cur = None; sec = None
        if want and t not in want: continue
        for n, l in enumerate(open(f, encoding="utf-8"), 1):
            h = re.match(r"#{2,6} +(?:\d[\d.]* +)?[`*]*(" + ID + r")\b", l)
            if h: cur = h.group(1); sec = re.sub(r"^#+ ", "", l).strip()[:70]
            elif re.match(r"#{1,6} ", l): cur = None; sec = re.sub(r"^#+ ", "", l).strip()[:70]
            if not P.search(l): continue
            if l.startswith("|"):
                m = re.match(r"[`*]*(" + ID + r")\b", R.cells(l)[0]); i = m.group(1) if m else None
                if i in known.get(t, ()): continue
                if cur in known.get(t, ()): continue
                k = "row"
            else:
                if cur in known.get(t, ()): continue
                k = "prose"
            out.append((t, n, k, (cur or "") + " " + (sec or ""), l.rstrip("\n")))
    return out
if __name__ == "__main__":
    W = int(os.environ.get("W", "170")); O = run(want)
    if os.environ.get("CNT"):
        from collections import Counter
        c = Counter((t, k) for t, _, k, _, _ in O); print(len(O), dict(sorted(c.items())))
    else:
        for t, n, k, c, l in O:
            i = P.search(l).start(); print(f"{t} L{n} {k} [{c.strip()[:60]}] {re.sub(chr(92)+'s+', ' ', l[max(0, i - W):i + W + 60])}")
