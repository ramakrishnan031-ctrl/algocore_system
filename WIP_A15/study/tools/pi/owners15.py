"""owners15.py: the topics named in the Owner text of each inherited item, read from its AUDIT record (Owner line of the record, or Owner column of its table row), else from the issue table of its approved record. Read-only."""
import sys, re, glob
sys.argv = ["x"]
import lists15 as L, rows_a15 as R
T = re.compile(r"\bA(?:0[1-9]|1\d|20)\b")
_c = {}
def txt(t, kind):
    k = (t, kind)
    if k not in _c: _c[k] = open(sorted(glob.glob(R.TW + f"{t}_*/{t}_{'AUDIT_20' if kind == 'audit' else 'RECONCILED_TOPIC_RECORD_'}*.md"))[-1], encoding="utf-8").read().split("\n")
    return _c[k]
def table_owner(rows, x, first=True):
    hdr = None
    for i, l in enumerate(rows):
        if l.startswith("|"):
            c = R.cells(l)
            if c and all(re.fullmatch(r":?-+:?", y) for y in c): hdr = R.cells(rows[i - 1]); continue
            if hdr and len(c) == len(hdr) and re.match(r"[`*]*" + re.escape(x) + r"\b(?!-)", c[0]):
                for k, h in enumerate(hdr):
                    if "owner" in h.lower(): return i + 1, c[k]
        else: hdr = None
    return None
def owner(t, x):
    """(source, line, text) of the Owner field"""
    A = txt(t, "audit")
    for i, l in enumerate(A):   # heading form
        if re.match(r"#{2,6} +(?:\d[\d.]* +)?[`*]*" + re.escape(x) + r"\b", l):
            for j in range(i + 1, min(i + 90, len(A))):
                if A[j].startswith("#"): break
                if re.match(r"\s*[-*] +[`*]*Owner", A[j]):
                    s = A[j]; k = j
                    while k + 1 < len(A) and A[k + 1].strip() and not re.match(r"\s*[-*] ", A[k + 1]) and not A[k + 1].startswith(("#", "|")): k += 1; s += " " + A[k].strip()
                    return "AUDIT", j + 1, re.sub(r"^[-* ]*[`*]*Owner(?: field)?s?:?[`*]*:?\s*", "", s)
    r = table_owner(A, x)
    if r: return "AUDIT", r[0], r[1]
    r = table_owner(txt(t, "rec"), x)
    if r: return "record", r[0], r[1]
    w = L.W.get(t, {}).get("IS-9" if (t, x) == ("A01", "IS-9.14") else x)
    if w: return "AUDIT*", w[0], re.sub(r"^\[[^\]]*\] ", "", w[1])
    return None
def topics(t, x):
    o = owner(t, x)
    return list(dict.fromkeys(T.findall(o[2]))) if o else []
if __name__ == "__main__":
    ks = list(dict.fromkeys(L.OWNER + L.A11 + L.TEXT + L.AFR)); none = []; no15 = []
    for k in ks:
        o = owner(*k); v = topics(*k)
        if not o or not v: none.append((k, o and o[2][:120]))
        elif "A15" not in v: no15.append((k, v, o[0], o[1]))
    print("items", len(ks)); print("NO OWNER FOUND", len(none)); [print("  ", a) for a in none]
    print("A15 NOT NAMED", len(no15)); [print("  ", a) for a in no15]
