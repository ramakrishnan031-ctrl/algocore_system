import re, sys, hashlib
P="/home/user/a12_work/registers/commit/package/"; O=sys.argv[1]+"/"; HM=sys.argv[2]
AF,OF="AUDIT_FINDINGS_REGISTER_2026-11-06.md","OPEN_ISSUES_REGISTER_2026-11-05.md"
rd=lambda p: open(p,encoding="utf-8").read()
sha=lambda p: hashlib.sha256(open(p,"rb").read()).hexdigest()
D="A12_REGISTERS_COMMIT_EXACT_DIFF_2026-12-22.diff"; N="A12_REGISTERS_NEW_TEXT_READING_COPY_2026-12-22.md"; V="A12_REGISTERS_VALIDATION_RESULTS_2026-12-22.txt"; Q="A12_REGISTERS_COMMIT_REVIEW_REQUEST_2026-12-22.txt"
open(O+D,"w",encoding="utf-8").write(rd(P+D))
out=["# READING COPY OF THE NEW TEXT (not a repository file)","","The same new text as in the exact diff, without the long revision-history lines, each part with its place. The exact diff governs.",""]
d=rd(P+D)
for f,tag in ((AF,"Seventy-ninth version"),(OF,"Eighty-eighth version")):
    b,n=rd(P+"base/"+f).split("\n"),rd(P+"built/"+f).split("\n")
    k=next(i for i,l in enumerate(b) if l.startswith("**Revision history:**"))
    add=n[k][len(b[k]):]; assert add.startswith(" "+tag)
    out+=["---","",f"## FILE: {f}","",f"**Line {k+1}, revision history.** Before, it ends: \"(…) {b[k][-160:]}\" Added at its end:","",add.strip(),"",
          f"**After the file's last line** (line {len(b)-1}: \"{b[-2][:150]}{' (…)' if len(b[-2])>150 else ''}\") **an empty line and this new section are added, to the end of the file:**",""]
    sec=n[len(b):-1]; assert all(("+"+l) in d for l in sec); out+=sec+[""]
open(O+N,"w",encoding="utf-8").write("\n".join(out))
cl=lambda s: s.replace("/tmp/a12reg_build","<REPO>")
open(O+V,"w",encoding="utf-8").write("VALIDATION RESULTS FOR THE A12 REGISTER CHANGE, 22-Dec-2026 (run on the exact tree 06f4dd79)\n\n=== 1. CLAUDE'S CHECK OF THE CHANGE (check_registers.py; it does not use the builder's code)\n"
  +rd(P+"check_registers.txt")+"\n=== 2. IDENTIFIER SCAN OF THE REGISTER FOLDER\n"+cl(rd(P+"scan_registers.txt"))+"\n=== 3. PROJECT VALIDATOR (95 checks)\n"+cl(rd(P+"validator.txt")))
msg=rd(P+"COMMIT_MESSAGE_A12_REGISTERS.txt")
RB="/mnt/project-files/a12/issue_sheet/readback/A12_READBACK_OF_ANSWERS_FOR_RAMA_2026-12-22.txt"
req=f"""A12 STEP 8 REGISTER COMMIT - REQUEST FOR CHATGPT'S EXACT-DIFF REVIEW, WITH THE COMMIT MESSAGE AND THE SHA-256 LIST
Date: 22-Dec-2026, {HM} IST. From: Claude. For: ChatGPT (through Rama).
Follows CHATGPT_A12_READBACK_REVIEW_2026-12-22.txt, section 5. Rama confirmed the read-back in the Claude chat on
22-Dec-2026, 14:43 IST: "Confirmed as written". Nothing is committed or pushed; algocore_system main stands at
b5fb9a179d9a4831173d4596986696189d006d2d.

1. FILES (four with this one; SHA-256)
{sha(O+D)}  {D}
    the complete exact diff from main b5fb9a17: 2 files modified; 388 new lines, and the revision-history line of each file replaced
{sha(O+N)}  {N}
    the same new text without the two long revision-history lines, with its place in each file; easier to read
{sha(O+V)}  {V}
Not attached, because of their size (the diff and main give them):
{sha(P+'base/'+AF)}  AUDIT_FINDINGS_REGISTER_2026-11-06.md before (main b5fb9a17)
{sha(P+'built/'+AF)}  the same, after
{sha(P+'base/'+OF)}  OPEN_ISSUES_REGISTER_2026-11-05.md before (main b5fb9a17)
{sha(P+'built/'+OF)}  the same, after
Git tree after the commit: 06f4dd79f0e3838f53d753e7bf2b497b91c67792
Read-back that Rama confirmed: {sha(RB)[:16]}...

2. AUDIT FINDINGS REGISTER (seventy-ninth version)
- One sentence added to the revision history; one new section, A12, at the end of the file. No other line changes.
- 97 rows, in the AUDIT's order. 92 ISSUE rows AGREED: T1 for 87 (TG1 to TG13), T2 for 5 (TG14). 5 UNKNOWN / NOT
  ESTABLISHED rows without treatment (AM-10, AM-12, EQ-22, AR-24, EJ-13).
- Every field cell is the AUDIT's own text with its AUDIT line at b5fb9a17. 503 cells are in full; 79 long
  intended-behaviour or actual-behaviour cells give the opening, marked "(...)", as in the A11 section.
- "A12 treatment decisions" holds Rama's words, the 14 groups and your 14 recommendations word for word: 13 marked
  CARRIED FORWARD - NOT APPROVED; TG14's only as the ground of T2, with no Phase 2 consideration. Claude's
  recommendations are not recorded as Rama's.

3. OPEN ISSUES REGISTER (eighty-eighth version)
- One sentence added to the revision history; one new section, A12, at the end of the file. No other line changes, so
  A11-03 and every earlier entry stay as they are.
- A12-01 to A12-05: Q-01 to Q-05, OPEN FOR RAMA. A12-06 to A12-14: KD-1 to KD-9, both readings kept, none chosen.
- A12-15: the AUDIT's OPEN QUESTION in EJ-07.

4. YOUR BOUNDARIES OF THE READ-BACK REVIEW, AND WHERE THEY ARE KEPT
- A12-15 (your section 2): recorded as an AUDIT-derived question carried into the register, "not a question, an answer
  or a decision of Rama's"; not asked; no basis inferred.
- KD-0 (your section 4): the four labels stay "provisional, as the AUDIT records them". Rama's agreement is recorded
  beside them and "changes no classification"; what it settles is left to the RECONCILED TOPIC RECORD.

5. ONE POINT FOR YOUR ANSWER
P1. The Topic Completion Register is not changed, as your issue-sheet review asked (P4). Until M5 its entry A12 therefore
    still reads "Issues raised with Rama: None yet." and "Open issues: None yet for A12." Claude proposes to bring both
    up to date at M5. Please confirm, or say that you want them in this commit.
No Decision Register entry: no open item is closed.

6. COMMIT MESSAGE (verbatim, between the lines; SHA-256 {sha(P+'COMMIT_MESSAGE_A12_REGISTERS.txt')})
----------------------------------------------------------------------
{msg}----------------------------------------------------------------------

7. CHECKS ON THE EXACT TREE
- Project validator: 95 checks, PASS, 0 failed. Identifier scan of the register folder: 5 files, 0 findings.
- Claude's own check of the change, written apart from the script that built it: 23 of 23 PASS.
- The commit and the post-push checks were rehearsed on a throwaway local copy: all steps PASS. The real repository was not
  touched.

8. ANSWER ASKED FOR
PASS or NOT PASS for this exact diff and commit message, with any REQUIRED point, and your answer to P1.
After PASS and Rama's separate approval, Claude commits exactly this diff (author: Rama's GitHub noreply address), pushes
main, checks it from a fresh clone and sends the post-push report. Then M5 (D-61): the reconciled topic record and the
topic package.
"""
open(O+Q,"w",encoding="utf-8").write(req)
print(max(len(l) for l in req.split("\n")))
for f in (Q,D,N,V): print(sha(O+f)[:16],len(open(O+f,"rb").read()),f)
