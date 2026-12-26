"""Builds the A20 RECONCILED TOPIC RECORD from the hand-written templates and the committed files at A20_BASE.
build_record.py OUT STEP9_JSON DAYT"""
import sys; sys.path.insert(0, '/home/user/a14/m5/tools'); sys.path.insert(0, '/home/user/a14/m5/draft')
from tables import *
from ltr_rows import LTR
D = '/home/user/a14/m5/draft/'
import json
OUT = sys.argv[1]
S9 = json.load(open(sys.argv[2])); assert S9["fails"] == 0
DAYT = sys.argv[3]
F = lambda i, k: R[i]['f'][k][1]
X = {}
D22 = disp22()
ORD = ["PF", "RC", "PD", "FI", "PI"]
key = lambda x: (ORD.index(x[:2]), x)
own = lambda c: re.sub(r"\bsections? (\d)", r"AUDIT \1", c)

# 6.1 points
rs = []
for p in sorted(PT, key=key):
    txt = PT[p][2].rstrip("."); ids, c = D22[p]
    rs.append(row(p, txt, own(c), "; ".join(f"{i} {result(i)}" for i in ids) or "—"))
    assert bool(ids) == (p[:2] != "PI"), p
assert len(rs) == 25
X['T_POINTS'] = table(["Point", "Subject, in the STUDY's words", "Where the AUDIT disposes of it (AUDIT 2.2)", "Result"], rs)

# 7
X['T_LTR'] = table(["Record and line", "What it says", "What the baseline shows", "Evidence"], [row(*r) for r in LTR])

# 8 UNKNOWN items
rs = [row(u, UN[u][2].rstrip("."), D22[u][1]) for u in sorted(UN, key=key)]
assert len(rs) == 9
X['T_UNK'] = table(["Item", "What is not established, in the STUDY's words", "AUDIT record(s)"], rs)

# 9.2
X['T_TOTALS'] = "\n".join(l for n, l in section("AUDIT", "### 14.1 ") if l.startswith("|"))

# 10.1 contested
kd = {}
for n, l in section("AUDIT", "### 12.2 "):
    m = re.match(r"^- \*\*(KD-\d+) \(((?:TR|NT|CH|FX|LG)-\d\d)\)\.\*\* (.*)$", l)
    if m: kd[m[1]] = (m[2], m[3])
assert len(kd) == 1
rs = []
for k, (i, t) in sorted(kd.items()):
    o = [e for e in ENT if ENT[e]['title'].startswith(k + ":")]; assert len(o) == 1 and o[0] in OIRREC[i], (k, o)
    rs.append(row(k, i, split_title(R[i]['title'])[0], t, "OPEN; neither reading chosen", o[0], f"{GOF[i]}, {TREAT[i]}"))
X['T_KDCONT'] = table(["Item", "Record", "Finding", "The two readings, in the AUDIT's words (12.2)", "Rama's answer", "Open entry", "Group"], rs)

# 11
for p, want in zip(PARTS, (3, 2, 8, 2, 4)):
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
for i in ("NT-03", "CH-10", "FX-04"):
    t, r = split_title(R[i]['title']); assert r.startswith("UNKNOWN")
    rs.append(row(i, t, r, ", ".join(u for u in sorted(UN, key=key) if i in D22[u][0]), F(i, "Severity or impact"), F(i, "Owner")))
assert sum(split_title(R[i]['title'])[1].startswith("UNKNOWN") for i in R) == 3
X['T_UNKREC'] = table(["ID", "Subject", "Result", "STUDY items it holds", "Severity or impact, in the AUDIT's words", "Owner"], rs)

# 13
assert len(IC) == 9
ichead = next(cells(l) for l in L["IS"] if l.startswith("| IC |"))
Q = {"IC-01": "KD-1, OPEN", "IC-04": "Q-02, OPEN", "IC-05": "Q-03, OPEN", "IC-07": "Q-01, OPEN"}
X['T_IC'] = table(ichead + ["Question or reading; state"], [row(*IC[k][1], Q.get(k, "none; unresolved, by Rama's answer")) for k in sorted(IC)])

# 14
qs = {}
for n, l in section("AUDIT", "### 12.1 "):
    m = re.match(r"^- \*\*(Q-0\d) \((.*?)\)\.\*\* (.*)$", l)
    if m: qs[m[1]] = (m[2], m[3])
assert len(qs) == 3
rs = []
for k in sorted(qs):
    o = "A20-0" + k[-1]; ref, txt = qs[k]
    assert f'"{txt}"' in ENT[o]['f']["Question or discrepancy"], k
    ics = ", ".join(re.findall(r"IC-\d\d", ref)); recs = ", ".join(re.findall(RX, ref))
    assert Q[ics].startswith(k) and IC[ics][1][3] == recs, (k, ics, recs)
    assert "Rama answered OPEN" in ENT[o]['f']['Status']
    rs.append(row(k, txt, recs, ics, "OPEN", o))
X['T_Q'] = table(["Question", "Wording", "Record", "Conflict", "Rama's answer", "Open entry"], rs)

# 15.1
rs = [row(name, s_, str(n), str(c["A"]), str(c["R"]), str(c["C"])) for name, s_, n, c in ledger()]
rs.append(row("A17 SE-11, whose field on the area names a reader of A20", "4.1", "1", "1", "0", "0"))
rs.append(row("Open Issues Register entries whose Owner field names A20", "3", "10", "—", "—", "—"))
rs.append(row("further MATCH records that describe A20's code", "5", "19", "—", "—", "—"))
X['T_INH'] = table(["Source", "Ledger section", "Items", "A", "R", "C"], rs, ["---", "---:", "---:", "---:", "---:", "---:"])

# 15.2
ho = [cells(l) for n, l in section("AUDIT", "## 11. ") if re.match(r"^\| A\d\d \|", l)]
assert len(ho) == 14, len(ho)
X['T_HANDOFF'] = table(["Topic", "What its owner may examine", "A20 record"], [row(c[0], c[1], own(c[2])) for c in ho])

# 18
rs = []
for g in G:
    m = re.search(r'a Phase 2 input, not a design decision\): "(.*)"$', g['text'].rstrip())
    assert re.match(r"Rama's choice: T1, ", g['text']) and m and "CARRIED FORWARD - NOT APPROVED" in g['text']
    assert all(TREAT[i] == "T1" for i in g['ids'])
    rs.append(row(g['id'], g['name'], f"{', '.join(g['ids'])} ({g['n']})", "T1", m[1]))
assert len(rs) == 6 and sum(g['n'] for g in G) == 19 == len(TREAT)
assert all("T1 AGREED — CARRIED FORWARD TO PHASE 2" in AF[i][1][14] for i in TREAT)
X['T_GROUPS'] = table(["Group", "Subject", "Findings", "Rama's choice", "Phase 2 consideration (CARRIED FORWARD, NOT APPROVED)"], rs)

# 19
rs, qc = [], []
sec = {"TR": "5.2", "NT": "6.2", "CH": "7.2", "FX": "8.2", "LG": "9.2"}
for k in sorted(ENT):
    f = ENT[k]['f']; ids = re.findall(RX, SUMM[k][1][1]); q = int(k[-2:]) <= 3
    where = ", ".join(sorted({sec[i[:2]] for i in ids}))
    st = "OPEN QUESTION, OPEN FOR RAMA; answered OPEN" if q else "OPEN QUESTION; answered OPEN, neither reading chosen"
    assert f['Status'].startswith("OPEN QUESTION, OPEN FOR RAMA" if q else "Reading: OPEN QUESTION"), f['Status']
    rs.append(row(k, ENT[k]['title'], f"{', '.join(ids)} (AUDIT {where})", st, "; ".join(f"{i}: {TREAT[i]} treatment agreed, carried forward to Phase 2 ({GOF[i]})" for i in ids)))
    m = re.search(r'no design decision\): "(.*)"$', f['Resolution'].rstrip())
    if q: qc.append(row(k, "Q-0" + k[-1], m[1]))
    else: assert not m
X['T_OIR'] = table(["Entry", "Question", "Evidence: records", "Status", "Treatment of the records"], rs)
X['T_QCONS'] = table(["Entry", "Question", "Phase 2 consideration (CARRIED FORWARD, NOT APPROVED)"], qc)
assert len(rs) == 4 and len(qc) == 3

# 24
ver = lambda k: S9["versions"][k]
names = []
for k in ("STUDY", "AUDIT", "PF", "RC", "PD", "FI", "PI", "IS"):
    h = "\n".join(L[k][:12]); assert "**Status:** DRAFT" in h
    names.append((k, "Revision 1, DRAFT" if "Revision 1," in h else "first version, DRAFT"))
names += [(k, ver(k)) for k in ("AFR", "OIR", "DR", "TCR")]
X['T_HASH'] = table(["File", "Status or version", "SHA-256"],
    [row("`" + (("evidence/" if "/evidence/" in P[k] else "") + P[k].split("/")[-1]) + "`", s, "`" + SHA[k] + "`") for k, s in names])
assert len(names) == len(P) == 12

full = subprocess.run(["git", "-C", REPO, "rev-parse", BASE], check=True, capture_output=True, text=True).stdout.strip()
back = {}
for i, t in S9["back"]:
    assert re.search(r"\b%s\b" % t, F(i, "Owner")), (i, t)
    back.setdefault(i, []).append(t)
V = {"DAYT": DAYT, "RDAY": "24-Dec-2026", "N": full[:8], "FULL": full, "NCHK": str(S9["checks"]), "NREF": str(S9["nref"]),
     "NLINE": str(S9["nline"]), "NPAIR": str(len(S9["pairs"])), "NBACK": str(len(S9["back"])), "TSUM": "T1 for all 19",
     "BACK": "; ".join(f"{i}: {ids_and(sorted(t))}" for i, t in sorted(back.items(), key=lambda x: (PARTS.index(x[0][:2]), x[0]))),
     "TLIST": "- T1, carried forward as a Phase 2 input: all 19 findings (groups G1 to G6).",
     "ANSWERS": "Rama left the three questions and the contested reading OPEN and chose T1 for all 6 groups (\"T1 for all six groups: G1, G2, G3, G4, G5 and G6.\"); Claude read all the answers back, and Rama confirmed them (\"YES — ALL CORRECT.\")."}
txt = open(D + "tpl_a.md", encoding="utf-8").read().rstrip("\n") + "\n\n" + open(D + "tpl_b.md", encoding="utf-8").read()
used = set(re.findall(r"@@(\w+)@@", txt))
assert used == set(X), (used ^ set(X))
for k in used:
    assert txt.count(f"@@{k}@@") == 1, k
    txt = txt.replace(f"@@{k}@@", X[k])
for k in sorted(set(re.findall(r"%%(\w+)%%", txt))):
    txt = txt.replace(f"%%{k}%%", V[k])
txt = txt.rstrip("\n") + "\n"
open(OUT, "w", encoding="utf-8", newline="\n").write(txt)
print(OUT, len(txt.split("\n")) - 1, len(txt.encode()))
