"""check_approval.py REPO_WITH_CHANGE CFG MESSAGE_FILE: independent check of the A16 approval change (does not import the builder)."""
import difflib, hashlib, re, runpy, subprocess, sys
C = runpy.run_path(sys.argv[2]); ISO, DAY = C["ISO"], C["DAY"]
N, R = sys.argv[1].rstrip("/") + "/", C["REPO"].rstrip("/") + "/"
BASE = C["BASE"]
G = "doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/"
T = "doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A16_SCHEDULER_CRON_REGISTRY_AND_SCHEDULED_JOB_CONTROL/"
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
S, A = T + "A16_STUDY_2026-12-23.md", T + "A16_AUDIT_2026-12-23.md"
E = [T + "evidence/" + f for f in ("A16_AUDIT_INTENT_SOURCES_2026-12-23.md", "A16_DECLARATIONS_GENERATION_AND_JOB_MAP_2026-12-23.md",
     "A16_GUARDS_OVERLAP_HEARTBEATS_AND_MARKERS_2026-12-23.md", "A16_OFFICER_DRIFT_CHECK_WATCHDOG_AND_READERS_2026-12-23.md",
     "A16_SOURCE_FILE_INVENTORY_2026-12-23.md", "A16_PRIOR_TOPIC_HANDOFFS_2026-12-23.md")]
for p in [S, A] + E:
    f = p.split("/")[-1]; o, n = old(p), new(p)
    if p == A: rev1 = open(C["AUDIT_FILE"], encoding="utf-8").read(); ck("1 the AUDIT starts from Revision 1 as ChatGPT passed it", sha(rev1) == C["AUDIT_SHA"]); base_audit, o = o, rev1
    L, M = o.split("\n"), n.split("\n")
    ck(f"1 {f}: only lines 3 and 5 changed", changed(o, n) == [3, 5], changed(o, n))
    ck(f"1 {f}: status APPROVED with D-69; no DRAFT or 'not approved' in it", M[2].startswith("**Status:** APPROVED — ") and "D-69" in M[2] and "DRAFT" not in M[2] and "not approved" not in M[2])
    ck(f"1 {f}: the old revision history kept, text only added", M[4].startswith(L[4].rstrip()) and "D-69" in M[4][len(L[4]):])
    added += [M[2], M[4]]
m = new(A).split("\n"); q = base_audit.split("\n"); dd = [x for x in difflib.SequenceMatcher(None, q, m, autojunk=False).get_opcodes() if x[0] != "equal"]
ck("1 AUDIT against main: lines 3, 5, 917, 1127 and 1282 replaced; one line (13.2) and section 13.4 inserted; nothing removed", [(x[1] + 1, x[2]) for x in dd if x[0] == "replace"] in ([(3, 3), (5, 5), (917, 917), (1127, 1127), (1282, 1282)],) and [x[0] for x in dd if x[0] != "replace"] == ["insert", "insert"] and not [x for x in dd if x[0] == "insert" and x[1] < 1290], dd)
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
ck("2 record: 18 lines changed, only in the header, 1.1, 6.2, 22.1, 22.2, 23, 23.1, 23.2 and 24", len(lines) == 18 and set(where) == {"header", "1.1", "6.2", "22.1", "22.2", "23", "23.1", "23.2", "24"}, (len(lines), where))
ck("2 record: one table of eight hashes inserted in section 24, nothing removed", len(ins) == 1 and ins[0][1] == ins[0][0] and ins[0][3] - ins[0][2] == 11 and sec(ins[0][0]) == "24", ins)
added += [RL[c] for t, a, b, x, e in ops for c in range(x, e)]
ck("2 record: no outdated sentence", not re.findall(r"not yet: step|\| not yet \||None is decided here|not approved$|proposed RECONCILED TOPIC RECORD of topic|only with Rama's approval of the package|with Rama's decision on point", r))
tab = dict(re.findall(r"^\| `([^`]+)` \| `([0-9a-f]{64})` \|$", r, re.M)); tab6 = dict(re.findall(r"^\| `([^`]+)` \| [^|]+ \| `([0-9a-f]{64})` \|$", r, re.M))
ck("2 record: 8 new hashes = the files as marked APPROVED", len(tab) == 8 and all(sha(new(T + f)) == h for f, h in tab.items()))
ck("2 record: 11 hashes at the base commit and the hash of the AUDIT's Revision 1 unchanged and right", len(tab6) == 12 and all(sha(rev1 if T + f == A else old((G if "REGISTER" in f else T) + f)) == h for f, h in tab6.items()))
ck("2 record: three decisions of Rama, each option (a)", len(re.findall(r"\*Rama's decision \(%s, D-69\):\* option \(a\): " % DAY, r)) == 3)
AF, OF, DF, TF = (G + x for x in ("AUDIT_FINDINGS_REGISTER_2026-11-06.md", "OPEN_ISSUES_REGISTER_2026-11-05.md", "DECISION_REGISTER_2026-11-04.md", "TOPIC_COMPLETION_REGISTER_2026-11-04.md"))
def at(p, start):                                     # line numbers inside the A13 section that begin with one of these
    L = old(p).split("\n"); a = next(i for i, l in enumerate(L) if l.startswith("## A16 "))
    return [i + 1 for i in range(a, len(L)) if L[i].startswith(start)]
tf = tuple(f"| {x} | " for x in ("Status", "STUDY", "AUDIT", "RECONCILED TOPIC RECORD", "Approval", "Publication reference"))
for p, want, tag, nn in ((AF, sorted([5] + at(AF, ("**Source:**", "**Entries:**", "| CW-07 | `scripts"))), "Eighty-fourth", 4), (OF, [5] + at(OF, "**Source:**"), "Ninety-third", 2), (TF, [5] + at(TF, tf), "Hundred-and-sixty-fifth", 7)):
    o, n = old(p), new(p); f = p.split("/")[-1]
    ck(f"3 {f}: only line 5 and the {nn - 1} named A16 line(s) changed {want}", changed(o, n) == want and len(want) == nn, changed(o, n))
    L, M = o.split("\n")[4], n.split("\n")[4]
    ck(f"3 {f}: revision history kept, '{tag} version, {ISO}' added", M.startswith(L.rstrip()) and M[len(L.rstrip()):].startswith(f" {tag} version, {ISO}: "))
    added += [M[len(L.rstrip()):]] + [n.split("\n")[i - 1] for i in want[1:]]
o, n = old(DF).split("\n"), new(DF).split("\n")
k = next(i for i, l in enumerate(n) if l.startswith("## D-69 — ")); D = "\n".join(n[k:n.index("", k + 3) if "" in n[k + 3:] else None])
ck("3 Decision Register: line 5 text added, D-69 inserted before the last line, everything else unchanged",
   [i for i in range(k) if o[i] != n[i]] == [4] and n[4].startswith(o[4].rstrip() + f" Fifty-first version, {ISO}: ") and n[k + D.count("\n") + 1:] == o[k - 1:] and n[-2].startswith("**Related documents:**"), k)
added += D.split("\n") + [n[4][len(o[4].rstrip()):]]
fields = re.findall(r"^\| ([^|]+) \| ", D, re.M)
od = "\n".join(o); D66 = od[od.index("## D-66"):od.index("## D-67")]
ck("3 D-69 has the fields of D-66, in the same order", fields == re.findall(r"^\| ([^|]+) \| ", D66, re.M), fields)
a, oi = new(AF), new(OF); a = a[a.index("\n## A16 — "):]; oi = oi[oi.index("\n## A16 — "):]
rows = re.findall(r"^\| ((?:SD|JR|CW)-\d\d) \|.*$", a, re.M); full = [l for l in a.split("\n") if re.match(r"\| (?:SD|JR|CW)-\d\d \|", l)]
st = re.findall(r"^### (A16-\d\d) ", oi, re.M)
agr = lambda l: l.rstrip().endswith("| AGREED |")
ck("4 counts recomputed: 54 entries, 52 AGREED, 2 UNKNOWN, 16 open entries", len(set(rows)) == 54 and len(st) == 16 and sum(map(agr, full)) == 52 and sorted(l[2:7] for l in full if not agr(l)) == ["JR-17", "SD-15"], (len(set(rows)), len(st), sum(map(agr, full))))
ck("4 the sixteen entries, the two UNKNOWN records and IC-009 named in D-69", all(x in D for x in ("A16-01 to A16-16", "SD-15", "JR-17", "IC-009")))
dr = new(DF); ck("4 every decision named in the record exists in the changed Decision Register", all(f"\n## {x} — " in dr for x in set(re.findall(r"\bD-\d\d\b", r))))
txt = "\n".join(added)
ck("5 no template residue, double blank, tab or double full stop in new text", not re.findall(r"[{}]|@@|join\(|\bTODO\b|\t|\w  \w|(?<!\.)\.\.(?!\.)|\. \.", txt), re.findall(r".{20}(?:[{}]|\w  \w|(?<!\.)\.\.(?!\.)|\. \.).{10}", txt)[:5])
olds = "\n".join(old(p) for p in (AF, OF, DF, TF, S, A))
hit = [m[0] for m in re.finditer(r".{0,30}(?:\b(?:he|his|him|she|her)\b|https?://|@[a-z]|/home/|/mnt/|session_).{0,10}", txt) if m[0] not in olds]
ck("5 no gendered pronoun, link, address or machine path in the new words", not hit, hit[:5])
MON = {"Dec": 12, "Nov": 11, "Oct": 10, "Sep": 9, "Aug": 8, "Jul": 7, "Jun": 6}
dates = re.findall(r"\b(2026-\d\d-\d\d)\b", txt) + [f"2026-{MON[m]:02d}-{d}" for d, m in re.findall(r"\b(\d\d)-([A-Z][a-z]{2})-2026\b", txt)]
ck(f"5 every date in the new text is not later than {DAY}", max(dates) <= ISO, max(dates))
left = [m for m in re.findall(r".{0,40}(?:0feddade|42ea5a15|8ff645b0|4aca1633|\bKE-\d\d|\bBK-\d\d|\bRV-\d\d|A13-\d\d|A13_[A-Z]|D-65).{0,20}", txt) if m not in olds]
ck("5 no A13 identifier left from the model", not left, left[:3])
msg = open(sys.argv[3], encoding="utf-8").read()
new_only = txt.replace("\n", " ") + " " + " ".join(msg.split())
ck("7 nowhere in the new text or the message: A16 closes with, or A17 starts after, the approval commit's verification", not re.findall(r"A16 (?:\(it )?closes (?:once|when)|it closes (?:once|when)|may then start", new_only), re.findall(r".{40}closes (?:once|when).{40}", new_only))
ck("7 the separate closure commit is named in D-69 (twice), the record, the register (twice) and the message", D.count("separate closure commit") == 2 and r.count("separate closure commit") == 1 and "\n".join(l for l in new(TF).split("\n")).count("A16 is not closed: ") == 2 and " ".join(msg.split()).count("separate closure commit") == 1)
tl = new(TF).split("\n"); q = next(i for i, l in enumerate(tl) if l.startswith("## A16 "))
ck("7 Topic Completion Register: A16 status APPROVED BY RAMA, closure date 'Not closed.'", any(l.startswith(f"| Status | APPROVED BY RAMA, on {ISO}") for l in tl[q:]) and "| Closure date | Not closed. |" in tl[q:q + 20])
al = subprocess.run(["git", "-C", N, "status", "--porcelain", "--untracked-files=all"], capture_output=True, text=True).stdout.split("\n")[:-1]
ck("6 exactly 13 files changed: 12 modified, 1 added", len(al) == 13 and sum(x.startswith("A ") for x in al) == 1 and sum(x.startswith("M ") for x in al) == 12, al)
print(f"\n{ok} PASS, {bad} FAIL")
