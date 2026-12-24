"""make_review_files.py OUTDIR HH:MM : the four files for ChatGPT's exact-diff review of the A20 step-8 register commit."""
import sys, hashlib
C="/home/user/a20/reg/commit/"; P=C+"package/"; O=sys.argv[1]+"/"; HM=sys.argv[2]
BASE="2a64280ba5afad87c965a2b8f96e40edd185176e"
AF,OF,TF="AUDIT_FINDINGS_REGISTER_2026-11-06.md","OPEN_ISSUES_REGISTER_2026-11-05.md","TOPIC_COMPLETION_REGISTER_2026-11-04.md"
rd=lambda p: open(p,encoding="utf-8").read()
sha=lambda p: hashlib.sha256(open(p,"rb").read()).hexdigest()
TREE=rd(C+"TREE.txt").strip()
D="A20_REGISTERS_COMMIT_EXACT_DIFF_REV1_FROM_2a64280b_2026-12-24.txt"; N="A20_REGISTERS_NEW_TEXT_READING_COPY_REV1_2026-12-24.md"
V="A20_REGISTERS_VALIDATION_RESULTS_REV1_2026-12-24.txt"; Q="A20_REGISTERS_COMMIT_REVIEW_REQUEST_REV1_2026-12-24.txt"
d=rd(P+D); open(O+D,"w",encoding="utf-8").write(d); assert sha(O+D)==sha(P+D)
out=["# READING COPY OF THE NEW TEXT (not a repository file)","","The same new text as in the exact diff, without the long revision-history lines, each part with its place. The exact diff governs.",""]
for f,tag in ((AF,"Eighty-seventh version"),(OF,"Ninety-sixth version")):
    b,n=rd(P+"base/"+f).split("\n"),rd(P+"built/"+f).split("\n")
    k=next(i for i,l in enumerate(b) if l.startswith("**Revision history:**"))
    add=n[k][len(b[k]):]; assert n[k].startswith(b[k]) and add.startswith(" "+tag)
    assert n[:k]==b[:k] and n[k+1:len(b)-1]==b[k+1:-1]
    out+=["---","",f"## FILE: {f}","",f"**Line {k+1}, revision history.** Before, it ends: \"(…) {b[k][-160:]}\" Added at its end:","",add.strip(),"",
          f"**After the file's last line** (line {len(b)-1}: \"{b[-2][:150]}{' (…)' if len(b[-2])>150 else ''}\") **an empty line and this new section are added, to the end of the file:**",""]
    sec=n[len(b):-1]; assert all(("+"+l) in d for l in sec); out+=sec+[""]
b,n=rd(P+"base/"+TF).split("\n"),rd(P+"built/"+TF).split("\n"); assert len(b)==len(n)
ch=[k for k in range(len(b)) if b[k]!=n[k]]; assert len(ch)==6,len(ch)
out+=["---","",f"## FILE: {TF}","","Six lines change: the revision history and five fields of the A20 entry. For each: the words removed, the words in their place, and for a field the whole new field.",""]
for k in ch:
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
cl=lambda s: s.replace(C+"scratch","<REPO>").replace(C+"package","<PACKAGE>")
chk=rd(P+"check_registers.txt"); np=chk.count("PASS ")-0
reh=rd(P+"rehearsal.txt")
vt=("VALIDATION RESULTS FOR THE A20 REGISTER CHANGE, REVISION 1, 24-Dec-2026 (run on the exact tree "+TREE[:8]+"; 3 files changed, all modified)\n\n"
  "=== 1. CLAUDE'S CHECK OF THE CHANGE (check_registers.py; it does not use the builder's code)\n"+cl(chk)+
  "\n=== 2. IDENTIFIER SCAN OF THE REGISTER FOLDER\n"+cl(rd(P+"scan_registers.txt"))+"\n=== 3. REVISION 1 AGAINST THE VERSION YOU REVIEWED (compare_v1.py)\n"+rd(P+"compare_v1.txt")+"\n=== 4. PROJECT VALIDATOR (95 checks)\n"+cl(rd(P+"validator.txt")))
assert "RESULT: PASS" in rd(P+"compare_v1.txt")
assert "/home/" not in vt, [l for l in vt.split("\n") if "/home/" in l][:3]
open(O+V,"w",encoding="utf-8").write(vt)
assert reh.count("RESULT: PASS")==2 and "FAIL" not in reh
last=chk.strip().split("\n")[-1]; assert last.endswith(" 0 FAIL"); npass=last.split()[0]
assert "RESULT: PASS (0 failed)" in rd(P+"validator.txt") and "FINDINGS 0" in rd(P+"scan_registers.txt")
msg=rd(C+"MESSAGE.txt")
import re, runpy
ANS=runpy.run_path(sys.argv[3]); SPLIT=runpy.run_path("/home/user/a20/reg/tools/split.py")["split"](ANS); RB=sys.argv[4]
full,short=re.search(r"\((\d+) in full, (\d+) openings\)",chk).groups()
req=f"""A20 STEP 8 REGISTER COMMIT, REVISION 1 - REQUEST FOR CHATGPT'S EXACT-DIFF REVIEW, WITH THE COMMIT MESSAGE AND SHA-256 LIST
Date: {ANS['DAY']}, {HM} IST. From: Claude (Opus 5.6). For: ChatGPT (through Rama).
Basis: your exact-diff review of 24-Dec-2026 (NOT PASS, one required correction; sha256 47f16ced...) and D-72, M4.
Nothing is committed or pushed; algocore_system main stands at
{BASE}.

0. YOUR REQUIRED CORRECTION, AND WHAT CHANGED
You are right: the sentence "every field cell gives the AUDIT's own words, with its AUDIT line" held for 6 of the 15 columns only.
Corrected in all three places that you name, with the distinction that you ask for:
- Register, "How this section is built": the cells now stand under three origins, (a) AUDIT text with its line, (b) from the AUDIT
  without a line number, (c) not AUDIT text. One difference from your example wording: it says that each AUDIT-derived cell gives
  its AUDIT line. Component, Finding, Area and flow and Issue category come from the AUDIT too but give no line, so they
  stand apart as (b). The last sentence now says that the AUDIT record governs the cells of (a) and (b).
- This request, section 3, and the validation results, check 2: the same distinction.
- The check itself: before, one check compared the (a) and (b) cells with the AUDIT and called them "every field cell"; it never
  tested the (c) cells as AUDIT text. Now (a), (b) and (c) are checked and named apart, and a new check compares the section's
  own description with what the 15 columns really hold. The (c) cells are compared with the sheet and Rama's answers, as before.
- The revision-history sentence of the same register said that the entries were taken "by program from its record blocks"; it now
  says this of the cells of AUDIT text only.
Nothing else changed: two lines of the Audit Findings Register differ from the version you reviewed; the Open Issues Register, the
Topic Completion Register and the commit message are byte-identical to it (validation results, part 3).
For your decision, not changed here: the same sentence stands word for word in the committed sections of A12, A13, A16 and A17 of
this register (lines 2361, 2500, 2590 and 2684 at 2a64280b), whose tables have the same 6, 6 and 3 columns; the sections of
A06 to A11 have a similar sentence ("each field cell"), which Claude has not examined further. Claude's proposal:
leave them out of this commit, which changes no earlier topic's entry, and correct those sentences later in one separate,
reviewed change, if you and Rama agree.

1. FILES (four with this one; SHA-256)
{sha(O+D)}  {D}
    the complete exact diff from main 2a64280b: 3 files modified
{sha(O+N)}  {N}
    the same new text with its place in each file; for the Topic Completion Register the words before and after
{sha(O+V)}  {V}
Not attached, because of their size (the diff and main give them); before (main 2a64280b), then after:
{sha(P+'base/'+AF)}  {AF}
{sha(P+'built/'+AF)}  after
{sha(P+'base/'+OF)}  {OF}
{sha(P+'built/'+OF)}  after
{sha(P+'base/'+TF)}  {TF}
{sha(P+'built/'+TF)}  after
Git tree after the commit: {TREE}
Read-back that Rama confirmed: {sha(RB)[:16]}...

2. RAMA'S ANSWERS, AS RECORDED
{ANS['REQ']}

3. AUDIT FINDINGS REGISTER (eighty-seventh version)
- One sentence added to the revision history; one new section, A20, at the end of the file. No other line changes.
- 22 rows, in the AUDIT's order: 19 ISSUE rows with the status "T1 AGREED — CARRIED FORWARD TO PHASE 2"; 3 UNKNOWN / NOT
  ESTABLISHED rows without treatment (NT-03, CH-10, FX-04). The 42 MATCH items and the ten observations of the AUDIT's
  section 7.6 are not entered.
- Where the cells of the 22 rows come from (15 columns):
  (a) AUDIT text with its AUDIT line at 2a64280b, 6 columns, 132 cells: intended behaviour, code path, actual behaviour,
      evidence, classification and severity. {full} cells in full; {short} long intended- or actual-behaviour cells give the opening,
      marked "(...)". For CH-06 and CH-07, which your first AUDIT review narrowed, the actual-behaviour cell is given in full.
  (b) From the AUDIT without a line number, 6 columns: finding ID, AUDIT record, component, finding, area and flow, issue
      category; equal to the record and to the AUDIT's section 13.
  (c) Not AUDIT text, 3 columns: "Raised with Rama", "Agreed treatment (Phase 2 input), or OPEN" and "Status"; from the combined
      issue sheet, Rama's answers and the confirmed read-back.
- T1 has the wording that you gave for A17 (REQUIRED-01 of that review); on what the agreement means, the treatment text quotes
  Rama's own sentences (section 1 of the answers file, read back and confirmed).
- "A20 treatment decisions" holds the 6 groups and your 6 recommendations word for word, marked CARRIED FORWARD - NOT APPROVED.
- The five conflicts without a question (IC-02, IC-03, IC-06, IC-08, IC-09) are named with their records there; they get no
  Open Issues Register entry, as Rama's answers ask and you agreed (P5).
- Earlier topics keep their entries: A16 CW-05, A03 G-06, G-25 and H-15 and A06 WD-13 are named and not counted again.

4. OPEN ISSUES REGISTER (ninety-sixth version)
- One sentence added to the revision history; one new section, A20, at the end of the file. No other line changes.
- A20-01 to A20-03: Q-01 to Q-03, answered OPEN, each with the question, its status OPEN and your own suggestion for that
  question word for word, NOT APPROVED.
- A20-04: KD-1 (TR-01), answered OPEN; both readings kept, none chosen, no KNOWN DEFECT label given. It also says that your
  review had advised to leave it OPEN and that the sheet did not repeat that advice to Rama.
- The other four conflicts stand with them: IC-07 (A20-01), IC-04 (A20-02), IC-05 (A20-03) and IC-01 (A20-04); none is chosen.

5. TOPIC COMPLETION REGISTER (hundred-and-seventy-sixth version)
- The revision-history line and five fields of the A20 entry (Status, STUDY, AUDIT, Issues raised with Rama, Open issues).
- A20 stays IN PROGRESS; M5 is stated as not started. Your PUSH VERIFIED of 2a64280b is recorded in the Status field.
No Decision Register entry: no open item is closed. No AUDIT result, label, owner or count and no earlier topic's entry
changes; the ten inherited entries keep their IDs, owners and statuses.

6. COMMIT MESSAGE (verbatim, between the lines; SHA-256 {sha(C+'MESSAGE.txt')})
----------------------------------------------------------------------
{msg}----------------------------------------------------------------------

7. CHECKS ON THE EXACT TREE {TREE[:8]} (all run again for Revision 1)
- Project validator: 95 checks, PASS, 0 failed. Identifier scan of the register folder: 5 files, 0 findings.
- Claude's own check of the change, written apart from the script that built it: {npass} of {npass} PASS. No helper was used.
- The commit and the post-push checks were rehearsed on a throwaway local copy: all steps PASS. The real repository was not
  touched.

8. ANSWER ASKED FOR
PASS or NOT PASS for this exact diff and commit message, with every REQUIRED and MINOR point in one reply.
After PASS and Rama's separate approval, Claude commits exactly this diff (author: Rama's GitHub noreply address), pushes
main, checks it from a fresh clone and sends the post-push report. Then M5 (D-72): the reconciled topic record.
No change to ChatGPT's Sources at this step.
"""
assert "{" not in req and "}" not in req
open(O+Q,"w",encoding="utf-8").write(req)
print("longest line",max(len(l) for l in req.split("\n")))
for f in (Q,D,N,V): print(sha(O+f)[:16],len(open(O+f,"rb").read()),f)
