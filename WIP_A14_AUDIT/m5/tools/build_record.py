"""Builds the A14 RECONCILED TOPIC RECORD from the hand-written templates and the committed files at A14_BASE.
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
ORD = ["NS", "SW", "CM", "CS", "SR", "FI", "PI"]
key = lambda x: (ORD.index(x[:2]), x)
own = lambda c: re.sub(r"\bsections? (\d)", r"AUDIT \1", c)
own17 = lambda c: c.replace("section 17.2", "AUDIT 17.2")

# 6.1 points
rs = []
for p in sorted(PT, key=key):
    txt = PT[p][2].rstrip("."); ids, c = D22[p]
    rs.append(row(p, txt, own(c), "; ".join(f"{i} {result(i)}" for i in ids) or "—"))
assert len(rs) == 52
X['T_POINTS'] = table(["Point", "Subject, in the STUDY's words", "Where the AUDIT disposes of it (AUDIT 2.2)", "Result"], rs)

# 7
X['T_LTR'] = table(["Record and line", "What it says", "What the baseline shows", "Evidence"], [row(*r) for r in LTR])

# 8 UNKNOWN items
rs = [row(u, re.sub(r"^UNKNOWN / NOT ESTABLISHED: ", "", UN[u][2]).rstrip("."), D22[u][1]) for u in sorted(UN, key=key)]
assert len(rs) == 16
X['T_UNK'] = table(["Item", "What is not established, in the STUDY's words", "AUDIT record(s)"], rs)

# 9.2
X['T_TOTALS'] = "\n".join(l for n, l in section("AUDIT", "### 16.1 ") if l.startswith("|"))

# 10.1 given
rs = []
for i in ("SV-01", "DV-01", "WT-01", "NC-01"):
    t, r = split_title(R[i]['title']); assert "KNOWN DEFECT (provisional)" in r, i
    m = re.search(r"KNOWN DEFECT test \(A01 AUDIT section 1\.6\): (\(a\) holds: .*?) Given \(provisional\)", F(i, "Result and classification")); assert m, i
    rs.append(row(i, t, own17(m[1]), F(i, "Owner"), f"{GOF[i]}, {TREAT[i]}"))
assert sum("KNOWN DEFECT (provisional)" in split_title(R[i]['title'])[1] for i in R) == 4
X['T_KDGIVEN'] = table(["Record", "Finding", "The four conditions, in the AUDIT's words", "Owner", "Group"], rs)

# 10.2 contested
kd = {}
for n, l in section("AUDIT", "### 14.2 "):
    m = re.match(r"^- \*\*(KD-\d+) \(((?:SV|DV|WT|OW|NC|JN|TE)-\d\d)\)\.\*\* (.*)$", l)
    if m: kd[m[1]] = (m[2], m[3])
assert {k: v[0] for k, v in kd.items()} == {'KD-1': 'DV-02', 'KD-2': 'WT-05'}
rs = []
for k, (i, t) in sorted(kd.items()):
    o = [e for e in ENT if ENT[e]['title'].startswith(k + ":")]; assert len(o) == 1 and o[0] in OIRREC[i], (k, o)
    rs.append(row(k, i, split_title(R[i]['title'])[0], t, "OPEN; neither reading chosen", o[0], f"{GOF[i]}, {TREAT[i]}"))
X['T_KDCONT'] = table(["Item", "Record", "Finding", "The two readings, in the AUDIT's words (14.2)", "Rama's answer", "Open entry", "Group"], rs)

# 11
for p, want in zip(PARTS, (4, 8, 10, 4, 4, 6, 6)):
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
for i in ("DV-10", "WT-14", "OW-10", "JN-10", "TE-10"):
    t, r = split_title(R[i]['title']); assert r.startswith("UNKNOWN")
    rs.append(row(i, t, r, ", ".join(u for u in sorted(UN, key=key) if i in D22[u][0]), F(i, "Severity or impact"), F(i, "Owner")))
assert sum(split_title(R[i]['title'])[1].startswith("UNKNOWN") for i in R) == 5
X['T_UNKREC'] = table(["ID", "Subject", "Result", "STUDY items it holds", "Severity or impact, in the AUDIT's words", "Owner"], rs)

# 13
assert len(IC) == 20
ichead = next(cells(l) for l in L["IS"] if l.startswith("| IC |"))
Q = {"IC-03": "Q-01, OPEN; beside it KD-1, OPEN", "IC-14": "Q-02, OPEN"}
ELEVEN = {"IC-01": "SV-01", "IC-02": "SV-03", "IC-05": "OW-03", "IC-07": "WT-03", "IC-08": "WT-01", "IC-10": "TE-04", "IC-12": "OW-02",
          "IC-13": "TE-04", "IC-17": "WT-06", "IC-18": "WT-02", "IC-19": "TE-06"}
LATER = {"IC-04": "SV-34", "IC-06": "WT-31", "IC-09": "WT-30", "IC-15": "SV-33", "IC-20": "TE-30"}
OTHER = {"IC-11": "rests on DV-10, UNKNOWN / NOT ESTABLISHED", "IC-16": "rests on A03 H-14"}
assert len(ELEVEN) == 11 and set(ELEVEN) | set(LATER) | set(OTHER) | set(Q) == set(IC)
for k, i in list(ELEVEN.items()) + list(LATER.items()): assert i in IC[k][1][3], (k, i)
def state(k):
    if k in Q: return Q[k]
    if k in ELEVEN: return f"none. Left open; its finding: {ELEVEN[k]} ({GOF[ELEVEN[k]]}, {TREAT[ELEVEN[k]]}); R-1"
    if k in LATER: return f"none; a later text names the change; MATCH: {LATER[k]}"
    return "none; " + OTHER[k]
X['T_IC'] = table(ichead + ["Question or reading; state"], [row(*IC[k][1][:-1], own(IC[k][1][-1]), state(k)) for k in sorted(IC)])

# 14
qs = {}
for n, l in section("AUDIT", "### 14.1 "):
    m = re.match(r"^- \*\*(Q-0\d) \((.*?)\)\.\*\* (.*)$", l)
    if m: qs[m[1]] = (m[2], m[3])
assert len(qs) == 2
rs = []
for k in sorted(qs):
    o = "A14-0" + k[-1]; ref, txt = qs[k]
    assert f'"{txt}"' in ENT[o]['f']["Question or discrepancy"], k
    ics = ", ".join(re.findall(r"IC-\d\d", ref)); recs = ", ".join(re.findall(RX, ref))
    assert Q[ics].startswith(k) and all(x in IC[ics][1][3] for x in recs.split(", ")), (k, ics, recs, IC[ics])
    assert "Rama answered OPEN" in ENT[o]['f']['Status']
    rs.append(row(k, txt, recs, ics, "OPEN", o))
X['T_Q'] = table(["Question", "Wording", "Record", "Conflict", "Rama's answer", "Open entry"], rs)

# 15.1
rs = [row(name, s_, str(n), str(c["A"]), str(c["R"]), str(c["C"])) for name, s_, n, c in ledger()]
rs.append(row("**Different items**", "2 and 4", "169", "65", "77", "27"))
rs.append(row("Open Issues Register entries whose Owner field names A14", "3", "15", "—", "—", "—"))
X['T_INH'] = table(["Source", "Ledger section", "Items", "A", "R", "C"], rs, ["---", "---:", "---:", "---:", "---:", "---:"])

# 15.2
ho = [cells(l) for n, l in section("AUDIT", "## 13. ") if re.match(r"^\| A\d\d \|", l)]
assert len(ho) == 18, len(ho)
X['T_HANDOFF'] = table(["Topic", "What its owner may examine", "A14 record"], [row(c[0], c[1], own(c[2])) for c in ho])

# 18
rs = []
for g in G:
    m = re.search(r'a Phase 2 input, not a design decision\): "(.*)"$', g['text'].rstrip())
    assert re.match(r"Rama's choice: T1, ", g['text']) and m and "CARRIED FORWARD - NOT APPROVED" in g['text']
    assert all(TREAT[i] == "T1" for i in g['ids'])
    rs.append(row(g['id'], g['name'], f"{', '.join(g['ids'])} ({g['n']})", "T1", m[1]))
assert len(rs) == 8 and sum(g['n'] for g in G) == 42 == len(TREAT)
assert all("T1 AGREED — CARRIED FORWARD TO PHASE 2" in AF[i][1][14] for i in TREAT)
X['T_GROUPS'] = table(["Group", "Subject", "Findings", "Rama's choice", "Phase 2 consideration (CARRIED FORWARD, NOT APPROVED)"], rs)

# 19
rs, qc = [], []
sec = {"SV": "5.2", "DV": "6.2", "WT": "7.2", "OW": "8.2", "NC": "9.2", "JN": "10.2", "TE": "11.2"}
for k in sorted(ENT):
    f = ENT[k]['f']; ids = re.findall(RX, SUMM[k][1][1]); q = int(k[-2:]) <= 2
    where = ", ".join(sorted({sec[i[:2]] for i in ids}))
    st = "OPEN QUESTION, OPEN FOR RAMA; answered OPEN" if q else "OPEN QUESTION; answered OPEN, neither reading chosen"
    assert f['Status'].startswith("OPEN QUESTION, OPEN FOR RAMA" if q else "Reading: OPEN QUESTION"), f['Status']
    rs.append(row(k, ENT[k]['title'], f"{', '.join(ids)} (AUDIT {where})", st, "; ".join(f"{i}: {TREAT[i]} treatment agreed, carried forward to Phase 2 ({GOF[i]})" for i in ids)))
    m = re.search(r'no design decision\): "(.*)"$', f['Resolution'].rstrip())
    if q: qc.append(row(k, "Q-0" + k[-1], m[1]))
    else: assert not m
X['T_OIR'] = table(["Entry", "Question", "Evidence: records", "Status", "Treatment of the records"], rs)
X['T_QCONS'] = table(["Entry", "Question", "Phase 2 consideration (CARRIED FORWARD, NOT APPROVED)"], qc)
assert len(rs) == 4 and len(qc) == 2

# 24
ver = lambda k: S9["versions"][k]
names = []
for k in ("STUDY", "AUDIT", "NS", "SW", "CM", "CS", "SR", "FI", "PI", "IS"):
    h = "\n".join(L[k][:12]); assert "**Status:** DRAFT" in h
    names.append((k, "Revision 1, DRAFT" if "Revision 1," in h else "first version, DRAFT"))
names += [(k, ver(k)) for k in ("AFR", "OIR", "DR", "TCR")]
X['T_HASH'] = table(["File", "Status or version", "SHA-256"],
    [row("`" + (("evidence/" if "/evidence/" in P[k] else "") + P[k].split("/")[-1]) + "`", s, "`" + SHA[k] + "`") for k, s in names])
assert len(names) == len(P) == 14

full = subprocess.run(["git", "-C", REPO, "rev-parse", BASE], check=True, capture_output=True, text=True).stdout.strip()
assert not S9["back"] and not S9["pairs"]
V = {"DAYT": DAYT, "RDAY": "26-Dec-2026", "N": full[:8], "FULL": full, "NCHK": str(S9["checks"]), "NREF": str(S9["nref"]),
     "NLINE": str(S9["nline"]), "TSUM": "T1 for all 42",
     "TLIST": "- T1, carried forward as a Phase 2 input: all 42 findings (groups G1 to G8).",
     "ANSWERS": "Rama left the two questions and the two contested readings OPEN and chose T1 for all 8 groups (\"T1 for all eight groups: G1, G2, G3, G4, G5, G6, G7 and G8.\" and \"No individual finding is to receive a different treatment.\"); Claude read all the answers back, and Rama confirmed them (\"Yes, all correct\")."}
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
