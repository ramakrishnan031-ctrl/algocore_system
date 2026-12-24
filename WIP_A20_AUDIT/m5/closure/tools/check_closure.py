"""Check of the A20 closure change, independent of the builder. args: NEW_REGISTER CFG MESSAGE"""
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
ck("same number of lines; exactly 4 lines changed: revision history, A20 Status, Publication reference, Closure date", len(O) == len(N) and [N[i].split(" | ")[0][:22] for i in ch] == ["**Revision history:** ", "| Status", "| Publication referenc", "| Closure date"])
a = N.index(next(l for l in N if l.startswith("## A20 "))); ck("the three fields are A20's", all(a < i < a + 25 for i in ch[1:]))
ck("the revision history is extended only (old text kept word for word)", N[4].startswith(O[4]))
add = N[4][len(O[4]):]; S, Pb, D = (N[i] for i in ch[1:]); every = " ".join([add, S, Pb, D, msg])
ck("version number: 178th follows 177th, once", O[4].count("Hundred-and-seventy-seventh version") == 1 and add.count(f"Hundred-and-seventy-eighth version, {ISO}") == 1 and "undred-and-seventy-eighth" in msg)
sec = re.split(r"(?m)^### ", oir); e = {x[:6]: x for x in sec if re.match(r"A20-\d\d", x)}
ck("OIR: A20 has exactly the entries A20-01 to A20-04, and each has an OPEN status", sorted(e) == [f"A20-{k:02d}" for k in range(1, 5)] and all(re.search(r"(?m)^\| Status \| [^|]*\bOPEN\b[^|]*Rama answered OPEN", x) for x in e.values()))
ck("AFR: its A20 entries line names exactly NT-03, CH-10 and FX-04 as UNKNOWN / NOT ESTABLISHED", f"**Entries:** 22, approved by Rama on {C['APPISO']} with the A20 topic package (D-73)" in afr and "19 ISSUE-category items and 3 UNKNOWN / NOT ESTABLISHED items (NT-03, CH-10 and FX-04)" in afr)
rec = g("doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A20_PRE_FLIGHT_ORCHESTRATION_AND_READINESS_CHECKS/" + C["REC"])
s8 = rec[rec.index("## 8. "):rec.index("## Part B")]; s18 = rec[rec.index("## 18. "):rec.index("## Part D")]; s19 = rec[rec.index("**One Phase 2 consideration for each question**"):rec.index("## 20. ")]
s8t = [[c.strip() for c in l.strip("|").split(" | ")] for l in s8.split("\n") if re.match(r"\| [A-Z]{2}-U\d\d \|", l)]
THREE = {"NT-03", "CH-10", "FX-04"}
s18t = s18[s18.index("**The considerations.**"):]
ng = len(re.findall(r"(?m)^\| G\d+ \|", s18t)); nq = len(re.findall(r"(?m)^\| A20-0[1-3] \|", s19))
nf = sum(int(x) for x in re.findall(r"(?m)^\| G\d+ \|.*?\((\d+)\) \| T1 \|", s18t))
cols = lambda x: set(y.strip() for y in x[-1].split(", "))
ck(f"the record: {len(s8t)} UNKNOWN items of the STUDY, each held by at least one of the three records, and each record holds one; {ng} + {nq} = {C['NCONS']} Phase 2 considerations; {nf} findings T1; Part D exists",
   len(s8t) == 9 and all(THREE & cols(x) for x in s8t) and THREE <= {y for x in s8t for y in cols(x)} and ng == 6 and nq == 3 and ng + nq == C["NCONS"] and nf == 19
   and "## Part D" in rec and "nine UNKNOWN items" in D and f"the {C['NCONS']} Phase 2 considerations" in D and "19 findings with the status T1 AGREED — CARRIED FORWARD TO PHASE 2" in D)
PAIR = {"IC-02": "TR-02", "IC-03": "TR-03", "IC-06": "CH-07", "IC-08": "FX-01", "IC-09": "LG-03"}
ck("the five conflicts: the pairs in Closure date are those of the record's section 23.2; all five named in Status, Closure date and message; no register entry of their own in the OIR's A20 part",
   all(f"{k} with {v}" in rec[rec.index("### 23.2"):] and f"{k} with {v}" in D for k, v in PAIR.items()) and all(k in t for k in PAIR for t in (S, D, msg)) and set(re.findall(r"IC-\d\d", D + msg)) == set(PAIR) and len(e) == 4
   and not any(re.match(r"A20-\d\d — IC-", x) for x in e.values()) and "without a register entry of its own" in D and "no side" not in D)
ck("all four entries and the three UNKNOWN records named in Status, Closure date and message", all(all(k in t for k in THREE) for t in (S, D, msg)) and all("A20-04" in t for t in (S, D, msg, add)))
ck("the full commit ID stands in Publication reference; every short ID is its beginning", C["BASE"] in Pb and add.count(f"`{N8}`") == 1 and S.count(f"`{N8}`") == 1)
ck("no sentence says that the closure commit is already verified, or that A18 may start at the approval commit's verification", not re.search(r"closure commit (?:is|was|has been) verified|closes once|closes when|may then start", every))
ck("Status, revision history and message each name ChatGPT's verification of the pushed closure commit before A18", all("A18" in t and re.search(r"verified (?:the pushed closure|this pushed) commit", t) for t in (add, S, msg)))
ck("no 'not closed' or 'to be verified' left in A20's Status, Publication reference and Closure date", not re.search(r"is not closed|Not closed|to be verified", S + Pb + D))
ck("open items: none said to be resolved", all("resolves none of them" in t for t in (S, D, msg)) and "closing resolves no open item" in add and not re.search(r"(?<!no )(?<!none )\b(?:is|are|now) (?:resolved|accepted|settled)\b", " ".join([add, D, msg])))
tail = O[ch[1]].split("UNDER REVIEW before the approval", 1)[1].split("This version of the entry")[0]
ck("the Status field's history from UNDER REVIEW on is kept word for word up to its last sentences", tail in S)
head = O[ch[1]].split("(Decision Register, D-73)", 1)[1].split("A20 is not closed:")[0]; ck("the Status field's account of the approval is kept word for word", len(head) > 300 and head in S)
dates = set(re.findall(r"2026-\d\d-\d\d|\d\d-Dec-2026", add)); ck(f"dates in the new version entry are {DAY} only", dates == {ISO, DAY})
ck("no template code in the changed lines; no topic number of the A17 pattern in the new text", not re.search(r"[{}]|\bNone\b", add + D) and not re.search(r"A17|D-71|UN-10|DH-12", add + D + msg + S.split("APPROVED BY RAMA earlier")[0]))
ck("message: lines up to 78 characters, Co-Authored-By last, no session link", max(map(len, open(sys.argv[3]).read().split("\n"))) <= 78 and open(sys.argv[3]).read().rstrip().split("\n")[-1].startswith("Co-Authored-By: Claude Opus 5.6 <") and "claude.ai" not in msg)
print(f"{n-f} PASS, {f} FAIL")
