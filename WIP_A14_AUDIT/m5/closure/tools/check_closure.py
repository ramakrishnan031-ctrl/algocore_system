"""Check of the A14 closure change, independent of the builder. args: NEW_REGISTER CFG MESSAGE"""
import re, runpy, subprocess, sys
C = runpy.run_path(sys.argv[2]); A8, B8, DAY, ISO = C["APP"][:8], C["BASE"][:8], C["DAY"], C["ISO"]
new = open(sys.argv[1], encoding="utf-8").read(); msg = " ".join(open(sys.argv[3], encoding="utf-8").read().split())
gt = lambda *a: subprocess.run(["git", "-C", C["REPO"], *a], capture_output=True, check=True).stdout.decode()
g = lambda p: gt("show", C["BASE"] + ":" + p)
R = "doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/"; TW = "doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"
old = g(R + "TOPIC_COMPLETION_REGISTER_2026-11-04.md"); oir = g(R + "OPEN_ISSUES_REGISTER_2026-11-05.md"); afr = g(R + "AUDIT_FINDINGS_REGISTER_2026-11-06.md"); dr = g(R + "DECISION_REGISTER_2026-11-04.md")
n = f = 0
def ck(t, ok):
    global n, f; n += 1; f += not ok; print(("PASS " if ok else "FAIL ") + t)
O, N = old.split("\n"), new.split("\n"); ch = [i for i in range(min(len(O), len(N))) if O[i] != N[i]]
ck("same number of lines; exactly 4 lines changed: revision history, A14 Status, Publication reference, Closure date", len(O) == len(N) and [N[i].split(" | ")[0][:22] for i in ch] == ["**Revision history:** ", "| Status", "| Publication referenc", "| Closure date"])
a = N.index(next(l for l in N if l.startswith("## A14 "))); ck("the three fields are A14's", all(a < i < a + 25 for i in ch[1:]))
ck("the revision history is extended only (old text kept word for word)", N[4].startswith(O[4]))
add = N[4][len(O[4]):]; S, Pb, D = (N[i] for i in ch[1:]); every = " ".join([add, S, Pb, D, msg])
ck("version number: 184th follows 183rd, once", O[4].count("Hundred-and-eighty-third version") == 1 and "undred-and-eighty-fourth" not in O[4] and add.count(f"Hundred-and-eighty-fourth version, {ISO}") == 1 and "undred-and-eighty-fourth version" in msg)
ck("commits: the base is the A06 note, a one-file commit on A06's record; its parent is the approval commit, which changed 15 files", gt("rev-parse", C["BASE"] + "^").strip() == C["APP"]
   and gt("diff", "--name-only", C["APP"], C["BASE"]).split() == [TW + "A06_SIGNAL_INTAKE_AND_WEBHOOK_LIFECYCLE/A06_RECONCILED_TOPIC_RECORD_2026-11-20.md"] and len(gt("diff", "--name-only", C["APP"] + "^", C["APP"]).split()) == 15)
sec = re.split(r"(?m)^### ", oir); e = {x[:6]: x for x in sec if re.match(r"A14-\d\d", x)}
ck("OIR: A14 has exactly the entries A14-01 to A14-04, each with question, evidence, impact, owner and next action, and an OPEN status", sorted(e) == [f"A14-{k:02d}" for k in range(1, 5)]
   and all(re.search(r"(?m)^\| Status \| [^|]*\bOPEN\b[^|]*Rama answered OPEN", x) and all(re.search(rf"(?m)^\| {q}[^|]* \| \S", x) for q in ("Question", "Evidence", "Impact", "Owner", "Next action")) for x in e.values()))
FIVE = {"DV-10", "WT-14", "OW-10", "JN-10", "TE-10"}
ck("AFR: its A14 entries line gives 47 entries, 42 ISSUE, and exactly the five UNKNOWN / NOT ESTABLISHED records", f"**Entries:** 47, approved by Rama on {C['APPISO']} with the A14 topic package (D-75)" in afr
   and "42 ISSUE-category items and 5 UNKNOWN / NOT ESTABLISHED items (DV-10, WT-14, OW-10, JN-10 and TE-10)" in afr)
rec = g(TW + "A14_ALERTS_AND_NOTIFICATIONS/" + C["REC"])
s8 = rec[rec.index("## 8. "):rec.index("## Part B")]; s18 = rec[rec.index("## 18. "):rec.index("## Part D")]; s19 = rec[rec.index("**One Phase 2 consideration for each question**"):rec.index("## 20. ")]
s8t = [[c.strip() for c in l.strip("| ").split(" | ")] for l in s8.split("\n") if re.match(r"\| [A-Z]{2}-U\d\d \|", l)]
s18t = s18[s18.index("**The considerations.**"):]
G = re.findall(r"(?m)^\| (G\d+) \| [^|]+ \| ([^|]*?) \((\d+)\) \| T1 \|", s18t); nq = len(re.findall(r"(?m)^\| A14-0[12] \|", s19)); nf = sum(int(x[2]) for x in G); ids = [y for x in G for y in x[1].split(", ")]
held = lambda x: set(re.findall(r"[A-Z]{2}-\d\d", x[-1]))
ck(f"the record: {len(s8t)} UNKNOWN items of the STUDY, each held by at least one of the five records, and each record holds one; {len(G)} + {nq} = {C['NCONS']} Phase 2 considerations; {nf} findings T1, {len(set(ids))} different; Part D exists",
   len(s8t) == 16 and all(FIVE & held(x) for x in s8t) and FIVE <= {y for x in s8t for y in held(x)} and len(G) == 8 and nq == 2 and len(G) + nq == C["NCONS"] and nf == 42 == len(ids) == len(set(ids))
   and "## Part D" in rec and "16 UNKNOWN items" in D and f"the {C['NCONS']} Phase 2 considerations" in D and "eight treatment groups and of the two questions" in D and "42 findings with the status T1 AGREED — CARRIED FORWARD TO PHASE 2" in D)
s13 = rec[rec.index("## 13. "):rec.index("## 14. ")]
PAIR = {m[0]: m[1] for m in re.findall(r"(?m)^\| (IC-\d\d) \| .*its finding: ([A-Z]{2}-\d\d) \(G\d, T1\); R-1 \|$", s13)}
dp = dict(re.findall(r"(IC-\d\d) with ([A-Z]{2}-\d\d)", D))
ck(f"the {len(PAIR)} conflicts: the pairs in Closure date are those of the record's table in section 13; all named in Status, Closure date and message, and no other; every finding of a pair is one of the 42",
   len(PAIR) == 11 and dp == PAIR and all(set(re.findall(r"IC-\d\d", t)) == set(PAIR) for t in (S.split("APPROVED BY RAMA earlier")[0], D, msg)) and set(PAIR.values()) <= set(ids))
ck("the conflicts have no register entry of their own; D-75 records R-1 option A for the same eleven", len(e) == 4 and not any(re.match(r"A14-\d\d — IC-", x) for x in e.values()) and "without a register entry of its own" in D
   and all(k in dr[dr.index("## D-75"):] for k in PAIR) and "(R-1) option A" in dr)
ck("the four entries and the five UNKNOWN records named in Status, Closure date and message; the four entries in the version entry", all(all(k in t for k in FIVE) for t in (S, D, msg)) and all("A14-04" in t for t in (S, D, msg, add)))
ck("full approval commit ID in Publication reference; short IDs: approval and A06 note once each in Status and version entry", C["APP"] in Pb and C["BASE"] not in Pb and all(t.count(f"`{x}`") == 1 for t in (add, S) for x in (A8, B8)) and A8 in msg and B8 in msg)
ck("no sentence says that the closure commit is already verified, or that A15 may start at the approval commit's verification", not re.search(r"closure commit (?:is|was|has been) verified|closes once|closes when|may then start", every))
ck("Status, version entry and message each name ChatGPT's verification of the pushed closure commit and Rama's instruction before A15", all("A15" in t and re.search(r"verified (?:the pushed closure|this pushed) commit", t) and "on Rama's instruction" in t for t in (add, S, msg)))
ck("no 'not closed' or 'to be verified' left in A14's Status, Publication reference and Closure date", not re.search(r"is not closed|Not closed|to be verified", S + Pb + D))
ck("open items: none said to be resolved", all("resolves none of them" in t for t in (S, D, msg)) and "closing resolves no open item" in add and not re.search(r"(?<!no )(?<!none )\b(?:is|are|now) (?:resolved|accepted|settled)\b", " ".join([add, D, msg])))
tail = O[ch[1]].split("UNDER REVIEW before the approval", 1)[1].split("This version of the entry")[0]
ck("the Status field's history from UNDER REVIEW on is kept word for word up to its last sentences", len(tail) > 2000 and tail in S)
head = O[ch[1]].split("(Decision Register, D-75)", 1)[1].split("A14 is not closed:")[0]; ck("the Status field's account of the approval is kept word for word", len(head) > 300 and head in S)
dates = set(re.findall(r"2026-\d\d-\d\d|\d\d-Dec-2026", add)); ck(f"dates in the new version entry are {DAY} only", dates == {ISO, DAY})
front = S.split("APPROVED BY RAMA earlier")[0]
ck("no template code in the changed lines; no name or number of the A20 pattern in the new text", not re.search(r"[{}]|\bNone\b", add + D + front) and not re.search(r"A20|A18|D-67|D-72|D-73|NT-03|CH-10|FX-04", add + D + msg + front))
ck("message: lines up to 78 characters, Co-Authored-By last, no session link", max(map(len, open(sys.argv[3]).read().split("\n"))) <= 78 and open(sys.argv[3]).read().rstrip().split("\n")[-1].startswith("Co-Authored-By: Claude Opus 5.6 <") and "claude.ai" not in msg)
print(f"{n-f} PASS, {f} FAIL")
