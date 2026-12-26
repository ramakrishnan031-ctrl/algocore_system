"""make_review_files.py OUTDIR HH:MM ANSWERS_FILE : the five files for ChatGPT's exact-diff review of the A14 step-8 register commit."""
import sys, hashlib, runpy
C="/home/user/a14/reg/commit/"; P=C+"package/"; O=sys.argv[1]+"/"; HM=sys.argv[2]; ANS=runpy.run_path(sys.argv[3])
BASE="48c7d8eafb7fcf6063966804a46bc4a963323d15"
AF,OF,TF="AUDIT_FINDINGS_REGISTER_2026-11-06.md","OPEN_ISSUES_REGISTER_2026-11-05.md","TOPIC_COMPLETION_REGISTER_2026-11-04.md"
rd=lambda p: open(p,encoding="utf-8").read()
sha=lambda p: hashlib.sha256(open(p,"rb").read()).hexdigest()
TREE=rd(C+"TREE.txt").strip()
D="A14_REGISTERS_COMMIT_EXACT_DIFF_FROM_48c7d8ea_2026-12-26.txt"
N1="A14_REGISTERS_NEW_TEXT_READING_COPY_PART_1_AUDIT_FINDINGS_REGISTER_2026-12-26.md"
N2="A14_REGISTERS_NEW_TEXT_READING_COPY_PART_2_OPEN_ISSUES_AND_TOPIC_COMPLETION_2026-12-26.md"
V="A14_REGISTERS_VALIDATION_RESULTS_2026-12-26.txt"; Q="A14_REGISTERS_COMMIT_REVIEW_REQUEST_2026-12-26.txt"
d=rd(P+D); open(O+D,"w",encoding="utf-8").write(d); assert sha(O+D)==sha(P+D)
INTRO=["","The same new text as in the exact diff, without the long revision-history lines, each part with its place. The exact diff governs.",""]
def part(f,tag):
    b,n=rd(P+"base/"+f).split("\n"),rd(P+"built/"+f).split("\n")
    k=next(i for i,l in enumerate(b) if l.startswith("**Revision history:**"))
    add=n[k][len(b[k]):]; assert n[k].startswith(b[k]) and add.startswith(" "+tag)
    assert n[:k]==b[:k] and n[k+1:len(b)-1]==b[k+1:-1]
    sec=n[len(b):-1]; assert all(("+"+l) in d for l in sec)
    return ["---","",f"## FILE: {f}","",f"**Line {k+1}, revision history.** Before, it ends: \"(…) {b[k][-160:]}\" Added at its end:","",add.strip(),"",
          f"**After the file's last line** (line {len(b)-1}: \"{b[-2][:150]}{' (…)' if len(b[-2])>150 else ''}\") **an empty line and this new section are added, to the end of the file:**",""]+sec+[""]
open(O+N1,"w",encoding="utf-8").write("\n".join(["# READING COPY OF THE NEW TEXT, PART 1 OF 2: AUDIT FINDINGS REGISTER (not a repository file)"]+INTRO+part(AF,"Eighty-ninth version")+["END OF PART 1",""]))
out=["# READING COPY OF THE NEW TEXT, PART 2 OF 2: OPEN ISSUES REGISTER AND TOPIC COMPLETION REGISTER (not a repository file)"]+INTRO+part(OF,"Ninety-eighth version")
b,n=rd(P+"base/"+TF).split("\n"),rd(P+"built/"+TF).split("\n"); assert len(b)==len(n)
ch=[k for k in range(len(b)) if b[k]!=n[k]]; assert len(ch)==6,len(ch)
out+=["---","",f"## FILE: {TF}","","Six lines change: the revision history and five fields of the A14 entry. For each: the words removed, the words in their place, and for a field the whole new field.",""]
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
open(O+N2,"w",encoding="utf-8").write("\n".join(out+["END OF PART 2",""]))
cl=lambda s: s.replace(C+"scratch","<REPO>").replace(C+"package","<PACKAGE>").replace(C+"rehearsal","<REHEARSAL>")
chk=rd(P+"check_registers.txt"); reh=rd(P+"rehearsal.txt")
vt=("VALIDATION RESULTS FOR THE A14 REGISTER CHANGE, 26-Dec-2026 (run on the exact tree "+TREE[:8]+"; 3 files changed, all modified)\n\n"
  "=== 1. CLAUDE'S CHECK OF THE CHANGE (check_registers.py; it does not use the builder's code or the sheet's data file)\n"+cl(chk)+
  "\n=== 2. IDENTIFIER SCAN OF THE REGISTER FOLDER\n"+cl(rd(P+"scan_registers.txt"))+"\n=== 3. PROJECT VALIDATOR (95 checks)\n"+cl(rd(P+"validator.txt"))+"\nEND\n")
assert "/home/" not in vt, [l for l in vt.split("\n") if "/home/" in l][:3]
open(O+V,"w",encoding="utf-8").write(vt)
assert reh.count("RESULT: PASS")==2 and "FAIL" not in reh
last=chk.strip().split("\n")[-1]; assert last.endswith(" 0 FAIL"); npass=last.split()[0]
assert "RESULT: PASS (0 failed)" in rd(P+"validator.txt") and "FINDINGS 0" in rd(P+"scan_registers.txt")
msg=rd(C+"MESSAGE.txt")
def dim(f):
    t=rd(O+f); L=t.rstrip("\n").split("\n"); return f"{len(t):,} characters; {len(L):,} lines; last line: {L[-1][:60]}{'...' if len(L[-1])>60 else ''}"
req=f"""A14 STEP 8 REGISTER COMMIT - REQUEST FOR CHATGPT'S EXACT-DIFF REVIEW, WITH THE COMMIT MESSAGE AND SHA-256 LIST
Date: {ANS['DAY']}, {HM} IST. From: Claude (Opus 5.6). For: ChatGPT (through Rama).
Basis: Rama's confirmed answers to the A14 combined issue sheet, section 7 of the answers file that you prepared, and D-74 (M4).
Nothing is committed or pushed; algocore_system main stands at
{BASE}.

1. FILES (five with this one; SHA-256; reading note)
{sha(O+D)}  {D}
    the complete exact diff from main 48c7d8ea: 3 files modified ({dim(D)})
{sha(O+N1)}  {N1}
    the new Audit Findings Register text with its place ({dim(N1)})
{sha(O+N2)}  {N2}
    the new text of the two other registers; for the Topic Completion Register the words before and after
    ({dim(N2)})
{sha(O+V)}  {V}
    ({dim(V)})
Your first view of a long text file can stop early. Please read each file on to its last line as given above; if a file cannot be
read to its end, say so and Claude splits it.
Not attached, because of their size (the diff and main give them); before (main 48c7d8ea), then after:
{sha(P+'base/'+AF)}  {AF}
{sha(P+'built/'+AF)}  after
{sha(P+'base/'+OF)}  {OF}
{sha(P+'built/'+OF)}  after
{sha(P+'base/'+TF)}  {TF}
{sha(P+'built/'+TF)}  after
Git tree after the commit: {TREE}

2. RAMA'S ANSWERS, AS RECORDED
{ANS['REQ']}

3. AUDIT FINDINGS REGISTER (eighty-ninth version)
- One sentence added to the revision history; one new section, A14, at the end of the file. No other line changes.
- 47 rows, in the AUDIT's order: 42 ISSUE rows with the status "T1 AGREED — CARRIED FORWARD TO PHASE 2"; 5 UNKNOWN / NOT
  ESTABLISHED rows without treatment (DV-10, WT-14, OW-10, JN-10, TE-10). The 50 MATCH items are not entered.
- Where the cells of the 47 rows come from (15 columns), in the form that you asked for at A20:
  (a) AUDIT text with its AUDIT line at 48c7d8ea, 6 columns, 282 cells: intended behaviour, code path, actual behaviour,
      evidence, classification and severity. All 282 are given in full; none is shortened. That is the one difference in form
      from A20, whose long cells gave the opening only.
  (b) From the AUDIT without a line number, 6 columns: finding ID, AUDIT record, component, finding, area and flow, issue
      category; equal to the record and to the AUDIT's section 15.
  (c) Not AUDIT text, 3 columns: "Raised with Rama", "Agreed treatment (Phase 2 input), or OPEN" and "Status"; from the combined
      issue sheet, Rama's answers and the confirmed read-back.
- T1 has the wording that you gave for A17; on what the agreement means, the text quotes Rama's own sentences.
- "A14 treatment decisions" holds the 8 groups and your 8 recommendations word for word, marked CARRIED FORWARD - NOT APPROVED.
- The four provisional KNOWN DEFECT labels (SV-01, DV-01, WT-01, NC-01) stay as the AUDIT gives them; the two contested readings
  (DV-02, WT-05) have none.
- Your precision to WT-01 (the closing command of the mail session) stands in the section's text; the AUDIT's own words in the row
  are unchanged.

4. R-1 AND R-2, OPEN: HOW THIS CHANGE KEEPS THEM
- R-1: the eleven conflicts are named with their findings in the section's text and in the rows of these findings, as left open and
  undecided. The Open Issues Register has no entry for them, and its text says that none is ruled out. A register version either
  holds an entry or does not; having none now is therefore stated as "not decided", not as a decision.
- R-2: no text of A06 is touched. The discrepancy with NC-01 is described in the section's text.
- Both are to be put to Rama again before A14's topic package is approved, R-2 with the exact text of the proposed note. The reason:
  Document 05, section 11.2, wants each unresolved issue of a topic settled as to its record before the topic closes.

5. OPEN ISSUES REGISTER (ninety-eighth version)
- One sentence added to the revision history; one new section, A14, at the end of the file. No other line changes.
- A14-01 and A14-02: Q-01 and Q-02, answered OPEN, each with the AUDIT's question unchanged, the sheet's choices and your own
  suggestion word for word, NOT APPROVED.
- A14-03 and A14-04: KD-1 (DV-02) and KD-2 (WT-05), answered OPEN; both readings kept, none chosen, no label given.
- Each entry says that your review had written or recommended OPEN, and that Claude's message with the sheet named it as your
  recommendation, not as Rama's answer.

6. TOPIC COMPLETION REGISTER (hundred-and-eighty-second version)
- The revision-history line and five fields of the A14 entry (Status, STUDY, AUDIT, Issues raised with Rama, Open issues).
- A14 stays IN PROGRESS; M5 is stated as not started. Your PUSH VERIFIED of 48c7d8ea is recorded in the Status field.
No Decision Register entry: no open item is closed and no new rule is made. No AUDIT result, label, owner or count and no earlier
topic's entry changes; the 15 inherited entries keep their IDs, owners and statuses.

7. COMMIT MESSAGE (verbatim, between the lines; SHA-256 {sha(C+'MESSAGE.txt')})
----------------------------------------------------------------------
{msg}----------------------------------------------------------------------

8. CHECKS ON THE EXACT TREE {TREE[:8]}
- Project validator: 95 checks, PASS, 0 failed. Identifier scan of the register folder: 5 files, 0 findings.
- Claude's own check of the change, written apart from the script that built it: {npass} of {npass} PASS. No helper was used.
- The commit and the post-push checks were rehearsed on a throwaway local copy: all steps PASS. The real repository was not
  touched.

9. ANSWER ASKED FOR
PASS or NOT PASS for this exact diff and commit message, with every REQUIRED and MINOR point in one reply.
After PASS and Rama's separate approval, Claude commits exactly this diff (author: Rama's GitHub noreply address), pushes
main, checks it from a fresh clone and sends the post-push report. Then M5: the reconciled topic record.
No change to ChatGPT's Sources at this step.

END
"""
assert "{" not in req and "}" not in req
open(O+Q,"w",encoding="utf-8").write(req)
print("longest line",max(len(l) for l in req.split("\n")))
for f in (Q,D,N1,N2,V): print(sha(O+f)[:16],len(open(O+f,"rb").read()),dim(f),f)
