"""Builds the A17 RECONCILED TOPIC RECORD from the hand-written templates and the committed files at A17_BASE.
build_record.py OUT STEP9_JSON DAY TIMEDAY PVDAY"""
import sys; sys.path.insert(0, '/home/user/a17/m5/tools'); sys.path.insert(0, '/home/user/a17/m5/draft')
from tables import *
from ltr_rows import LTR
D = '/home/user/a17/m5/draft/'
import json
OUT = sys.argv[1]
S9 = json.load(open(sys.argv[2]))
DAY, DAYT, PVDAY = sys.argv[3:6]
F = lambda i, k: R[i]['f'][k][1]
X = {}
D22 = disp22()
ORD = ["UL", "HD", "SG", "DK", "FI", "PI"]
SECT = {"SG-P11": "none: AUDIT 7.5, a hand-off to A19", "FI-P01": "none: AUDIT 3 and the intent-sources file", "FI-P03": "none: AUDIT 9; section 7 below"}

# 6.1 points
rs = []
for p in sorted(PT, key=lambda x: (ORD.index(x[:2]), x)):
    txt = PT[p][2].rstrip(".")
    if p[:2] == "PI": rs.append(row(p, txt, "AUDIT 4", "disposed of item by item")); continue
    if p in SECT: assert not D22[p]; rs.append(row(p, txt, SECT[p], "—")); continue
    rs.append(row(p, txt, ", ".join(D22[p]), "; ".join(f"{i} {result(i)}" for i in D22[p])))
assert len(rs) == 44
X['T_POINTS'] = table(["Point", "Subject, in the STUDY's words", "AUDIT record(s)", "Result"], rs)

# 7
X['T_LTR'] = table(["Record and line", "What it says", "What the baseline does", "Evidence"], [row(*r) for r in LTR])

# 8 UNKNOWN items
rs = [row(u, UN[u][2].rstrip("."), ", ".join(D22[u])) for u in sorted(UN, key=lambda x: (ORD.index(x[:2]), x))]
assert len(rs) == 19
X['T_UNK'] = table(["Item", "What is not established, in the STUDY's words", "AUDIT record(s)"], rs)

# 9.2
X['T_TOTALS'] = "\n".join(l for n, l in section("AUDIT", "### 13.1 ") if l.startswith("|"))

# 10.1 contested
kd = {}
for n, l in section("AUDIT", "### 11.2 "):
    m = re.match(r"^- \*\*(KD-\d+) \(((?:UN|DH|SE|DD)-\d\d)\)\.\*\* (.*)$", l)
    if m: kd[m[1]] = (m[2], m[3])
assert len(kd) == 5
rs = []
for k, (i, t) in sorted(kd.items()):
    o = [e for e in ENT if ENT[e]['title'].startswith(k + ":")]; assert len(o) == 1 and o[0] in OIRREC[i], (k, o)
    rs.append(row(k, i, split_title(R[i]['title'])[0], t, "OPEN; neither reading chosen", o[0], f"{GOF[i]}, {TREAT[i]}"))
X['T_KDCONT'] = table(["Item", "Record", "Finding", "The two readings, in the AUDIT's words (11.2)", "Rama's answer", "Open entry", "Group"], rs)

# 11
for p, want in zip(PARTS, (8, 11, 13, 9)):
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
for i in ("UN-10", "DH-12", "SE-13", "DD-10"):
    t, r = split_title(R[i]['title']); assert r.startswith("UNKNOWN")
    rs.append(row(i, t, r, ", ".join(u for u in sorted(D22) if i in D22[u] and "-U" in u), F(i, "Severity or impact"), F(i, "Owner")))
assert sum(split_title(R[i]['title'])[1].startswith("UNKNOWN") for i in R) == 4
X['T_UNKREC'] = table(["ID", "Subject", "Result", "STUDY items it holds", "Severity or impact, in the AUDIT's words", "Owner"], rs)

# 13
assert len(IC) == 18
ichead = next(cells(l) for l in L["IS"] if l.startswith("| IC |"))
X['T_IC'] = table(ichead, [row(*IC[k][1]) for k in sorted(IC)])

# 14
qs = {}
for n, l in section("AUDIT", "### 11.1 "):
    m = re.match(r"^- \*\*(Q-0\d) \((.*?)\)\.\*\* (.*?) Answers: (.*)$", l)
    if m: qs[m[1]] = (m[2], m[3])
assert len(qs) == 5
rs = []
for k in sorted(qs):
    o = "A17-0" + k[-1]; ref, txt = qs[k]
    assert f'"{txt}"' in ENT[o]['f']["Question or discrepancy"], k
    ics = ", ".join(re.findall(r"IC-\d\d", ref)) or "none"; recs = ", ".join(re.findall(RX, ref))
    assert "Rama answered OPEN" in ENT[o]['f']['Status']
    rs.append(row(k, txt, recs, ics, "OPEN", o))
X['T_Q'] = table(["Question", "Wording", "Records", "Conflict", "Rama's answer", "Open entry"], rs)

# 15.1
rs = [row(name, s_, str(c["A"]), str(c["R"]), str(c["C"])) for name, s_, c in ledger()]
X['T_INH'] = table(["Source", "Ledger section", "A", "R", "C"], rs, ["---", "---:", "---:", "---:", "---:"])

# 15.2
ho = [cells(l) for n, l in section("AUDIT", "## 10. ") if l.startswith("|") and not l.startswith("| Topic") and not l.startswith("|---")]
assert len(ho) == 12, len(ho)
X['T_HANDOFF'] = table(["Topic", "What its owner may examine", "A17 record"], [row(*c) for c in ho])

# 18
rs = []
for g in G:
    m = re.search(r'a Phase 2 input, not a design decision\): "(.*)"$', g['text'].rstrip())
    assert re.match(r"Rama's choice: T1, ", g['text']) and m and "CARRIED FORWARD - NOT APPROVED" in g['text']
    assert all(TREAT[i] == "T1" for i in g['ids'])
    rs.append(row(g['id'], g['name'], f"{', '.join(g['ids'])} ({g['n']})", "T1", m[1]))
assert len(rs) == 11 and sum(g['n'] for g in G) == 41 == len(TREAT)
assert all("T1 AGREED — CARRIED FORWARD TO PHASE 2" in AF[i][1][14] for i in TREAT)
X['T_GROUPS'] = table(["Group", "Subject", "Findings", "Rama's choice", "Phase 2 consideration (CARRIED FORWARD, NOT APPROVED)"], rs)

# 19
rs, qc = [], []
sec = {"UN": "5.2", "DH": "6.2", "SE": "7.2", "DD": "8.2"}
for k in sorted(ENT):
    f = ENT[k]['f']; ids = re.findall(RX, SUMM[k][1][1]); q = int(k[-2:]) <= 5
    where = ", ".join(sorted({sec[i[:2]] for i in ids}))
    st = "OPEN QUESTION, OPEN FOR RAMA; answered OPEN" if q else "OPEN QUESTION; answered OPEN, neither reading chosen"
    assert f['Status'].startswith("OPEN QUESTION, OPEN FOR RAMA" if q else "Reading: OPEN QUESTION")
    rs.append(row(k, ENT[k]['title'], f"{', '.join(ids)} (AUDIT {where})", st, "; ".join(f"{i}: {TREAT[i]} treatment agreed, carried forward to Phase 2 ({GOF[i]})" for i in ids)))
    m = re.search(r'no design decision\): "(.*)"$', f['Resolution'].rstrip())
    if q: qc.append(row(k, "Q-0" + k[-1], m[1]))
    else: assert not m
X['T_OIR'] = table(["Entry", "Question", "Evidence: records", "Status", "Treatment of the records"], rs)
X['T_QCONS'] = table(["Entry", "Question", "Phase 2 consideration (CARRIED FORWARD, NOT APPROVED)"], qc)
assert len(rs) == 10 and len(qc) == 5

# 24
ver = lambda k: S9["versions"][k]
names = [("STUDY", "DRAFT"), ("AUDIT", "Revision 1, DRAFT")] + [(k, "DRAFT") for k in ("UL", "HD", "SG", "DK", "FI", "PI", "IS")] + [(k, ver(k)) for k in ("AFR", "OIR", "DR", "TCR")]
X['T_HASH'] = table(["File", "Status or version", "SHA-256"],
    [row("`" + (("evidence/" if "/evidence/" in P[k] else "") + P[k].split("/")[-1]) + "`", s, "`" + SHA[k] + "`") for k, s in names])
assert len(names) == len(P) == 13

full = subprocess.run(["git", "-C", REPO, "rev-parse", BASE], check=True, capture_output=True, text=True).stdout.strip()
V = {"DAY": DAY, "DAYT": DAYT, "PVDAY": PVDAY, "RDAY": "24-Dec-2026", "N": full[:8], "FULL": full, "NCHK": str(S9["checks"]), "NREF": str(S9["nref"]),
     "NLINE": str(S9["nline"]), "NPAIR": str(S9["pairs"] if isinstance(S9["pairs"], int) else len(S9["pairs"])), "TSUM": "T1 for all 41",
     "TLIST": "- T1, carried forward as a Phase 2 input: all 41 findings (groups G1 to G11).",
     "ANSWERS": "Rama left the five questions and the five contested readings OPEN and chose T1 for all 11 groups (\"Option A (T1 for all 11 groups)\"); Claude read all the answers back, and Rama confirmed them (\"A — Yes, all correct, please kindly proceed\")."}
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
