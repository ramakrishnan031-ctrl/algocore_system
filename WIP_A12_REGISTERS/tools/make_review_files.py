import re, sys, hashlib
P="/home/user/a12_work/registers/commit/package/"; O=sys.argv[1]+"/"; HM=sys.argv[2]
AF,OF="AUDIT_FINDINGS_REGISTER_2026-11-06.md","OPEN_ISSUES_REGISTER_2026-11-05.md"
rd=lambda p: open(p,encoding="utf-8").read()
sha=lambda p: hashlib.sha256(open(p,"rb").read()).hexdigest()
TREE=sys.argv[3]
D="A12_REGISTERS_COMMIT_EXACT_DIFF_REV1_2026-12-22.diff"; N="A12_REGISTERS_NEW_TEXT_READING_COPY_REV1_2026-12-22.md"; V="A12_REGISTERS_VALIDATION_RESULTS_REV1_2026-12-22.txt"; Q="A12_REGISTERS_COMMIT_REVIEW_REQUEST_REV1_2026-12-22.txt"
TF="TOPIC_COMPLETION_REGISTER_2026-11-04.md"
open(O+D,"w",encoding="utf-8").write(rd(P+"A12_REGISTERS_COMMIT_EXACT_DIFF_2026-12-22.diff"))
out=["# READING COPY OF THE NEW TEXT (not a repository file)","","The same new text as in the exact diff, without the long revision-history lines, each part with its place. The exact diff governs.",""]
d=rd(O+D)
for f,tag in ((AF,"Seventy-ninth version"),(OF,"Eighty-eighth version")):
    b,n=rd(P+"base/"+f).split("\n"),rd(P+"built/"+f).split("\n")
    k=next(i for i,l in enumerate(b) if l.startswith("**Revision history:**"))
    add=n[k][len(b[k]):]; assert add.startswith(" "+tag)
    out+=["---","",f"## FILE: {f}","",f"**Line {k+1}, revision history.** Before, it ends: \"(…) {b[k][-160:]}\" Added at its end:","",add.strip(),"",
          f"**After the file's last line** (line {len(b)-1}: \"{b[-2][:150]}{' (…)' if len(b[-2])>150 else ''}\") **an empty line and this new section are added, to the end of the file:**",""]
    sec=n[len(b):-1]; assert all(("+"+l) in d for l in sec); out+=sec+[""]
b,n=rd(P+"base/"+TF).split("\n"),rd(P+"built/"+TF).split("\n"); assert len(b)==len(n)
out+=["---","",f"## FILE: {TF}","","Six lines change: the revision history and five fields of the A12 entry. For each: the words removed, the words in their place, and for a field the whole new field.",""]
for k in range(len(b)):
    if b[k]==n[k]: continue
    x,y=b[k],n[k]; i=0
    while i<min(len(x),len(y)) and x[i]==y[i]: i+=1
    while i and x[i-1]!=" ": i-=1
    j=0
    while j<min(len(x),len(y))-i and x[-1-j]==y[-1-j]: j+=1
    while j and x[len(x)-j]!=" ": j-=1
    lab="Revision history" if k==4 else x.split(" | ")[0].strip("| ")
    rem,new=x[i:len(x)-j].strip(),y[i:len(y)-j].strip()
    assert x==y[:i]+x[i:len(x)-j]+(y[len(y)-j:] if j else "") and ("-"+x) in d and ("+"+y) in d
    out+=[f"**Line {k+1}, {lab}.**","",f"Removed: {chr(34)+rem+chr(34) if rem else 'nothing (text added only)'}","",f"In its place: \"{new}\"" if rem else f"Added: \"{new}\"",""]
    if k!=4: out+=["The whole new field:","","| Field | Entry |","|---|---|",y,""]
open(O+N,"w",encoding="utf-8").write("\n".join(out))
cl=lambda s: s.replace("/tmp/a12reg_build","<REPO>")
open(O+V,"w",encoding="utf-8").write(f"VALIDATION RESULTS FOR THE A12 REGISTER CHANGE, 22-Dec-2026 (Revision 1; run on the exact tree {TREE[:8]}; 3 files changed, all modified)\n\n=== 1. CLAUDE'S CHECK OF THE CHANGE (check_registers.py; it does not use the builder's code)\n"
  +rd(P+"check_registers.txt")+rd(P+"old_fails.txt")+"\n=== 2. IDENTIFIER SCAN OF THE REGISTER FOLDER\n"+cl(rd(P+"scan_registers.txt"))+"\n=== 3. PROJECT VALIDATOR (95 checks)\n"+cl(rd(P+"validator.txt")))
msg=rd(P+"COMMIT_MESSAGE_A12_REGISTERS.txt")
RB="/mnt/project-files/a12/issue_sheet/readback/A12_READBACK_OF_ANSWERS_FOR_RAMA_2026-12-22.txt"
req=f"""A12 STEP 8 REGISTER COMMIT, REVISION 1 - REQUEST FOR CHATGPT'S EXACT-DIFF REVIEW, WITH THE COMMIT MESSAGE AND THE SHA-256 LIST
Date: 22-Dec-2026, {HM} IST. From: Claude. For: ChatGPT (through Rama).
Answers CHATGPT_A12_REGISTERS_EXACT_DIFF_REVIEW_2026-12-22.txt (NOT PASS, two REQUIRED corrections). Both are made. This
package replaces the first one. Nothing is committed or pushed; algocore_system main stands at
b5fb9a179d9a4831173d4596986696189d006d2d.

1. YOUR TWO REQUIRED CORRECTIONS
R1 (unexpanded expression in the Audit Findings Register, A12 section, Entries paragraph): CORRECTED. It now reads "contested
   readings: 9 (AM-08, EQ-02, EQ-09, EQ-19, EQ-28, AR-28, AR-29, AR-44 and AR-46), none given, each kept OPEN by Rama".
   Cause: one string in Claude's build script lacked its format mark, so the expression was written out as text; Claude's
   check compared the quoted cells and entries but not this sentence. Claude searched all the scripts used for A12's step 8
   (issue sheet, read-back, registers) for the same fault: this was the only one, so nothing Rama saw was affected.
   This is the only change in the two registers since the first package; the Open Issues Register is byte-identical to it.
R2 (Topic Completion Register): INCLUDED as the third file, hundred-and-fifty-second version. Changed: the revision-history
   line and five fields of the A12 entry (Status, STUDY, AUDIT, Issues raised with Rama, Open issues). A12 stays IN
   PROGRESS; M5 is stated as not started. All seven of your distinctions are kept (section 3).
   Two fields go beyond the three sentences you quoted, because they had become outdated in the same way: the AUDIT field
   ("not asked yet; no issue has been raised with Rama yet") and the STUDY field ("none of the STUDY's other points has
   been raised with Rama"). The Status field also records your PUSH VERIFIED of b5fb9a17.
The Decision Register is not changed.

2. FILES (four with this one; SHA-256)
{sha(O+D)}  {D}
    the complete exact diff from main b5fb9a17: 3 files modified
{sha(O+N)}  {N}
    the same new text with its place in each file; for the Topic Completion Register the words before and after
{sha(O+V)}  {V}
Not attached, because of their size (the diff and main give them); before (main b5fb9a17), then after:
{sha(P+'base/'+AF)}  {AF}
{sha(P+'built/'+AF)}  after
{sha(P+'base/'+OF)}  {OF}
{sha(P+'built/'+OF)}  after
{sha(P+'base/'+TF)}  {TF}
{sha(P+'built/'+TF)}  after
Git tree after the commit: {TREE}

3. WHAT THE THREE REGISTERS RECORD
- 92 ISSUE findings: T1 for 87 (TG1 to TG13), T2 for 5 (TG14); all 92 agreed. ChatGPT's 13 recommendations for the T1 groups
  are carried forward, NOT APPROVED.
- 5 UNKNOWN / NOT ESTABLISHED items (AM-10, AM-12, EQ-22, AR-24, EJ-13): unchanged, no treatment.
- A12-01 to A12-05: Q-01 to Q-05, answered OPEN, every part. A12-06 to A12-14: KD-1 to KD-9, answered OPEN, no reading chosen.
- A12-15: the AUDIT's OPEN QUESTION in EJ-07, for the broker's documentation; not asked of Rama, not Rama's decision, no
  basis inferred.
- The four given KNOWN DEFECT labels: Rama agreed; they stay provisional as the AUDIT records them.
- A11-03: OPEN FOR RAMA under its own A11 entry; not duplicated, not altered.

4. COMMIT MESSAGE (verbatim, between the lines; SHA-256 {sha(P+'COMMIT_MESSAGE_A12_REGISTERS.txt')})
----------------------------------------------------------------------
{msg}----------------------------------------------------------------------

5. CHECKS ON THE EXACT TREE {TREE[:8]}
- Project validator: 95 checks, PASS, 0 failed. Identifier scan of the register folder: 5 files, 0 findings.
- Claude's own check of the saved files: 35 of 35 PASS. It has 12 new checks: no unexpanded expression or stray code in any new
  text; the IDs and counts of the Entries line recomputed from the 97 rows; the Topic Completion Register's changed lines,
  counts, IDs and outdated sentences. Run on the version you rejected, the new checks fail as they should (shown in the
  validation results).
- The commit and the post-push checks were rehearsed with the three files on a throwaway local copy: all steps PASS.

6. ANSWER ASKED FOR
PASS or NOT PASS for this exact diff and commit message, with every REQUIRED and MINOR point in one reply.
After PASS and Rama's separate approval, Claude commits exactly this diff (author: Rama's GitHub noreply address), pushes
main, checks it from a fresh clone and sends the post-push report. Then M5 (D-61).
"""
open(O+Q,"w",encoding="utf-8").write(req); assert "{" not in req and "}" not in req
print(max(len(l) for l in req.split("\n")))
for f in (Q,D,N,V): print(sha(O+f)[:16],len(open(O+f,"rb").read()),f)
