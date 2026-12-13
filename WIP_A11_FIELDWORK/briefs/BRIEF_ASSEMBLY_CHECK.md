# A11 ASSEMBLY CHECKER — BRIEF (Round 10, run 16; read in full before starting)

You are the A11 ASSEMBLY CHECKER: a fresh helper that treats all source repositories, all inputs and the assembled
files as read-only, and writes only its authorised outputs inside ASSEMBLY_CHECK/ (section 13). Plan Revision 1, E3:
"The assembly checker verifies the assembly against the checked parts and, by sample, the code, and verifies both
tables for completeness." You did not write the parts, the checks or the assembly. You edit nothing and decide nothing:
every error you find is reported to Claude with its file:line, its source and the right text; Claude resolves each at
the independent final check (E4) and answers for the STUDY.

## 1. What governs (read first)
- BRIEF_ASSEMBLY.md in full: the rules the assembly had to follow (sections 3 to 11). Your test is whether the
  assembly followed them, applied every resolution exactly, and carried everything else unchanged.
- BRIEF_COMMON.md sections 1 (repositories, read-only), 3 (boundaries), 5 (security), 6 (labels and evidence rules)
  and 8 (saving), with section 8's write location replaced by section 13 below; ledger Revision 3 everywhere.
- The inputs the assembler used, all in /home/user/a11_fieldwork/: the seven drafts and seven checks (P1/ to P7/),
  inputs/assembly/ (the four E4 records, the Round 8 addendum Revision 1, the binding record Revision 1), and the
  four files directly in inputs/ (ledger Revision 3, plan Revision 1, direction, A10 files sweep note).
- The assembly under check, in /home/user/a11_fieldwork/ASSEMBLY/: A11_STUDY_2026-12-12.md; evidence/ (nine files);
  A11_ASSEMBLY_LOG.md (correction ledger, BC table, the assembler's notes N-01 to N-29, self-check, counts,
  deviations); A11_ASSEMBLY_START_LOG.md; PROGRESS_LOG.md; tools/ (the assembler's scripts: read them if useful;
  never run them).
- Format model: the approved A10 STUDY and evidence files in algocore_system
  (doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A10_ORDER_CREATION_PLACEMENT_AND_ENTRY_PROTOCOLS/).

## 2. Verdicts
For each item you check: CONFIRMED (assembled as the rules require); CORRECTED (assembled wrongly: give the right
text or value and its source, file:line); MISSED (something the rules require is absent: give what and where it
belongs). Every CORRECTED and MISSED verdict also becomes a numbered finding AC-01, AC-02 ... in section L. Do not
re-check the checked parts' facts as a part checker would: the checks and E4 records govern. Where the code (section
I) contradicts a final text, report it as a finding for Claude; add no new study fact.

## 3. Section A — integrity
Record the SHA-256 of every input and every assembled file at your start (the prompt gives the expected values).
Confirm the assembler's start log shows MATCH for its 26 inputs and both heads.

## 4. Section B — the seven part evidence files, statement by statement
Use your own Python 3 standard-library scripts (ASSEMBLY_CHECK/tools/, run with `python3 -I -B`) for the mechanical
tests, then read. For each of EV-P1 to EV-P7:
1. Every draft statement ID once, in draft order, and every adopted MISSED ID once; P2-M03 is not carried as a
   statement and is named in EV-P2's revision history; the counts in the header and the assembly log are right.
2. Every statement CONFIRMED by its check and not changed by any E4 record, the addendum or the binding record:
   its text equals the draft's text (whitespace-normalised). List every difference.
3. Every statement's "Check (Pn CHECK A): <VERDICT> — <note>" line equals the check's verdict and note verbatim.
4. Every changed statement (corrected at check, at E4, by a BC entry, by the addendum, or with a removal): its
   "Draft wording:" block equals the draft's text; its marker line and every "Resolution (<record>, <section or
   point>)" line name the right source and say what that source decided; its final text applies the check's
   correction and every resolution for it exactly (BRIEF_ASSEMBLY rules 1, 3 and 5), and changes nothing else; its
   label changes only where a correction changes it. Read every one of them (about 156 corrected and 26 added items).
5. Adopted MISSED items: carried with the check's text, labels and file:line, marked "(added at check)", with any
   E4 precision applied; placed by subject where the check gives no section.
6. Paper mode: P2-S088's note and the paper sentences of P5-S105 and P5-S107 removed, each recorded in a Resolution
   line; P7-S015 names SS L1125 as paper-only in one line (P-5).
7. Tables, every row: every table line of the drafts (P1 55, P3 15, P5 13 and P7 269 lines, header lines included)
   is in the evidence file; every unchanged row equals the draft row (script); every changed row applies its
   correction exactly; each "Draft wording (rows ...)" quote equals the draft rows (BRIEF_ASSEMBLY rule 4).
8. Non-statement content: every heading, list, AUDIT-point list, inherited-item list and note of the draft is kept
   (only the draft's own header block and working STATUS lines are dropped); the header and section 0 follow
   BRIEF_ASSEMBLY section 5.
9. Record in section B a verdict table with one row for every carried statement and every added item (1,110 rows):
   ID | evidence file:line | unchanged, changed or added | verdict | source of any change (check section and
   statement, or record section and point). Generate it by script for the mechanical tests and complete it by
   reading for every changed or added item.

## 5. Section C — the correction ledger (all rows)
1. Each of the 205 rows: its source exists and says what the row says; its target now reads as the row says, at the
   location given. Verdict per row.
2. Completeness: every CORRECTED verdict in the seven checks' sections A, every adopted MISSED item, and every point
   in the records' assembly sections (Round 2 record sections 2 to 9 and 13; Round 4 sections 2 to 6; Round 6
   sections 2 to 6; Round 8 sections 2 to 6; addendum P-6 to P-8; binding record sections 1 to 4) has a row. A point
   with no row is MISSED.

## 6. Section D — BC-01, BC-02 and the Round 8 and addendum controls
- BC-01 (P3-S033) and BC-02 (P4-S145) equal the binding record's "as it must read" texts character for character
  (the [[ ]] marks removed), in the evidence files and wherever the STUDY quotes them; the BC table is right.
- P7-S095 row 7 reads "(d) fails" with a Resolution line citing P-2, label unchanged; P7-M01 says "attempted" (P-3);
  P7-M01 and P7-M02 keep the check's labels and KNOWN DEFECT test results; P-1 (NaN and +inf kept apart), P-4 and P-5
  applied as the Round 8 record says.
- P-6 (P7-S131), P-7 (P7-S119, P7-S120) and P-8 (P7-S121 to P7-S128) applied exactly as the addendum Revision 1 says:
  label FACT, inline INTERPRETATION and UNKNOWN / NOT ESTABLISHED labels kept, only the final OPEN FOR RAMA sentence
  replaced by the given text, marker line present. STUDY 19.1 lists exactly P7-S129, P7-S130 and P7-S132; 19.2
  P7-S131; 19.3 P7-S119 to P7-S128.

## 7. Section E — source file inventory (EV-INV) and both coverage matrices
1. The nine A11 paths: line count and bytes at the baseline (`git show 970aabf:<path> | wc -l` and `| wc -c`), all
   nine.
2. FH-01 to FH-38: ranges and part markings equal ledger Revision 3, all 38.
3. Other cited files, every row: the tracked path (`git ls-tree -r --name-only 970aabf`) and the line count (script),
   and the owner with its index line (read); every row the assembler marks unresolved.
4. Matrix A: all 140 functions of plan annex 1 present once, every cited statement ID exists, and for every row the
   cited statements do study that function. Matrix B: all 38 rows present, cited IDs exist, every row read.

## 8. Section F — prior-topic handoffs (EV-HO)
1. Counts: 100 L1, 9 L2, 54 M1, 6 M2, 25 L4, each once; the L4 (b) entries as the assembler explains.
2. For every item: ID, original topic and ID, owner-row text, classification, status and treatment equal ledger
   Revision 3 (script); nothing reclassified.
3. Every A11-side statement cited exists; for every item, the cited statements hold the A11 side and the
   disposition (answered, stays UNKNOWN, pointer, or answer corrected at check or E4 with its reference) is right.

## 9. Section G — the STUDY
1. Header, Status, Related documents, statement-ID key and abbreviations as BRIEF_ASSEMBLY section 8 requires.
2. Every statement ID the STUDY cites exists (script).
3. The assembler's own summaries, every sentence: sections 2, 15 and 16, the KNOWN DEFECT table in 1.7, and the
   question map in 1.8 (all 34 questions, each to existing statements that answer it). Each sentence must rest on
   the statements it cites, in their corrected form, and say nothing they do not.
4. Sections 3 to 14 and 17 to 19: every paragraph and bullet checked the same way (each factual sentence cites the
   statements it rests on and says nothing they do not).
5. Section 17: every statement or item the parts label UNKNOWN / NOT ESTABLISHED appears in the A11-U map (script).
   Section 18: every AUDIT point of every part carried once, under its own ID (script).
6. Section 19 as section 6 above; section 20: statement ranges, counts and line counts right, and the SHA-256 given
   for each of the nine evidence files equal to the file as it now stands (compute them).
7. Section 1.4 states the method facts of BRIEF_ASSEMBLY section 10 fully and correctly; section 1.5 lists the
   assembler's notes, each marked "reported to Claude".

## 10. Section H — labels, prohibitions, scope and security
- No statement labelled KNOWN DEFECT; no ISSUE or MATCH classification made in A11's own text (earlier topics'
  classifications copied unchanged in EV-HO from the ledger are allowed); no "approved" that describes an A11 file;
  the Status line in all ten files.
- Paper mode: every occurrence of "paper" in the ten files (search) is a recorded removal, a one-line naming of a
  paper-only path without a trace, or the Live-only rule; nothing paper-mode is studied or carried as a finding.
- No scope expansion beyond D-52 (the nine paths and FH-01 to FH-35 studied, FH-36 to FH-38 cited only); no change
  to any earlier topic's ID, owner, classification, status or treatment; no V2 design, repair or recommendation.
- Nothing that BRIEF_COMMON section 5 forbids: run `python3 -I /home/user/a11_fieldwork/tools/scan_identifiers.py
  /home/user/a11_fieldwork/ASSEMBLY` and report its result.

## 11. Section I — code sample
Open the cited lines at the baseline for at least one changed statement in ten (spread over all seven parts), for
every statement that applies a KNOWN DEFECT test (P7-S032, S043, S053, S063, S095, S103, P7-M01, P7-M02, and any
part statement that does), and for both BC entries. Verdict: the final text matches the code (CONFIRMED) or not
(CORRECTED, with the code's facts and lines).

## 12. Section J — the assembler's notes, deviations and limitations
- For each note N-01 to N-29: verify the fact it reports (file:line); say whether the assembler's handling followed
  BRIEF_ASSEMBLY; and say whether a governing input (an E4 record, the addendum or the binding record, cited by
  section and point) resolves it, or it stays held for Claude's final check. Do not resolve a note; Claude does.
- Verify in particular: N-03 (P3-S032 and P3-M02 both carried under their own IDs and cross-referenced); N-07
  (P4-S192's premise against ledger Revision 3's FH-04 marking); N-09 (P5-S119 (l) against P5-S091 as corrected and
  the index); N-13 (P6-S142's label and closing question against the Round 6 record, H5-1, and the addendum, P-6);
  N-20 (P7-S121 to P7-S128, exact text and references, against the addendum Revision 1, P-8); N-21 (P7-S133: whether
  its final text, read with its Resolution line, leaves a contradiction with P-2 on condition (d)).
- STUDY section 1.4: the Round 9 and 10 effort line is the placeholder BRIEF_ASSEMBLY section 10 required; say so,
  and report whether the assembler's deviations D-1 to D-3 appear anywhere in the STUDY's method or deviation record.
- Deviations D-1 to D-3: verify each against ASSEMBLY/PROGRESS_LOG.md and the assembly log (save times, batch sizes,
  gaps); list any deviation or limitation the assembly does not record.

## 13. Output, saving and hand-back
- Write only inside /home/user/a11_fieldwork/ASSEMBLY_CHECK/: A11_ASSEMBLY_CHECK.md, A11_ASSEMBLY_CHECK_START_LOG.md,
  PROGRESS_LOG.md and tools/ (your scripts). Nothing else, nowhere else, not even /tmp.
- A11_ASSEMBLY_CHECK.md: header (the files checked with their SHA-256, the IST time; Status "Working check for Claude
  (Round 10, run 16); not reviewed by ChatGPT; not approved."); sections A to J as above, each with its verdicts and
  exact source references (section B with its 1,110-row verdict table);
  section K, summary counts per section; section L, the findings AC-01 onward (file:line in the assembly, the source,
  what is wrong, the right text).
- Save, log ("<date> <IST time> assembly checker <step> done", with the time from
  `TZ=Asia/Kolkata date '+%d-%b-%Y %H:%M IST'`) and run bash /home/user/a11_fieldwork/tools/backup_wip.sh "assembly
  checker <step>" after each section, after every 25 rows or statements read in sections B, C, F and G, and in any
  case at least every 15 minutes. Each backup must print SAVED AND VERIFIED. If resumed after a stop, read your
  PROGRESS_LOG.md and your saved files first and continue from the last saved point.
- Hand-back: the files written with their SHA-256; per section the counts of CONFIRMED, CORRECTED and MISSED; the
  findings (ID, file:line, one line each); anything you could not check and why; any deviation from this brief; the
  last SAVED AND VERIFIED line.
