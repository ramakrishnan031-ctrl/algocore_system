"""Tables of the A17 reconciled record, generated from the committed files at A17_BASE (m5lib)."""
import sys; sys.path.insert(0, '/home/user/a17/m5/tools')
from m5lib import *
from collections import Counter

RX = r"\b(?:UN|DH|SE|DD)-\d\d\b"
R = records(); M = match_rows(); G = groups(); AF = afr_rows(); SUMM, ENT = oir(); PT, UN = points(); ISR, IC = is_rows()
GOF = {i: g['id'] for g in G for i in g['ids']}
TREAT = {i: re.match(r"A17 group G\d+, (T\d)[:,]", AF[i][1][13])[1] for i in GOF}   # as the register holds it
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
        m = re.match(r"^\| ((?:UL|HD|SG|DK|FI)-[PU]\d\d) \|", l)
        if m: out[m[1]] = re.findall(RX, cells(l)[1])
    assert len(out) == 60, len(out)
    return out


def ledger():
    """hand-off ledger: per section the count of A, R and C (the groups overlap: no total, D-70, A2)"""
    out = []
    for s, name, want in (("## 2. ", "the owner rows of A01 to A13 and A16", 101), ("## 3. ", "Open Issues Register entries whose Owner field names A17", 14),
                          ("## 4. ", "AUDIT records whose Owner text names A17 without a hand-off row", 26),
                          ("## 6. ", "points handed over without a record of their own", 25)):
        c = Counter()
        for n, l in section("PI", s):
            if l.startswith("### "): break
            if l.startswith("| "):
                d = [x for x in cells(l) if x in ("A", "R", "C")]
                if d: c[d[-1]] += 1
        assert sum(c.values()) == want, (s, c)
        out.append((name, s.strip("# ."), c))
    return out


def ids_and(v):
    return ", ".join(v[:-1]) + " and " + v[-1] if len(v) > 1 else v[0]
