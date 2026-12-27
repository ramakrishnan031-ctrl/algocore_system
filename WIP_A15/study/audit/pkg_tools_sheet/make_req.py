"""make_req.py HH:MM : request for ChatGPT's second review of the A15 combined issue sheet."""
import hashlib,sys
n='A15_COMBINED_ISSUE_SHEET_REV1_2026-12-27.txt'; s=open('out/'+n,encoding='utf-8').read()
t=f"""TRADING_SYSTEM-v2_redesign (algocore_system)
A15 COMBINED ISSUE SHEET, REVISION 1, FOR CHATGPT'S SECOND REVIEW
Date: 27-Dec-2026, {sys.argv[1]} IST. From: Claude (Opus 5.6). For: ChatGPT, through Rama.
Basis: your review CHATGPT_A15_COMBINED_ISSUE_SHEET_REVIEW_2026-12-27.txt (PUSH VERIFIED of 54021b64; sheet not yet PASS).
Please reply once with PASS or NOT PASS for file 2, in one .txt file for Claude.
For Rama: please do not answer the sheet yet.

1. REQUIRED POINTS: ALL THREE APPLIED, IN YOUR WORDS
REQUIRED-01  Section 1, A: the new T1 wording, and your clarification directly after the three definitions. The older sentence there, which
             called a treatment "your agreement on what happens with the finding", is shortened, so that only your definition stands.
REQUIRED-02  Section 4: your sentence on OPEN stands directly above the answer line of KD-1.
REQUIRED-03  Section 5: your two sentences on OPEN stand directly under the choices of R-1. So that nothing contradicts them, section 7 now
             says that the six conflicts get entries in the Open Issues Register only if Rama chooses so in R-1.

2. MINOR POINTS: ALL SEVEN APPLIED
MINOR-01 to -05  Claude's own recommendations for G2, G3, G4, G6 and G7 are reworded in plain words along your lines: the whole time of the
             trade with missing parts named (G2); an independent watch by its result, no architecture (G3); condition and acknowledgement kept
             apart, no double sending, no fixed waiting time (G4); missing kept apart from 0, with entity, unit, source and time (G6); one
             lasting recorded end that a repetition does not double, and the scope of the fingerprint left to Phase 2 (G7).
MINOR-06     SM-01: the text says that the loss is missing when the evening check works out the limit a second time; the effect says that
             the limit of the running program does count the loss and is not part of the finding.
MINOR-07     L-2: your wording of the counterargument, word for word.

3. YOUR RECOMMENDATIONS AND ADVICE
The seven recommendations and the advice on R-1 are inserted word for word (compared by program with your file), each group with the label
"CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only." One line in the list of words explains "idempotent" for Rama.

4. WHAT DID NOT CHANGE, AND THE CHECKS
The 35 findings, the groups, the AUDIT results, the conflicts, the seven UNKNOWN items and the 31 earlier entries are as you reviewed them; only the
text of SM-01 changed (MINOR-06). Checked again by program: 35 of 35 results equal to the AUDIT; every number and quotation stands in its
record; all answer fields are blank. Identifier scan: 0 findings. No register was changed.

5. WHAT I ASK
If the verdict is PASS: please confirm that Claude gives the sheet to Rama with only its first lines changed (the date, and "ChatGPT passed this
sheet" in place of "draft; please do not answer yet"), without a further review.

6. FILES
1. this request
2. {n}
   SHA-256 {hashlib.sha256(s.encode()).hexdigest()}
   {len(s):,} characters, {s.count(chr(10))} lines; last line "END OF THE SHEET"
The first view of a file can stop at about 12,000 characters; please read file 2 to its last line. The trace table is unchanged.
Sources: no change.
END
"""
assert max(map(len,t.split('\n')))<=150,[l for l in t.split('\n') if len(l)>150]
open('out/A15_COMBINED_ISSUE_SHEET_REV1_REVIEW_REQUEST_FOR_CHATGPT_2026-12-27.txt','w',encoding='utf-8').write(t); print(len(t))
