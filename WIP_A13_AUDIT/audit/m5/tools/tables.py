"""Tables of the A13 reconciled record, generated from the committed files at 0feddade (m5lib)."""
import sys; sys.path.insert(0, '/home/user/a13_work/m5/tools')
from m5lib import *
from collections import Counter

RX = r"\b(?:KE|BK|RV)-\d\d\b"
R = records(); M = match_rows(); G = groups(); AF = afr_rows(); SUMM, ENT = oir(); PT, UN = points(); ISR, IC = is_rows()
GOF = {i: g['id'] for g in G for i in g['ids']}
TREAT = {i: ("T2" if i == "KE-14" else "T1") for i in GOF}
OIRREC = {}
for k, (n, c) in SUMM.items():
    for i in re.findall(RX, c[1]):
        OIRREC.setdefault(i, []).append(k)


def esc(s): return s.replace("|", "\\|")
def row(*c): return "| " + " | ".join(esc(x) for x in c) + " |"
def table(head, rows, align=None):
    return "\n".join([row(*head), "|" + "|".join(align or ["---"] * len(head)) + "|"] + rows)


def split_title(t):
    """finding and result of a record title: the result is the last top-level bracket"""
    t = t.rstrip()
    assert t.endswith(")"), t
    d, i = 0, len(t) - 1
    while i >= 0:
        if t[i] == ")": d += 1
        elif t[i] == "(":
            d -= 1
            if d == 0: break
        i -= 1
    return t[:i].rstrip(), t[i + 1:-1]


def result(i):
    if i in R: return split_title(R[i]['title'])[1]
    assert i in M, i
    return "MATCH"


def disp22():
    """AUDIT 2.2: point or item -> records"""
    out = {}
    for n, l in section("AUDIT", "### 2.2 "):
        m = re.match(r"^\| ((?:KW|TB|RR|IV)-[PU]\d\d) \|", l)
        if m: out[m[1]] = re.findall(RX, cells(l)[1])
    assert len(out) == 49
    return out


def ledger():
    """hand-off ledger: per section the count of A, R and C"""
    out = []
    for s, name in (("## 2. ", "the Owner rows of A01 to A10"), ("## 3. ", "the A11 AUDIT's rows for A13 (13.1)"),
                    ("## 4. ", "the A12 record's row for A13 (15.3)"), ("## 5. ", "Open Issues Register entries whose Owner field names A13"),
                    ("## 8. ", "records of earlier AUDITs whose Owner text names A13, without a hand-off row")):
        c = Counter()
        for n, l in section("IH", s):
            if l.startswith("### "): break
            if l.startswith("| ") and cells(l)[-1] in ("A", "R", "C"): c[cells(l)[-1]] += 1
        out.append((name, s.strip("# ."), c))
    return out
