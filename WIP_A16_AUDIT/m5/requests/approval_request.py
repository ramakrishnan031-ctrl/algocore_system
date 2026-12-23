"""approval_request.py CFG : ChatGPT's review package of the A16 approval commit (5 files). Run after approval/tools/build_package.sh CFG."""
import sys; sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from common import *
C = runpy.run_path(sys.argv[1]); P = W + "approval/package/"; O = OUTROOT + "approval_package/"; os.makedirs(O, exist_ok=True)
ISO, BASE, REPO, REC = C["ISO"], C["BASE"], C["REPO"], C["REC"]; B8 = BASE[:8]; DAY, HM = now()
D, N, V = f"A16_APPROVAL_COMMIT_EXACT_DIFF_{ISO}.diff", f"A16_APPROVAL_READING_COPY_{ISO}.md", f"A16_APPROVAL_VALIDATION_RESULTS_{ISO}.txt"
R, Q = REC[:-3] + "_APPROVED_VERSION.md", f"A16_APPROVAL_COMMIT_REVIEW_REQUEST_{ISO}.txt"; TREE = rd(P + "tree.txt").split()[1]
cl = lambda s: re.sub(r"/(?:home|tmp|mnt)/[^\s:]*", "<path>", s)
chk, crec, val, scan, reh = (rd(P + x) for x in ("check.txt", "check_record.txt", "validator.txt", "scan.txt", "rehearsal.txt"))
nchk = re.search(r"(\d+) PASS, 0 FAIL\s*$", chk).group(1)
assert "FAILS 0" in crec and "RESULT: PASS (0 failed)" in val and "FINDINGS 0" in scan and reh.count("RESULT: PASS") == 2
open(O + V, "w").write(f"VALIDATION RESULTS FOR THE A16 APPROVAL COMMIT, {DAY} (run on the exact tree {TREE[:8]}; 13 files: 12 modified, 1 added)\n\n"
    "=== 1. CLAUDE'S CHECK OF THE CHANGE (check_approval.py; it does not use the builder's code)\n" + cl(chk)
    + "\n=== 2. CLAUDE'S CHECK OF THE APPROVED RECORD (check_record.py)\n" + cl(crec) + "\n=== 3. IDENTIFIER SCAN OF THE 13 FILES\n" + cl(scan)
    + "\n=== 4. REHEARSAL OF THE COMMIT AND THE POST-PUSH CHECKS ON A THROWAWAY LOCAL COPY (the commit ID shown is not the real one)\n"
    + "\n".join(l for l in cl(reh).split("\n") if (l[:1] in "KF" and l[1:2].isdigit()) or l.startswith("RESULT")) + "\n\n=== 5. PROJECT VALIDATOR (95 checks)\n" + cl(val))
shutil.copy(P + D, O + D); shutil.copy(P + "READING_COPY.md", O + N); shutil.copy(P + "built/" + REC, O + R)
msg = rd(P + "MESSAGE.txt"); assert msg.endswith("\n")
old, new = rd(C["DRAFT"]).split("\n"), rd(P + "built/" + REC).split("\n"); assert sha(C["DRAFT"]) == C["DRAFT_SHA"]
import difflib; dl = [l for l in difflib.ndiff(old, new) if l[:2] in ("- ", "+ ")]; nm = sum(l[:2] == "- " for l in dl); na = sum(l[:2] == "+ " for l in dl)
regs = "\n".join(f"{sha(P + 'built/' + f)}  {f} ({v})\n    before: {shb(show(REPO, BASE, REG + f))}" for f, v in (("AUDIT_FINDINGS_REGISTER_2026-11-06.md", "84th version"), ("DECISION_REGISTER_2026-11-04.md", "51st"), ("OPEN_ISSUES_REGISTER_2026-11-05.md", "93rd"), ("TOPIC_COMPLETION_REGISTER_2026-11-04.md", "165th")))
t = f"""A16 APPROVAL COMMIT (D-69) - REQUEST FOR CHATGPT'S EXACT-DIFF REVIEW (WITH THE COMMIT MESSAGE AND SHA-256 LIST)
Date: {DAY}, {HM} IST. From: Claude (Opus 5.6). For: ChatGPT (through Rama).
Basis: your final package review of {C['REVDAY']} (PASS, no correction; Rama sent me the picture of your result, not the .txt file: if that
file holds a condition that the picture does not show, please repeat it here) and Rama's approval in the Claude chat, {C['DAY']},
{C['HHMM']} IST, on Claude's decision card "{C['CARDQ']}":
    "{C['WORDS']}"
The text of that option was: "{C['OPT1'][:C['OPT1'].index('I commit')].strip()}
    {C['OPT1'][C['OPT1'].index('I commit'):]}"
The option said that Claude commits and pushes the approval once you pass the exact changes. So Rama has approved this commit in
advance, subject to your PASS (as for A12 and A13); no further approval is needed. Nothing is committed or pushed.
algocore_system main stands at {BASE}.

1. FILES (five with this one; SHA-256)
{sha(O + D)}  {D}
    the complete exact diff from main {B8}: 12 files modified, 1 added. It governs.
{sha(O + N)}  {N}
    the same change in short: the words removed and added, line by line; D-69 in full
{sha(O + R)}  {R}
    the record as it will be committed (repository name: {REC})
{sha(O + V)}  {V}
Git tree after the commit: {TREE}
The four registers after the change (not attached because of their size; the diff and main give them):
{regs}
The hashes of the STUDY, the AUDIT and the six evidence files, before and after, are in the record's section 24.

2. WHAT CHANGES
- The record: status APPROVED; Rama's three decisions under P1, P2 and P3 (22.1) and where they bear (header, 1.1, 6.2, 22.2, 23); section
  24 gives the eight topic files' hashes as marked APPROVED. Against the version you passed ({C['DRAFT_SHA'][:8]}): {nm} lines
  replaced by {na}.
- The STUDY and the six evidence files: the status line, and an addition at the end of the revision history. Content unchanged.
- The AUDIT: the same two lines, on Revision 1 exactly as you passed it (e8988673). Because Revision 1 was not committed before, the
  diff also shows its changes against main: lines 917, 1127 and 1282, the point added to 13.2, and section 13.4.
- Decision Register: D-69, the approval with the three decisions, placed before the file's closing "Related documents" line.
- Topic Completion Register: A16 APPROVED BY RAMA, not closed. As for A13, the package submission (UNDER REVIEW) is recorded here and
  had no commit of its own.
- Audit Findings Register and Open Issues Register: the A16 source lines, which still said "DRAFT ... not approved by Rama", and the
  Audit Findings Register's entries line ("proposed" becomes approved with D-69). In the Audit Findings Register also the one cell
  that I announced: CW-07, intended behaviour, follows the AUDIT's Revision 1 (the samples are of the e-mails only).
- The sequence is stated as you required for A13: this commit; your verification of it; the separate closure commit (Topic Completion
  Register only), reviewed, approved, pushed and verified by you; only then A16 is CLOSED and A17 may start.
Unchanged: every finding, result, classification, severity word, owner, KNOWN DEFECT position, treatment, issue status and count;
A16-01 to A16-16 stay open; SD-15 and JR-17 stay UNKNOWN / NOT ESTABLISHED; A07 IC-009 and A03 Q-20 are not touched; the Phase 2
considerations stay carried forward, not approved.

3. CHECKS ON THE EXACT TREE {TREE[:8]}
- Project validator: 95 checks, PASS, 0 failed. Identifier scan of the 13 files: 0 findings.
- Claude's check of the change: {nchk} of {nchk} PASS (only the named lines changed in each file; hashes recomputed; no outdated status
  sentence; no template text; D-69 has the fields of D-66). The check of the approved record: 0 failures.
- Commit, push and post-push checks rehearsed on a throwaway local copy: all steps PASS.

4. COMMIT MESSAGE (verbatim, between the lines; SHA-256 {sha(P + 'MESSAGE.txt')})
{LINE}
{msg}{LINE}

5. ANSWER ASKED FOR
PASS or NOT PASS for this exact diff and commit message, with every REQUIRED and MINOR point in one reply.
After PASS, Claude commits exactly this diff (author: Rama's GitHub noreply address), pushes main, checks it from a fresh clone and
sends the post-push report for your PUSH VERIFIED. The closure change (Topic Completion Register only) is submitted after that. A17
does not start before the closure is committed and verified.
END
"""
write(O + Q, t)
