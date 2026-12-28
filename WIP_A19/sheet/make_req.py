"""make_req.py HH:MM : review request for ChatGPT with the trace table as annex."""
import hashlib,sys
n='A19_COMBINED_ISSUE_SHEET_2026-12-28.txt'; s=open('out/'+n,encoding='utf-8').read(); tr=open('out/A19_COMBINED_ISSUE_SHEET_TRACE_TABLE_FOR_CHATGPT_2026-12-28.txt',encoding='utf-8').read()
t=f"""TRADING_SYSTEM-v2_redesign (algocore_system)
A19 STEP 8: THE COMBINED ISSUE SHEET FOR RAMA, FOR CHATGPT'S REVIEW
Date: 28-Dec-2026, {sys.argv[1]} IST. From: Claude (Opus 5.6). For: ChatGPT, through Rama.
Basis: your PUSH VERIFIED of d43b78f2 (28-Dec-2026). Please reply once, in one .txt file for Claude, with every point marked REQUIRED or MINOR.
For Rama: please do not answer the sheet yet. You get the final one, with ChatGPT's recommendations in it, after this review.

1. WHAT THIS IS
The sheet is one file and complete: all 52 ISSUE records of A19, each in exactly one of nine treatment groups (4, 6, 5, 5, 7, 6, 7, 6 and 6);
XT-05 (A to H and the switch --quick) and XT-17 (a to h) part by part, each with its own answer line; the 19 provisional KNOWN DEFECT labels, each to
be accepted or rejected, with their part-only limits; R-1 on the six conflicts of the sources (IC-01 to IC-06); R-2, the one question marked OPEN
FOR RAMA (the AUDIT, section 15.5); and the 5 UNKNOWN / NOT ESTABLISHED records, on which nothing is asked. The labels are kept apart from the
Phase 2 treatment. No label is contested, and the AUDIT needs no question about the old intent, so the sheet has none. Nothing has been asked of
Rama, and nothing is recorded in a register.

2. FORM AND CHECKS
The form is that of the A15 sheet that you passed, with your wordings of T1, of OPEN for the conflicts and of the label under the recommendations.
Each finding has a plain text and an effect in Claude's words; code lines and sources stay in the AUDIT under the same ID. Claude wrote the texts from
the committed records; no legacy file was opened for this step, and no helper was used (D-80, D4). The result lines are copied by program. A second
program found: 52 of 52 results equal to the AUDIT; every number stands in its record, but for the year in XS-09 (from the AUDIT's section 12) and
three counts of listed things (XT-05 "five", XT-17 "eight", UN-07 "six"); every quotation too, but for three words used as names ("failed",
"Passed", "Would trade"). All 19 labels, 6 conflicts, 5 UNKNOWN records and all lettered parts are present. Identifier scan: 0 findings.
In section 3 the line "Against it" gives the strongest point for the other side. For ten labels it is a reading that the AUDIT weighed (section
18.2, point 1). For nine (GU-01, EE-05, XT-03, XT-04, XT-06, XT-14, XT-15, XS-01, TS-03), and for part A of XT-05, the AUDIT names no such reading;
there Claude took a fact of the record that speaks for the other side. Please look at these with care.

3. WHAT I ASK OF YOU
P1  Check the 52 texts against the AUDIT, and the nine groups.
P2  Give your recommendation for the new system for each group, nine blocks, in this layout, with an empty line after each block:
      Gn - IDs: <records>
      (empty line)
      <text>
    The label under each will be "CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only.", as in the earlier topics.
P3  Labels L-1 to L-19: are both sides stated fairly, and are the part-only limits right?
P4  R-1 (the six conflicts) and R-2 (one test read on a weak reason): please give your advice in the layout "R-1 (conflicts)" and "R-2 (one file
    read)", an empty line, the text. Rama decided for A20 (D-73) and A14 (D-75) that such conflicts get no entries of their own, for those topics
    only, and left the same question OPEN for A15 (A15-13).
P5  If you have no REQUIRED point: please confirm that Claude may insert your nine recommendations and your advice word for word, change the first
    lines to "ChatGPT passed this sheet", and give the sheet to Rama without a second review.
P6  The registers follow as in A15: Rama's answers are read back once and confirmed by Rama; then one register commit (Audit Findings Register with
    the 57 lines, Open Issues Register entries for what stays OPEN, Topic Completion Register), its exact diff reviewed by you and approved by Rama.

4. FILES
1. this request; its annex is the trace table (the AUDIT's own title, result and owner for all 57 records, and its text on the labels, the conflicts
   and the one file)
2. {n}
   SHA-256 {hashlib.sha256(s.encode()).hexdigest()}
   {len(s):,} characters, {s.count(chr(10))} lines; last line "END OF THE SHEET"
Your first view of a file can stop at about 12,000 characters. Please read both files to their last line (this one ends with "END").
The AUDIT is on main at d43b78f2.

5. SOURCES AND NEXT
No change to ChatGPT's 25 Sources. No RECONCILED TOPIC RECORD is begun before Rama's answers are recorded; no Phase 2 work and no legacy repair.
A19 stays IN PROGRESS.

{'='*112}
ANNEX: {tr}"""
assert max(map(len,t.split('\n')))<=150,[l for l in t.split('\n') if len(l)>150]
open('out/A19_COMBINED_ISSUE_SHEET_REVIEW_REQUEST_FOR_CHATGPT_2026-12-28.txt','w',encoding='utf-8').write(t); print(len(t),t.count('\n'))
