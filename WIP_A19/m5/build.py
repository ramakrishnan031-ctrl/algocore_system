"""build.py : A19 RECONCILED TOPIC RECORD from text.py, step9.txt and the committed files (df114131)."""
import re, subprocess, hashlib, collections, sys
sys.path.insert(0, "/home/user/a19reg/tools")
from src import R, ISS, UNK, GT, GI, REC, LAB, IC, INH, LINES
import text
REPO, REF = "/home/user/algocore_system", "df1141315fcbb0733521be1c37a3f0d110cbb632"
git = lambda *a: subprocess.run(["git", "-C", REPO, *a], check=True, capture_output=True).stdout
T = "doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A19_TESTING_TEST_INFRASTRUCTURE_AND_VALIDATION/"
G = "doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/"
assert git("show", f"{REF}:{T}A19_AUDIT_2026-12-28.md").decode().split("\n") == LINES
f = lambda i, k: R[i]["f"][k][2]
grp = {i: g for g in GI for i in GI[g]}
def tab(head, rows, al=None):
    esc = lambda c: re.sub(r"(?<!\\)\|", r"\\|", str(c))
    return "\n".join(["| " + " | ".join(head) + " |", "|" + "|".join(al or ["---"] * len(head)) + "|"] + ["| " + " | ".join(esc(c) for c in r) + " |" for r in rows])
units = "RU GU EE UN XT XS TS CV".split(); assert units == list(dict.fromkeys(i[:2] for i in R)) or set(units) == {i[:2] for i in R}
V = {}
# --- 8
led = git("show", f"{REF}:{T}evidence/A19_AUDIT_COVERAGE_LEDGER_2026-12-28.md").decode()
ev = "\n".join(git("show", f"{REF}:{n}").decode() for n in git("ls-tree", "-r", "--name-only", REF, T + "evidence/").decode().split())
held = {m[1]: m[2] for m in re.finditer(r"(?m)^\| ([A-Z]{2}-U0\d\d) \| (.*?) \| stays UNKNOWN", led)}
what = {}
for m in re.finditer(r"(?m)^- ([A-Z]{2}-U0\d\d) UNKNOWN / NOT ESTABLISHED: (.*)$", ev): what[m[1]] = m[2]
assert len(held) == 7 and set(held) == set(what)
V["T_U"] = tab(["Item", "What is not established (the STUDY's words)", "Carried by"], [[u, what[u], held[u]] for u in held])
# --- 9.2
match = [m[1] for l in LINES if (m := re.match(r"\| ([A-Z]{2}-[3-9]\d) \|", l))]; assert len(match) == len(set(match)) == 40
cnt = lambda u, p: sum(1 for i in R if i[:2] == u and p(i)); has = lambda w: (lambda i: i in ISS and w in R[i]["result"])
kd = [i for i in ISS if "KNOWN DEFECT (provisional)" in R[i]["result"]]
rows = [[u, cnt(u, lambda i: i in ISS), cnt(u, lambda i: i in kd), 0, cnt(u, has("minor")), cnt(u, has("latent")), cnt(u, lambda i: i in UNK), sum(m[:2] == u for m in match)] for u in units]
rows.append(["**Total**"] + [f"**{sum(r[c] for r in rows)}**" for c in range(1, 8)])
a = {}
for l in LINES[LINES.index("### 17.1 Totals"):LINES.index("### 17.2 Gaps")]:
    c = [x.strip().strip("*") for x in l.split("|")[1:-1]]
    if len(c) == 8 and (c[0] in units or c[0] == "Total"): a[c[0]] = c[1:]
assert {r[0].strip("*"): [str(x).strip("*") for x in r[1:]] for r in rows} == a, (rows, a)
V["T_TOT"] = tab(["Unit", "ISSUE", "of these KNOWN DEFECT (provisional)", "contested", "minor", "latent", "UNKNOWN", "MATCH"], rows, ["---"] + ["---:"] * 7)
V["T_S9"] = open("step9_table.md", encoding="utf-8").read().strip(); V["N_MUT"] = open("n_mut.txt").read().strip()
# --- 10
assert sorted(LAB[k]["rec"] for k in LAB) == sorted(kd) and len(LAB) == 19
eno = {k: f"A19-{10+n:02d}" for n, k in enumerate(LAB)}
print("parts:", {k: LAB[k]["part"] for k in LAB if LAB[k]["part"]})
V["T_KD"] = tab(["Record", "Finding", "For the label, as put to Rama", "Against it", "Entry"],
    [[f"{v['rec']} ({k})" + (f"; {v['part']}" if v["part"] else ""), R[v["rec"]]["title"], v["pro"], v["con"], eno[k]] for k, v in LAB.items()])
# --- 11
NAMES = dict(RU="The runner and the failing tests", GU="The guards around a test run", EE="The integration tests", UN="The unit tests", XT="The crash-test tools", XS="The scenarios and the reports on them", TS="The four scripts", CV="Coverage of the code")
gn = lambda g: f"A19-{int(g[1]):02d}"; lab = {v["rec"]: eno[k] for k, v in LAB.items()}; ic = collections.defaultdict(list)
for k, v in IC.items(): ic[v[1]].append(k)
out = []
for u in units:
    rs = [i for i in ISS if i[:2] == u]
    out.append(f"**{u}, {NAMES[u]} (AUDIT {R[rs[0]]['sec']})**\n\n" + tab(["ID", "Finding", "Result", "Severity or impact", "Owner", "Open"],
        [[i, R[i]["title"], R[i]["result"], f(i, "Severity or impact"), f(i, "Owner"), f"{grp[i]}: " + ", ".join([gn(grp[i])] + ([lab[i]] if i in lab else []) + ic[i])] for i in rs]))
V["T_ISS"] = "\n\n".join(out)
d = collections.OrderedDict()
for m in match: d.setdefault(m[:2], []).append(int(m[3:]))
assert all(v == list(range(v[0], v[-1] + 1)) for v in d.values())
V["MATCH"] = ", ".join(f"{u}-{v[0]}" + (f" to {u}-{v[-1]}" if len(v) > 1 else "") for u, v in d.items())
# --- 12, 13, 15
V["T_UNK"] = tab(["ID", "What is not established", "Actual behaviour, as the AUDIT has it", "Evidence", "Owner"], [[i, R[i]["title"], f(i, "Actual behaviour"), f(i, "Evidence"), f(i, "Owner")] for i in UNK])
V["T_IC"] = tab(["ID", "The two sides", "Finding", "Its group and entry"], [[k, v[0], v[1], f"{grp[v[1]]}, {gn(grp[v[1]])}"] for k, v in IC.items()])
a14 = LINES[next(n for n, l in enumerate(LINES) if l.startswith("## 14.")):next(n for n, l in enumerate(LINES) if l.startswith("## 15."))]
own = [[c.strip() for c in l.split("|")[1:-1]] for l in a14 if re.match(r"\| A\d\d \|", l)]; assert len(own) == 16
V["T_OWN"] = tab(["Topic", "Records with a part for it"], [[c[0], c[2]] for c in own])
V["INH"] = ", ".join(INH)
# --- 18, 19
V["T_TR"] = tab(["Group", "Findings", "Rama's answer", "Entry", "Input for Phase 2 consideration only, NOT APPROVED (ChatGPT)"],
    [[f"{g}. {GT[g]}", ", ".join(GI[g]), "T3, OPEN, no exception", gn(g), '"' + REC[g] + '"'] for g in GT])
oir = git("show", f"{REF}:{G}OPEN_ISSUES_REGISTER_2026-11-05.md").decode()
E = {}
for m in re.finditer(r"(?ms)^### (A19-\d\d) — (.*?)\n(.*?)(?=^### |^## |\Z)", oir): E[m[1]] = (m[2], dict(re.findall(r"(?m)^\| ([A-Z][^|]*?) \| (.*) \|$", m[3])))
assert len(E) == 30 and all("OPEN QUESTION" in e[1]["Status"] for e in E.values())
keys = list(GT) + list(LAB) + ["R-1", "R-2"]; assert len(keys) == 30
for n, k in enumerate(keys):
    e = E[f"A19-{n+1:02d}"]
    if k in REC: assert '"' + REC[k] + '"' in e[1]["Resolution"], k
    if k in LAB: assert LAB[k]["rec"] in e[0] and k + ":" in e[0], (k, e[0])
    if k in GT: assert all(i in e[0] for i in GI[k])
def opened(k):
    if k in GT: return [f"What treatment do the {len(GI[k])} findings of {k} receive: T1 (agree, carry forward as an input for Phase 2), T2 (agree, do not carry forward) or T3 (leave OPEN)?",
        "The findings stay visible as OPEN; no result, label or owner of the AUDIT changes", f"AUDIT records {', '.join(GI[k])}", "T3: treatment OPEN"]
    if k in LAB: r = LAB[k]["rec"]; return [f"Is the provisional KNOWN DEFECT label of {r}" + (f" ({LAB[k]['part']})" if LAB[k]["part"] else "") + " accepted, rejected or left OPEN?",
        f"The label only; {r} stays an ISSUE in any case", f"AUDIT record {r}; section 10.1", "OPEN; the label stays provisional"]
    if k == "R-1": return ["Do the six conflicts IC-01 to IC-06 get entries of their own?", "Their visibility only; each stands in the entry of its finding's group", "AUDIT 15.3; section 13", "OPEN; no decision made on separate entries"]
    return ["Was the reason for reading one test of `test_instrument_cache.py`, a file that was only to be listed, enough under D-80 (D2)?", "None on a finding, a count or a label; the reading is no permission for more", "AUDIT 15.5; coverage ledger, section 2.2", "OPEN; no decision made (OPEN FOR RAMA)"]
V["T_OPEN"] = tab(["Entry", "Subject", "Question", "Impact", "Evidence", "Status"], [[f"A19-{n+1:02d}", k] + opened(k) for n, k in enumerate(keys)])
V["T_REC"] = tab(["Entry", "Subject", "Suggestion"], [[f"A19-{n+1:02d}", k, '"' + REC[k] + '"'] for n, k in enumerate(keys) if k[0] == "R"])
# --- 24
fs = git("ls-tree", "-r", "--name-only", REF, T).decode().split()
fs = sorted(fs, key=lambda n: ("evidence/" in n, "AUDIT_" in n, n)) + sorted(G + x for x in ["AUDIT_FINDINGS_REGISTER_2026-11-06.md", "OPEN_ISSUES_REGISTER_2026-11-05.md", "DECISION_REGISTER_2026-11-04.md", "TOPIC_COMPLETION_REGISTER_2026-11-04.md"])
assert len(fs) == 16
V["T_HASH"] = tab(["File", "Lines", "SHA-256"], [["`" + n.replace(T, "").replace(G, "") + "`", f"{(b := git('show', f'{REF}:{n}')).count(b'\n'):,}", "`" + hashlib.sha256(b).hexdigest() + "`"] for n in fs], ["---", "---:", "---"])
t = text.HEAD
used = set(re.findall(r"\{([A-Z][A-Z_0-9]*)\}", t)); assert used == set(V), used ^ set(V)
for k in V: t = t.replace("{" + k + "}", V[k])
open(sys.argv[1], "w", encoding="utf-8", newline="\n").write(t)
print(sys.argv[1], t.count("\n"), "lines", len(t), "chars", len(t.encode()), "bytes", hashlib.sha256(t.encode()).hexdigest()[:16])
