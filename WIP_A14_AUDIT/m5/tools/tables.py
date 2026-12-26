"""Tables of the A14 reconciled record, generated from the committed files at A14_BASE (m5lib)."""
import sys; sys.path.insert(0, '/home/user/a14/m5/tools')
from m5lib import *
from collections import Counter

RX = r"\b(?:SV|DV|WT|OW|NC|JN|TE)-\d\d\b"
R = records(); M = match_rows(); G = groups(); AF = afr_rows(); SUMM, ENT = oir(); PT, UN = points(); ISR, IC = is_rows()
GOF = {i: g['id'] for g in G for i in g['ids']}
TREAT = {i: re.match(r"A14 group G\d+, (T\d)[:,]", AF[i][1][13])[1] for i in GOF}   # as the register holds it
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


def longrec(s):
    """'WT-01 to WT-04' and 'WT-01, 02' written out"""
    ids = expand(s, r"(?:SV|DV|WT|OW|NC|JN|TE)-")
    return sorted((i for i in ids if i in R or i in M), key=lambda i: (PARTS.index(i[:2]), i))


def disp22():
    """AUDIT 2.2: point or item -> (records, the cell in the AUDIT's words)"""
    out = {}
    for n, l in section("AUDIT", "### 2.2 "):
        m = re.match(r"^\| ((?:NS|SW|CM|CS|SR|FI|PI)-[PU]\d\d) \|", l)
        if m: c = cells(l)[1]; out[m[1]] = (longrec(c), c)
    assert len(out) == 68, len(out)
    return out


def ledger():
    """hand-off ledger: per section the count of A, R and C"""
    out = []
    for s, name, want in (("### 2.1 ", "entries of the owner rows of the approved records (103 items; one item stands in two rows)", 104),
                          ("### 2.2 ", "items of A11's seven hand-off rows", 20),
                          ("## 4. ", "AUDIT records whose owner text names A14 without a hand-off row", 46)):
        c = Counter()
        for n, l in section("PI", s)[1:]:
            if l.startswith("#"): break
            if re.match(r"^\| \d+ \|", l):
                d = cells(l)[-1]; assert d in "ARC" and len(d) == 1, l
                c[d] += 1
        assert sum(c.values()) == want, (s, c)
        out.append((name, s.strip("# ."), want, c))
    return out


def ids_and(v):
    return ", ".join(v[:-1]) + " and " + v[-1] if len(v) > 1 else v[0]
