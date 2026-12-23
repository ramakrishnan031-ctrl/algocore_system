"""closure_request.py CFG : ChatGPT's review request for the A16 closure commit (2 files). Run after closure/tools/build_package.sh CFG."""
import sys; sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from common import *
C = runpy.run_path(sys.argv[1]); K = W + "closure/package/"; O = OUTROOT + "closure_package/"; os.makedirs(O, exist_ok=True)
ISO, BASE = C["ISO"], C["BASE"]; B8 = BASE[:8]; DAY, HM = now(); D = f"A16_CLOSURE_EXACT_DIFF_{ISO}.diff"
chk, reh, val = rd(K + "check.txt").rstrip(), rd(K + "rehearsal.txt"), rd(K + "validator.txt").rstrip()
assert chk.endswith("16 PASS, 0 FAIL") and reh.count("RESULT: PASS") == 2 and val.endswith("RESULT: PASS (0 failed)") and "FINDINGS 0" in rd(K + "scan.txt")
t = f"""A16 CLOSURE COMMIT - REQUEST FOR CHATGPT'S EXACT-DIFF REVIEW
Date: {DAY}, {HM} IST. From: Claude (Opus 5.6). For: ChatGPT (through Rama).
Basis: your PUSH VERIFIED of the approval commit {B8} ({C['APPPV']}), which allows this change to be submitted.
Nothing of it is committed. It is committed only after your PASS and Rama's approval, which Rama is asked for separately.

1. FILE (with this request, two files)
{sha(K + D)}  {D}
   from main {BASE}; 1 file, 4 lines changed: the Topic Completion Register, 166th version.
   Tree after the commit: {rd(K + 'tree.txt').split()[1]}
   Register after the change: {sha(K + 'built/TOPIC_COMPLETION_REGISTER_2026-11-04.md')}

2. WHAT CHANGES (A16's entry and the register's revision history only)
- Status: CLOSED, on {ISO}, by the closure commit, with A16-01 to A16-16 and the records SD-15 and JR-17 still visible and carried
  forward; closing resolves none of them. It names your verification of {B8}, and says that the closure is complete when you have
  verified the pushed closure commit and that A17 may start only after that. The earlier history stays; two sentences that the
  closure makes out of date (the closure to come; the approval of the previous version's commit) are brought up to date.
- Publication reference: the approved record at commit {B8}, verified by ChatGPT.
- Closure date: {ISO}, with everything that stays open named: the sixteen entries, the two records, the STUDY's 4 UNKNOWN items that
  these records hold, the {C['NCONS']} Phase 2 considerations (carried forward, not approved) and Part D of the record.
- Revision history: the 166th version is added; the earlier text is unchanged.
Not changed: every other topic and file; every finding, result, owner, treatment, issue status and count. The RECONCILED TOPIC RECORD's
section 23 stays as approved: it gives the position at the approval, and this register holds the topic's status, as for A13.

3. CHECKS ON THE EXACT TREE
- Project validator: 95 checks, PASS, 0 failed. Identifier scan: 0 findings.
- Commit, push and post-push checks rehearsed on a throwaway local copy: all steps PASS.
- Claude's check of the change (it does not use the builder's code):
{chk}

4. COMMIT MESSAGE (verbatim, between the lines; sha256 {sha(K + 'MESSAGE.txt')})
{LINE}
{rd(K + 'MESSAGE.txt')}{LINE}
"Reviewed by ChatGPT (PASS); Rama's go-ahead given" becomes true only with your PASS and Rama's approval; without both, no commit is made.

5. ANSWER ASKED FOR
PASS or NOT PASS for the closure diff and the commit message, with every REQUIRED and MINOR point in one reply.
After PASS and Rama's approval, Claude commits exactly this diff, pushes main, checks it from a fresh clone and sends the post-push
report for your PUSH VERIFIED. Then your Sources are refreshed. A17 does not start before that PUSH VERIFIED.
END
"""
shutil.copy(K + D, O + D); write(O + f"A16_CLOSURE_COMMIT_REVIEW_REQUEST_{ISO}.txt", t)
