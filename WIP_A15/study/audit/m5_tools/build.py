"""build.py : A15 RECONCILED TOPIC RECORD from text.py and the committed files (f01d603e)."""
import re, subprocess, hashlib, collections, sys
from src import R, ISS, UNK, GT, GI, REC, LAB, KD, IC, INH, LINES
import text
REPO, REF = "/home/user/algocore_system", "f01d603e4cd774c61085c956132c12b2139bb3ed"
git = lambda *a: subprocess.run(["git", "-C", REPO, *a], check=True, capture_output=True).stdout
T = "doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A15_REPORTS_LOGS_MONITORING_AND_EVIDENCE/"
G = "doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/"
f = lambda i, k: R[i]["f"][k][1]
grp = {i: g for g in GI for i in GI[g]}
bs = chr(92)
def tab(head, rows, al=None):
    esc = lambda c: re.sub(r"(?<!\\)\|", bs + "|", str(c))
    return "\n".join(["| " + " | ".join(head) + " |", "|" + "|".join(al or ["---"] * len(head)) + "|"] + ["| " + " | ".join(esc(c) for c in r) + " |" for r in rows])
units = list(dict.fromkeys(i[:2] for i in R)) 
V = {}
V["SHORT"] = next(l for l in LINES if l.startswith("LOG `core/logger.py`; EVC")).split(' "L" is a line.')[0].rstrip(".")
# --- 8 UNKNOWN items of the STUDY
led = git("show", f"{REF}:{T}evidence/A15_AUDIT_COVERAGE_LEDGER_2026-12-27.md").decode()
ev = "\n".join(git("show", f"{REF}:{n}").decode() for n in git("ls-tree", "-r", "--name-only", REF, T + "evidence/").decode().split())
WHAT = {"CL-U001": "whether records still in the queue at the end of the program were written",
 "CL-U010": "whether evidence files were written, with how many rows and in which states, and whether the CRITICAL message was ever sent",
 "CL-U011": "whether a count of acts was ever written, what it said, and whether anybody read it",
 "SP-U001": "whether any of the six programs that ask the old AI ran, what a model answered, whether it was right, and whether an alert followed",
 "SP-U002": "whether any of the declared jobs ran, when, with which result, and whether its message or file was seen",
 "SP-U003": "whether the outside monitor of the health page existed; who or what started the watchman",
 "CT-U001": "whether the tower ever ran, what it found, and whether a person read its pages",
 "FI-U001": "everything that only the machine, the accounts, the browser or the model service could show",
 "DB-U001": "whether the dashboard was installed and running, in which version and with which local settings, and what a page showed",
 "DP-U001": "how the pages look and behave in a browser",
 "DP-U002": "whether the pages were served, and what a table without a writer held",
 "RP-U001": "whether the retired daily report ran by hand after 29-Aug-2026, and which workbooks existed",
 "RP-U002": "whether the trade review ran on the declared days, what its files said, and whether anybody opened them"}
held = {m[1]: (m[2] == "\\*", m[3], m[4].strip()) for m in re.finditer(r"(?m)^\| ([A-Z]{2}-U0\d\d)(\\\*)? \| \d+ \| ([A-Z]{2}-10) \| (.*?) \|$", led)}
aside = {}
for m in re.finditer(r"(?m)^\| ((?:[A-Z]{2}-U0\d\d(?:, )?)+) \| \d \| .* \| (D\d) \|$", led):
    for u in m[1].split(", "): aside[u] = m[2]
assert set(held) | set(aside) == set(WHAT) and len(held) == 8 and len(aside) == 5 and sum(v[0] for v in held.values()) == 4
assert set(re.findall(r"(?m)^- ([A-Z]{2}-U0\d\d) ", ev)) == set(WHAT)
V["T_U"] = tab(["Item", "What is not established", "Held by"], [[u, w, (held[u][1] + (", in part; set aside: " + held[u][2] if held[u][0] else "")) if u in held else f"the STUDY; set aside (D-77, {aside[u]})"] for u, w in WHAT.items()])
# --- 9.2 totals
match = [l.split("|")[1].strip() for l in LINES if re.match(r"\| [A-Z]{2}-[3-9]\d \|", l)]
cnt = lambda u, p: sum(1 for i in R if i[:2] == u and p(i))
kd = [i for i in ISS if "KNOWN DEFECT (provisional)" in R[i]["result"]]; con = [i for i in ISS if "contested" in R[i]["result"]]
rows = []
for u in units:
    rows.append([u, cnt(u, lambda i: i in ISS), cnt(u, lambda i: i in kd), cnt(u, lambda i: i in con), cnt(u, lambda i: "minor" in R[i]["result"]),
                 cnt(u, lambda i: "latent" in R[i]["result"]), cnt(u, lambda i: i in UNK), sum(m[:2] == u for m in match)])
rows.append(["**Total**"] + [f"**{sum(r[c] for r in rows)}**" for c in range(1, 8)])
a = {}
for l in LINES[next(n for n, l in enumerate(LINES) if l.startswith("### 19.1")):][:20]:
    c = [x.strip().strip("*") for x in l.split("|")[1:-1]]
    if len(c) == 8 and (c[0] in units or c[0] == "Total"): a[c[0]] = c[1:]
assert {r[0].strip("*"): [str(x).strip("*") for x in r[1:]] for r in rows} == a, (rows, a)
V["T_TOT"] = tab(["Unit", "ISSUE", "of these KNOWN DEFECT (provisional)", "contested", "minor", "latent", "UNKNOWN", "MATCH"], rows, ["---"] + ["---:"] * 7)
# --- 10
assert [LAB[k]["rec"] for k in LAB] == kd and con == ["TW-04"]
V["T_KD"] = tab(["Record", "Finding", "For the label, as put to Rama", "Against it", "Entry"],
    [[f"{LAB[k]['rec']} ({k})" + (", memory value only" if LAB[k]["rec"] == "MD-01" else ""), R[LAB[k]["rec"]]["title"], LAB[k]["pro"], LAB[k]["con"], f"A15-{8+n:02d}"] for n, k in enumerate(LAB)])
V["TW04"] = R["TW-04"]["title"]
# --- 11
NAMES = dict(LG="Log files", EV="Evidence records", TL="Counts of acts and daily values", CC="The check of the candles", HP="Health page and probes", MD="Metrics and disk", XR="The excursion run", SM="The evening check", TW="The Control Tower")
sev = lambda s: s[0].upper() + s[1:]
out = []
extra = collections.defaultdict(list)
for n, k in enumerate(LAB): extra[LAB[k]["rec"]].append(f"A15-{8+n:02d}")
extra["TW-04"].append("A15-12")
gn = lambda g: f"A15-{int(g[1]):02d}"
for u in units:
    rs = [i for i in ISS if i[:2] == u]
    if not rs: continue
    out.append(f"**{u}, {NAMES[u]} (AUDIT {R[rs[0]]['sec']})**\n\n" + tab(["ID", "Finding", "Result", "Severity or impact", "Owner", "Open"],
        [[i, R[i]["title"], R[i]["result"], f(i, "Severity or impact"), f(i, "Owner"), f"{grp[i]}: " + ", ".join([gn(grp[i])] + extra[i])] for i in rs]))
V["T_ISS"] = "\n\n".join(out)
d = collections.OrderedDict()
for m in match: d.setdefault(m[:2], []).append(int(m[3:]))
assert len(match) == 69 and all(v == list(range(v[0], v[-1] + 1)) for v in d.values())
V["MATCH"] = ", ".join(f"{u}-{v[0]} to {u}-{v[-1]}" for u, v in d.items())
# --- 12, 13, 15.2
V["T_UNK"] = tab(["ID", "What is not established", "Why, and what would settle it", "Owner"], [[i, R[i]["title"], f(i, "Evidence"), f(i, "Owner")] for i in UNK])
V["T_IC"] = tab(["ID", "The two sides", "Finding", "Its group and entry"], [[k, v[0], v[2], f"{grp[v[1]]}, {gn(grp[v[1]])}"] for k, v in IC.items()])
a16 = LINES[next(n for n, l in enumerate(LINES) if l.startswith("## 16.")):next(n for n, l in enumerate(LINES) if l.startswith("## 17."))]
own = [[c.strip() for c in l.split("|")[1:-1]] for l in a16 if re.match(r"\| A\d\d \|", l)]
V["T_OWN"] = tab(["Topic", "Records with a part for it"], [[c[0], c[2]] for c in own])
V["INH"] = ", ".join(INH); assert len(INH) == 31
# --- 18, 19
V["T_TR"] = tab(["Group", "Findings", "Rama's answer", "Entry", "Input for Phase 2 consideration only, NOT APPROVED (ChatGPT)"],
    [[f"{g}. {GT[g]}", ", ".join(GI[g]), "T3, OPEN, no exception", gn(g), '"' + REC[g] + '"'] for g in GT])
oir = git("show", f"{REF}:{G}OPEN_ISSUES_REGISTER_2026-11-05.md").decode()
E = {}
for m in re.finditer(r"(?ms)^### (A15-\d\d) — (.*?)\n(.*?)(?=^### |^## |\Z)", oir): E[m[1]] = (m[2], dict(re.findall(r"(?m)^\| ([A-Z][^|]*?) \| (.*) \|$", m[3])))
assert len(E) == 13 and all("OPEN QUESTION" in e[1]["Status"] for e in E.values())
keys = list(GT) + list(LAB) + ["KD-1", "R-1"]
for n, k in enumerate(keys): assert '"' + REC[k] + '"' in E[f"A15-{n+1:02d}"][1]["Resolution"], k
def opened(n, k):
    if k in GT: return [f"What treatment do the {len(GI[k])} findings of {k} receive: T1 (agree, carry forward as an input for Phase 2), T2 (agree, do not carry forward) or T3 (leave OPEN)?",
        "The findings stay visible as OPEN; no result, label or owner of the AUDIT changes", f"AUDIT records {', '.join(GI[k])}", "T3: treatment OPEN"]
    if k in LAB: return [f"Is the provisional KNOWN DEFECT label of {LAB[k]['rec']}" + (" (memory value only)" if LAB[k]["rec"] == "MD-01" else "") + " accepted, rejected or left OPEN?",
        f"The label only; {LAB[k]['rec']} stays an ISSUE in any case", f"AUDIT record {LAB[k]['rec']}; section 10.1", "OPEN; the label stays provisional"]
    if k == "KD-1": return ["Which reading of TW-04 counts: the identity of a finding (no label) or the promise of `ack` (KNOWN DEFECT, provisional)?", "The label only; TW-04 stays an ISSUE in any case", "AUDIT record TW-04 and section 17.2; section 10.2", "OPEN; neither reading chosen"]
    return ["Do the six conflicts IC-01 to IC-06 get entries of their own?", "Their visibility only; each stands in the entry of its finding's group", "AUDIT 17.3; section 13", "OPEN; no separate entry made or refused"]
V["T_OPEN"] = tab(["Entry", "Subject", "Question", "Impact", "Evidence", "Status"], [[f"A15-{n+1:02d}", k] + opened(n, k) for n, k in enumerate(keys)])
V["T_REC"] = tab(["Entry", "Subject", "Recommendation"], [[f"A15-{n+1:02d}", k, '"' + REC[k] + '"'] for n, k in enumerate(keys) if k not in GT])
# --- 24
fs = [n for n in git("ls-tree", "-r", "--name-only", REF, T).decode().split() if n.endswith(".md")]
fs = sorted(fs, key=lambda n: ("evidence/" in n, "AUDIT_2026" in n, n)) + sorted(G + x for x in ["AUDIT_FINDINGS_REGISTER_2026-11-06.md", "OPEN_ISSUES_REGISTER_2026-11-05.md", "DECISION_REGISTER_2026-11-04.md", "TOPIC_COMPLETION_REGISTER_2026-11-04.md"])
assert len(fs) == 21
V["T_HASH"] = tab(["File", "Lines", "SHA-256"], [["`" + n.replace(T, "").replace(G, "") + "`", f"{(b := git('show', f'{REF}:{n}')).count(b'\n'):,}", "`" + hashlib.sha256(b).hexdigest() + "`"] for n in fs], ["---", "---:", "---"])
V["L_GDI"], V["L_RXC"] = "3057", "3330"
t = text.HEAD
used = set(re.findall(r"\{([A-Z][A-Z_0-9]*)\}", t)); assert used == set(V), used ^ set(V)
for k in V: t = t.replace("{" + k + "}", V[k])
out = sys.argv[1]
open(out, "w", encoding="utf-8", newline="\n").write(t)
print(out, t.count("\n"), "lines", len(t), "chars", hashlib.sha256(t.encode()).hexdigest()[:16])
