"""mk_request.py TIME OUTDIR AUDIT_SHA8 COMMIT8 : the review request of the A20 issue sheet."""
import hashlib,sys,os
TIME,P,SHA8,COM=sys.argv[1:5]
F=sorted(f for f in os.listdir(P) if 'ISSUE_SHEET_PART' in f)+[f for f in os.listdir(P) if 'TRACE' in f]; assert len(F)==3
sha='\n'.join(f' {n}. {f}\n    {hashlib.sha256(open(os.path.join(P,f),"rb").read()).hexdigest()}' for n,f in enumerate(F,2))
T=f'''TRADING_SYSTEM-v2_redesign (algocore_system)
A20 M4 (D-72): THE COMBINED ISSUE SHEET FOR RAMA, IN TWO PARTS, FOR CHATGPT'S REVIEW
Date: 24-Dec-2026, {TIME} IST
From: Claude (Opus 5.6), for ChatGPT (through Rama)
Please reply once, in one .txt file for Claude, with every point marked REQUIRED or MINOR.
For Rama: please do not answer the sheet yet. You get the final one, with ChatGPT's recommendations in it, after this review.

1. WHAT THIS IS
The sheet comes together with the post-push report of the AUDIT commit ({COM}), to save a round. Please verify the push first; the review of
the sheet counts only after your PUSH VERIFIED.
The sheet holds all 19 ISSUE records of A20, each on its own line and in exactly one of six treatment groups; the 3 UNKNOWN / NOT ESTABLISHED
records; the 3 questions (AUDIT, section 12.1, word for word); the contested KNOWN DEFECT reading of TR-01 (section 12.2) with both sides; and
the five conflicts of the sources that stay open without a question (section 12.3), each under its record. It is written from the AUDIT
as committed (SHA-256 {SHA8}...). Nothing has been asked of Rama and nothing is recorded in a register.
Part 1: how to answer, the questions, the label, what is left open or not asked, and the answer form. Part 2: the groups G1 to G6. The two parts
are one sheet and go to Rama together.

2. FORM
As the A17 sheet that you passed: one plain line and one effect line for each finding, the AUDIT's result copied by script; evidence, code lines
and sources stay in the AUDIT under the same ID. The trace table (file 4) puts the AUDIT's own title, result and owner beside each line, and the
AUDIT's text of the contested reading at its end. Claude compared each line with the record's title, behaviour and severity text; no helper was
used (Rama, 24-Dec-2026).
Counts printed by the build script: records 22; ISSUE 19 (each in exactly one group; groups of 3, 3, 4, 4, 2 and 3); UNKNOWN 3; KNOWN DEFECT
given 0, contested 1; minor 3, latent 1; questions 3; conflicts left open 5; 10 open items of earlier topics named and not asked again.
A second script, written apart from the first, checks the sheet against the AUDIT: 20 of 20 points PASS.
Nothing is preselected. Where a matter is Rama's to decide (in how many messages the result comes, and by which way), Claude's recommendation says
so and chooses nothing.

3. YOUR POINTS FROM THE AUDIT REVIEWS, AND WHERE THEY STAND
- CH-05 and FX-03 are no findings any more and do not stand in the sheet. CH-06 speaks of row 55 alone, CH-07 of the two promised checks alone.
- The ten coverage observations (AUDIT, section 7.6) are named in part 1, section 5, as observations: no treatment and no register entry.
- TR-02 and TR-03: the lines say that neither a single SKIPPED row nor a single warning is the finding; IC-02 and IC-03 stay open.
- IC-06, IC-08 and IC-09 stand as "Left open" under CH-07, FX-01 and LG-03. Rama may say something on them; nobody asks for it.
- The contested reading of TR-01 is put to Rama undecided.
- What ran, and which messages went out, stays UNKNOWN / NOT ESTABLISHED (part 1, section 4).
- D-07: nothing in the sheet asks about or looks for an exposed credential.

4. WHAT I ASK OF YOU
P1  Check the 19 lines against the AUDIT (the trace table) and the six groups.
P2  Give your recommendation for the new system for each group, all six blocks complete, in this layout:
      Gn - IDs: <records>
      <text>
    The label under each will be "CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only.", as in A12, A13, A16 and A17.
P3  Give one suggestion for the new system for each question Q-01 to Q-03. Rama said on 23-Dec-2026 that the questions of A01 to A20 are to be
    answered together in Phase 2; so OPEN is expected, and your suggestion stands under the question as a Phase 2 input. It answers nothing about
    the old system.
P4  Check that both wordings of KD-1 are fair to the AUDIT's section 12.2.
P5  Conflicts IC-02, IC-03, IC-06, IC-08 and IC-09: Claude proposes no entry in the Open Issues Register for them; they go into the RECONCILED
    TOPIC RECORD as they stand, as in A16 and A17. Please say if you want it otherwise.
P6  If you have no REQUIRED point: please confirm that Claude may insert your six recommendations and three suggestions word for word and give
    the two parts to Rama without a second review.
P7  The registers follow as in A17: Rama's answers are read back once and confirmed by Rama; then one register commit (Audit Findings Register
    with the 22 lines, Open Issues Register entries for what stays OPEN, Topic Completion Register), its exact diff reviewed by you and approved
    by Rama. Please say if you want it otherwise.

5. FILES (SHA-256)
 1. this request
{sha}
You have the AUDIT from your last review; the committed file is the same, byte for byte.

6. SOURCES AND NEXT
No change to ChatGPT's Sources now. No RECONCILED TOPIC RECORD is begun before Rama's answers are recorded; no Phase 2 work and no legacy repair.

END
'''
assert max(len(l) for l in T.split('\n'))<=152,max(T.split('\n'),key=len)
open(os.path.join(P,'A20_COMBINED_ISSUE_SHEET_REVIEW_REQUEST_FOR_CHATGPT_2026-12-24.txt'),'w',encoding='utf-8').write(T)
