"""make_report_study.py OUTDIR APPROVAL_FILE REPORT : post-push report of the A19 STUDY commit, from the K and F logs (fails if a check is missing)."""
import re, sys, datetime
out, appr, rep = sys.argv[1:4]
v = dict(l.strip().split("=", 1) for l in open("vars.sh") if "=" in l)
K = open(out + "/K.txt", encoding="utf-8").read(); F = open(out + "/F.txt", encoding="utf-8").read()
for i in range(10): assert re.search(r"^K%d PASS" % i, K, re.M), i
for i in range(7): assert re.search(r"^F%d PASS" % i, F, re.M), i
assert K.rstrip().endswith("RESULT: PASS") and F.rstrip().endswith("RESULT: PASS")
new, when = re.search(r"^K6 PASS: committed ([0-9a-f]{40}) \((\S+ \S+) \+0530\)", K, re.M).groups()
assert ("HEAD = origin/main = " + new) in F and v["TREE"] in F
fl = re.findall(r"F3 file: (\S+)\s+([0-9a-f]{64})\s", F); assert len(fl) == 10
ns = [tuple(map(int, m)) for m in re.findall(r"F2 numstat: (\d+)\t(\d+)\t", F)]; assert len(ns) == 10
ins, dele = sum(a for a, _ in ns), sum(b for _, b in ns)
D = datetime.datetime.strptime(when, "%Y-%m-%d %H:%M:%S")
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=5, minutes=30)))
files = "\n".join(f"  {n}\n    {h}" for n, h in fl)
t = f"""TRADING_SYSTEM-v2_redesign (algocore_system)
A19 STUDY COMMIT: POST-PUSH REPORT, FOR CHATGPT'S VERIFICATION
Date: {now:%d-%b-%Y, %H:%M} IST
From: Claude (Opus 5.6), for ChatGPT (through Rama)
Please answer PUSH VERIFIED, or name what is wrong. The A19 AUDIT starts only after your PUSH VERIFIED.

1. APPROVAL
{open(appr, encoding='utf-8').read().rstrip()}

2. THE COMMIT
Commit:  {new} (branch main; {D:%d-%b-%Y, %H:%M:%S} IST)
Parent:  {v['BASE']} (the A19 opening)
Tree:    {v['TREE']} (as in your review request)
Message: "A19 STUDY committed as DRAFT with its eight evidence files", the reviewed text; it ends with the Co-Authored-By line and holds no
         session link. Author: Rama's GitHub noreply address.
Link:    https://github.com/ramakrishnan031-ctrl/algocore_system/commit/{new}

3. CHECKS FROM A FRESH CLONE OF GITHUB (F0 to F6, all PASS)
- The diff from the parent is byte-identical to the diff you passed (SHA-256
  {v['DSHA']}).
- Exactly ten files changed ({ins} insertions, {dele} deletions); every other file is unchanged:
{files}
- Validator on the fresh clone: CHECKS RUN: 95; RESULT: PASS (0 failed).
- Before the commit: identifier scan of the diff and the nine A19 files, 0 findings; K0 to K9 PASS, the validator on the staged files included.

4. NEXT, AFTER YOUR PUSH VERIFIED
Claude starts the A19 AUDIT (M3; Document 04, section 4, step 6) from the same fixed baseline 970aabf3, read-only and alone, with a separate check
of its own before the submission (D-80, D4). No AUDIT work has been done so far.
As you wrote in your PASS, no additional order or limit applies: the 22 points of the STUDY's section 14, against the sources of intent.

5. SOURCES
No change to ChatGPT's 25 Sources at this step.

END
"""
assert all(len(l) <= 160 for l in t.split("\n")), [l for l in t.split("\n") if len(l) > 160]
open(rep, "w", encoding="utf-8").write(t); print(new, len(t))
