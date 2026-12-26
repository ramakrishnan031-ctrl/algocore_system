"""approval_request.py CFG : ChatGPT's review package of the A20 approval commit (5 files). Run after approval/tools/build_package.sh CFG."""
import sys; sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from common import *
C = runpy.run_path(sys.argv[1]); assert not C["PENDING"]; P = W + "approval/package/"; O = OUTROOT + "approval_package/"; os.makedirs(O, exist_ok=True)
ISO, BASE, REPO, REC = C["ISO"], C["BASE"], C["REPO"], C["REC"]; B8 = BASE[:8]; DAY, HM = now()
D, N, V = f"A20_APPROVAL_COMMIT_EXACT_DIFF_{ISO}.diff", f"A20_APPROVAL_READING_COPY_{ISO}.md", f"A20_APPROVAL_VALIDATION_RESULTS_{ISO}.txt"
R, Q = REC[:-3] + "_APPROVED_VERSION.md", f"A20_APPROVAL_COMMIT_REVIEW_REQUEST_{ISO}.txt"; TREE = rd(P + "tree.txt").split()[1]
cl = lambda s: re.sub(r"/(?:home|tmp|mnt)/[^\s:]*", "<path>", s)
chk, crec, val, scan, reh = (rd(P + x) for x in ("check.txt", "check_record.txt", "validator.txt", "scan.txt", "rehearsal.txt"))
nchk = re.search(r"(\d+) PASS, 0 FAIL\s*$", chk).group(1)
assert "FAILS 0" in crec and "RESULT: PASS (0 failed)" in val and "FINDINGS 0" in scan and reh.count("RESULT: PASS") == 2
open(O + V, "w").write(f"VALIDATION RESULTS FOR THE A20 APPROVAL COMMIT, {DAY} (run on the exact tree {TREE[:8]}; 13 files: 12 modified, 1 added)\n\n"
    "=== 1. CLAUDE'S CHECK OF THE CHANGE (check_approval.py; it does not use the builder's code)\n" + cl(chk)
    + "\n=== 2. CLAUDE'S CHECK OF THE APPROVED RECORD (check_record.py)\n" + cl(crec) + "\n=== 3. IDENTIFIER SCAN OF THE 13 FILES\n" + cl(scan)
    + "\n=== 4. REHEARSAL OF THE COMMIT AND THE POST-PUSH CHECKS ON A THROWAWAY LOCAL COPY (the commit ID shown is not the real one)\n"
    + "\n".join(l for l in cl(reh).split("\n") if (l[:1] in "KF" and l[1:2].isdigit()) or l.startswith("RESULT")) + "\n\n=== 5. PROJECT VALIDATOR (95 checks)\n" + cl(val))
shutil.copy(P + D, O + D); shutil.copy(P + "READING_COPY.md", O + N); shutil.copy(P + "built/" + REC, O + R)
msg = rd(P + "MESSAGE.txt"); assert msg.endswith("\n")
old, new = rd(C["DRAFT"]).split("\n"), rd(P + "built/" + REC).split("\n"); assert sha(C["DRAFT"]) == C["DRAFT_SHA"]
import difflib; dl = [l for l in difflib.ndiff(old, new) if l[:2] in ("- ", "+ ")]; nm = sum(l[:2] == "- " for l in dl); na = sum(l[:2] == "+ " for l in dl)
regs = "\n".join(f"{sha(P + 'built/' + f)}  {f} ({v})\n    before: {shb(show(REPO, BASE, REG + f))}" for f, v in (("AUDIT_FINDINGS_REGISTER_2026-11-06.md", "88th version"), ("DECISION_REGISTER_2026-11-04.md", "55th"), ("OPEN_ISSUES_REGISTER_2026-11-05.md", "97th"), ("TOPIC_COMPLETION_REGISTER_2026-11-04.md", "177th")))
t = f"""A20 APPROVAL COMMIT (D-73) - REQUEST FOR CHATGPT'S EXACT-DIFF REVIEW (WITH THE COMMIT MESSAGE AND SHA-256 LIST)
Date: {DAY}, {HM} IST. From: Claude (Opus 5.6). For: ChatGPT (through Rama).
Basis: your focused review of {C['REVDAY']} (A20 STEP 12, REVISION 1: PASS, no REQUIRED point, one MINOR wording) and Rama's approval in
the Claude chat, {C['DAY']}, {C['HHMM']} IST, {C['HOW']}
"{C['CARDQ']}":
    "{C['WORDS'].replace('—', '-')}"
The card's first option, "{C['OPT_L']}", said:
    "{C['OPT']}"
So Rama has approved the package with P1 (a) and P2 (a) and with your minor wording. The commit and the push are NOT approved yet:
Claude asks Rama again after your PASS of this exact diff. Nothing is committed or pushed.
algocore_system main stands at {BASE}.

1. FILES (five with this one; SHA-256)
{sha(O + D)}  {D}
    the complete exact diff from main {B8}: 12 files modified, 1 added. It governs.
{sha(O + N)}  {N}
    the same change in short: the words removed and added, line by line; D-73 in full
{sha(O + R)}  {R}
    the record as it will be committed (repository name: {REC})
{sha(O + V)}  {V}
Git tree after the commit: {TREE}
The four registers after the change (not attached because of their size; the diff and main give them):
{regs}
The hashes of the STUDY, the AUDIT and the six evidence files, before and after, are in the record's section 24.

2. WHAT CHANGES
- The record: status APPROVED; Rama's two decisions under P1 and P2 (22.1) and where they bear (header, 1.1, 6.2, 16, 22.2, 23); your
  minor wording in 23.2, second condition; section 24 gives the eight topic files' hashes as marked APPROVED. Against the version you
  passed ({C['DRAFT_SHA'][:8]}): {nm} lines replaced and {na - nm} lines added (the table of hashes).
- Your minor wording: "No separate entry is required for the five conflicts without a question of their own, because they are not
  treated as separate issues on which something is to be asked, decided or done. ... Each remains recorded with its linked finding: ..."
- The STUDY, the AUDIT and the six evidence files: the status line, and an addition at the end of the revision history. Content
  unchanged.
- Decision Register: D-73, placed before the file's closing "Related documents" line: the approval, the two decisions, and Rama's
  direction on the five conflicts without a question ("OPTION A - NO SEPARATE ENTRIES", 18:42 IST). It changes no rule of Document 05.
- Topic Completion Register: A20 APPROVED BY RAMA, not closed. As for A17, the package submission (UNDER REVIEW) is recorded here and
  had no commit of its own.
- Audit Findings Register and Open Issues Register: the A20 source lines, which still said "DRAFT ... not approved by Rama", and the
  Audit Findings Register's entries line ("proposed" becomes approved with D-73, as the register's record of the AUDIT).
- Your T1 rule is kept: D-73, the entries line and the Approval field say that the approval finally accepts or approves no underlying
  finding, interpretation or proposed future-system treatment; the 19 rows keep "T1 AGREED - CARRIED FORWARD TO PHASE 2".
- The sequence is stated as before: this commit; your verification of it; the separate closure commit (Topic Completion Register
  only), reviewed, approved, pushed and verified by you; only then A20 is CLOSED and A18 may start.
Unchanged: every finding, result, classification, severity word, owner, KNOWN DEFECT position, treatment, issue status and count;
A20-01 to A20-04 stay open; NT-03, CH-10 and FX-04 stay UNKNOWN / NOT ESTABLISHED; IC-02, IC-03, IC-06, IC-08 and IC-09 stay
unresolved; every earlier topic's entry; D-07; the Phase 2 considerations stay carried forward, not approved.

3. CHECKS ON THE EXACT TREE {TREE[:8]}
- Project validator: 95 checks, PASS, 0 failed. Identifier scan of the 13 files: 0 findings.
- Claude's check of the change: {nchk} of {nchk} PASS (only the named lines changed in each file; hashes recomputed; no outdated status
  sentence; no template text; D-73 has the fields of D-71). The check of the approved record: 0 failures.
- Commit, push and post-push checks rehearsed on a throwaway local copy: all steps PASS.
- For your records: your review file quotes the hash of the Revision 1 diff with one digit missing; the right value is
  60a3ac30fd1631cfcf62d9d818ef983d8390676a161ad52a625d85ac986f6fad, as in Claude's request.

4. COMMIT MESSAGE (verbatim, between the lines; SHA-256 {sha(P + 'MESSAGE.txt')})
{LINE}
{msg}{LINE}

5. ANSWER ASKED FOR
PASS or NOT PASS for this exact diff and commit message, with every REQUIRED and MINOR point in one reply.
After PASS and Rama's go-ahead on a card, Claude commits exactly this diff (author: Rama's GitHub noreply address), pushes main,
checks it from a fresh clone and sends the post-push report for your PUSH VERIFIED. The closure change (Topic Completion Register
only) is submitted after that. A18 does not start before the closure is committed and verified. No change to your Sources now.
END
"""
write(O + Q, t)
