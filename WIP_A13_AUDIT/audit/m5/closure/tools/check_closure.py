"""Check of the A13 closure change, independent of the builder. args: NEW_REGISTER REPO MESSAGE"""
import re, subprocess, sys
new = open(sys.argv[1], encoding="utf-8").read(); msg = " ".join(open(sys.argv[3], encoding="utf-8").read().split())
g = lambda p: subprocess.run(["git", "-C", sys.argv[2], "show", "4aca1633:" + p], capture_output=True, check=True).stdout.decode()
R = "doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/"
old = g(R + "TOPIC_COMPLETION_REGISTER_2026-11-04.md"); oir = g(R + "OPEN_ISSUES_REGISTER_2026-11-05.md"); afr = g(R + "AUDIT_FINDINGS_REGISTER_2026-11-06.md")
n = f = 0
def ck(t, ok):
    global n, f; n += 1; f += not ok; print(("PASS " if ok else "FAIL ") + t)
O, N = old.split("\n"), new.split("\n"); ch = [i for i in range(min(len(O), len(N))) if O[i] != N[i]]
ck("same number of lines; exactly 4 lines changed: revision history, A13 Status, Publication reference, Closure date", len(O) == len(N) and [N[i].split(" | ")[0][:22] for i in ch] == ["**Revision history:** ", "| Status", "| Publication referenc", "| Closure date"])
a = N.index(next(l for l in N if l.startswith("## A13 "))); ck("the three fields are A13's", all(a < i < a + 25 for i in ch[1:]))
ck("the revision history is extended only (old text kept word for word)", N[4].startswith(O[4]))
add = N[4][len(O[4]):]; S, Pb, D = (N[i] for i in ch[1:]); every = " ".join([add, S, Pb, D, msg])
ck("version number: 160th follows 159th, once", O[4].count("Hundred-and-fifty-ninth version") == 1 and add.count("Hundred-and-sixtieth version, 2026-12-23") == 1 and "undred-and-sixtieth" in msg)
sec = re.split(r"(?m)^### ", oir); e = {x[:6]: x for x in sec if re.match(r"A13-\d\d", x)}
ck("OIR: A13 has exactly the entries A13-01 to A13-06, and each has an OPEN status", sorted(e) == [f"A13-0{k}" for k in range(1, 7)] and all(re.search(r"(?m)^\| Status \| [^|]*\bOPEN\b[^|]*Rama answered OPEN", x) for x in e.values()))
ck("AFR: its A13 entries line names exactly KE-19, BK-10 and RV-16 as UNKNOWN / NOT ESTABLISHED", "**Entries:** 51, approved by Rama on 2026-12-23 with the A13 topic package (D-66): 48 ISSUE-category items and 3 UNKNOWN / NOT ESTABLISHED items (KE-19, BK-10 and RV-16)" in afr)
rec = g("doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A13_KILL_SWITCH_CIRCUIT_BREAKERS_FAILURE_AND_RECOVERY/A13_RECONCILED_TOPIC_RECORD_2026-12-23.md")
s8 = rec[rec.index("## 8. "):rec.index("## Part B")]; s18 = rec[rec.index("## 18. "):rec.index("## Part D")]; s19 = rec[rec.index("**One Phase 2 consideration for each question**"):rec.index("## 20. ")]
u = re.findall(r"(?m)^\| ((?:KW|TB|RR|IV)-U\d\d) \|.*\| (KE-19|BK-10|RV-16) \|$", s8)
ck("the record: 10 UNKNOWN items of the STUDY, all held by the three records; 11 + 3 = 14 Phase 2 considerations; Part D exists", len(u) == 10 and len({x for x, _ in u}) == 10 and len(re.findall(r"(?m)^\| G\d+ \|", s18[s18.index("**The eleven considerations.**"):])) == 11 and len(re.findall(r"(?m)^\| A13-0[123] \|", s19)) == 3 and "## Part D" in rec and "10 UNKNOWN items" in D and "14 Phase 2 considerations" in D)
ck("the full commit ID stands in Publication reference; every short ID is its beginning", "4aca1633c1cf73884a96c70065b9fb2d04736209" in Pb and add.count("`4aca1633`") == 1 and S.count("`4aca1633`") == 1)
ck("no sentence says that the closure commit is already verified, or that A14 may start at the approval commit's verification", not re.search(r"closure commit (?:is|was|has been) verified|closes once|closes when|may then start", every))
ck("Status, revision history and message each name ChatGPT's verification of the pushed closure commit before A14", all("A14" in t and re.search(r"verified (?:the pushed closure|this pushed) commit", t) for t in (add, S, msg)))
ck("no 'not closed' or 'to be verified' left in A13's Status, Publication reference and Closure date", not re.search(r"is not closed|Not closed|to be verified", S + Pb + D))
ck("open items: none said to be resolved", all("resolves none of them" in t for t in (S, D, msg)) and "closing resolves no open item" in add)
tail = O[ch[1]].split("UNDER REVIEW earlier on 2026-12-23", 1)[1].split("This version of the entry")[0]
ck("the Status field's history from UNDER REVIEW on is kept word for word up to its last sentences", tail in S)
dates = set(re.findall(r"2026-\d\d-\d\d|\d\d-Dec-2026", add)); ck("dates in the new version entry are 23-Dec-2026 only", dates == {"2026-12-23", "23-Dec-2026"})
ck("no template code in the changed lines", not re.search(r"[{}]|\bNone\b", add + D))
ck("message: lines up to 78 characters, Co-Authored-By last, no session link", max(map(len, open(sys.argv[3]).read().split("\n"))) <= 78 and open(sys.argv[3]).read().rstrip().split("\n")[-1].startswith("Co-Authored-By: Claude Opus 5.6 <") and "claude.ai" not in msg)
print(f"{n-f} PASS, {f} FAIL")
