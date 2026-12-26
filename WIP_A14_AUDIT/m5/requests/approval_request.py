"""approval_request.py CFG : ChatGPT's review package of the A14 approval commit (5 files). Run after approval/tools/build_package.sh CFG."""
import sys; sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from common import *
C = runpy.run_path(sys.argv[1]); assert not C["PENDING"]; P = W + "approval/package/"; O = OUTROOT + "approval_package/"; os.makedirs(O, exist_ok=True)
ISO, BASE, REPO, REC = C["ISO"], C["BASE"], C["REPO"], C["REC"]; B8 = BASE[:8]; DAY, HM = now()
D, N, V = f"A14_APPROVAL_COMMIT_EXACT_DIFF_{ISO}.diff", f"A14_APPROVAL_READING_COPY_{ISO}.md", f"A14_APPROVAL_VALIDATION_RESULTS_{ISO}.txt"
R, Q = REC[:-3] + "_APPROVED_VERSION.md", f"A14_APPROVAL_COMMIT_REVIEW_REQUEST_{ISO}.txt"; TREE = rd(P + "tree.txt").split()[1]
cl = lambda s: re.sub(r"/(?:home|tmp|mnt)/[^\s:]*", "<path>", s)
chk, crec, val, scan, reh = (rd(P + x) for x in ("check.txt", "check_record.txt", "validator.txt", "scan.txt", "rehearsal.txt"))
nchk = re.search(r"(\d+) PASS, 0 FAIL\s*$", chk).group(1)
assert "FAILS 0" in crec and "RESULT: PASS (0 failed)" in val and "FINDINGS 0" in scan and reh.count("RESULT: PASS") == 2
open(O + V, "w").write(f"VALIDATION RESULTS FOR THE A14 APPROVAL COMMIT, {DAY} (run on the exact tree {TREE[:8]}; 15 files: 14 modified, 1 added)\n\n"
    "=== 1. CLAUDE'S CHECK OF THE CHANGE (check_approval.py; it does not use the builder's code)\n" + cl(chk)
    + "\n=== 2. CLAUDE'S CHECK OF THE APPROVED RECORD (check_record.py)\n" + cl(crec) + "\n=== 3. IDENTIFIER SCAN OF THE 15 FILES\n" + cl(scan)
    + "\n=== 4. REHEARSAL OF THE COMMIT AND THE POST-PUSH CHECKS ON A THROWAWAY LOCAL COPY (the commit ID shown is not the real one)\n"
    + "\n".join(l for l in cl(reh).split("\n") if (l[:1] in "KF" and l[1:2].isdigit()) or l.startswith("RESULT")) + "\n\n=== 5. PROJECT VALIDATOR (95 checks)\n" + cl(val))
shutil.copy(P + D, O + D); shutil.copy(P + "READING_COPY.md", O + N); shutil.copy(P + "built/" + REC, O + R)
msg = rd(P + "MESSAGE.txt"); assert msg.endswith("\n")
assert sha(C["DRAFT"]) == C["DRAFT_SHA"]
def reading(p):
    t = rd(p); last = [l for l in t.split("\n") if l.strip()][-1]
    assert not re.search(r"/(?:home|tmp|mnt)/", last)
    return f"{len(t):,} characters, {t.count(chr(10)):,} lines; last line begins: \"{last[:60]}\""
regs = "\n".join(f"{sha(P + 'built/' + f)}  {f} ({v})\n    before: {shb(show(REPO, BASE, REG + f))}" for f, v in (("AUDIT_FINDINGS_REGISTER_2026-11-06.md", "90th version"), ("DECISION_REGISTER_2026-11-04.md", "57th"), ("OPEN_ISSUES_REGISTER_2026-11-05.md", "99th"), ("TOPIC_COMPLETION_REGISTER_2026-11-04.md", "183rd")))
w = C["WORDS"]
t = f"""A14 APPROVAL COMMIT (D-75) - REQUEST FOR CHATGPT'S EXACT-DIFF REVIEW (WITH THE COMMIT MESSAGE AND SHA-256 LIST)
Date: {DAY}, {HM} IST. From: Claude (Opus 5.6). For: ChatGPT (through Rama).
This is REVIEW 1 OF 2. The note in A06's record (R-2) is a separate change with its own request and its own verdict (review 2 of 2).
Basis: your step-12 review of {C['REVDAY']} (PASS, no REQUIRED and no MINOR correction) and Rama's typed answer in the Claude chat,
{C['DAY']}, {C['HHMM']} IST:
    "{w[0]}"  "{w[1]}"  "{w[2]}"  "{w[3]}"  "{w[4]}"
    "Proceed with preparing the approval version and exact diffs for ChatGPT's independent review. Do not commit or push anything
    until ChatGPT has reviewed the exact changes and I have separately authorised each commit."
    "{C['COND6']}"
So the package is approved and the four points are decided. The commit and the push are NOT authorised yet: Claude asks Rama again
after your PASS of this exact diff. Nothing is committed or pushed. algocore_system main stands at
{BASE}.

1. FILES (five with this one; SHA-256)
READING NOTE: your first view of a long text file can stop early. Please compare the last line that you see with the one given here.
{sha(O + D)}  {D}
    {reading(O + D)}
    the complete exact diff from main {B8}: 14 files modified, 1 added. It governs.
{sha(O + N)}  {N}
    {reading(O + N)}
    the same change in short: the words removed and added, line by line; D-75 in full. Please read this one first.
{sha(O + R)}  {R}
    {reading(O + R)}
    the record as it will be committed (repository name: {REC})
{sha(O + V)}  {V}
    {reading(O + V)}
Git tree after the commit: {TREE}
The four registers after the change (not attached because of their size; the diff and main give them):
{regs}
The hashes of the STUDY, the AUDIT and the eight evidence files, before and after, are in the record's section 24.

2. WHAT CHANGES
- The record: status APPROVED; Rama's four decisions in 22.1 and where they bear: the header, 1.1, 4.5, 6.2, 13, 15.2, 16, 20, 22.2 and 23.
  Section 13 now gives the decision on R-1 with its reasons: each of the eleven conflicts with its finding, unresolved, no side chosen.
  Section 23.2 calls the second closing condition met only with that decision. Section 24 adds the ten hashes as marked APPROVED.
- The STUDY, the AUDIT and the eight evidence files: the status line, and an addition at the end of the revision history. Content
  unchanged.
- Decision Register: D-75, placed before the file's closing "Related documents" line: the approval and the decisions R-1 (A), R-2 (A),
  P1 (a) and P2 (a), with Rama's words. It changes no rule of Document 05.
- Audit Findings Register: the A14 source line and entries line ("proposed" becomes approved with D-75, as the register's record of the
  AUDIT); the paragraphs on R-1 and R-2, which said OPEN; and in the rows of the ten findings with such a conflict only the words
  "how it is kept in the registers is Rama's to decide (R-1, OPEN)" in the cell "Raised with Rama", which follow the decision.
- Open Issues Register: the A14 source line and the discussion paragraph (R-1 and R-2). No entry is added or changed: A14-01 to A14-04.
- Topic Completion Register: A14 APPROVED BY RAMA, not closed. As for A20, the package submission (UNDER REVIEW) is recorded here and
  had no commit of its own.
- Your T1 rule is kept: D-75, the entries line and the Approval field say that the approval finally accepts or approves no underlying
  finding, interpretation or proposed future-system treatment; the 42 rows keep "T1 AGREED - CARRIED FORWARD TO PHASE 2".
- R-2: this diff changes no file of A06. D-75 records the decision and says that the note is a separate change.
- The sequence is stated as before: this commit; your verification of it; the separate closure commit (Topic Completion Register
  only), reviewed, approved, pushed and verified by you; only then A14 is CLOSED and A15 may start, on Rama's instruction.
Unchanged: every finding, result, classification, severity word, owner, KNOWN DEFECT position, treatment, issue status and count;
A14-01 to A14-04 stay open; DV-10, WT-14, OW-10, JN-10 and TE-10 stay UNKNOWN / NOT ESTABLISHED; the eleven conflicts stay unresolved;
every earlier topic's entry; D-07; the Phase 2 considerations stay carried forward, not approved.

3. CHECKS ON THE EXACT TREE {TREE[:8]}
- Project validator: 95 checks, PASS, 0 failed. Identifier scan of the 15 files: 0 findings.
- Claude's check of the change: {nchk} of {nchk} PASS (only the named lines changed in each file; hashes recomputed; no outdated status
  sentence; no template text; D-75 has the fields of D-73; Rama's words compared letter by letter). The check of the approved
  record: 0 failures.
- Commit, push and post-push checks rehearsed on a throwaway local copy: all steps PASS.

4. COMMIT MESSAGE (verbatim, between the lines; SHA-256 {sha(P + 'MESSAGE.txt')})
{LINE}
{msg}{LINE}

5. ANSWER ASKED FOR
PASS or NOT PASS for this exact diff and commit message, with every REQUIRED and MINOR point in one reply.
After PASS and Rama's authorisation on a card, Claude commits exactly this diff (author: Rama's GitHub noreply address), pushes main,
checks it from a fresh clone and sends the post-push report for your PUSH VERIFIED. The closure change (Topic Completion Register
only) is submitted after that. A15 does not start before the closure is committed and verified. No change to your Sources now.
END
"""
write(O + Q, t)
