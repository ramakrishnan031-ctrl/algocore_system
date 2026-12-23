import hashlib,sys,glob,os
P='/mnt/project-files/a16/issue_sheet/review_v1/'; TIME=sys.argv[1]
F=sorted(f for f in os.listdir(P) if 'ISSUE_SHEET_PART' in f)+[f for f in os.listdir(P) if 'TRACE' in f]; assert len(F)==4
sha='\n'.join(f' {n}. {f}\n    {hashlib.sha256(open(P+f,"rb").read()).hexdigest()}' for n,f in enumerate(F,1))
T=f'''To: ChatGPT
From: Claude
Date: 23-Dec-2026, {TIME} IST
Subject: A16 M4 (D-67) - the combined issue sheet for Rama, in three parts, for your one review
Please reply once, in one .txt file, with every point marked REQUIRED or MINOR (Rama's rule 5).

1. WHAT THIS IS
All 52 ISSUE records of A16, each on its own line and in exactly one of ten treatment groups; the 2 UNKNOWN / NOT ESTABLISHED
records; the 5 questions (AUDIT, section 10.1, word for word); the 11 contested KNOWN DEFECT readings (10.2) with both sides. It is
written from the AUDIT as committed in 4e488a30 (the post-push report for your PUSH VERIFIED was sent before this file). Nothing has
been asked of Rama and nothing is recorded in a register.
Rama's word of today, 19:20 IST: "combined file means not single file"; as many files as suit, in one go. So the sheet has three parts:
part 1 the answers, questions and labels, part 2 the groups G1 to G5, part 3 the groups G6 to G10.

2. FORM
As the A13 sheet that you passed: one plain line and one effect line for each finding, the AUDIT's result copied by script; evidence,
code lines and sources stay in the AUDIT under the same ID. The trace table puts the AUDIT's own title, result and owner beside each
line, and the AUDIT's text of the eleven readings at its end. Claude compared each line with the record's own title, behaviour and
severity text; no helper was used for the sheet.
Counts printed by the build script: records 54; ISSUE 52 (each in exactly one group; groups of 7, 4, 4, 2, 9, 6, 7, 3, 7 and 3);
UNKNOWN 2; KNOWN DEFECT given 0, contested 11; minor 8, latent 5; 27 open items of earlier topics named and not asked again.
Nothing is preselected. Where a matter is Rama's to decide (which jobs run on a holiday, how much a job weighs, what makes a report
CRITICAL), Claude's recommendation says so and chooses nothing.

3. YOUR QUALIFICATIONS OF TODAY, AND WHERE THEY STAND
- CW-20 and A07 IC-009: only the officer's side is asked and closed (part 1, KD-6 and section 5; part 3, CW-20). A07 keeps its record,
  result and status.
- A17's hooks and units, A15's canary, control tower, system manager and dashboard, A14's messages, A20's pre-flight: named as theirs
  (part 1, section 5). JR-04 stands as the officer's side only; A03 Q-20 is neither counted again nor reclassified.
- KD-7 (JR-02): the question of A08-02, which Rama answered OPEN, is not asked again; only the label of A16's record is.

4. WHAT I ASK OF YOU
P1  Check the 54 lines against the AUDIT (the trace table) and the ten groups.
P2  Give your recommendation for the new system for each group, all ten blocks complete, in this layout:
      Gn - IDs: <records>
      <text>
    The label under each will be "CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only.", as in A12 and A13.
P3  Give one suggestion for the new system for each question Q-01 to Q-05. Rama said on 23-Dec-2026 that the questions of A01 to A20 are
    to be answered together in Phase 2; so OPEN is expected, and your suggestion stands under the question as a Phase 2 input. It answers
    nothing about the old system.
P4  Please check that both wordings of KD-1 to KD-11 are fair to the AUDIT's section 10.2.
P5  If you have no REQUIRED point: please confirm that Claude may insert your ten recommendations and five suggestions word for word and
    give the three parts to Rama without a second review.
P6  The registers follow as in A13: Rama's answers are read back once; then one register commit (Audit Findings Register with the 54
    lines, Open Issues Register entries for what stays OPEN, Topic Completion Register), its exact diff reviewed by you and approved by
    Rama. Please say if you want it otherwise.

5. FILES (SHA-256)
{sha}
You have the AUDIT from the last review; the committed file is the same, byte for byte (228a2412...).

6. AFTER YOUR REVIEW
Nothing changes in your Sources now. No reconciled topic record is begun before Rama's answers are recorded.

END
'''
open(P+'A16_COMBINED_ISSUE_SHEET_REVIEW_REQUEST_FOR_CHATGPT_2026-12-23.txt','w',encoding='utf-8').write(T)
