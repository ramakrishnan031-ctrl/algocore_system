"""Builds the A16 RECONCILED TOPIC RECORD from the hand-written templates and the committed files at A16_BASE.
build_record.py OUT STEP9_JSON DAY TIMEDAY PVDAY"""
import sys; sys.path.insert(0, '/home/user/a16_work/m5/tools'); sys.path.insert(0, '/home/user/a16_work/m5/draft')
from tables import *
from ltr_rows import LTR
D = '/home/user/a16_work/m5/draft/'
import json
OUT = sys.argv[1]
S9 = json.load(open(sys.argv[2]))
DAY, DAYT, PVDAY = sys.argv[3:6]
F = lambda i, k: R[i]['f'][k][1]
X = {}
D22 = disp22()

# 6.1 points
rs = []
for p in sorted(PT, key=lambda x: (["DG", "HB", "OF", "HT"].index(x[:2]), x)):
    txt = PT[p][2]
    if p in ("HT-P01", "HT-P02"):
        rs.append(row(p, txt.rstrip("."), "AUDIT 4", "disposed of item by item")); continue
    if p == "HT-P03": D22[p] = ["CW-20"]
    rs.append(row(p, txt.rstrip("."), ", ".join(D22[p]), "; ".join(f"{i} {result(i)}" for i in D22[p])))
assert len(rs) == 41
X['T_POINTS'] = table(["Point", "Subject, in the STUDY's words", "AUDIT record(s)", "Result"], rs)

# 7
X['T_LTR'] = table(["Record and line", "What it says", "What the baseline does", "Evidence"], [row(*r) for r in LTR])

# 8 UNKNOWN items
rs = []
for u in sorted(UN, key=lambda x: (["DG", "HB", "SI"].index(x[:2]), x)):
    rs.append(row(u, UN[u][2].rstrip("."), ", ".join(D22[u])))
assert len(rs) == 4
X['T_UNK'] = table(["Item", "What is not established", "AUDIT record"], rs)

# 9.2
X['T_TOTALS'] = "\n".join(l for n, l in section("AUDIT", "## 12. ") if l.startswith("|"))

# 10.1 contested
kd = {}
for n, l in section("AUDIT", "### 10.2 "):
    m = re.match(r"^- \*\*(KD-\d+) \(((?:SD|JR|CW)-\d\d)\)\.\*\* (.*)$", l)
    if m: kd[m[1]] = (m[2], m[3])
assert len(kd) == 11
rs = []
for k, (i, t) in sorted(kd.items(), key=lambda x: int(x[0][3:])):
    o = [e for e in ENT if ENT[e]['title'].startswith(k + ":")]; assert len(o) == 1 and o[0] in OIRREC[i], (k, o)
    rs.append(row(k, i, split_title(R[i]['title'])[0], t, "OPEN; neither reading chosen", o[0], f"{GOF[i]}, {TREAT[i]}"))
X['T_KDCONT'] = table(["Item", "Record", "Finding", "The two readings, in the AUDIT's words (10.2)", "Rama's answer", "Open entry", "Group"], rs)

# 11
for p, want in zip(PARTS, (14, 17, 21)):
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
for i in ("SD-15", "JR-17"):
    t, r = split_title(R[i]['title']); assert r.startswith("UNKNOWN")
    rs.append(row(i, t, r, ", ".join(u for u in sorted(D22) if i in D22[u] and "-U" in u), F(i, "Severity or impact"), F(i, "Owner")))
X['T_UNKREC'] = table(["ID", "Subject", "Result", "STUDY items it holds", "Severity or impact, in the AUDIT's words", "Owner"], rs)

# 13
X['T_IC'] = table(["IC", "Sources in conflict", "Subject", "Recorded in"], [row(*IC[k][1]) for k in sorted(IC)])
assert len(IC) == 24

# 14
qs = {}
for n, l in section("AUDIT", "### 10.1 "):
    m = re.match(r"^- \*\*(Q-0\d) \((.*?)\)\.\*\* (.*?) Answers: (.*)$", l)
    if m: qs[m[1]] = (m[2], m[3])
assert len(qs) == 5
rs = []
for k in sorted(qs):
    o = "A16-0" + k[-1]; ref, txt = qs[k]
    assert f'"{txt}"' in ENT[o]['f']["Question or discrepancy"], k
    ics = ", ".join(re.findall(r"IC-\d\d", ref)) or "none"; recs = ", ".join(re.findall(RX, ref))
    assert "Rama answered OPEN" in ENT[o]['f']['Status']
    rs.append(row(k, txt, recs, ics, "OPEN", o))
X['T_Q'] = table(["Question", "Wording", "Records", "Conflict", "Rama's answer", "Open entry"], rs)

# 15.1
rs = [row(name, s_, str(c["A"]), str(c["R"]), str(c["C"])) for name, s_, c in ledger()]
X['T_INH'] = table(["Source", "Ledger section", "A", "R", "C"], rs, ["---", "---:", "---:", "---:", "---:"])

# 15.2
ho = [cells(l) for n, l in section("AUDIT", "## 9. ") if l.startswith("|") and not l.startswith("| Topic") and not l.startswith("|---")]
assert len(ho) == 14, len(ho)
X['T_HANDOFF'] = table(["Topic", "What its owner may examine", "A16 record"], [row(*c) for c in ho])

# 18
rs, tl, t2 = [], [], []
for g in G:
    m = re.search(r'a Phase 2 input, not a design decision\): "(.*)"$', g['text'].rstrip())
    tr = {i: TREAT[i] for i in g['ids']}
    main = re.match(r"Rama's choice: (T\d)", g['text'])[1]
    exc = [i for i in g['ids'] if tr[i] != main]
    ch = main + "".join(f"; {i}: {tr[i]}" for i in exc)
    ones = [i for i in g['ids'] if tr[i] == "T1"]
    t2 += [i for i in g['ids'] if tr[i] == "T2"]
    assert bool(m) == bool(ones), g['id']
    if m: assert "CARRIED FORWARD - NOT APPROVED" in g['text']
    cons = (m[1] + (f" (for {ids_and(ones)} only)" if len(ones) < g['n'] else "")) if m else "none is carried forward (T2)"
    rs.append(row(g['id'], g['name'], f"{', '.join(g['ids'])} ({g['n']})", ch, cons))
    tl.append((g['id'], ch))
assert len(rs) == 10
X['T_GROUPS'] = table(["Group", "Subject", "Findings", "Rama's choice", "Phase 2 consideration (CARRIED FORWARD, NOT APPROVED)"], rs)
n1 = sum(v == "T1" for v in TREAT.values())
assert n1 + len(t2) == 52 and not [v for v in TREAT.values() if v == "T3"]

# 19
rs, qc = [], []
sec = {"SD": "5.2", "JR": "6.2", "CW": "7.2"}
for k in sorted(ENT):
    f = ENT[k]['f']; ids = re.findall(RX, SUMM[k][1][1])
    where = ", ".join(sorted({sec[i[:2]] for i in ids}))
    st = "OPEN QUESTION, OPEN FOR RAMA; answered OPEN" if int(k[-2:]) <= 5 else "OPEN QUESTION; answered OPEN, neither reading chosen"
    assert f['Status'].startswith("OPEN QUESTION, OPEN FOR RAMA" if int(k[-2:]) <= 5 else "Reading: OPEN QUESTION")
    rs.append(row(k, ENT[k]['title'], f"{', '.join(ids)} (AUDIT {where})", st, "; ".join(f"{i} {TREAT[i]} ({GOF[i]})" if i in GOF else f"{i} none (UNKNOWN / NOT ESTABLISHED)" for i in ids)))
    m = re.search(r'no design decision\): "(.*)"$', f['Resolution'].rstrip())
    if int(k[-2:]) <= 5: qc.append(row(k, "Q-0" + k[-1], m[1]))
    else: assert not m
X['T_OIR'] = table(["Entry", "Question", "Evidence: records", "Status", "Treatment of the records"], rs)
X['T_QCONS'] = table(["Entry", "Question", "Phase 2 consideration (CARRIED FORWARD, NOT APPROVED)"], qc)
assert len(rs) == 16 and len(qc) == 5

# 24
ver = lambda k: S9["versions"][k]
names = [("STUDY", "Revision 1, DRAFT"), ("AUDIT", "Revision 1, DRAFT"), ("DG", "DRAFT"), ("HB", "DRAFT"), ("OF", "DRAFT"), ("SI", "DRAFT"), ("HT", "DRAFT"),
         ("IS", "DRAFT"), ("AFR", ver("AFR")), ("OIR", ver("OIR")), ("DR", ver("DR")), ("TCR", ver("TCR"))]
X['T_HASH'] = table(["File", "Status or version", "SHA-256"],
    [row("`" + (("evidence/" if "/evidence/" in P[k] else "") + P[k].split("/")[-1]) + "`", s, "`" + SHA[k] + "`") for k, s in names])

oldest = re.search(r"read-back confirmed by Rama on (\d\d-[A-Z][a-z]{2}-\d{4})", T['AFR'][T['AFR'].index("## A16 — "):])[1]
full = subprocess.run(["git", "-C", REPO, "rev-parse", BASE], check=True, capture_output=True, text=True).stdout.strip()
tsum = "T1 for all 52" if not t2 else "T2 for all 52" if not n1 else f"T1 {n1} and T2 {len(t2)} ({ids_and(t2)})"
V = {"DAY": DAY, "DAYT": DAYT, "PVDAY": PVDAY, "RDAY": oldest, "N": full[:8], "FULL": full, "NCHK": str(S9["checks"]), "NREF": str(S9["nref"]),
     "NLINE": str(S9["nline"]), "TSUM": tsum,
     "C12TEXT": S9["c12"],
     "T23": "52 treated (" + tsum + ")",
     "TLIST": ("- T1, agreed and carried forward as a Phase 2 input: all 52 findings (groups G1 to G10)." if not t2 else
               f"- T1, agreed and carried forward as a Phase 2 input: {n1} findings.\n- T2, agreed and not carried forward: {len(t2)} findings ({ids_and(t2)})." if n1 else
               "- T2, agreed and not carried forward: all 52 findings (groups G1 to G10)."),
     "CONSNOTE": "" if not t2 else "; for a finding with T2 none is carried forward",
     "ANSWERS": ("Rama left the five questions and the eleven contested readings OPEN and chose " + ("T1 for all ten groups" if not t2 else "T2 for all ten groups" if not n1 else
                 f"T1 for {n1} findings and T2 for {len(t2)}") + "; Claude read all the answers back once, and Rama confirmed them."),
     "T3TEXT": f"None. Rama chose no T3 for A16: all 52 treatments are agreed ({tsum}), so every open item of A16 is in section 19."}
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
