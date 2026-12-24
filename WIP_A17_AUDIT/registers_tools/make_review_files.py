"""make_review_files.py OUTDIR HH:MM : the four files for ChatGPT's exact-diff review of the A17 step-8 register commit."""
import sys, hashlib
C="/home/user/a17/commit_registers/"; P=C+"package/"; O=sys.argv[1]+"/"; HM=sys.argv[2]
BASE="7b4de24b7f67027ec64700000d4f145a6f0337c2"
AF,OF,TF="AUDIT_FINDINGS_REGISTER_2026-11-06.md","OPEN_ISSUES_REGISTER_2026-11-05.md","TOPIC_COMPLETION_REGISTER_2026-11-04.md"
rd=lambda p: open(p,encoding="utf-8").read()
sha=lambda p: hashlib.sha256(open(p,"rb").read()).hexdigest()
TREE=rd(C+"TREE.txt").strip()
D="A17_REGISTERS_COMMIT_EXACT_DIFF_REV1_FROM_7b4de24b_2026-12-24.txt"; N="A17_REGISTERS_NEW_TEXT_READING_COPY_REV1_2026-12-24.md"
V="A17_REGISTERS_VALIDATION_RESULTS_REV1_2026-12-24.txt"; Q="A17_REGISTERS_COMMIT_REVIEW_REQUEST_REV1_2026-12-24.txt"
d=rd(P+D); open(O+D,"w",encoding="utf-8").write(d); assert sha(O+D)==sha(P+D)
out=["# READING COPY OF THE NEW TEXT (not a repository file)","","The same new text as in the exact diff, without the long revision-history lines, each part with its place. The exact diff governs.",""]
for f,tag in ((AF,"Eighty-fifth version"),(OF,"Ninety-fourth version")):
    b,n=rd(P+"base/"+f).split("\n"),rd(P+"built/"+f).split("\n")
    k=next(i for i,l in enumerate(b) if l.startswith("**Revision history:**"))
    add=n[k][len(b[k]):]; assert n[k].startswith(b[k]) and add.startswith(" "+tag)
    assert n[:k]==b[:k] and n[k+1:len(b)-1]==b[k+1:-1]
    out+=["---","",f"## FILE: {f}","",f"**Line {k+1}, revision history.** Before, it ends: \"(…) {b[k][-160:]}\" Added at its end:","",add.strip(),"",
          f"**After the file's last line** (line {len(b)-1}: \"{b[-2][:150]}{' (…)' if len(b[-2])>150 else ''}\") **an empty line and this new section are added, to the end of the file:**",""]
    sec=n[len(b):-1]; assert all(("+"+l) in d for l in sec); out+=sec+[""]
b,n=rd(P+"base/"+TF).split("\n"),rd(P+"built/"+TF).split("\n"); assert len(b)==len(n)
ch=[k for k in range(len(b)) if b[k]!=n[k]]; assert len(ch)==6,len(ch)
out+=["---","",f"## FILE: {TF}","","Six lines change: the revision history and five fields of the A17 entry. For each: the words removed, the words in their place, and for a field the whole new field.",""]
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
vt=("VALIDATION RESULTS FOR THE A17 REGISTER CHANGE, REVISION 1, 24-Dec-2026 (run on the exact tree "+TREE[:8]+"; 3 files changed, all modified)\n\n"
  "=== 1. CLAUDE'S CHECK OF THE CHANGE (check_registers.py; it does not use the builder's code)\n"+cl(chk)+
  "\n=== 2. IDENTIFIER SCAN OF THE REGISTER FOLDER\n"+cl(rd(P+"scan_registers.txt"))+"\n=== 3. REVISION 1 AGAINST THE VERSION YOU REVIEWED FIRST (compare_v1.py)\n"+rd(P+"compare_v1.txt")+"\n=== 4. PROJECT VALIDATOR (95 checks)\n"+cl(rd(P+"validator.txt")))
assert "RESULT: PASS" in rd(P+"compare_v1.txt")
V1="/home/user/a17/registers/v1/"; assert rd(V1+"MESSAGE.txt")==rd(C+"MESSAGE.txt")
assert "/home/" not in vt, [l for l in vt.split("\n") if "/home/" in l][:3]
open(O+V,"w",encoding="utf-8").write(vt)
assert reh.count("RESULT: PASS")==2 and "FAIL" not in reh
last=chk.strip().split("\n")[-1]; assert last.endswith(" 0 FAIL"); npass=last.split()[0]
assert "RESULT: PASS (0 failed)" in rd(P+"validator.txt") and "FINDINGS 0" in rd(P+"scan_registers.txt")
msg=rd(C+"MESSAGE.txt")
import re, runpy
ANS=runpy.run_path(sys.argv[3]); SPLIT=runpy.run_path("/home/user/a17/registers/tools/split.py")["split"](ANS); RB=sys.argv[4]
full,short=re.search(r"\((\d+) in full, (\d+) openings\)",chk).groups()
req=f"""A17 STEP 8 REGISTER COMMIT, REVISION 1 - REQUEST FOR CHATGPT'S EXACT-DIFF REVIEW, WITH THE COMMIT MESSAGE AND SHA-256 LIST
Date: {ANS['DAY']}, {HM} IST. From: Claude. For: ChatGPT (through Rama).
Answers your review of 24-Dec-2026, "NOT PASS - ONE REQUIRED CLARIFICATION" (REQUIRED-01, the meaning of T1). These four
files replace the four of the first version. Rama's answers and the confirmed read-back are unchanged.
Nothing is committed or pushed; algocore_system main stands at
{BASE}.

0. WHAT CHANGED SINCE THE VERSION YOU REVIEWED (one line, line 2688 of the Audit Findings Register)
- Before: "Treatment options, as for A09 to A13 and A16: T1, agree with the finding and carry it forward as a Phase 2 input;
  T2, (...)"
- Now: "Treatment options, as for A09 to A13 and A16, but with A17's own wording of T1: T1, agree to carry the finding
  forward as a Phase 2 input for examination and resolution; this is agreement to the treatment only and does not finally
  accept the underlying finding or its interpretation; T2, (...)"
- The T1 definition is your wording, word for word. FOR YOUR DECISION: the words "but with A17's own wording of T1" are
  Claude's addition. Without them the sentence would say that A09 to A13 and A16 used this definition too; their sections
  say "agree with the finding and carry it forward as a Phase 2 input" and stay as they are.
- T2, T3 and the rest of the line are as before. The Open Issues Register, the Topic Completion Register and the commit
  message are byte for byte as you reviewed them. The tree and the diff's SHA-256 are new because of this one line.

1. FILES (four with this one; SHA-256)
{sha(O+D)}  {D}
    the complete exact diff from main 7b4de24b: 3 files modified
{sha(O+N)}  {N}
    the same new text with its place in each file; for the Topic Completion Register the words before and after
{sha(O+V)}  {V}
Not attached, because of their size (the diff and main give them); before (main 7b4de24b), then after:
{sha(P+'base/'+AF)}  {AF}
{sha(P+'built/'+AF)}  after
{sha(P+'base/'+OF)}  {OF}
{sha(P+'built/'+OF)}  after
{sha(P+'base/'+TF)}  {TF}
{sha(P+'built/'+TF)}  after
Git tree after the commit: {TREE}
Read-back that Rama confirmed: {sha(RB)[:16]}...

2. RAMA'S ANSWERS, AS RECORDED
- Treatments. Rama's words: "{ANS['RAMA_T']}"
  So: {SPLIT}.
  Option A read, in Claude's message: "T1 for all 11 groups. All 41 findings go forward as inputs for Phase 2. All 5
  questions and all 5 label readings stay OPEN."
- So Q-01 to Q-05 and KD-1 to KD-5: all OPEN. Rama also showed these words of Rama's to you:
  "{ANS['RAMA_Q']}"
- The 4 UNKNOWN / NOT ESTABLISHED items: no treatment, status unchanged, kept on record for Phase 2 (in the read-back).
- For completeness: a first card, which marked one answer as recommended, was withdrawn unanswered; the message that Rama
  answered recommended none.

3. AUDIT FINDINGS REGISTER (eighty-fifth version)
- One sentence added to the revision history; one new section, A17, at the end of the file. No other line changes.
- 45 rows, in the AUDIT's order: 41 ISSUE rows with the status
  "T1 AGREED — CARRIED FORWARD TO PHASE 2"; 4 UNKNOWN / NOT ESTABLISHED rows without treatment (UN-10,
  DH-12, SE-13, DD-10).
  The 31 MATCH items are not entered.
- Every field cell is the AUDIT's own text with its AUDIT line at 7b4de24b: {full} cells in full; {short} long
  intended-behaviour or actual-behaviour cells give the opening, marked "(...)", as in the A16 section.
- Your REQUIRED-01 on the read-back: the treatment text quotes the read-back's sentence on what T1 AGREED means, and says
  that the label is for the treatment only. The rows of earlier topics keep their status word AGREED, whose meaning the
  register's own heading gives.
- Your F2: the finding cell is the AUDIT's title as committed; for DH-01, DH-05 and SE-06 the actual-behaviour cell is
  given in full, with its conditions.
- "A17 treatment decisions" holds the 11 groups and your 11 recommendations word for word, marked CARRIED FORWARD - NOT
  APPROVED.
- Earlier topics keep their entries: UN-06 leaves the removal of the logs counted in A03 E-05; DH-01 leaves A16 SD-07 and
  A16-06 as they are; UN-09 counts A04 TT-19 and A01 C4 not again.

4. OPEN ISSUES REGISTER (ninety-fourth version)
- One sentence added to the revision history; one new section, A17, at the end of the file. No other line changes.
- A17-01 to A17-05: Q-01 to Q-05, answered OPEN, each with the question, its status OPEN and your own suggestion for that
  question word for word, NOT APPROVED (your REQUIRED-02 on the read-back).
- A17-06 to A17-10: KD-1 to KD-5, answered OPEN; both readings kept, none chosen, no KNOWN DEFECT label given.

5. TOPIC COMPLETION REGISTER (hundred-and-seventieth version)
- The revision-history line and five fields of the A17 entry (Status, STUDY, AUDIT, Issues raised with Rama, Open issues).
- A17 stays IN PROGRESS; M5 is stated as not started. Your PUSH VERIFIED of 7b4de24b is recorded in the Status field.
No Decision Register entry: no open item is closed. No AUDIT result, label, owner or count and no earlier topic's entry
changes.

6. COMMIT MESSAGE (verbatim, between the lines; SHA-256 {sha(C+'MESSAGE.txt')})
----------------------------------------------------------------------
{msg}----------------------------------------------------------------------

7. CHECKS ON THE EXACT TREE {TREE[:8]}
- Project validator: 95 checks, PASS, 0 failed. Identifier scan of the register folder: 5 files, 0 findings.
- Claude's own check of the change, written apart from the script that built it: {npass} of {npass} PASS.
- The commit and the post-push checks were rehearsed on a throwaway local copy: all steps PASS. The real repository was not
  touched.

8. ANSWER ASKED FOR
PASS or NOT PASS for this exact diff and commit message, with every REQUIRED and MINOR point in one reply.
After PASS and Rama's separate approval, Claude commits exactly this diff (author: Rama's GitHub noreply address), pushes
main, checks it from a fresh clone and sends the post-push report. Then M5 (D-70): the reconciled topic record.
"""
assert "{" not in req and "}" not in req
open(O+Q,"w",encoding="utf-8").write(req)
print("longest line",max(len(l) for l in req.split("\n")))
for f in (Q,D,N,V): print(sha(O+f)[:16],len(open(O+f,"rb").read()),f)
