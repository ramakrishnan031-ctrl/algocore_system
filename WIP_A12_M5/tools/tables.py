"""Tables of the A12 reconciled record, generated from the committed files at 6a25b997 (m5lib)."""
import sys; sys.path.insert(0,'/home/user/a12_work/m5/tools')
from m5lib import *
from collections import Counter, OrderedDict

R = records(); M = match_rows(); G = groups(); AF = afr_rows(); SUMM, ENT = oir(); PT, UN = points(); ISR, IC = is_rows()
GOF = {i: g['id'] for g in G for i in g['ids']}
TREAT = {g['id']: ('T2' if g['id'] == 'TG14' else 'T1') for g in G}
OIRREC = {}
for k, (n, c) in SUMM.items():
    ids = re.findall(r"\b(?:AM|EQ|AR|EJ)-\d\d\b", c[1])
    for i in ids: OIRREC.setdefault(i, []).append(k)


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


def disp(sec):
    out = []
    for n, l in section("AUDIT", sec):
        if l.startswith("| ") and not l.startswith("| Point") and not l.startswith("| Item") and not l.startswith("|---"):
            out.append((n, cells(l)))
    return out


def t_points():
    rows = []
    for s in ("#### 5.2.1", "#### 6.2.1", "#### 7.2.1", "#### 8.2.1"):
        for n, c in disp(s):
            assert len(c) == 4, (n, c)
            rows.append(c)
    return rows


def t_unk():
    rows = []
    for s in ("#### 5.2.2", "#### 6.2.2", "#### 7.2.2", "#### 8.2.2"):
        for n, c in disp(s):
            assert len(c) == 3, (n, c)
            rows.append(c)
    return rows


def corr():
    out = []
    for n, l in section("AUDIT", "## 13. "):
        if re.match(r"^\| \d+ \|", l):
            c = cells(l); assert len(c) == 5, (n, len(c)); out.append(c)
    assert len(out) == 29
    return out


if __name__ == "__main__":
    pr = t_points(); ur = t_unk()
    print(len(pr), len(ur))
    for c in pr: print(c)
    for c in ur: print(c)
    # inherited
    for s in ("### 4.2", "### 4.4", "### 4.5", "### 4.6"):
        k = Counter()
        for n, l in section("AUDIT", s):
            if re.match(r"^\| \d+", l):
                c = cells(l); k[re.split(r"[ ,;(]", c[-1])[0]] += 1
                if s == "### 4.2" : print(n, [x[:120] for x in c])
        print(s, k)
