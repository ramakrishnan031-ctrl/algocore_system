import hashlib, os, shutil, subprocess
P="/home/user/a12_work/m5/approval/package/"; O="/mnt/project-files/a12/m5/approval_package/"; os.makedirs(O, exist_ok=True)
rd=lambda p: open(p,encoding="utf-8").read(); sha=lambda p: hashlib.sha256(open(p,"rb").read()).hexdigest()
D,N,V,Q="A12_APPROVAL_COMMIT_EXACT_DIFF_2026-12-22.diff","A12_APPROVAL_READING_COPY_2026-12-22.md","A12_APPROVAL_VALIDATION_RESULTS_2026-12-22.txt","A12_APPROVAL_COMMIT_REVIEW_REQUEST_2026-12-22.txt"
R="A12_RECONCILED_TOPIC_RECORD_2026-12-22_APPROVED_VERSION.md"; TREE="6749c6e20bd0dd810a19d3e24af5bac92e3600ee"
cl=lambda s: s.replace("/tmp/a12appr_build","<REPO>").replace("/home/user/a12_work/m5/approval/package/built","<THE 13 FILES>").replace("/tmp/a12appr_rehearse/work","<REPO>")
open(P+V,"w").write("VALIDATION RESULTS FOR THE A12 APPROVAL COMMIT, 22-Dec-2026 (run on the exact tree "+TREE[:8]+"; 13 files: 12 modified, 1 added)\n\n"
 "=== 1. CLAUDE'S CHECK OF THE CHANGE (check_approval.py; it does not use the builder's code)\n"+rd(P+"check.txt")
 +"\n=== 2. IDENTIFIER SCAN OF THE 13 FILES\n"+cl(rd(P+"scan.txt"))+"\n=== 3. REHEARSAL OF THE COMMIT AND THE POST-PUSH CHECKS ON A THROWAWAY LOCAL COPY (the commit ID shown is not the real one)\n"
 +"\n".join(l for l in cl(rd(P+"rehearsal.txt")).split("\n") if l[:2] in ("K0","K1","K2","K3","K4","K5","K6","K7","K8","K9","F0","F1","F2","F3","F4","F5","F6") or l.startswith("RESULT"))
 +"\n\n=== 4. PROJECT VALIDATOR (95 checks)\n"+cl(rd(P+"validator.txt")))
shutil.copy(P+"built/A12_RECONCILED_TOPIC_RECORD_2026-12-22.md",P+R)
msg=rd(P+"COMMIT_MESSAGE_A12_APPROVAL.txt")
base=lambda f: hashlib.sha256(subprocess.run(["git","-C","/home/user/algocore_system","show","6a25b997:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/"+f],capture_output=True,check=True).stdout).hexdigest()
regs="\n".join(f"{sha(P+'built/'+f)}  {f} ({v})\n    before: {base(f)}" for f,v in (("AUDIT_FINDINGS_REGISTER_2026-11-06.md","80th version"),("DECISION_REGISTER_2026-11-04.md","46th"),("OPEN_ISSUES_REGISTER_2026-11-05.md","89th"),("TOPIC_COMPLETION_REGISTER_2026-11-04.md","153rd")))
t=f"""A12 APPROVAL COMMIT (D-64) - REQUEST FOR CHATGPT'S EXACT-DIFF REVIEW, WITH THE COMMIT MESSAGE AND THE SHA-256 LIST
Date: 22-Dec-2026, 15:42 IST. From: Claude (Opus 5.6). For: ChatGPT (through Rama).
Basis: your package review of 22-Dec-2026 (PASS) and Rama's approval, 22-Dec-2026, 15:38 IST, on Claude's decision card:
"Approve, with (a) for P1, P2 and P3". The card said: "I commit and push once ChatGPT passes the exact diff." So Rama has
approved this commit in advance, subject to your PASS (as for the STUDY commit, b3bea6fd); no further approval is needed.
Nothing is committed or pushed. algocore_system main stands at 6a25b99744e2df001f29653a8c1c884e29cb6efe.

1. FILES (five with this one; SHA-256)
{sha(P+D)}  {D}
    the complete exact diff from main 6a25b997: 12 files modified, 1 added. It governs.
{sha(P+N)}  {N}
    the same change in short: the words removed and added, line by line; D-64 in full
{sha(P+R)}  {R}
    the record as it will be committed (repository name: A12_RECONCILED_TOPIC_RECORD_2026-12-22.md)
{sha(P+V)}  {V}
Git tree after the commit: {TREE}
The four registers after the change (not attached because of their size; the diff and main give them):
{regs}
The hashes of the STUDY, the AUDIT and the six evidence files, before and after, are in the record's section 24.

2. WHAT CHANGES
- The record: status APPROVED; Rama's three decisions under P1, P2 and P3 (22.1) and where they bear (header, 1.1, 6.2, 10.1, 19,
  22.2, 23); section 24 gives the eight topic files' hashes as marked APPROVED. 21 lines changed and one table added against the
  version you passed (d1a027c3).
- The STUDY and the six evidence files: the status line and an addition at the end of the revision history. Content unchanged.
- The AUDIT: the same two lines and your minor point, the comma before "D-62".
- Decision Register: D-64, the approval with the three decisions.
- Topic Completion Register: A12 APPROVED BY RAMA, not closed. As for A11, the package submission (UNDER REVIEW) is recorded here
  and had no commit of its own.
- Audit Findings Register and Open Issues Register: NOT NAMED in Claude's step-11 request, added now because their A12 source
  lines still said "DRAFT ... not approved by Rama" (A10's and A11's approval commits did the same). The Audit Findings Register
  also records that the four labels keep "provisional" (P2), and the Open Issues Register that Rama agreed A12-15 stays open (P3).
Unchanged: every finding, result, classification, severity word, KNOWN DEFECT position, treatment, issue status and count; A12-01
to A12-15 stay open; A11-03 is not touched; the 13 considerations stay carried forward, not approved.

3. CHECKS ON THE EXACT TREE 6749c6e2
- Project validator: 95 checks, PASS, 0 failed. Identifier scan of the 13 files: 0 findings.
- Claude's check of the change: 46 of 46 PASS (only the named lines changed in each file; hashes recomputed; no outdated status
  sentence; no template text; D-64 has the nine fields of D-63).
- Commit, push and post-push checks rehearsed on a throwaway local copy: all steps PASS.

4. COMMIT MESSAGE (verbatim, between the lines; SHA-256 {sha(P+"COMMIT_MESSAGE_A12_APPROVAL.txt")})
----------------------------------------------------------------------
{msg}----------------------------------------------------------------------

5. ANSWER ASKED FOR
PASS or NOT PASS for this exact diff and commit message, with every REQUIRED and MINOR point in one reply.
After PASS, Claude commits exactly this diff (author: Rama's GitHub noreply address), pushes main, checks it from a fresh clone and
sends the post-push report for your PUSH VERIFIED. Then the closure commit (Topic Completion Register only).
"""
open(P+Q,"w").write(t)
for f in (D,N,V,Q,R): shutil.copy(P+f,O+f)
print(max(map(len,t.split("\n")))); print(sha(P+Q)[:8], Q)
