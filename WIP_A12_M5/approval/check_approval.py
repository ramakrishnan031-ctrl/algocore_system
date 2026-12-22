"""check_approval.py REPO_WITH_CHANGE BASE_REPO: independent check of the A12 approval change (does not import the builder)."""
import hashlib, re, subprocess, sys
N, R = sys.argv[1].rstrip("/") + "/", sys.argv[2].rstrip("/") + "/"
BASE = "6a25b99744e2df001f29653a8c1c884e29cb6efe"
G = "doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/"
T = "doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A12_END_OF_DAY_SQUARE_OFF_CLOSURE_AND_RECONCILIATION/"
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
S, A = T + "A12_STUDY_2026-12-21.md", T + "A12_AUDIT_2026-12-21.md"
E = [T + "evidence/" + f for f in ("A12_AUDIT_INTENT_SOURCES_2026-12-21.md", "A12_SESSION_CLOSE_EOD_AND_MIS_SQUAREOFF_2026-12-21.md",
     "A12_RECONCILER_CHECKS_AND_CLOSURE_CLASSIFICATION_2026-12-21.md",
     "A12_EOD_SCRIPTS_RECONCILIATION_REPORTS_AND_NEXT_SESSION_2026-12-21.md", "A12_SOURCE_FILE_INVENTORY_2026-12-21.md",
     "A12_PRIOR_TOPIC_HANDOFFS_2026-12-21.md")]
for p in [S, A] + E:
    f = p.split("/")[-1]; o, n = old(p), new(p); L, M = o.split("\n"), n.split("\n")
    want = [3, 5, 8] if p == A else [3, 5]
    ck(f"1 {f}: only lines {want} changed", changed(o, n) == want, changed(o, n))
    ck(f"1 {f}: status APPROVED with D-64; no DRAFT or 'not approved' in it", M[2].startswith("**Status:** APPROVED — ") and "D-64" in M[2] and "DRAFT" not in M[2] and "not approved" not in M[2])
    ck(f"1 {f}: the old revision history kept, text only added", M[4].startswith(L[4].rstrip()) and "D-64" in M[4][len(L[4]):])
    if p == A: ck("1 AUDIT line 8: exactly one comma added", M[7].replace("M1 to M5), D-62", "M1 to M5) D-62") == L[7] and len(M[7]) == len(L[7]) + 1)
    added += [M[i - 1] for i in want]
REC = T + "A12_RECONCILED_TOPIC_RECORD_2026-12-22.md"
d = open("/mnt/project-files/a12/m5/package/A12_RECONCILED_TOPIC_RECORD_2026-12-22.md", encoding="utf-8").read(); r = new(REC)
ck("2 the record starts from the version ChatGPT reviewed (d1a027c3)", sha(d).startswith("d1a027c3e1cd6655"))
import difflib
ops = [x for x in difflib.SequenceMatcher(None, d.split("\n"), r.split("\n"), autojunk=False).get_opcodes() if x[0] != "equal"]
lines = [i + 1 for t, a, b, c, e in ops if b - a == e - c for i in range(a, b)]
ins = [(c + 1, e - c) for t, a, b, c, e in ops if b - a != e - c]
ck("2 record: changed lines and the one inserted table", lines == [3, 5, 7, 8, 14, 220, 376, 679, 720, 722, 723, 724, 728, 730, 734, 745, 746, 747, 748, 754, 761] and ins == [(778, 11)], (lines, ins))
RL = r.split("\n"); added += [RL[c] for t, a, b, x, e in ops for c in range(x, e)]
ck("2 record: no outdated sentence", not re.findall(r"not yet: step|None is decided here|not approved$|proposed RECONCILED TOPIC RECORD of topic|only with Rama's approval of the package", r))
tab = dict(re.findall(r"^\| `([^`]+)` \| `([0-9a-f]{64})` \|$", r, re.M)); tab6 = dict(re.findall(r"^\| `([^`]+)` \| [^|]+ \| `([0-9a-f]{64})` \|$", r, re.M))
ck("2 record: 8 new hashes = the files as marked APPROVED", len(tab) == 8 and all(sha(new(T + f)) == h for f, h in tab.items()))
ck("2 record: 12 hashes at 6a25b997 unchanged and right", len(tab6) == 12 and all(sha(old((G if "REGISTER" in f else T) + f)) == h for f, h in tab6.items()))
ck("2 record: three decisions of Rama, each option (a)", len(re.findall(r"\*Rama's decision \(22-Dec-2026, D-64\):\* option \(a\): ", r)) == 3)
AF, OF, DF, TF = (G + x for x in ("AUDIT_FINDINGS_REGISTER_2026-11-06.md", "OPEN_ISSUES_REGISTER_2026-11-05.md", "DECISION_REGISTER_2026-11-04.md", "TOPIC_COMPLETION_REGISTER_2026-11-04.md"))
for p, want, tag in ((AF, [5, 2357, 2359], "Eightieth"), (OF, [5, 7975, 8217], "Eighty-ninth"), (TF, [5, 225, 226, 227, 228, 229, 232, 233], "Hundred-and-fifty-third")):
    o, n = old(p), new(p); f = p.split("/")[-1]
    ck(f"3 {f}: only lines {want} changed", changed(o, n) == want, changed(o, n))
    L, M = o.split("\n")[4], n.split("\n")[4]
    ck(f"3 {f}: revision history kept, '{tag} version, 2026-12-22' added", M.startswith(L.rstrip()) and M[len(L.rstrip()):].startswith(f" {tag} version, 2026-12-22: "))
    added += [M[len(L.rstrip()):]] + [n.split("\n")[i - 1] for i in want[1:]]
o, n = old(DF).split("\n"), new(DF).split("\n")
ck("3 Decision Register: line 5 text added; the rest unchanged; D-64 appended", [i for i in range(len(o) - 1) if o[i] != n[i]] == [4] and n[4].startswith(o[4].rstrip() + " Forty-sixth version, 2026-12-22: ") and n[len(o)].startswith("## D-64 — "))
D = "\n".join(n[len(o) - 1:]); added += n[len(o) - 1:] + [n[4][len(o[4].rstrip()):]]
fields = re.findall(r"^\| ([^|]+) \| ", D, re.M)
D63 = "\n".join(o); D63 = D63[D63.index("## D-63"):]
ck("3 D-64 has the fields of D-63, in the same order", fields == re.findall(r"^\| ([^|]+) \| ", D63, re.M), fields)
a, oi = new(AF), new(OF); a = a[a.index("\n## A12 — "):]; oi = oi[oi.index("\n## A12 — "):]
rows = re.findall(r"^\| ((?:AM|EQ|AR|EJ)-\d\d) \|", a, re.M); st = re.findall(r"^### (A12-\d\d) ", oi, re.M)
ck("4 counts in the texts recomputed: 97 entries, 92 AGREED, 5 without treatment, 15 open entries, 4 labels", len(rows) == 97 and len(st) == 15 and len([1 for l in a.split("\n") if re.match(r"\| (AM|EQ|AR|EJ)-\d\d \|", l) and l.rstrip("| ").endswith("AGREED") or re.match(r"\| (AM|EQ|AR|EJ)-\d\d \|", l) and "| AGREED" in l]) == 92, (len(rows), len(st)))
aud = old(A); kd = sorted(set(re.findall(r"^##### ((?:AM|EQ|AR|EJ)-\d\d) — .*KNOWN DEFECT \(provisional\)", aud, re.M))); unk = sorted(m[0] for m in re.findall(r"^##### ((?:AM|EQ|AR|EJ)-\d\d) — .*\((UNKNOWN[^)]*)\)$", aud, re.M))
print("     from the AUDIT's headings:", kd, unk)
ck("4 the five UNKNOWN records named in D-64", all(x in D for x in ("AM-10", "AM-12", "EQ-22", "AR-24", "EJ-13")) and all(re.search(r"^\| %s \|.*UNKNOWN / NOT ESTABLISHED" % x, a, re.M) for x in ("AM-10", "AM-12", "EQ-22", "AR-24", "EJ-13")))
dr = new(DF); ck("4 every decision named in the record exists in the changed Decision Register", all(f"\n## {x} — " in dr for x in set(re.findall(r"\bD-\d\d\b", r))))
txt = "\n".join(added)
ck("5 no template residue, double blank, tab or double full stop in new text", not re.findall(r"[{}]|@@|join\(|\bTODO\b|\t|\w  \w|(?<!\.)\.\.(?!\.)|\. \.", txt), re.findall(r".{20}(?:[{}]|\w  \w|(?<!\.)\.\.(?!\.)|\. \.).{10}", txt)[:5])
olds = "\n".join(old(p) for p in (AF, OF, DF, TF, S, A))
hit = [m[0] for m in re.finditer(r".{0,30}(?:\b(?:he|his|him|she|her)\b|https?://|@[a-z]|/home/|/mnt/|session_).{0,10}", txt) if m[0] not in olds]
ck("5 no gendered pronoun, link, address or machine path in the new words", not hit, hit[:5])
ck("5 every date in the new register and record text is not later than 22-Dec-2026", not re.findall(r"2026-12-(?:2[3-9]|3\d)|(?:2[3-9]|3\d)-Dec-2026", txt))
al = subprocess.run(["git", "-C", N, "status", "--porcelain", "--untracked-files=all"], capture_output=True, text=True).stdout.split("\n")[:-1]
ck("6 exactly 13 files changed: 12 modified, 1 added", len(al) == 13 and sum(x.startswith("A ") for x in al) == 1 and sum(x.startswith("M ") for x in al) == 12, al)
print(f"\n{ok} PASS, {bad} FAIL")
