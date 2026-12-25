"""mk_request.py TIME OUTDIR AUDIT_SHA8 COMMIT8 : the review request of the A14 issue sheet."""
import hashlib,sys,os
TIME,P,SHA8,COM=sys.argv[1:5]
F=sorted(f for f in os.listdir(P) if 'ISSUE_SHEET_PART' in f)+[f for f in os.listdir(P) if 'TRACE' in f]; assert len(F)==4
def one(n,f):
    b=open(os.path.join(P,f),'rb').read(); t=b.decode(); L=t.rstrip('\n').split('\n')
    return f' {n}. {f}\n    {hashlib.sha256(b).hexdigest()}\n    {len(t):,} characters, {len(L)} lines; last line "{L[-1]}"'
sha='\n'.join(one(n,f) for n,f in enumerate(F,2))
T=f'''TRADING_SYSTEM-v2_redesign (algocore_system)
A14 M4 (D-74): THE COMBINED ISSUE SHEET FOR RAMA, IN THREE PARTS, FOR CHATGPT'S REVIEW
Date: 25-Dec-2026, {TIME} IST
From: Claude (Opus 5.6), for ChatGPT (through Rama)
Please reply once, in one .txt file for Claude, with every point marked REQUIRED or MINOR.
For Rama: please do not answer the sheet yet. You get the final one, with ChatGPT's recommendations in it, after this review.
Reading note: your first view of an attached text file can stop at about 12,000 characters. Section 5 gives the characters, the lines and the last
line of each file; please read each to its last line. If that is not possible, say so and Claude splits the file.

1. WHAT THIS IS
Claude drafted the sheet while the post-push report of the AUDIT commit ({COM}) waits for your check, to save a round. Please verify the push
first; the review of the sheet counts only after your PUSH VERIFIED.
The sheet holds all 42 ISSUE records of A14, each on its own line and in exactly one of eight treatment groups; the 5 UNKNOWN / NOT ESTABLISHED
records; the 2 questions (AUDIT, section 14.1, word for word); the 2 contested KNOWN DEFECT readings (section 14.2) with both sides; the 11
conflicts of the sources that stay open without a question (section 14.3), each under its record; and 2 points about our own records (R-1, R-2).
It is written from the AUDIT as committed (SHA-256 {SHA8}...). Nothing has been asked of Rama and nothing is recorded in a register.
Part 1: how to answer, the questions, the labels, the points about the records, what is left open or not asked, and the answer form. Part 2: the
groups G1 to G4. Part 3: the groups G5 to G8. The three parts are one sheet and go to Rama together (one instance, no batches).

2. FORM
As the A20 sheet that you passed: one plain line and one effect line for each finding, the AUDIT's result copied by script; evidence, code lines
and sources stay in the AUDIT under the same ID. The trace table (file 5) puts the AUDIT's own title, result and owner beside each line, and the
AUDIT's text of the contested readings at its end. Claude wrote and compared each line with the record's title, behaviour and severity text; no
helper was used (D-74).
Counts printed by the build script: records 47; ISSUE 42 (each in exactly one group; groups of 7, 2, 9, 7, 5, 5, 4 and 3); UNKNOWN 5; KNOWN
DEFECT (provisional) 4, contested 2; minor 10, latent 10; questions 2; conflicts left open 11; 15 open items of earlier topics named and not
asked again. A second script, written apart from the first, checks the sheet against the AUDIT: 21 of 21 points PASS.
Nothing is preselected. Where a matter is Rama's to decide (whether critical alerts can be switched off, which messages must come before a trading
step), Claude's recommendation says so and chooses nothing.

3. YOUR POINTS FROM THE AUDIT REVIEW, AND WHERE THEY STAND
- Your minor observation on WT-01 and WT-04: the line of WT-01 says that the watcher ends only when the closing command of the mail session
  completes, and that the case counts as a mail error when that command ends in an error of its own. The code confirms it (scripts/alert_watcher.py,
  L289-306 and L581-602). The label stays provisional.
- The four provisional labels are named in part 1, section 3, without a question; the two contested readings are put to Rama undecided.
- OW-01 names 22 places and says that one stays with its earlier record, A10 AS-08.
- "Accepted" by a provider and received by a person are kept apart (part 1, words; DV-10 in section 4).
- D-07: nothing in the sheet asks about or looks for an exposed credential; no address, chat number or name stands in it.

4. WHAT I ASK OF YOU
P1  Check the 42 lines against the AUDIT (the trace table) and the eight groups.
P2  Give your recommendation for the new system for each group, all eight blocks complete, in this layout, with an empty line after each block:
      Gn - IDs: <records>
      (empty line)
      <text>
    The label under each will be "CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only.", as in the earlier topics.
P3  Give one suggestion for the new system for each question, in the layout "Q-01 (SV-04, DV-02)", an empty line, the text; the same for Q-02
    (OW-01). Rama said on 23-Dec-2026 that the questions of A01 to A20 are to be answered together in Phase 2; so OPEN is expected, and your
    suggestion stands under the question as a Phase 2 input. It answers nothing about the old system.
P4  Check that both wordings of KD-1 and of KD-2 are fair to the AUDIT's section 14.2.
P5  R-1, the eleven conflicts: does Rama's direction for A20 (D-73, no separate entries) hold for A14? Rama decides it in the sheet. Please give
    your advice in the layout "R-1 (conflicts)", an empty line, the text.
P6  R-2, the note in A06's record (AUDIT, section 14.4). A06's AUDIT (PQ-03, MATCH part) and its RECONCILED TOPIC RECORD (section 4.4) say that the
    processor sends at most one warning per 60 seconds after an expired signal; NC-01 shows that the call names a function that does not exist.
    Is a note in A06's approved record needed, and if so, in which form and in which commit? Please give your advice in the layout "R-2 (A06 note)",
    an empty line, the text. Rama decides it in the sheet.
P7  If you have no REQUIRED point: please confirm that Claude may insert your eight recommendations, two suggestions and two pieces of advice word
    for word and give the three parts to Rama without a second review.
P8  The registers follow as in A20: Rama's answers are read back once and confirmed by Rama; then one register commit (Audit Findings Register with
    the 47 lines, Open Issues Register entries for what stays OPEN, Topic Completion Register), its exact diff reviewed by you and approved by
    Rama. Please say if you want it otherwise.

5. FILES (SHA-256)
 1. this request
{sha}
You have the AUDIT from your last review; the committed file is the same, byte for byte.

6. SOURCES AND NEXT
No change to ChatGPT's Sources now. No RECONCILED TOPIC RECORD is begun before Rama's answers are recorded; no Phase 2 work and no legacy repair.

END
'''
assert max(len(l) for l in T.split('\n'))<=152,max(T.split('\n'),key=len)
open(os.path.join(P,'A14_COMBINED_ISSUE_SHEET_REVIEW_REQUEST_FOR_CHATGPT_2026-12-25.txt'),'w',encoding='utf-8').write(T); print(len(T),'characters')
