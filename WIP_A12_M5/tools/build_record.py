"""Builds the A12 RECONCILED TOPIC RECORD from the hand-written templates and the committed files at 6a25b997."""
import sys; sys.path.insert(0, '/home/user/a12_work/m5/tools'); sys.path.insert(0, '/home/user/a12_work/m5/draft')
from tables import *
from ltr_rows import LTR
D = '/home/user/a12_work/m5/draft/'
OUT = sys.argv[1] if len(sys.argv) > 1 else None
APPLIED = {1: ['4.1'], 2: ['4.5'], 3: ['4.2', '4.3', '4.5'], 4: ['4.5'], 5: ['4.8'], 6: ['4.3', '4.5', '4.6'], 7: ['4.6'],
           8: ['4.2'], 9: ['4.2'], 10: ['4.2'], 11: ['4.1'], 12: ['4.3'], 13: ['4.3'], 14: ['4.3'], 15: ['4.3'], 16: ['4.3'],
           28: ['4.6'], **{n: ['4.5'] for n in list(range(17, 28)) + [29]}}
KD = {r: f"KD-{i}" for i, r in enumerate(["AM-08", "EQ-02", "EQ-19", "EQ-09", "AR-28", "AR-29", "AR-44", "EQ-28", "AR-46"], 1)}
F = lambda i, k: R[i]['f'][k][1]
X = {}

# 6.1, 6.2, 7, 8
X['T_POINTS'] = table(["Point", "Subject", "AUDIT record(s)", "Result"], [row(*c) for c in t_points()])
cr = []
for c in corr():
    n = int(c[0]); cr.append(row(c[0], c[1], c[3], c[4], ", ".join(APPLIED[n])))
X['T_CORR'] = table(["#", "Correction or addition", "AUDIT record", "Nearest STUDY statement", "Applied in section"], cr)
X['T_LTR'] = table(["Record and line", "What it says", "What the baseline does", "Evidence"], [row(*r) for r in LTR])
UTXT = {}
for u, (k, n, t) in UN.items():
    UTXT[u] = t
ur = t_unk()

# 9.2 totals: rows of AUDIT 14, recomputed
rows14 = [l for n, l in section("AUDIT", "## 14. ") if l.startswith("|")]
X['T_TOTALS'] = "\n".join(rows14)

# 10
def kdtest(i):
    t = F(i, "Result and classification")
    a = t.index("(a) holds"); b = t.index(" Given (provisional)")
    return t[a:b].rstrip()
X['T_KDGIVEN'] = table(["Record", "Finding", "The four conditions, as the AUDIT states them", "Group"],
    [row(i, split_title(R[i]['title'])[0], kdtest(i), GOF[i]) for i in ("AM-02", "AM-06", "EQ-13", "EQ-21")])
kc = []
for n, l in section("AUDIT", "### 15.3 "):
    m = re.match(r"^\s*\| ((?:AM|EQ|AR)-\d\d) \|", l)
    if m:
        c = cells(l.strip()); i = c[0]
        o = [k for k in OIRREC[i] if KD[i] in SUMM[k][1][1]]
        assert len(c) == 5 and len(o) == 1, (i, o)
        kc.append((int(KD[i][3:]), row(KD[i], i, c[1], c[2], c[3], c[4], o[0], GOF[i])))
assert len(kc) == 9
X['T_KDCONT'] = table(["Item", "Record", "What it is", "Turns on", "Under the AUDIT's reading", "Under the other reading", "Open entry", "Group"], [r for _, r in sorted(kc)])

# 11
for p in PARTS:
    rs = []
    for i in sorted(R):
        if i[:2] != p or split_title(R[i]['title'])[1].startswith("UNKNOWN"): continue
        t, r = split_title(R[i]['title'])
        o = sorted(set(OIRREC.get(i, [])))
        if i in ("EQ-18",): assert 'A12-01' in o
        rs.append(row(i, t, r, F(i, "Severity or impact"), ", ".join(o) if o else "—", f"{GOF[i]}, {TREAT[GOF[i]]}"))
    X['T_ISSUE_' + p] = table(["ID", "Finding", "Result", "Severity or impact", "Open", "Group"], rs)
    X['_n' + p] = len(rs)
assert [X['_n' + p] for p in PARTS] == [14, 28, 36, 14]

# 12
um = {}
for c in ur:
    for i in re.findall(r"\b(?:AM|EQ|AR|EJ)-\d\d\b", c[1]): um.setdefault(i, []).append(c[0])
rs = []
for i in ("AM-10", "AM-12", "EQ-22", "AR-24", "EJ-13"):
    t, r = split_title(R[i]['title'])
    rs.append(row(i, t, r, ", ".join(um.get(i, [])) or "—", ", ".join(OIRREC.get(i, [])) or "—"))
X['T_UNKREC'] = table(["ID", "Subject", "Result", "STUDY items it holds", "Open"], rs)

# 13
X['T_IC'] = table(["IC", "Sources in conflict", "Subject", "Recorded in"], [row(*IC[k][1]) for k in sorted(IC)])
assert len(IC) == 28

# 14
qs = {}
for n, l in section("AUDIT", "### 11.1 "):
    m = re.match(r"^- \*\*(Q-0\d)\*\* \((.*?)\): (.*)$", l)
    if m: qs[m[1]] = (m[2], m[3])
assert len(qs) == 5
rs = []
for k in sorted(qs):
    o = "A12-0" + k[-1]; ref, txt = qs[k]
    assert f'"{txt}"' in ENT[o]['f']["Question or discrepancy"], k
    ics = ", ".join(re.findall(r"IC-\d\d", ref)); recs = re.sub(r"; IC-.*$", "", ref)
    st = ENT[o]['f']['Status']; every = "every part" in st
    rs.append(row(k, txt, recs, ics, "OPEN, every part" if every else "OPEN", o))
X['T_Q'] = table(["Question", "Wording", "Records", "Conflicts", "Rama's answer", "Open entry"], rs)

# 15.1
def kind(t):
    if re.search(r"\bISSUE\b", t): return 0
    if re.search(r"\bUNKNOWN\b", t): return 2
    if re.search(r"\bMATCH\b", t): return 1
    return 3
SRC = [("### 4.2 ", "the A11 AUDIT's rows for A12 (13.1)", 6), ("### 4.4 ", "the A01 to A10 AUDIT rows handed to A12", 80),
       ("### 4.5 ", "records of A01 to A10 whose Owner text names A12", 33), ("### 4.6 ", "Open Issues Register entries owned by A12", 29)]
rs, tot = [], [0] * 5
for s, name, want in SRC:
    k = [0] * 4; seen = 0; hdr = None
    for n, l in section("AUDIT", s):
        if re.match(r"^\| \d+ \|", l):
            c = cells(l)
            if s == "### 4.2 " and seen == 6: break
            k[kind(c[-1])] += 1; seen += 1
    assert seen == want, (s, seen)
    rs.append(row(name, s.strip("# "), str(want), *map(str, k)))
    tot = [a + b for a, b in zip(tot, [want] + k)]
rs.append(row("**Total**", "", *[f"**{x}**" for x in tot])); assert tot[0] == 148
X['T_INH'] = table(["Source", "AUDIT section", "Items", "an ISSUE on A12's side", "MATCH only", "UNKNOWN only", "no A12-side issue beyond the owner's record"], rs,
                   ["---", "---", "---:", "---:", "---:", "---:", "---:"])


# 15.3
ho = [cells(l) for n, l in section("AUDIT", "## 10. ") if l.startswith("|") and not l.startswith("| Owner") and not l.startswith("|---")]
assert len(ho) == 11, len(ho)
X['T_HANDOFF'] = table(["Owner", "What the owner may examine", "A12 record"], [row(*[x.replace("section 4.4, row 8", "AUDIT 4.4, row 8") for x in c]) for c in ho])

# 18
rs = []
for g in G:
    if g['id'] == 'TG14':
        cons = "— (T2: not carried forward)"
    else:
        m = re.search(r'a Phase 2 input, not a design decision\): "(.*)"', g['text']); assert m, g['id']
        cons = m[1]
        assert "CARRIED FORWARD - NOT APPROVED" in g['text']
    rs.append(row(g['id'], g['name'], f"{', '.join(g['ids'])} ({g['n']})", TREAT[g['id']], cons))
X['T_GROUPS'] = table(["Group", "Subject", "Findings", "Rama's choice", "Phase 2 consideration (CARRIED FORWARD, NOT APPROVED)"], rs)

# 19
rs = []
for k in sorted(ENT):
    f = ENT[k]['f']; ids = sorted(set(re.findall(r"\b(?:AM|EQ|AR|EJ)-\d\d\b", SUMM[k][1][1])))
    title = ENT[k]['title']
    ev = ", ".join(ids)
    sec = {"AM": "5.3", "EQ": "6.3", "AR": "7.3", "EJ": "8.3"}
    where = ", ".join(sorted({sec[i[:2]] for i in ids}))
    if k == "A12-15": st = "OPEN QUESTION, for the broker's documentation; not asked of Rama"
    elif int(k[-2:]) <= 5: st = "OPEN QUESTION, OPEN FOR RAMA; answered OPEN" + (", every part" if "every part" in f['Status'] else "")
    else: st = "OPEN QUESTION; answered OPEN, neither reading chosen"
    grp = sorted({GOF[i] for i in ids if i in GOF}, key=lambda x: int(x[2:]))
    tr = f"{', '.join(TREAT[g] + ' (' + g + ')' for g in grp)}" if grp else "none (UNKNOWN / NOT ESTABLISHED)"
    rs.append(row(k, title, f"{ev} (AUDIT {where})", st, tr))
X['T_OIR'] = table(["Entry", "Question", "Evidence: records", "Status", "Treatment of the records"], rs)

# 24
names = [("STUDY", "DRAFT"), ("AUDIT", "Revision 2, DRAFT"), ("IS", "DRAFT"), ("EM", "DRAFT"), ("RC", "DRAFT"), ("SN", "DRAFT"), ("INV", "DRAFT"), ("HO", "DRAFT"),
         ("AFR", "79th version"), ("OIR", "88th version"), ("DR", "45th version"), ("TCR", "152nd version")]
X['T_HASH'] = table(["File", "Status or version", "SHA-256"],
    [row("`" + (("evidence/" if "/evidence/" in P[k] else "") + P[k].split("/")[-1]) + "`", s, "`" + SHA[k] + "`") for k, s in names])

# 8: UNKNOWN items
UTXT = {k: v.rstrip('.') for k, v in UTXT.items()}
rows_u = [(c[0], UTXT[c[0][:6]], c[1], c[2]) for c in ur]
rows_u += [tuple([c[0], UTXT[c[0]], c[2], c[3]]) for c in (cells(l) for n, l in section("AUDIT", "### 4.3 ") if l.startswith("| HO-U0"))]
assert {r[0][:6] for r in rows_u} == set(UTXT) and len(UTXT) == 25 and len(rows_u) == 26
X['T_UNK'] = table(["Item", "What is not established", "AUDIT record(s)", "Disposition"], [row(*r) for r in rows_u])

txt = open(D + "tpl_a.md", encoding="utf-8").read().rstrip("\n") + "\n" + open(D + "tpl_b.md", encoding="utf-8").read()
used = set(re.findall(r"@@(\w+)@@", txt))
have = {k for k in X if k.startswith("T_")}
assert used == have, (used ^ have)
for k in used:
    assert txt.count(f"@@{k}@@") == 1
    txt = txt.replace(f"@@{k}@@", X[k])
txt = txt.rstrip("\n") + "\n"
open(OUT, "w", encoding="utf-8", newline="\n").write(txt)
print(OUT, len(txt.split("\n")) - 1, len(txt.encode()))
