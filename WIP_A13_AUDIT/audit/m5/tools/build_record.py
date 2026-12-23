"""Builds the A13 RECONCILED TOPIC RECORD from the hand-written templates and the committed files at 0feddade."""
import sys; sys.path.insert(0, '/home/user/a13_work/m5/tools'); sys.path.insert(0, '/home/user/a13_work/m5/draft')
from tables import *
from ltr_rows import LTR
D = '/home/user/a13_work/m5/draft/'
OUT = sys.argv[1]
F = lambda i, k: R[i]['f'][k][1]
X = {}
D22 = disp22()

# 6.1 points
rs = []
for p in sorted(PT, key=lambda x: (["KW", "TB", "RR", "IH"].index(x[:2]), x)):
    txt = PT[p][2]
    if p.startswith("IH"):
        rs.append(row(p, txt.rstrip("."), "AUDIT 4", "disposed of item by item")); continue
    rs.append(row(p, txt.rstrip("."), ", ".join(D22[p]), "; ".join(f"{i} {result(i)}" for i in D22[p])))
assert len(rs) == 41
X['T_POINTS'] = table(["Point", "Subject, in the STUDY's words", "AUDIT record(s)", "Result"], rs)

# 7
X['T_LTR'] = table(["Record and line", "What it says", "What the baseline does", "Evidence"], [row(*r) for r in LTR])

# 8 UNKNOWN items
rs = []
for u in sorted(UN, key=lambda x: (["KW", "TB", "RR", "IV"].index(x[:2]), x)):
    t = UN[u][2].rstrip(".")
    if u == "RR-U03": 
        assert t == "RR-S066", t
        t = "RR-S066: whether the watcher can start the service after the reset of `resume.sh` and before a successful clear"
        assert "whether the watcher can start the service after the reset of `resume.sh` and before a successful clear" in T['STUDY']
    rs.append(row(u, t, ", ".join(D22[u])))
assert len(rs) == 10
X['T_UNK'] = table(["Item", "What is not established", "AUDIT record"], rs)

# 9.2
X['T_TOTALS'] = "\n".join(l for n, l in section("AUDIT", "## 12. ") if l.startswith("|"))

# 10.1 contested
kd = {}
for n, l in section("AUDIT", "### 10.2 "):
    m = re.match(r"^- \*\*(KD-\d) \((KE-\d\d|RV-\d\d)\)\.\*\* (.*)$", l)
    if m: kd[m[1]] = (m[2], m[3])
assert len(kd) == 3
rs = []
for k, (i, t) in sorted(kd.items()):
    o = [e for e in ENT if k in ENT[e]['title']]; assert len(o) == 1 and OIRREC[i] == o, (k, o)
    rs.append(row(k, i, split_title(R[i]['title'])[0], t, "OPEN; neither reading chosen", o[0], f"{GOF[i]}, {TREAT[i]}"))
X['T_KDCONT'] = table(["Item", "Record", "Finding", "The two readings, in the AUDIT's words (10.2)", "Rama's answer", "Open entry", "Group"], rs)

# 11
for p, want in zip(PARTS, (22, 11, 15)):
    rs = []
    for i in sorted(R):
        t, r = split_title(R[i]['title'])
        if i[:2] != p or r.startswith("UNKNOWN"): continue
        o = sorted(OIRREC.get(i, []))
        rs.append(row(i, t, r, F(i, "Severity or impact"), F(i, "Owner"), ", ".join(o) or "—", f"{GOF[i]}, {TREAT[i]}"))
    assert len(rs) == want
    X['T_ISSUE_' + p] = table(["ID", "Finding", "Result", "Severity or impact", "Owner", "Open", "Group"], rs)

# 12
rs = []
for i in ("KE-19", "BK-10", "RV-16"):
    t, r = split_title(R[i]['title']); assert r.startswith("UNKNOWN")
    rs.append(row(i, t, r, ", ".join(u for u in sorted(D22) if i in D22[u] and "-U" in u), F(i, "Severity or impact"), F(i, "Owner")))
X['T_UNKREC'] = table(["ID", "Subject", "Result", "STUDY items it holds", "Severity or impact, in the AUDIT's words", "Owner"], rs)

# 13
X['T_IC'] = table(["IC", "Sources in conflict", "Subject", "Recorded in"], [row(*IC[k][1]) for k in sorted(IC)])
assert len(IC) == 21

# 14
qs = {}
for n, l in section("AUDIT", "### 10.1 "):
    m = re.match(r"^- \*\*(Q-0\d) \((.*?)\)\.\*\* (.*?) Answers: (.*)$", l)
    if m: qs[m[1]] = (m[2], m[3])
assert len(qs) == 3
rs = []
for k in sorted(qs):
    o = "A13-0" + k[-1]; ref, txt = qs[k]
    assert f'"{txt}"' in ENT[o]['f']["Question or discrepancy"], k
    ics = ", ".join(re.findall(r"IC-\d\d", ref)) or "none"; recs = ", ".join(re.findall(RX, ref))
    assert "Rama answered OPEN" in ENT[o]['f']['Status']
    rs.append(row(k, txt, recs, ics, "OPEN", o))
X['T_Q'] = table(["Question", "Wording", "Records", "Conflict", "Rama's answer", "Open entry"], rs)

# 15.1
rs, tot = [], Counter()
for name, s, c in ledger():
    tot += c; rs.append(row(name, s, str(sum(c.values())), str(c["A"]), str(c["R"]), str(c["C"])))
assert (sum(tot.values()), tot["A"], tot["R"], tot["C"]) == (153, 14, 136, 3), tot
rs.append(row("**Total**", "", "**153**", "**14**", "**136**", "**3**"))
X['T_INH'] = table(["Source", "Ledger section", "Items", "A", "R", "C"], rs, ["---", "---:", "---:", "---:", "---:", "---:"])

# 15.2
rs = [cells(l) for n, l in section("AUDIT", "### 4.3 ") if l.startswith("| ") and not l.startswith("| Item")]
assert len(rs) == 3
X['T_A12'] = table(["Item", "Status, unchanged", "A13's side"], [row(*c) for c in rs])

# 15.3
ho = [cells(l) for n, l in section("AUDIT", "## 9. ") if l.startswith("|") and not l.startswith("| Topic") and not l.startswith("|---")]
assert len(ho) == 12, len(ho)
X['T_HANDOFF'] = table(["Topic", "What its owner may examine", "A13 record"], [row(*c) for c in ho])

# 18
rs = []
for g in G:
    m = re.search(r'a Phase 2 input, not a design decision\): "(.*)"$', g['text'].rstrip()); assert m, g['id']
    assert "CARRIED FORWARD - NOT APPROVED" in g['text']
    ch = "T1; KE-14: T2" if g['id'] == "G11" else "T1"
    cons = m[1] + (" (for BK-05 and KE-23 only; KE-14 has none)" if g['id'] == "G11" else "")
    rs.append(row(g['id'], g['name'], f"{', '.join(g['ids'])} ({g['n']})", ch, cons))
assert len(rs) == 11
X['T_GROUPS'] = table(["Group", "Subject", "Findings", "Rama's choice", "Phase 2 consideration (CARRIED FORWARD, NOT APPROVED)"], rs)

# 19
rs, qc = [], []
sec = {"KE": "5.2", "BK": "6.2", "RV": "7.2"}
for k in sorted(ENT):
    f = ENT[k]['f']; ids = re.findall(RX, SUMM[k][1][1])
    where = ", ".join(sorted({sec[i[:2]] for i in ids}))
    st = "OPEN QUESTION, OPEN FOR RAMA; answered OPEN" if int(k[-2:]) <= 3 else "OPEN QUESTION; answered OPEN, neither reading chosen"
    assert f['Status'].startswith("OPEN QUESTION, OPEN FOR RAMA" if int(k[-2:]) <= 3 else "Reading: OPEN QUESTION")
    rs.append(row(k, ENT[k]['title'], f"{', '.join(ids)} (AUDIT {where})", st, "; ".join(f"{i} {TREAT[i]} ({GOF[i]})" for i in ids)))
    m = re.search(r'no design decision\): "(.*)"$', f['Resolution'].rstrip())
    if int(k[-2:]) <= 3: qc.append(row(k, "Q-0" + k[-1], m[1]))
    else: assert not m
X['T_OIR'] = table(["Entry", "Question", "Evidence: records", "Status", "Treatment of the records"], rs)
X['T_QCONS'] = table(["Entry", "Question", "Phase 2 consideration (CARRIED FORWARD, NOT APPROVED)"], qc)
assert len(rs) == 6 and len(qc) == 3

# 24
names = [("STUDY", "Revision 2, DRAFT"), ("AUDIT", "Revision 1, DRAFT"), ("KW", "DRAFT"), ("TB", "DRAFT"), ("RR", "DRAFT"), ("IV", "DRAFT"), ("IH", "DRAFT"),
         ("IS", "Revision 1, DRAFT"), ("AFR", "81st version"), ("OIR", "90th version"), ("DR", "47th version"), ("TCR", "158th version")]
X['T_HASH'] = table(["File", "Status or version", "SHA-256"],
    [row("`" + (("evidence/" if "/evidence/" in P[k] else "") + P[k].split("/")[-1]) + "`", s, "`" + SHA[k] + "`") for k, s in names])

txt = open(D + "tpl_a.md", encoding="utf-8").read().rstrip("\n") + "\n\n" + open(D + "tpl_b.md", encoding="utf-8").read()
used = set(re.findall(r"@@(\w+)@@", txt))
assert used == set(X), (used ^ set(X))
for k in used:
    assert txt.count(f"@@{k}@@") == 1, k
    txt = txt.replace(f"@@{k}@@", X[k])
txt = txt.rstrip("\n") + "\n"
open(OUT, "w", encoding="utf-8", newline="\n").write(txt)
print(OUT, len(txt.split("\n")) - 1, len(txt.encode()))
