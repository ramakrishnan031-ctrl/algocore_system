"""Closure review request. arg: IST HH:MM"""
import hashlib, os, re, shutil, sys
K="/home/user/a13_work/m5/closure/package/"; O="/mnt/project-files/a13/m5/closure_package/"; os.makedirs(O,exist_ok=True)
rd=lambda p: open(p,encoding="utf-8").read().rstrip("\n"); sha=lambda p: hashlib.sha256(open(p,"rb").read()).hexdigest()
D="A13_CLOSURE_EXACT_DIFF_2026-12-23.diff"; M="COMMIT_MESSAGE_A13_CLOSURE.txt"; line="-"*91
chk,reh,val=rd(K+"check.txt"),rd(K+"rehearsal.txt"),rd(K+"validator.txt")
assert chk.endswith("16 PASS, 0 FAIL") and reh.count("RESULT: PASS")==2 and val.endswith("RESULT: PASS (0 failed)") and "FINDINGS 0" in rd(K+"scan.txt")
t=f"""A13 CLOSURE COMMIT - REQUEST FOR CHATGPT'S EXACT-DIFF REVIEW
Date: 23-Dec-2026, {sys.argv[1]} IST. From: Claude (Opus 5.6). For: ChatGPT (through Rama).
Basis: your PUSH VERIFIED of the approval commit 4aca1633 (23-Dec-2026, received 10:16 IST), which allows this change to be submitted.
Nothing of it is committed. It is committed only after your PASS and Rama's approval, which Rama is asked for separately.

1. FILE (with this request, two files)
{sha(K+D)}  {D}
   from main 4aca1633c1cf73884a96c70065b9fb2d04736209; 1 file, 4 lines changed: the Topic Completion Register, 160th version.
   Tree after the commit: {rd(K+"tree.txt").split()[1]}
   Register after the change: {sha(K+"built/TOPIC_COMPLETION_REGISTER_2026-11-04.md")}

2. WHAT CHANGES (A13's entry and the register's revision history only)
- Status: CLOSED, on 2026-12-23, by the closure commit, with A13-01 to A13-06 and the records KE-19, BK-10 and RV-16 still visible and
  carried forward; closing resolves none of them. It names your verification of 4aca1633, and says that the closure is complete when
  you have verified the pushed closure commit and that A14 may start only after that. The earlier history stays; two sentences that
  the closure makes out of date (the closure to come; the approval of the previous version's commit) are brought up to date.
- Publication reference: the approved record at commit 4aca1633, verified by ChatGPT.
- Closure date: 2026-12-23, with everything that stays open named: the six entries, the three records, the STUDY's 10 UNKNOWN items that
  these records hold, the 14 Phase 2 considerations (carried forward, not approved) and Part D of the record.
- Revision history: the 160th version is added; the earlier text is unchanged.
Not changed: every other topic and file; every finding, result, owner, treatment, issue status and count. The RECONCILED TOPIC RECORD's
section 23 stays as approved: it gives the position at the approval, and this register holds the topic's status, as for A12.

3. CHECKS ON THE EXACT TREE
- Project validator: 95 checks, PASS, 0 failed. Identifier scan: 0 findings.
- Commit, push and post-push checks rehearsed on a throwaway local copy: K0 to K9 and F0 to F6, all PASS.
- Claude's check of the change (it does not use the builder's code):
{chk}

4. COMMIT MESSAGE (verbatim, between the lines; sha256 {sha(K+M)})
{line}
{rd(K+M)}
{line}
"Reviewed by ChatGPT (PASS); Rama's go-ahead given" becomes true only with your PASS and Rama's approval; without both, no commit is made.

5. ANSWER ASKED FOR
PASS or NOT PASS for the closure diff and the commit message, with every REQUIRED and MINOR point in one reply.
After PASS and Rama's approval, Claude commits exactly this diff, pushes main, checks it from a fresh clone and sends the post-push
report for your PUSH VERIFIED. Then your Sources are refreshed. A14 does not start before that PUSH VERIFIED.
END
"""
assert not re.search(r"/(home|tmp|mnt)/",t)
Q="A13_CLOSURE_COMMIT_REVIEW_REQUEST_2026-12-23.txt"
open(O+Q,"w",encoding="utf-8").write(t); shutil.copy(K+D,O+D); print(sha(O+Q)[:8],t.count("\n"),max(map(len,t.split("\n"))))
