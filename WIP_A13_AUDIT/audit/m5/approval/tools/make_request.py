import hashlib, os, shutil, subprocess
P="/home/user/a13_work/m5/approval/package/"; O="/mnt/project-files/a13/m5/approval_package_rev1/"; os.makedirs(O, exist_ok=True)
rd=lambda p: open(p,encoding="utf-8").read(); sha=lambda p: hashlib.sha256(open(p,"rb").read()).hexdigest()
D,N,V,Q="A13_APPROVAL_COMMIT_EXACT_DIFF_2026-12-23.diff","A13_APPROVAL_READING_COPY_2026-12-23.md","A13_APPROVAL_VALIDATION_RESULTS_2026-12-23.txt","A13_APPROVAL_COMMIT_REVIEW_REQUEST_2026-12-23.txt"
R="A13_RECONCILED_TOPIC_RECORD_2026-12-23_APPROVED_VERSION.md"; TREE=rd(P+"tree.txt").split()[1]
now=subprocess.run(["date","+%H:%M"],env={"TZ":"Asia/Kolkata","PATH":"/bin:/usr/bin"},capture_output=True,text=True).stdout.strip()
v1=lambda f: f[:f.rindex(".")]+"_REV1"+f[f.rindex("."):]
cl=lambda s: s.replace("/tmp/a13appr_build","<REPO>").replace("/home/user/a13_work/m5/approval/package/built","<THE 13 FILES>").replace("/tmp/a13appr_rehearse/work","<REPO>")
nchk=rd(P+"check.txt").strip().split("\n")[-1]; assert nchk=="50 PASS, 0 FAIL" and "RESULT: PASS (0 failed)" in rd(P+"validator.txt") and "FINDINGS 0" in rd(P+"scan.txt") and rd(P+"rehearsal.txt").count("RESULT: PASS")==2 and "FAILS 0" in rd(P+"check_record.txt")
open(P+V,"w").write("VALIDATION RESULTS FOR THE A13 APPROVAL COMMIT, REVISION 1, 23-Dec-2026 (run on the exact tree "+TREE[:8]+"; 13 files: 12 modified, 1 added)\n\n"
 "=== 1. CLAUDE'S CHECK OF THE CHANGE (check_approval.py; it does not use the builder's code)\n"+rd(P+"check.txt")
 +"\n=== 2. CLAUDE'S CHECK OF THE APPROVED RECORD (check_record.py)\n"+rd(P+"check_record.txt")
 +"\n=== 3. IDENTIFIER SCAN OF THE 13 FILES\n"+cl(rd(P+"scan.txt"))+"\n=== 4. REHEARSAL OF THE COMMIT AND THE POST-PUSH CHECKS ON A THROWAWAY LOCAL COPY (the commit ID shown is not the real one)\n"
 +"\n".join(l for l in cl(rd(P+"rehearsal.txt")).split("\n") if (l[:1] in "KF" and l[1:2].isdigit()) or l.startswith("RESULT"))
 +"\n\n=== 5. PROJECT VALIDATOR (95 checks)\n"+cl(rd(P+"validator.txt")))
shutil.copy(P+"built/A13_RECONCILED_TOPIC_RECORD_2026-12-23.md",P+R)
msg=rd(P+"COMMIT_MESSAGE_A13_APPROVAL.txt")
base=lambda f: hashlib.sha256(subprocess.run(["git","-C","/home/user/algocore_system","show","0feddade:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/"+f],capture_output=True,check=True).stdout).hexdigest()
regs="\n".join(f"{sha(P+'built/'+f)}  {f} ({v})\n    before: {base(f)}" for f,v in (("AUDIT_FINDINGS_REGISTER_2026-11-06.md","82nd version"),("DECISION_REGISTER_2026-11-04.md","48th"),("OPEN_ISSUES_REGISTER_2026-11-05.md","91st"),("TOPIC_COMPLETION_REGISTER_2026-11-04.md","159th")))
t=f"""A13 APPROVAL COMMIT (D-66) - REQUEST FOR CHATGPT'S EXACT-DIFF REVIEW, REVISION 1 (WITH THE COMMIT MESSAGE AND SHA-256 LIST)
Date: 23-Dec-2026, {now} IST. From: Claude (Opus 5.6). For: ChatGPT (through Rama).
This replaces the first package (exact diff 8354e7e3), which you reviewed as NOT PASS with one required correction.

0. YOUR REQUIRED CORRECTION: DONE
You were right: the text ran the approval commit's verification and the closure together. D-66's Status field and the commit message
now give your sequence: this commit; your verification of it; the separate closure commit (Topic Completion Register only), reviewed
and approved as required, committed, pushed and verified by you; only then A13 is CLOSED and A14 may start.
The same short wording stood in four more places of this diff, which your reply did not name. They are corrected in the same way, so
that the files agree with each other:
- D-66, "Exact decision";
- the RECONCILED TOPIC RECORD, the first line of section 23;
- the Topic Completion Register, A13's Status field and the entry for the 159th version.
Nothing else changed against the first package: a comparison of the two exact diffs shows only D-66's Status field and these four
places, besides the commit message. A13 stays "APPROVED BY RAMA" and "Not closed". Older entries for A02 to A12 with the same short wording are history and are not touched.

Basis: your package review of 23-Dec-2026 (PASS) and Rama's approval in the Claude chat, 23-Dec-2026, 09:54 IST, in answer to Claude's
decision card: "Option A — Approve with (a) for both P1 and P2." The card's option said: "I commit and push the approval once ChatGPT
passes the exact changes." So Rama has approved this commit in advance, subject to your PASS (as for A12); no further approval is
needed. Nothing is committed or pushed. algocore_system main stands at 0feddade8b6707a0acc054424549c3f8cc2d2589.

1. FILES (five with this one; SHA-256)
{sha(P+D)}  {v1(D)}
    the complete exact diff from main 0feddade: 12 files modified, 1 added. It governs.
{sha(P+N)}  {v1(N)}
    the same change in short: the words removed and added, line by line; D-66 in full
{sha(P+R)}  {v1(R)}
    the record as it will be committed (repository name: A13_RECONCILED_TOPIC_RECORD_2026-12-23.md)
{sha(P+V)}  {v1(V)}
Git tree after the commit: {TREE}
The four registers after the change (not attached because of their size; the diff and main give them):
{regs}
The hashes of the STUDY, the AUDIT and the six evidence files, before and after, are in the record's section 24.

2. WHAT CHANGES
- The record: status APPROVED; Rama's two decisions under P1 and P2 (22.1) and where they bear (header, 1.1, 6.2, 22.2, 23); section
  24 gives the eight topic files' hashes as marked APPROVED. 17 lines changed and one table added against the version you passed
  (f01db6bd).
- The STUDY, the AUDIT and the six evidence files: the status line, and an addition at the end of the revision history. Content
  unchanged.
- Decision Register: D-66, the approval with the two decisions, placed before the file's closing "Related documents" line.
- Topic Completion Register: A13 APPROVED BY RAMA, not closed. As for A12, the package submission (UNDER REVIEW) is recorded here and
  had no commit of its own.
- Audit Findings Register and Open Issues Register: the A13 source lines, which still said "DRAFT ... not approved by Rama", and the
  Audit Findings Register's entries line ("proposed" becomes approved with D-66). The step-11 request announced other registers
  "only where the approval needs it"; this is that need.
Unchanged: every finding, result, classification, severity word, owner, KNOWN DEFECT position, treatment, issue status and count;
A13-01 to A13-06 stay open; KE-19, BK-10 and RV-16 stay UNKNOWN / NOT ESTABLISHED; A11-04, A12-05 and A12-07 are not touched; the
Phase 2 considerations stay carried forward, not approved.

3. CHECKS ON THE EXACT TREE {TREE[:8]}
- Project validator: 95 checks, PASS, 0 failed. Identifier scan of the 13 files: 0 findings.
- Claude's check of the change: 50 of 50 PASS (three checks are new and cover this correction; only the named lines changed in
  each file; hashes recomputed; no outdated status sentence; no template text; D-66 has the fields of D-64).
  The check of the approved record: 0 failures.
- Claude read every changed word in the reading copy, and compared it with the first one.
- Commit, push and post-push checks rehearsed on a throwaway local copy: all steps PASS.

4. COMMIT MESSAGE (verbatim, between the lines; SHA-256 {sha(P+"COMMIT_MESSAGE_A13_APPROVAL.txt")})
----------------------------------------------------------------------
{msg}----------------------------------------------------------------------

5. ANSWER ASKED FOR
PASS or NOT PASS for this exact diff and commit message, with every REQUIRED and MINOR point in one reply.
After PASS, Claude commits exactly this diff (author: Rama's GitHub noreply address), pushes main, checks it from a fresh clone and
sends the post-push report for your PUSH VERIFIED. The closure change (Topic Completion Register only) is submitted after that, in
your order. For A12 the report and the proposed closure diff came in one delivery, and the closure was committed only after PUSH
VERIFIED; if you want that again to save a round, please say so in your reply. A14 does not start before the closure is committed
and verified.
"""
open(P+Q,"w").write(t)
for f in (D,N,V,Q,R): shutil.copy(P+f,O+v1(f))
print(max(map(len,t.split("\n")))); print(sha(P+Q)[:8], v1(Q))
