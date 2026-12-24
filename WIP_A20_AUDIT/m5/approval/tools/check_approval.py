"""check_approval.py REPO_WITH_CHANGE CFG MESSAGE_FILE: independent check of the A20 approval change (does not import the builder)."""
import difflib, hashlib, re, runpy, subprocess, sys
C = runpy.run_path(sys.argv[2]); ISO, DAY = C["ISO"], C["DAY"]
N, R = sys.argv[1].rstrip("/") + "/", C["REPO"].rstrip("/") + "/"
BASE = C["BASE"]
G = "doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/"
T = "doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A20_PRE_FLIGHT_ORCHESTRATION_AND_READINESS_CHECKS/"
sha = lambda s: hashlib.sha256(s.encode()).hexdigest()
old = lambda p: subprocess.run(["git", "-C", R, "show", BASE + ":" + p], capture_output=True, check=True).stdout.decode()
new = lambda p: open(N + p, encoding="utf-8").read()
ok = bad = 0
def ck(name, cond, info=""):
    global ok, bad
    if cond: ok += 1; print("PASS", name)
    else: bad += 1; print("FAIL", name, info)
def changed(a, b):
    a, b = a.split("\n"), b.split("\n")
    return [i + 1 for i in range(len(a)) if a[i] != b[i]] if len(a) == len(b) else None
added = []                                            # every changed or added line, for the text checks
S, A = T + "A20_STUDY_2026-12-24.md", T + "A20_AUDIT_2026-12-24.md"
E = [T + "evidence/A20_" + f + "_2026-12-24.md" for f in ("AUDIT_INTENT_SOURCES", "FRAMEWORK_PHASES_AND_RESULTS", "READINESS_CHECKS",
     "DECLARED_TIMES_READERS_AND_PREDECESSOR", "SOURCE_FILE_INVENTORY", "PRIOR_TOPIC_HANDOFFS")]
for p in [S, A] + E:
    f = p.split("/")[-1]; o, n = old(p), new(p)
    L, M = o.split("\n"), n.split("\n")
    ck(f"1 {f}: only lines 3 and 5 changed", changed(o, n) == [3, 5], changed(o, n))
    ck(f"1 {f}: status APPROVED with D-73; no DRAFT or 'not approved' in it", M[2].startswith("**Status:** APPROVED — ") and "D-73" in M[2] and "DRAFT" not in M[2] and "not approved" not in M[2])
    ck(f"1 {f}: the old revision history kept, text only added", M[4].startswith(L[4].rstrip()) and "D-73" in M[4][len(L[4]):])
    added += [M[2], M[4]]
REC = T + C["REC"]
d = open(C["DRAFT"], encoding="utf-8").read(); r = new(REC)
ck(f"2 the record starts from the version ChatGPT passed ({sha(d)[:8]})", sha(d) == C["DRAFT_SHA"])
DL, RL = d.split("\n"), r.split("\n")
ops = [x for x in difflib.SequenceMatcher(None, DL, RL, autojunk=False).get_opcodes() if x[0] != "equal"]
lines = [i for t, a, b, c, e in ops if b - a == e - c for i in range(a, b)]
ins = [(a, b, c, e) for t, a, b, c, e in ops if b - a != e - c]
def sec(i):                                           # number of the section a draft line stands in
    k = [m[1] for l in DL[:i + 1] for m in [re.match(r"^#{2,3} (\d+(?:\.\d+)?)[. ]", l)] if m]
    return k[-1] if k else "header"
where = [sec(i) for i in lines]
ck("2 record: 20 lines changed, only in the header, 1.1, 6.2, 16, 22.1, 22.2, 23, 23.1, 23.2 and 24", len(lines) == 20 and set(where) == {"header", "1.1", "6.2", "16", "22.1", "22.2", "23", "23.1", "23.2", "24"}, (len(lines), where))
ck("2 record: one table of eight hashes inserted in section 24, nothing removed", len(ins) == 1 and ins[0][1] == ins[0][0] and ins[0][3] - ins[0][2] == 11 and sec(ins[0][0]) == "24", ins)
added += [RL[c] for t, a, b, x, e in ops for c in range(x, e)]
ck("2 record: no outdated sentence", not re.findall(r"not yet: step|\| not yet \||None is decided here|not approved$|proposed RECONCILED TOPIC RECORD of topic|only with Rama's approval of the package|with Rama's decision on point|to be recorded in the Decision Register|The condition asks for no entries", r))
tab = dict(re.findall(r"^\| `([^`]+)` \| `([0-9a-f]{64})` \|$", r, re.M)); tab6 = dict(re.findall(r"^\| `([^`]+)` \| [^|]+ \| `([0-9a-f]{64})` \|$", r, re.M))
ck("2 record: 8 new hashes = the files as marked APPROVED", len(tab) == 8 and all(sha(new(T + f)) == h for f, h in tab.items()))
ck("2 record: 12 hashes at the base commit unchanged and right", len(tab6) == 12 and all(sha(old((G if "REGISTER" in f else T) + f)) == h for f, h in tab6.items()), len(tab6))
ck("2 record: two decisions of Rama, each option (a)", len(re.findall(r"\*Rama's decision \(%s, D-73\):\* option \(a\): " % DAY, r)) == 2)
AF, OF, DF, TF = (G + x for x in ("AUDIT_FINDINGS_REGISTER_2026-11-06.md", "OPEN_ISSUES_REGISTER_2026-11-05.md", "DECISION_REGISTER_2026-11-04.md", "TOPIC_COMPLETION_REGISTER_2026-11-04.md"))
def at(p, start):                                     # line numbers inside the A20 section that begin with one of these
    L = old(p).split("\n"); a = next(i for i, l in enumerate(L) if l.startswith("## A20 "))
    return [i + 1 for i in range(a, len(L)) if L[i].startswith(start)]
tf = tuple(f"| {x} | " for x in ("Status", "STUDY", "AUDIT", "RECONCILED TOPIC RECORD", "Approval", "Publication reference"))
for p, want, tag, nn in ((AF, sorted([5] + at(AF, ("**Source:**", "**Entries:**"))), "Eighty-eighth", 3), (OF, [5] + at(OF, "**Source:**"), "Ninety-seventh", 2), (TF, [5] + at(TF, tf), "Hundred-and-seventy-seventh", 7)):
    o, n = old(p), new(p); f = p.split("/")[-1]
    ck(f"3 {f}: only line 5 and the {nn - 1} named A20 line(s) changed {want}", changed(o, n) == want and len(want) == nn, changed(o, n))
    L, M = o.split("\n")[4], n.split("\n")[4]
    ck(f"3 {f}: revision history kept, '{tag} version, {ISO}' added", M.startswith(L.rstrip()) and M[len(L.rstrip()):].startswith(f" {tag} version, {ISO}: "))
    added += [M[len(L.rstrip()):]] + [n.split("\n")[i - 1] for i in want[1:]]
o, n = old(DF).split("\n"), new(DF).split("\n")
k = next(i for i, l in enumerate(n) if l.startswith("## D-73 — ")); D = "\n".join(n[k:n.index("", k + 3) if "" in n[k + 3:] else None])
ck("3 Decision Register: line 5 text added, D-73 inserted before the last line, everything else unchanged",
   [i for i in range(k) if o[i] != n[i]] == [4] and n[4].startswith(o[4].rstrip() + f" Fifty-fifth version, {ISO}: ") and n[k + D.count("\n") + 1:] == o[k - 1:] and n[-2].startswith("**Related documents:**"), k)
added += D.split("\n") + [n[4][len(o[4].rstrip()):]]
fields = re.findall(r"^\| ([^|]+) \| ", D, re.M)
od = "\n".join(o); D71x = od[od.index("## D-71"):od.index("## D-72")]
ck("3 D-73 has the fields of D-71, in the same order", fields == re.findall(r"^\| ([^|]+) \| ", D71x, re.M), fields)
a, oi = new(AF), new(OF); a = a[a.index("\n## A20 — "):]; oi = oi[oi.index("\n## A20 — "):]
rows = re.findall(r"^\| ((?:TR|NT|CH|FX|LG)-\d\d) \|.*$", a, re.M); full = [l for l in a.split("\n") if re.match(r"\| (?:TR|NT|CH|FX|LG)-\d\d \|", l)]
st = re.findall(r"^### (A20-\d\d) ", oi, re.M)
agr = lambda l: l.rstrip().endswith("| T1 AGREED — CARRIED FORWARD TO PHASE 2 |")
ck("4 counts recomputed: 22 entries, 19 T1 AGREED - CARRIED FORWARD, 3 UNKNOWN, 4 open entries", len(set(rows)) == 22 and len(st) == 4 and sum(map(agr, full)) == 19 and sorted(l[2:7] for l in full if not agr(l)) == ["CH-10", "FX-04", "NT-03"], (len(set(rows)), len(st), sum(map(agr, full))))
ck("4 the four entries, the three UNKNOWN records, the five conflicts with their findings, D-07 and the T1 wording named in D-73", all(x in D for x in ("A20-01 to A20-04", "NT-03, CH-10 and FX-04", "IC-02, IC-03, IC-06, IC-08 and IC-09", "TR-02, TR-03, CH-07, FX-01 and LG-03", "no separate entries in the Open Issues Register", "This direction changes no rule of Document 05", "D-07 stays in force", "T1 AGREED — CARRIED FORWARD TO PHASE 2")))
ck("4 the wording that ChatGPT suggested stands in 23.2; each conflict with its finding as in the committed AUDIT 12.3", "No separate entry is required for the five conflicts without a question of their own, because they are not treated as separate issues on which something is to be asked, decided or done." in r and all(f"{i} with {f}" in r and re.search(re.escape(i) + r"[^;]{1,70}?\(" + f + r"\)", old(A)) for i, f in (("IC-02", "TR-02"), ("IC-03", "TR-03"), ("IC-06", "CH-07"), ("IC-08", "FX-01"), ("IC-09", "LG-03"))))
ck("4 no plain AGREED status in the new text", not re.findall(r"(?<!T1 )\bAGREED\b", "\n".join(added)))
dr = new(DF); ck("4 every decision named in the record exists in the changed Decision Register", all(f"\n## {x} — " in dr for x in set(re.findall(r"\bD-\d\d\b", r))))
txt = "\n".join(added)
ck("5 no template residue, double blank, tab or double full stop in new text", not re.findall(r"[{}]|@@|join\(|\bTODO\b|\t|\w  \w|(?<!\.)\.\.(?!\.)|\. \.", txt), re.findall(r".{20}(?:[{}]|\w  \w|(?<!\.)\.\.(?!\.)|\. \.).{10}", txt)[:5])
olds = "\n".join(old(p) for p in (AF, OF, DF, TF, S, A))
hit = [m[0] for m in re.finditer(r".{0,30}(?:\b(?:he|his|him|she|her)\b|https?://|@[a-z]|/home/|/mnt/|session_).{0,10}", txt) if m[0] not in olds]
ck("5 no gendered pronoun, link, address or machine path in the new words", not hit, hit[:5])
MON = {"Dec": 12, "Nov": 11, "Oct": 10, "Sep": 9, "Aug": 8, "Jul": 7, "Jun": 6}
dates = re.findall(r"\b(2026-\d\d-\d\d)\b", txt) + [f"2026-{MON[m]:02d}-{d}" for d, m in re.findall(r"\b(\d\d)-([A-Z][a-z]{2})-2026\b", txt)]
ck(f"5 every date in the new text is not later than {DAY}", max(dates) <= ISO, max(dates))
left = [m for m in re.findall(r".{0,40}(?:761e58ae|7b4de24b|6984ced2|98a73c92|\bUN-\d\d|\bDH-\d\d|\bSE-\d\d|\bDD-\d\d|A17-\d\d|A17_[A-Z]|D-70|M5-01|A21).{0,20}", txt) if m not in olds]
ck("5 no A17 identifier left from the model", not left, left[:3])
msg = open(sys.argv[3], encoding="utf-8").read()
new_only = txt.replace("\n", " ") + " " + " ".join(msg.split())
ck("7 nowhere in the new text or the message: A20 closes with, or A18 starts after, the approval commit's verification", not re.findall(r"A20 (?:\(it )?closes (?:once|when)|it closes (?:once|when)|may then start", new_only), re.findall(r".{40}closes (?:once|when).{40}", new_only))
ck("7 the separate closure commit is named in D-73 (twice), the record (twice), the register (twice) and the message", D.count("separate closure commit") == 2 and r.count("separate closure commit") == 2 and "\n".join(l for l in new(TF).split("\n")).count("A20 is not closed: ") == 2 and " ".join(msg.split()).count("separate closure commit") == 1)
tl = new(TF).split("\n"); q = next(i for i, l in enumerate(tl) if l.startswith("## A20 "))
ck("7 Topic Completion Register: A20 status APPROVED BY RAMA, closure date 'Not closed.'", any(l.startswith(f"| Status | APPROVED BY RAMA, on {ISO}") for l in tl[q:]) and "| Closure date | Not closed. |" in tl[q:q + 20])
al = subprocess.run(["git", "-C", N, "status", "--porcelain", "--untracked-files=all"], capture_output=True, text=True).stdout.split("\n")[:-1]
ck("6 exactly 13 files changed: 12 modified, 1 added", len(al) == 13 and sum(x.startswith("A ") for x in al) == 1 and sum(x.startswith("M ") for x in al) == 12, al)
print(f"\n{ok} PASS, {bad} FAIL")
