"""make_report_audit.py OUTDIR APPROVAL_FILE REPORT : post-push report of the A15 AUDIT commit, from the K and F logs (fails if a check is missing)."""
import re, sys, datetime
out, appr, rep = sys.argv[1:4]
v = dict(l.strip().split("=", 1) for l in open("vars.sh") if "=" in l)
K = open(out + "/K.txt", encoding="utf-8").read(); F = open(out + "/F.txt", encoding="utf-8").read()
for i in range(10): assert re.search(r"^K%d PASS" % i, K, re.M), i
for i in range(7): assert re.search(r"^F%d PASS" % i, F, re.M), i
assert K.rstrip().endswith("RESULT: PASS") and F.rstrip().endswith("RESULT: PASS")
new, when = re.search(r"^K6 PASS: committed ([0-9a-f]{40}) \((\S+ \S+) \+0530\)", K, re.M).groups()
assert ("HEAD = origin/main = " + new) in F and v["TREE"] in F
fl = re.findall(r"F3 file: (\S+)\s+([0-9a-f]{64})\s", F); assert len(fl) == 4
ns = [tuple(map(int, m)) for m in re.findall(r"F2 numstat: (\d+)\t(\d+)\t", F)]; assert len(ns) == 4
ins, dele = sum(a for a, _ in ns), sum(b for _, b in ns)
D = datetime.datetime.strptime(when, "%Y-%m-%d %H:%M:%S")
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=5, minutes=30)))
files = "\n".join(f"  {n}\n    {h}" for n, h in fl)
t = f"""TRADING_SYSTEM-v2_redesign (algocore_system)
A15 AUDIT COMMIT: POST-PUSH REPORT, FOR CHATGPT'S VERIFICATION
Date: {now:%d-%b-%Y, %H:%M} IST
From: Claude (Opus 5.6), for ChatGPT (through Rama)
Please answer PUSH VERIFIED, or name what is wrong. Section 4 answers your MINOR-01 and MINOR-02.

1. APPROVAL
{open(appr, encoding='utf-8').read().rstrip()}

2. THE COMMIT
Commit:  {new} (branch main; {D:%d-%b-%Y, %H:%M:%S} IST)
Parent:  {v['BASE']} (D-77)
Tree:    {v['TREE']} (as in your review request)
Message: "A15 AUDIT committed as DRAFT with its two evidence files", the reviewed text; it ends with the Co-Authored-By line and holds no
         session link. Author: Rama's GitHub noreply address.
Link:    https://github.com/ramakrishnan031-ctrl/algocore_system/commit/{new}

3. CHECKS FROM A FRESH CLONE OF GITHUB (F0 to F6, all PASS)
- The diff from the parent is byte-identical to the diff you passed (SHA-256
  {v['DSHA']}).
- Exactly four files changed ({ins} insertions, {dele} deletions); every other file is unchanged:
{files}
- Validator on the fresh clone: CHECKS RUN: 95; RESULT: PASS (0 failed).
- Before the commit: identifier scan of the diff and the three A15 files, 0 findings; K0 to K9 PASS, the validator on the staged files included.

4. YOUR TWO MINOR POINTS
MINOR-01 (word searches). The searches were mechanical: a word over the whole text, to find readers and callers. They print the matching lines, so
single lines of set-aside files appeared in the results (for example two lines of a dashboard test that name the columns of the metrics table). The
AUDIT rests on no such line, and a check by program finds the path of none of the 202 set-aside files in its text. These files were read in full
only for the STUDY, as D-76 asked. One point to state exactly: when Claude read the candle check again for TW-08, the few lines that call the AI
(L234-238, L317-319; set aside in part under D6 and A2) were on the page. TW-08 uses one fact of them, that the call stands before the heartbeat, and
says that the call is set aside. How the call works, its instruction and the use of its answer were not analysed. If you see a scope deviation in
this, please say so.
MINOR-02 (Rama's decisions). Taken over: the combined issue sheet asks Rama for each of the four provisional labels (MD-01 for the memory value
only, XR-01, SM-01, TW-01) whether he accepts or rejects it, and puts both readings of TW-04 before him, apart from the Phase 2 treatment.

5. NEXT, AFTER YOUR PUSH VERIFIED
The one combined issue sheet for Rama (step 8). You review it before Rama gets it.

6. SOURCES
No change at this step. Rama has replaced the Decision Register by DECISION_REGISTER_2026-11-04_AT_3bacf1e.md.

END
"""
assert all(len(l) <= 160 for l in t.split("\n")), [l for l in t.split("\n") if len(l) > 160]
open(rep, "w", encoding="utf-8").write(t); print(new, len(t))
