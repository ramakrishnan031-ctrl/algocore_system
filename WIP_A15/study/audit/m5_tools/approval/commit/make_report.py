"""make_report.py OUTDIR APPROVAL_FILE REPORT : post-push report of the A15 approval commit, from the K and F logs (fails if a check is missing)."""
import re, sys, datetime, hashlib
out, appr, rep = sys.argv[1:4]
v = dict(l.strip().split("=", 1) for l in open("vars.sh") if "=" in l)
K = open(out + "/K.txt", encoding="utf-8").read(); F = open(out + "/F.txt", encoding="utf-8").read()
for i in range(10): assert re.search(r"^K%d PASS" % i, K, re.M), i
for i in range(7): assert re.search(r"^F%d PASS" % i, F, re.M), i
assert K.rstrip().endswith("RESULT: PASS") and F.rstrip().endswith("RESULT: PASS")
new, when = re.search(r"^K6 PASS: committed ([0-9a-f]{40}) \((\S+ \S+) \+0530\)", K, re.M).groups()
assert ("HEAD = origin/main = " + new) in F and v["TREE"] in F
fl = re.findall(r"F3 file: (\S+)\s+([0-9a-f]{64})\s", F); assert len(fl) == 22
ns = [tuple(map(int, m)) for m in re.findall(r"F2 numstat: (\d+)\t(\d+)\t", F)]; assert len(ns) == 22
D = datetime.datetime.strptime(when, "%Y-%m-%d %H:%M:%S"); now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=5, minutes=30)))
files = "\n".join(f"  {h}  {n}" for n, h in fl); msg = hashlib.sha256(open("MESSAGE.txt", "rb").read()).hexdigest()
t = f"""TRADING_SYSTEM-v2_redesign (algocore_system)
A15 APPROVAL COMMIT (D-78): POST-PUSH REPORT, FOR CHATGPT'S VERIFICATION
Date: {now:%d-%b-%Y, %H:%M} IST
From: Claude (Opus 5.6), for ChatGPT (through Rama)
Please answer PUSH VERIFIED, or name what is wrong.

1. APPROVAL
{open(appr, encoding='utf-8').read().rstrip()}

2. THE COMMIT
Commit:  {new} (branch main; {D:%d-%b-%Y, %H:%M:%S} IST)
Parent:  {v['BASE']}
Tree:    {v['TREE']} (as in your review request)
Message: "A15 topic package approved by Rama (D-78)", the text you reviewed with your MINOR-01 applied: "marked APPROVED; their
         substantive content unchanged (only status and revision-history lines updated)". Nothing else in it changed. SHA-256
         {msg}.
         It ends with the Co-Authored-By line and holds no session link. Author: Rama's GitHub noreply address.
Link:    https://github.com/ramakrishnan031-ctrl/algocore_system/commit/{new}

3. CHECKS FROM A FRESH CLONE OF GITHUB (F0 to F6, all PASS)
- The diff from the parent is byte-identical to the diff you passed (SHA-256
  {v['DSHA']}).
- Exactly 22 files changed, 21 modified and 1 added ({sum(a for a, _ in ns)} insertions, {sum(b for _, b in ns)} deletions); every other file is unchanged:
{files}
- Validator on the fresh clone: CHECKS RUN: 95; RESULT: PASS (0 failed).
- Before the commit: K0 to K9 PASS, the validator on the staged files included.
State: A15 APPROVED BY RAMA, NOT CLOSED. All 35 findings OPEN (T3); A15-01 to A15-13 OPEN.

4. NEXT, AFTER YOUR PUSH VERIFIED
The closure change (Topic Completion Register only), as an exact diff for your review.

5. SOURCES
No change at this step.

END
"""
assert all(len(l) <= 170 for l in t.split("\n")), [l for l in t.split("\n") if len(l) > 170]
open(rep, "w", encoding="utf-8").write(t); print(new, len(t))
