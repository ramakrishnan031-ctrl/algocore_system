"""check_approval.py REPO_WITH_CHANGE BASE_REPO: independent check of the A13 approval change (does not import the builder)."""
import difflib, hashlib, re, subprocess, sys
N, R = sys.argv[1].rstrip("/") + "/", sys.argv[2].rstrip("/") + "/"
BASE = "0feddade8b6707a0acc054424549c3f8cc2d2589"
G = "doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/"
T = "doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A13_KILL_SWITCH_CIRCUIT_BREAKERS_FAILURE_AND_RECOVERY/"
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
S, A = T + "A13_STUDY_2026-12-22.md", T + "A13_AUDIT_2026-12-22.md"
E = [T + "evidence/" + f for f in ("A13_AUDIT_INTENT_SOURCES_2026-12-22.md", "A13_KILL_SWITCH_STATE_ENFORCEMENT_AND_FLATTEN_2026-12-22.md",
     "A13_TRIGGERS_CALLBACKS_AND_CIRCUIT_BREAKERS_2026-12-22.md", "A13_HALT_RESUME_RESTART_AND_RECOVERY_2026-12-22.md",
     "A13_SOURCE_FILE_INVENTORY_2026-12-22.md", "A13_PRIOR_TOPIC_HANDOFFS_2026-12-22.md")]
for p in [S, A] + E:
    f = p.split("/")[-1]; o, n = old(p), new(p); L, M = o.split("\n"), n.split("\n")
    ck(f"1 {f}: only lines 3 and 5 changed", changed(o, n) == [3, 5], changed(o, n))
    ck(f"1 {f}: status APPROVED with D-66; no DRAFT or 'not approved' in it", M[2].startswith("**Status:** APPROVED — ") and "D-66" in M[2] and "DRAFT" not in M[2] and "not approved" not in M[2])
    ck(f"1 {f}: the old revision history kept, text only added", M[4].startswith(L[4].rstrip()) and "D-66" in M[4][len(L[4]):])
    added += [M[2], M[4]]
REC = T + "A13_RECONCILED_TOPIC_RECORD_2026-12-23.md"
d = open("/mnt/project-files/a13/m5/package_rev1/A13_RECONCILED_TOPIC_RECORD_2026-12-23.md", encoding="utf-8").read(); r = new(REC)
ck("2 the record starts from the version ChatGPT passed (f01db6bd)", sha(d) == "f01db6bda5ec0c952c109cadef36d81a23edfe966d5c22af80aa3c00b0b8d645")
DL, RL = d.split("\n"), r.split("\n")
ops = [x for x in difflib.SequenceMatcher(None, DL, RL, autojunk=False).get_opcodes() if x[0] != "equal"]
lines = [i for t, a, b, c, e in ops if b - a == e - c for i in range(a, b)]
ins = [(a, b, c, e) for t, a, b, c, e in ops if b - a != e - c]
def sec(i):                                           # number of the section a draft line stands in
    k = [m[1] for l in DL[:i + 1] for m in [re.match(r"^#{2,3} (\d+(?:\.\d+)?)[. ]", l)] if m]
    return k[-1] if k else "header"
where = [sec(i) for i in lines]
ck("2 record: 17 lines changed, only in the header, 1.1, 6.2, 22.1, 22.2, 23, 23.1, 23.2 and 24", len(lines) == 17 and set(where) == {"header", "1.1", "6.2", "22.1", "22.2", "23", "23.1", "23.2", "24"}, (len(lines), where))
ck("2 record: one table of eight hashes inserted in section 24, nothing removed", len(ins) == 1 and ins[0][1] == ins[0][0] and ins[0][3] - ins[0][2] == 11 and sec(ins[0][0]) == "24", ins)
added += [RL[c] for t, a, b, x, e in ops for c in range(x, e)]
ck("2 record: no outdated sentence", not re.findall(r"not yet: step|\| not yet \||None is decided here|not approved$|proposed RECONCILED TOPIC RECORD of topic|only with Rama's approval of the package|with Rama's decision on point", r))
tab = dict(re.findall(r"^\| `([^`]+)` \| `([0-9a-f]{64})` \|$", r, re.M)); tab6 = dict(re.findall(r"^\| `([^`]+)` \| [^|]+ \| `([0-9a-f]{64})` \|$", r, re.M))
ck("2 record: 8 new hashes = the files as marked APPROVED", len(tab) == 8 and all(sha(new(T + f)) == h for f, h in tab.items()))
ck("2 record: 12 hashes at 0feddade unchanged and right", len(tab6) == 12 and all(sha(old((G if "REGISTER" in f else T) + f)) == h for f, h in tab6.items()))
ck("2 record: two decisions of Rama, each option (a)", len(re.findall(r"\*Rama's decision \(23-Dec-2026, D-66\):\* option \(a\): ", r)) == 2)
AF, OF, DF, TF = (G + x for x in ("AUDIT_FINDINGS_REGISTER_2026-11-06.md", "OPEN_ISSUES_REGISTER_2026-11-05.md", "DECISION_REGISTER_2026-11-04.md", "TOPIC_COMPLETION_REGISTER_2026-11-04.md"))
def at(p, start):                                     # line numbers inside the A13 section that begin with one of these
    L = old(p).split("\n"); a = next(i for i, l in enumerate(L) if l.startswith("## A13 "))
    return [i + 1 for i in range(a, len(L)) if L[i].startswith(start)]
tf = tuple(f"| {x} | " for x in ("Status", "STUDY", "AUDIT", "RECONCILED TOPIC RECORD", "Approval", "Publication reference"))
for p, want, tag, nn in ((AF, [5] + at(AF, ("**Source:**", "**Entries:**")), "Eighty-second", 3), (OF, [5] + at(OF, "**Source:**"), "Ninety-first", 2), (TF, [5] + at(TF, tf), "Hundred-and-fifty-ninth", 7)):
    o, n = old(p), new(p); f = p.split("/")[-1]
    ck(f"3 {f}: only line 5 and the {nn - 1} named A13 line(s) changed {want}", changed(o, n) == want and len(want) == nn, changed(o, n))
    L, M = o.split("\n")[4], n.split("\n")[4]
    ck(f"3 {f}: revision history kept, '{tag} version, 2026-12-23' added", M.startswith(L.rstrip()) and M[len(L.rstrip()):].startswith(f" {tag} version, 2026-12-23: "))
    added += [M[len(L.rstrip()):]] + [n.split("\n")[i - 1] for i in want[1:]]
o, n = old(DF).split("\n"), new(DF).split("\n")
k = next(i for i, l in enumerate(n) if l.startswith("## D-66 — ")); D = "\n".join(n[k:n.index("", k + 3) if "" in n[k + 3:] else None])
ck("3 Decision Register: line 5 text added, D-66 inserted before the last line, everything else unchanged",
   [i for i in range(k) if o[i] != n[i]] == [4] and n[4].startswith(o[4].rstrip() + " Forty-eighth version, 2026-12-23: ") and n[k + D.count("\n") + 1:] == o[k - 1:] and n[-2].startswith("**Related documents:**"), k)
added += D.split("\n") + [n[4][len(o[4].rstrip()):]]
fields = re.findall(r"^\| ([^|]+) \| ", D, re.M)
od = "\n".join(o); D64 = od[od.index("## D-64"):od.index("## D-65")]
ck("3 D-66 has the fields of D-64, in the same order", fields == re.findall(r"^\| ([^|]+) \| ", D64, re.M), fields)
a, oi = new(AF), new(OF); a = a[a.index("\n## A13 — "):]; oi = oi[oi.index("\n## A13 — "):]
rows = re.findall(r"^\| ((?:KE|BK|RV)-\d\d) \|.*$", a, re.M); full = [l for l in a.split("\n") if re.match(r"\| (?:KE|BK|RV)-\d\d \|", l)]
st = re.findall(r"^### (A13-\d\d) ", oi, re.M)
ck("4 counts recomputed: 51 entries, 48 AGREED, 3 UNKNOWN, 6 open entries", len(set(rows)) == 51 and len(st) == 6 and sum("AGREED" in l for l in full) == 48 and sorted(l[2:7] for l in full if "AGREED" not in l) == ["BK-10", "KE-19", "RV-16"], (len(set(rows)), len(st), sum("AGREED" in l for l in full)))
ck("4 the six entries and the three UNKNOWN records named in D-66", all(x in D for x in ("A13-01 to A13-06", "KE-19", "BK-10", "RV-16")))
dr = new(DF); ck("4 every decision named in the record exists in the changed Decision Register", all(f"\n## {x} — " in dr for x in set(re.findall(r"\bD-\d\d\b", r))))
txt = "\n".join(added)
ck("5 no template residue, double blank, tab or double full stop in new text", not re.findall(r"[{}]|@@|join\(|\bTODO\b|\t|\w  \w|(?<!\.)\.\.(?!\.)|\. \.", txt), re.findall(r".{20}(?:[{}]|\w  \w|(?<!\.)\.\.(?!\.)|\. \.).{10}", txt)[:5])
olds = "\n".join(old(p) for p in (AF, OF, DF, TF, S, A))
hit = [m[0] for m in re.finditer(r".{0,30}(?:\b(?:he|his|him|she|her)\b|https?://|@[a-z]|/home/|/mnt/|session_).{0,10}", txt) if m[0] not in olds]
ck("5 no gendered pronoun, link, address or machine path in the new words", not hit, hit[:5])
ck("5 every date in the new text is not later than 23-Dec-2026", not re.findall(r"2026-12-(?:2[4-9]|3\d)|(?:2[4-9]|3\d)-Dec-2026", txt))
ck("5 no A12 identifier left from the model", not [m for m in re.findall(r".{0,40}(?:6a25b997|b5fb9a17|b3bea6fd|TG\d+|A12_[A-Z]).{0,20}", txt) if m not in olds])
msg = open("/home/user/a13_work/m5/approval/COMMIT_MESSAGE_A13_APPROVAL.txt", encoding="utf-8").read()
new_only = txt.replace("\n", " ") + " " + " ".join(msg.split())
ck("7 nowhere in the new text or the message: A13 closes with, or A14 starts after, the approval commit's verification", not re.findall(r"A13 (?:\(it )?closes (?:once|when)|it closes (?:once|when)|may then start", new_only), re.findall(r".{40}closes (?:once|when).{40}", new_only))
ck("7 the separate closure commit is named in D-66 (twice), the record, the register (twice) and the message", D.count("separate closure commit") == 2 and r.count("separate closure commit") == 1 and "\n".join(l for l in new(TF).split("\n")).count("A13 is not closed: ") == 2 and " ".join(msg.split()).count("separate closure commit") == 1)
tl = new(TF).split("\n"); q = next(i for i, l in enumerate(tl) if l.startswith("## A13 "))
ck("7 Topic Completion Register: A13 status APPROVED BY RAMA, closure date 'Not closed.'", any(l.startswith("| Status | APPROVED BY RAMA, on 2026-12-23") for l in tl[q:]) and "| Closure date | Not closed. |" in tl[q:q + 20])
al = subprocess.run(["git", "-C", N, "status", "--porcelain", "--untracked-files=all"], capture_output=True, text=True).stdout.split("\n")[:-1]
ck("6 exactly 13 files changed: 12 modified, 1 added", len(al) == 13 and sum(x.startswith("A ") for x in al) == 1 and sum(x.startswith("M ") for x in al) == 12, al)
print(f"\n{ok} PASS, {bad} FAIL")
