"""Check of the A16 closure change, independent of the builder. args: NEW_REGISTER CFG MESSAGE"""
import re, runpy, subprocess, sys
C = runpy.run_path(sys.argv[2]); N8, DAY, ISO = C["BASE"][:8], C["DAY"], C["ISO"]
new = open(sys.argv[1], encoding="utf-8").read(); msg = " ".join(open(sys.argv[3], encoding="utf-8").read().split())
g = lambda p: subprocess.run(["git", "-C", C["REPO"], "show", C["BASE"] + ":" + p], capture_output=True, check=True).stdout.decode()
R = "doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/"
old = g(R + "TOPIC_COMPLETION_REGISTER_2026-11-04.md"); oir = g(R + "OPEN_ISSUES_REGISTER_2026-11-05.md"); afr = g(R + "AUDIT_FINDINGS_REGISTER_2026-11-06.md")
n = f = 0
def ck(t, ok):
    global n, f; n += 1; f += not ok; print(("PASS " if ok else "FAIL ") + t)
O, N = old.split("\n"), new.split("\n"); ch = [i for i in range(min(len(O), len(N))) if O[i] != N[i]]
ck("same number of lines; exactly 4 lines changed: revision history, A16 Status, Publication reference, Closure date", len(O) == len(N) and [N[i].split(" | ")[0][:22] for i in ch] == ["**Revision history:** ", "| Status", "| Publication referenc", "| Closure date"])
a = N.index(next(l for l in N if l.startswith("## A16 "))); ck("the three fields are A16's", all(a < i < a + 25 for i in ch[1:]))
ck("the revision history is extended only (old text kept word for word)", N[4].startswith(O[4]))
add = N[4][len(O[4]):]; S, Pb, D = (N[i] for i in ch[1:]); every = " ".join([add, S, Pb, D, msg])
ck("version number: 166th follows 165th, once", O[4].count("Hundred-and-sixty-fifth version") == 1 and add.count(f"Hundred-and-sixty-sixth version, {ISO}") == 1 and "undred-and-sixty-sixth" in msg)
sec = re.split(r"(?m)^### ", oir); e = {x[:6]: x for x in sec if re.match(r"A16-\d\d", x)}
ck("OIR: A16 has exactly the entries A16-01 to A16-16, and each has an OPEN status", sorted(e) == [f"A16-{k:02d}" for k in range(1, 17)] and all(re.search(r"(?m)^\| Status \| [^|]*\bOPEN\b[^|]*Rama answered OPEN", x) for x in e.values()))
ck("AFR: its A16 entries line names exactly SD-15 and JR-17 as UNKNOWN / NOT ESTABLISHED", f"**Entries:** 54, approved by Rama on {C['APPISO']} with the A16 topic package (D-69): 52 ISSUE-category items and 2 UNKNOWN / NOT ESTABLISHED items (SD-15 and JR-17)" in afr)
rec = g("doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A16_SCHEDULER_CRON_REGISTRY_AND_SCHEDULED_JOB_CONTROL/" + C["REC"])
s8 = rec[rec.index("## 8. "):rec.index("## Part B")]; s18 = rec[rec.index("## 18. "):rec.index("## Part D")]; s19 = rec[rec.index("**One Phase 2 consideration for each question**"):rec.index("## 20. ")]
u = re.findall(r"(?m)^\| ((?:DG|HB|SI)-U\d\d) \|.*\| ((?:SD-15|JR-17)(?:, JR-17)?) \|$", s8)
ng = len([l for l in s18.split("\n") if re.match(r"\| G\d+ \|", l) and "| none is carried forward (T2) |" not in l]); nq = len(re.findall(r"(?m)^\| A16-0[1-5] \|", s19))
ck(f"the record: 4 UNKNOWN items of the STUDY, all held by the two records; {ng} + {nq} = {C['NCONS']} Phase 2 considerations; Part D exists", len(u) == 4 and nq == 5 and ng + nq == C["NCONS"] and "## Part D" in rec and "4 UNKNOWN items" in D and f"{C['NCONS']} Phase 2 considerations" in D)
ck("the full commit ID stands in Publication reference; every short ID is its beginning", C["BASE"] in Pb and add.count(f"`{N8}`") == 1 and S.count(f"`{N8}`") == 1)
ck("no sentence says that the closure commit is already verified, or that A17 may start at the approval commit's verification", not re.search(r"closure commit (?:is|was|has been) verified|closes once|closes when|may then start", every))
ck("Status, revision history and message each name ChatGPT's verification of the pushed closure commit before A17", all("A17" in t and re.search(r"verified (?:the pushed closure|this pushed) commit", t) for t in (add, S, msg)))
ck("no 'not closed' or 'to be verified' left in A16's Status, Publication reference and Closure date", not re.search(r"is not closed|Not closed|to be verified", S + Pb + D))
ck("open items: none said to be resolved", all("resolves none of them" in t for t in (S, D, msg)) and "closing resolves no open item" in add)
tail = O[ch[1]].split("UNDER REVIEW before the approval", 1)[1].split("This version of the entry")[0]
ck("the Status field's history from UNDER REVIEW on is kept word for word up to its last sentences", tail in S)
dates = set(re.findall(r"2026-\d\d-\d\d|\d\d-Dec-2026", add)); ck(f"dates in the new version entry are {DAY} only", dates == {ISO, DAY})
ck("no template code in the changed lines", not re.search(r"[{}]|\bNone\b", add + D))
ck("message: lines up to 78 characters, Co-Authored-By last, no session link", max(map(len, open(sys.argv[3]).read().split("\n"))) <= 78 and open(sys.argv[3]).read().rstrip().split("\n")[-1].startswith("Co-Authored-By: Claude Opus 5.6 <") and "claude.ai" not in msg)
print(f"{n-f} PASS, {f} FAIL")
