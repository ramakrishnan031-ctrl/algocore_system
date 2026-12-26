"""check_approval.py REPO_WITH_CHANGE CFG MESSAGE_FILE: independent check of the A14 approval change (does not import the builder)."""
import difflib, hashlib, re, runpy, subprocess, sys
C = runpy.run_path(sys.argv[2]); ISO, DAY = C["ISO"], C["DAY"]
N, R = sys.argv[1].rstrip("/") + "/", C["REPO"].rstrip("/") + "/"
BASE = C["BASE"]
G = "doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/"
T = "doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A14_ALERTS_AND_NOTIFICATIONS/"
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
S, A = T + "A14_STUDY_2026-12-24.md", T + "A14_AUDIT_2026-12-25.md"
E = [T + "evidence/A14_" + f + ".md" for f in ("AUDIT_INTENT_SOURCES_2026-12-25", "SEND_PATH_AND_SETTINGS_2026-12-24", "CRITICAL_FILES_WATCHER_AND_SERVICE_2026-12-24",
     "CRON_ALERTS_AND_MIS_SQUARE_OFF_NOTICES_2026-12-24", "ALERT_CALL_SITES_IN_OTHER_TOPICS_2026-12-24", "STORED_TRACES_READERS_HISTORY_AND_LEGACY_TEXTS_2026-12-24",
     "SOURCE_FILE_INVENTORY_2026-12-24", "PRIOR_TOPIC_HANDOFFS_2026-12-24")]
for p in [S, A] + E:
    f = p.split("/")[-1]; o, n = old(p), new(p)
    L, M = o.split("\n"), n.split("\n")
    ck(f"1 {f}: only lines 3 and 5 changed", changed(o, n) == [3, 5], changed(o, n))
    ck(f"1 {f}: status APPROVED with D-75; no DRAFT or 'not approved' in it", M[2].startswith("**Status:** APPROVED — ") and "D-75" in M[2] and "DRAFT" not in M[2] and "not approved" not in M[2])
    ck(f"1 {f}: the old revision history kept, text only added", M[4].startswith(L[4].rstrip()) and "D-75" in M[4][len(L[4]):])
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
where = [sec(i) for i in lines]; wins = [sec(x[0]) for x in ins]
WANT = {"header", "1.1", "4.5", "6.2", "15.2", "20", "22.1", "22.2", "23", "23.1", "23.2", "24"}
ck("2 record: lines changed one for one only in the header, 1.1, 4.5, 6.2, 15.2, 20, 22.1, 22.2, 23, 23.1, 23.2 and 24", set(where) == WANT and len(lines) == 25, (len(lines), sorted(set(where) ^ WANT), where))
ck("2 record: three places with more lines: section 13 (1 line became 7), 16 (one bullet added), 24 (table of ten hashes)", sorted((sec(a), b - a, e - c) for a, b, c, e in ins) == [("13", 1, 7), ("16", 1, 2), ("24", 0, 13)], [(sec(a), b - a, e - c) for a, b, c, e in ins])
added += [RL[c] for t, a, b, x, e in ops for c in range(x, e)]
ck("2 record: no outdated sentence", not re.findall(r"not yet: step|\| not yet \||None is decided here|not approved$|point R-[12], not decided|has not yet decided|Neither is Rama's answer|proposed RECONCILED TOPIC RECORD of topic|only with Rama's approval of the package|with Rama's decision on point|Not decided for|for ChatGPT's review\. Claude|A06's record is not changed by A14, and the question", r))
ck("2 record: the table rows of section 13 and all findings, considerations, entries unchanged", all(l in RL for l in DL if re.match(r"\| (?:IC-\d\d|(?:SV|DV|WT|OW|NC|JN|TE)-\d\d|G\d|A14-0\d) \|", l)))
tab = dict(re.findall(r"^\| `([^`]+)` \| `([0-9a-f]{64})` \|$", r, re.M)); tab6 = dict(re.findall(r"^\| `([^`]+)` \| [^|]+ \| `([0-9a-f]{64})` \|$", r, re.M))
ck("2 record: 10 new hashes = the files as marked APPROVED", len(tab) == 10 and all(sha(new(T + f)) == h for f, h in tab.items()), len(tab))
ck("2 record: 14 hashes at the base commit unchanged and right", len(tab6) == 14 and all(sha(old((G if "REGISTER" in f else T) + f)) == h for f, h in tab6.items()), len(tab6))
ck("2 record: four decisions of Rama: P1 (a), P2 (a), R-1 A, R-2 A", re.findall(r"^- \*\*(P1|P2|R-1|R-2)\. .*\*Rama's decision \(%s, D-75\):\* option (\(a\)|A): " % DAY, r, re.M) == [("P1", "(a)"), ("P2", "(a)"), ("R-1", "A"), ("R-2", "A")])
AF, OF, DF, TF = (G + x for x in ("AUDIT_FINDINGS_REGISTER_2026-11-06.md", "OPEN_ISSUES_REGISTER_2026-11-05.md", "DECISION_REGISTER_2026-11-04.md", "TOPIC_COMPLETION_REGISTER_2026-11-04.md"))
def at(p, start):                                     # line numbers inside the A14 section that begin with one of these
    L = old(p).split("\n"); a = next(i for i, l in enumerate(L) if l.startswith("## A14 "))
    return [i + 1 for i in range(a, len(L)) if L[i].startswith(start)]
F10 = ("SV-01", "SV-03", "OW-02", "OW-03", "WT-01", "WT-02", "WT-03", "WT-06", "TE-04", "TE-06")
tf = tuple(f"| {x} | " for x in ("Status", "STUDY", "AUDIT", "RECONCILED TOPIC RECORD", "Issues raised with Rama", "Open issues", "Approval", "Publication reference"))
for p, want, tag, nn in ((AF, sorted([5] + at(AF, ("**Source:**", "**Entries:**", "R-1, OPEN", "R-2, OPEN") + tuple(f"| {x} | " for x in F10))), "Ninetieth", 15), (OF, [5] + at(OF, ("**Source:**", "**Discussion:**")), "Ninety-ninth", 3), (TF, [5] + at(TF, tf), "Hundred-and-eighty-third", 9)):
    o, n = old(p), new(p); f = p.split("/")[-1]
    ck(f"3 {f}: only line 5 and the {nn - 1} named A14 line(s) changed {want}", changed(o, n) == want and len(want) == nn, (changed(o, n), want))
    L, M = o.split("\n")[4], n.split("\n")[4]
    ck(f"3 {f}: revision history kept, '{tag} version, {ISO}' added", M.startswith(L.rstrip()) and M[len(L.rstrip()):].startswith(f" {tag} version, {ISO}: "))
    added += [M[len(L.rstrip()):]] + [n.split("\n")[i - 1] for i in want[1:]]
# the ten rows of the AFR: only the cell "Raised with Rama" differs, and in it only the words on R-1
oa, na = old(AF).split("\n"), new(AF).split("\n"); rowbad = []
for i in range(len(oa)):
    if oa[i] != na[i] and re.match(r"\| [A-Z]{2}-\d\d \|", oa[i]):
        x, y = re.split(r"(?<!\\) \| ", oa[i]), re.split(r"(?<!\\) \| ", na[i])
        df = [j for j in range(len(x)) if x[j] != y[j]] if len(x) == len(y) else None
        cut = lambda c: re.sub(r"; (?:how (?:it is|they are) kept in the registers is Rama's to decide \(R-1, OPEN\)|(?:it stays|they stay) unresolved with this finding, without (?:an entry of its|entries of their) own in the Open Issues Register \(R-1, Rama's decision of 26-Dec-2026, D-75\))$", "", c)
        if not df or len(df) != 1 or cut(x[df[0]]) != cut(y[df[0]]) or not x[df[0]].startswith("26-Dec-2026, A14's combined issue sheet"): rowbad.append((i + 1, df))
ck("3 AFR: in the ten rows only the words on R-1 in the cell 'Raised with Rama' changed", not rowbad, rowbad)
ck("3 no 'R-1, OPEN' or 'R-2, OPEN' left in the three registers' A14 sections", not re.search(r"R-[12], OPEN|R-1 and R-2 are OPEN|which Rama left OPEN|is OPEN too|wait for Rama's decision", "".join(new(p)[new(p).index("\n## A14 — "):] for p in (AF, OF, TF))))
o, n = old(DF).split("\n"), new(DF).split("\n")
k = next(i for i, l in enumerate(n) if l.startswith("## D-75 — ")); D = "\n".join(n[k:n.index("", k + 3)])
ck("3 Decision Register: line 5 text added, D-75 inserted before the last line, everything else unchanged",
   [i for i in range(k) if o[i] != n[i]] == [4] and n[4].startswith(o[4].rstrip() + f" Fifty-seventh version, {ISO}: ") and n[k + D.count("\n") + 1:] == o[k - 1:] and n[-2].startswith("**Related documents:**"), k)
added += D.split("\n") + [n[4][len(o[4].rstrip()):]]
fields = re.findall(r"^\| ([^|]+) \| ", D, re.M)
od = "\n".join(o); D73x = od[od.index("## D-73"):od.index("## D-74")]
ck("3 D-75 has the fields of D-73, in the same order", fields == re.findall(r"^\| ([^|]+) \| ", D73x, re.M), fields)
ck("3 Rama's words in D-75, word for word", all('"' + w + '"' in D for w in C["WORDS"] + [C["COND"], C["COND6"]]))
a, oi = new(AF), new(OF); a = a[a.index("\n## A14 — "):]; oi = oi[oi.index("\n## A14 — "):]
RX = r"(?:SV|DV|WT|OW|NC|JN|TE)-\d\d"
full = [l for l in a.split("\n") if re.match(r"\| " + RX + r" \|", l)]
st = re.findall(r"^### (A14-\d\d) ", oi, re.M)
agr = lambda l: l.rstrip().endswith("| T1 AGREED — CARRIED FORWARD TO PHASE 2 |")
ck("4 counts recomputed: 47 entries, 42 T1 AGREED - CARRIED FORWARD, 5 UNKNOWN, 4 open entries", len(full) == 47 and st == ["A14-01", "A14-02", "A14-03", "A14-04"] and sum(map(agr, full)) == 42 and sorted(l[2:7] for l in full if not agr(l)) == ["DV-10", "JN-10", "OW-10", "TE-10", "WT-14"], (len(full), st, sum(map(agr, full))))
PAIR = {"IC-01": "SV-01", "IC-02": "SV-03", "IC-05": "OW-03", "IC-07": "WT-03", "IC-08": "WT-01", "IC-10": "TE-04", "IC-12": "OW-02", "IC-13": "TE-04", "IC-17": "WT-06", "IC-18": "WT-02", "IC-19": "TE-06"}
ck("4 the four entries, the five UNKNOWN records, the eleven conflicts, their ten findings, D-07 and the T1 wording named in D-75", all(x in D for x in ("A14-01 to A14-04", "DV-10, WT-14, OW-10, JN-10 and TE-10", ", ".join(list(PAIR)[:-1]) + " and IC-19", ", ".join(F10[:-1]) + " and TE-06", "no separate entries in the Open Issues Register", "This changes no rule of Document 05", "D-07 stays in force", "T1 AGREED — CARRIED FORWARD TO PHASE 2")) and set(PAIR.values()) == set(F10))
b13 = r[r.index("**The eleven conflicts and the closing rule"):r.index("## 14. ")]
grp = {m[1]: m[2] for m in re.finditer(r"^\| (IC-\d\d) \|.*its finding: (" + RX + r" \(G\d), T1\); R-1 \|$", r, re.M)}
ck("4 section 13's list = its table = the register's pairs", len(grp) == 11 and all(grp[i].startswith(f) for i, f in PAIR.items()) and all((f"{i} to {grp[i]})" in b13) or i in ("IC-10", "IC-13") for i in PAIR) and "IC-10 and IC-13 to TE-04 (G8)" in b13 and all(re.search(i + (r"" if i != "IC-10" else r" and IC-13") + " with " + f, a) for i, f in PAIR.items() if i != "IC-13"), grp)
ck("4 no plain AGREED status in the new text", not re.findall(r"(?<!T1 )\bAGREED\b(?! \(Document| treatment)", "\n".join(x for x in added if not x.startswith("| "))))
dr = new(DF); ck("4 every decision named in the record exists in the changed Decision Register", all(f"\n## {x} — " in dr for x in set(re.findall(r"\bD-\d\d\b", r))))
diffnew = []                                          # only the new words of each changed line
olds = "\n".join(old(p) for p in [AF, OF, DF, TF, S, A] + E) + d
txt = "\n".join(added)
ck("5 no template residue, double blank, tab or double full stop in new text", not re.findall(r"@@|join\(|\bTODO\b|\t|\w  \w|(?<!\.)\.\.(?!\.)|\. \.", txt) and not [x for x in re.findall(r".{0,20}[{}].{0,20}", txt) if x not in olds], re.findall(r".{20}(?:\w  \w|(?<!\.)\.\.(?!\.)|\. \.).{10}", txt)[:5])
hit = [m[0] for m in re.finditer(r".{0,30}(?:\b(?:he|his|him|she|her)\b|https?://|@[a-z]|/home/|/mnt/|session_).{0,10}", txt) if m[0] not in olds]
ck("5 no gendered pronoun, link, address or machine path in the new words", not hit, hit[:5])
newwords = "\n".join(x for x in added if x not in olds)
MON = {"Dec": 12, "Nov": 11, "Oct": 10, "Sep": 9, "Aug": 8, "Jul": 7, "Jun": 6, "May": 5}
dates = re.findall(r"\b(2026-\d\d-\d\d)\b", txt) + [f"2026-{MON[m]:02d}-{x}" for x, m in re.findall(r"\b(\d\d)-([A-Z][a-z]{2})-2026\b", txt)]
ck(f"5 every date in the new text is not later than {DAY}", max(dates) <= ISO, max(dates))
left = [m for m in re.findall(r".{0,40}(?:35a6c674|3f7b30cf|0473bc1e|10ee3054|2a64280b|\b(?:TR|NT|CH|FX|LG)-\d\d|A20-\d\d|A20_[A-Z]|A18|D-72).{0,20}", txt) if m not in olds]
ck("5 no A20 identifier left from the model", not left, left[:3])
msg = open(sys.argv[3], encoding="utf-8").read()
new_only = txt.replace("\n", " ") + " " + " ".join(msg.split())
ck("7 nowhere in the new text or the message: A14 closes with, or A15 starts after, the approval commit's verification", not re.findall(r"A14 (?:\(it )?closes (?:once|when)|it closes (?:once|when)|may then start", new_only), re.findall(r".{40}closes (?:once|when).{40}", new_only))
ck("7 the separate closure commit is named in D-75 (twice), the record (twice), the register (twice) and the message", D.count("separate closure commit") == 2 and r.count("separate closure commit") == 2 and new(TF).count("A14 is not closed: ") == 2 and " ".join(msg.split()).count("separate closure commit") == 0 + ("a separate closure commit" in " ".join(msg.split())))
tl = new(TF).split("\n"); q = next(i for i, l in enumerate(tl) if l.startswith("## A14 "))
ck("7 Topic Completion Register: A14 status APPROVED BY RAMA, closure date 'Not closed.'", any(l.startswith(f"| Status | APPROVED BY RAMA, on {ISO}") for l in tl[q:]) and "| Closure date | Not closed. |" in tl[q:q + 20])
al = subprocess.run(["git", "-C", N, "status", "--porcelain", "--untracked-files=all"], capture_output=True, text=True).stdout.split("\n")[:-1]
ck("6 exactly 15 files changed: 14 modified, 1 added", len(al) == 15 and sum(x.startswith("A ") for x in al) == 1 and sum(x.startswith("M ") for x in al) == 14, al)
a6 = [x for x in al if "A06_" in x]; ck("8 the A06 clarification is no part of this change: no A06 file changed; D-75, the record, the three registers and the message say it is separate", not a6 and "It is a separate change: it has its own exact diff" in D and "as a separate change with its own exact diff" in r and all("separate change" in new(p)[new(p).index("\n## A14 — "):] for p in (AF, OF, TF)) and "as a separate change, which is not part of this commit" in " ".join(msg.split()), a6)
print(f"\n{ok} PASS, {bad} FAIL")
