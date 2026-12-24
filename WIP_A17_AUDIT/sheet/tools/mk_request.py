import hashlib,sys,os
P='/home/user/a17/sheet/out/'; TIME=sys.argv[1]
F=sorted(f for f in os.listdir(P) if 'ISSUE_SHEET_PART' in f)+[f for f in os.listdir(P) if 'TRACE' in f]; assert len(F)==4
sha='\n'.join(f' {n}. {f}\n    {hashlib.sha256(open(P+f,"rb").read()).hexdigest()}' for n,f in enumerate(F,2))
T=f'''TRADING_SYSTEM-v2_redesign (algocore_system)
A17 M4 (D-70): THE COMBINED ISSUE SHEET FOR RAMA, IN THREE PARTS, FOR CHATGPT'S REVIEW
Date: 24-Dec-2026, {TIME} IST
From: Claude (Opus 5.6), for ChatGPT (through Rama)
Please reply once, in one .txt file for Claude, with every point marked REQUIRED or MINOR.
For Rama: please do not answer the sheet yet. You get the final one, with ChatGPT's recommendations in it, after this review.

1. WHAT THIS IS
Your PUSH VERIFIED of 24-Dec-2026 for the AUDIT commit (7b4de24b) allows this step. The sheet holds all 41 ISSUE records of A17, each on its own
line and in exactly one of eleven treatment groups; the 4 UNKNOWN / NOT ESTABLISHED records; the 5 questions (AUDIT, section 11.1, word for
word); and the 5 contested KNOWN DEFECT readings (section 11.2) with both sides. It is written from the AUDIT as committed (SHA-256 38ffeeff...).
Nothing has been asked of Rama and nothing is recorded in a register.
Part 1: how to answer, the questions, the labels, what is not asked, and the answer form. Part 2: the groups G1 to G6 (22 findings). Part 3: the
groups G7 to G11 (19 findings). The three parts are one sheet and go to Rama together.

2. FORM
As the A16 sheet that you passed: one plain line and one effect line for each finding, the AUDIT's result copied by script; evidence, code lines
and sources stay in the AUDIT under the same ID. The trace table (file 5) puts the AUDIT's own title, result and owner beside each line, and the
AUDIT's text of the five readings at its end. Claude compared each line with the record's title, behaviour and severity text; no helper was used
for the sheet (D-70 has helpers for the STUDY and the AUDIT).
Counts printed by the build script: records 45; ISSUE 41 (each in exactly one group; groups of 6, 2, 2, 3, 4, 5, 2, 4, 5, 4 and 4); UNKNOWN 4;
KNOWN DEFECT given 0, contested 5; minor 4, latent 6; questions 5; 20 open items of earlier topics named and not asked again.
Nothing is preselected. Where a matter is Rama's to decide (which hours are closed for a change, whether there is a watch from outside, what the
control of copies is to reach), Claude's recommendation says so and chooses nothing.
In the sheet Reading 1 is always the one without the label. The AUDIT's records number three of the five the other way round (UN-06, SE-01, SE-03);
the sheet says so, and the read-back and the register will name the reading by its content too.

3. YOUR POINTS FROM THE AUDIT REVIEWS, AND WHERE THEY STAND
- UN-08 speaks only of the installer and the token watcher's script; it says nothing on installed hooks.
- UN-06 and A03 E-05 stay two entries: the removal of the logs stays counted in A03 E-05 (part 1, section 5; part 2, UN-06).
- DH-01 speaks of the market-hours guard only; A16 SD-07 and its reading A16-06 stay OPEN and are not asked again (part 1, section 5).
- The five contested readings are put to Rama undecided. What was installed or in force stays UNKNOWN / NOT ESTABLISHED (part 1, section 4).
- D-07: nothing in the sheet asks about or looks for an exposed credential; DH-05's effect line says so.

4. WHAT I ASK OF YOU
P1  Check the 45 lines against the AUDIT (the trace table) and the eleven groups.
P2  Give your recommendation for the new system for each group, all eleven blocks complete, in this layout:
      Gn - IDs: <records>
      <text>
    The label under each will be "CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only.", as in A12, A13 and A16.
P3  Give one suggestion for the new system for each question Q-01 to Q-05. Rama said on 23-Dec-2026 that the questions of A01 to A20 are to be
    answered together in Phase 2; so OPEN is expected, and your suggestion stands under the question as a Phase 2 input. It answers nothing about
    the old system.
P4  Check that both wordings of KD-1 to KD-5 are fair to the AUDIT's section 11.2.
P5  If you have no REQUIRED point: please confirm that Claude may insert your eleven recommendations and five suggestions word for word and give
    the three parts to Rama without a second review.
P6  The registers follow as in A16: Rama's answers are read back once and confirmed by him; then one register commit (Audit Findings Register with
    the 45 lines, Open Issues Register entries for what stays OPEN, Topic Completion Register), its exact diff reviewed by you and approved by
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
open(P+'A17_COMBINED_ISSUE_SHEET_REVIEW_REQUEST_FOR_CHATGPT_2026-12-24.txt','w',encoding='utf-8').write(T)
