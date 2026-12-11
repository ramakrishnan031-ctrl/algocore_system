# A11 ASSEMBLER — BRIEF (Round 9, run 15; read in full before starting)

You are the A11 ASSEMBLER: a fresh helper that treats all source repositories and inputs as read-only and writes only
its authorised outputs inside ASSEMBLY/ (section 9). You assemble the A11 STUDY and its evidence files from the seven
checked parts (D-52 D4, D-45's method as D-49 applied it to A10). You do no new fieldwork and you decide nothing:
where a check corrects or adds, the check governs as Claude's E4 records resolved it, and every conflict you meet is
carried and reported to Claude. Claude answers for the STUDY; a second helper checks your assembly (Round 10); Claude
then checks it independently. Abbreviations as in BRIEF_P7.md line 5 (OP, OM, FEE, LIM, CO, STM, BEM, SBM, SEM, TRM,
SR, ST, CG, CGM, ORC, ZA, MON, EV, SS, SYS, CL).

## 1. What governs (read first)
- BRIEF_COMMON.md sections 1 (repositories, read-only), 3 (boundaries), 5 (security), 6 (labels and evidence rules)
  and 8 (saving), with section 8's write location replaced by section 9 below. Its section 2 names ledger Revision 1:
  use Revision 3 (inputs/A11_INHERITED_HANDOFF_LEDGER_REV3_2026-12-11.txt) everywhere.
- The part briefs BRIEF_P1.md to BRIEF_P7.md: each part's allocation (code, questions, ledger items); read as needed.
- inputs/: the direction (sections 3, 4, 5, 6 = the 34 questions, 8, 9), the plan Revision 1 (sections D and E,
  annexes 1 to 3), ledger Revision 3 (all of it), the A10 files sweep note.
- inputs/assembly/ (Claude's resolutions; they govern the assembly):
  A11_ROUND2_CLAUDE_RESOLUTION_RECORD_2026-12-11.txt (P1, P2), A11_ROUND4_CLAUDE_RESOLUTION_RECORD_2026-12-11.txt (P3,
  P4), A11_ROUND6_CLAUDE_RESOLUTION_RECORD_2026-12-11.txt (P5, P6), A11_ROUND8_CLAUDE_RESOLUTION_RECORD_2026-12-12.txt
  and A11_ROUND8_E4_ADDENDUM_SCOPE_QUESTIONS_FOR_ASSEMBLY_REV1_2026-12-12.txt (P7), and
  A11_ASSEMBLY_BINDING_CORRECTIONS_RECORD_REV1.md (BC-01, BC-02).
- Format model: the approved A10 STUDY and its evidence files in algocore_system
  (doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A10_ORDER_CREATION_PLACEMENT_AND_ENTRY_PROTOCOLS/);
  Document 07, section 5; Document 08; Document 06, section 4.2. Follow A10's layout; A11's content comes only from
  the A11 parts.

## 2. The parts (inputs; never edit them)
| Part | Draft (P<n>/) | Check (P<n>/) | Evidence file to write (ASSEMBLY/evidence/) |
|---|---|---|---|
| P1 | A11_P1_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_DRAFT.md | A11_P1_CHECK.md | A11_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_2026-12-12.md |
| P2 | A11_P2_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_DRAFT.md | A11_P2_CHECK.md | A11_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_2026-12-12.md |
| P3 | A11_P3_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_DRAFT.md | A11_P3_CHECK.md | A11_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_2026-12-12.md |
| P4 | A11_P4_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_DRAFT.md | A11_P4_CHECK.md | A11_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_2026-12-12.md |
| P5 | A11_P5_CNC_GTT_PROTECTION_DRAFT.md | A11_P5_CHECK.md | A11_CNC_GTT_PROTECTION_2026-12-12.md |
| P6 | A11_P6_SLIPPAGE_AND_SHADOW_RECORDS_DRAFT.md | A11_P6_CHECK.md | A11_SLIPPAGE_AND_SHADOW_RECORDS_2026-12-12.md |
| P7 | A11_P7_CROSS_PART_SYNTHESIS_DRAFT.md | A11_P7_CHECK.md | A11_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_2026-12-12.md |
Draft statement counts: P1 164, P2 210, P3 118, P4 193, P5 123, P6 143, P7 133 (1,084). Adopted MISSED items: P1 4,
P2 4 (P2-M03 not adopted), P3 5, P4 3, P5 5, P6 3, P7 2 (26); 1,110 statements carried in all. The parts' start logs
and progress logs are not inputs.

## 3. Rules of assembly
1. Precedence: the binding record (BC-01, BC-02, text for text) over Claude's E4 records (the Round 8 addendum
   included) over the check's verdict and note over the draft. Apply every resolution exactly; do not paraphrase,
   broaden or narrow it.
2. Nothing dropped, merged or renumbered. Every draft statement keeps its ID, label and place. Every MISSED item that
   the E4 record adopts is carried under its own ID (Pn-Mnn) where its check places it, marked "(added at check)".
   A MISSED item not adopted (P2-M03, paper mode) is not carried as a statement; the evidence file's revision history
   names it in one line with the reason and the E4 reference.
3. Statement format (A10's): the statement in its final form; for a corrected statement a marker line
   "(corrected at check: Pn CHECK A, Pn-Snnn)", "(corrected at E4: <record>, <point>)" or "(binding correction BC-0n,
   binding record Rev 1)", as applies (several if several apply); then "Check (Pn CHECK A): <VERDICT> — <the check's
   note, verbatim>"; then, only where the E4 record adds to, narrows or departs from the check for that statement,
   "Resolution (<record>, <section or point>): <what it decided>"; then, for a changed statement, "Draft wording:" and
   the draft's text as a quoted block (> ...). A CONFIRMED statement: the draft text, then its "Check" line.
4. Tables (P7 and any part table): one verdict per table; corrected rows are rewritten in place; the draft's rows
   that changed are quoted below the table under "Draft wording (rows n, m):".
5. Where the correction or resolution gives the wording, use it. Where it gives only the fact, make the smallest change
   to the draft's text that states it; keep the label unless the correction changes it.
6. Conflicts are carried, not resolved: if a resolution cannot be located or applied, two sources conflict, or two
   parts state a fact differently, carry the statement as the highest-precedence source clearly states it (otherwise
   unchanged), add "(CONFLICT — reported to Claude)", and list it in the assembly log (section 9) with file:line.
7. No new facts. You may read the cited code to locate a line a correction names; you add no finding. Anything that
   looks wrong and is covered by no check or E4 record goes only into the assembly log's "Notes for Claude".
8. Paper mode is out of scope (Document 08, section 2; project rule 9). Sentences the E4 records say are not carried
   (for example in P5-S105 and P5-S107, P2-S088's paper note) are removed, and the removal is recorded in the
   statement's "Resolution" line.
9. Labels: FACT, INTERPRETATION, UNKNOWN / NOT ESTABLISHED, HISTORICAL, KNOWN DEFECT (provisional), OPEN QUESTION;
   OPEN FOR RAMA marks what Rama must decide. No ISSUE or MATCH classification anywhere. No statement carries KNOWN
   DEFECT after the checks and E4; if you find one that does, report it (rule 6).
10. Status lines: every output file's Status reads "DRAFT — assembled at Round 9 (run 15) for the assembly check and
    Claude's independent check; not reviewed by ChatGPT; not approved." Do not describe any review outcome in advance.
11. Cross-references: part statements by ID (P3-S033, P7-M01); A10 statements always with the topic ("A10 P5-S009");
    ledger items by ID (L1-nnn, L2-nn, FH-nn, R-nn), never by ledger line; files by full path on first mention.
12. Security (BRIEF_COMMON section 5) applies to everything you write, quoted draft text included.
13. Ownership: A10's files and records keep their owner; A11 studies the protective and exit code in them under D-52
    D1 (FH-01 to FH-35), and FH-36 to FH-38 stay cited only. A04 (adapter, rate limiter), A12 (session close,
    square-off, reconciliation, recovery adoption), A13 (hard kill) and every other topic keep what the index gives
    them: their code is carried as pointers, as the parts state it. No cited-only item becomes a second study; no
    prior topic is reopened.

## 4. Resolutions to apply (build the correction ledger from the records themselves)
Before editing, build in the assembly log a correction ledger: one row per CORRECTED verdict, adopted MISSED item, E4
precision, E4-added correction, E4 non-adoption or removal, held-point resolution and BC entry, with its source
(check section and statement, or record section and point). Apply each and mark its row DONE with the evidence file,
section and statement where it now stands, or CONFLICT. The records' own summaries (Round 2 record section 13; Round 4
record section 6; Round 6 record section 6; Round 8 record section 6 and addendum) list what each round adds; the
checks' sections A and B list the verdicts. Points to watch:
- P1/P2 (Round 2): all 30 + 16 corrections; MISSED P1-M01 to M04, P2-M01, M02, M04, M05 adopted, P2-M03 not; F-1
  (section 2); Claude's added corrections P1-S123 (the delivery_enabled row) and P2-S139; precisions at P1-S002,
  P1-S102, P1-M02, P1-M03; P2-M04 recorded once in P2 with a pointer from P1-S037; the L1-093 and L1-090 field
  replacements and R-49's owner text, as Revision 3 gives them; P2's "ledger Lnnn" citations become item IDs (rule 11).
- P3/P4 (Round 4): 10 + 6 corrections, 5 + 3 MISSED; L1-004 rewording; H-2 (P3-S018 cites P3-S025); H-4 (P4-S026 and
  P4-S174 full paths; the broken path at P4 draft line 441); P4-M03 adds a pointer to the FH-38 sites in P4-S077; the
  S090 grep sites; BC-01 (P3-S033) and BC-02 (P4-S145) exactly as the binding record's "as it must read" texts.
- P5/P6 (Round 6): 19 corrections (P5-S107 upheld in part) and 12; 5 + 3 MISSED; precisions (P5-S017 infinite tick,
  P5-S027 OverflowError, P5-M03 sweep order, P6-M03 SS L531, P6-S122 first submit only); H5-1 (P6-S142 pointers to A15
  and A03); H5-4 (P5-S091 "A12's"); the "OM" citation fix in the P5 check (S105, M05 mean broker/order_monitor.py);
  the MON abbreviation line in the P6 draft fixed to broker/order_monitor.py.
- P7 (Round 8): 39 corrections, P7-M01 and P7-M02 adopted, precisions P-1 to P-5, addendum Rev 1 P-6 to P-8. P7-S095
  row 7: condition (d) FAILS (P-2), carried as the resolved outcome with a "Resolution" line citing P-2; the check
  file itself stays as it is. P7-M01: the closing order "is then attempted" (P-3). P7-M01 and P7-M02 keep the labels
  and KNOWN DEFECT test results that the check and the Round 8 record give them (FACT for the code; INTERPRETATION for
  the outcome; occurrence UNKNOWN / NOT ESTABLISHED; M01 (d) fails, M02 (a) fails; no KNOWN DEFECT): never upgraded.
  P-1 keeps NaN and +inf apart, with the band gate and the LONG/SHORT difference; the adapter's NaN handling stays
  A04's.
- BC-01 and BC-02: fill the binding record's section 4 table in the assembly log (entry, evidence file, section,
  statement, the applied text quoted); the applied text must equal the record's text character for character.

## 5. The seven evidence files
Header, as A10's: title "# A11 evidence: <part title> (part Pn)"; Status (rule 10); Date 2026-12-12; Revision history
(first version, 2026-12-12: assembled from part Pn under D-52 D4; writer and checker runs; counts: N draft statements
carried in part order, X as written, Y in corrected form with the markers used, Z added at check, the non-adopted
items and removals, total; "Nothing dropped, merged or renumbered"); Purpose and scope (the part's allocation from plan
section D and its brief); Source (baseline 970aabf, read-only clone, D-07 exclusions, nothing run, no endpoint;
algocore_system main 1c164c9); Related documents. Then "## 0. Conventions" (the draft's abbreviations and conventions,
the statement format of rule 3), then the draft's sections and statements in order. Drop the draft's own header block
and its working "STATUS:" lines; keep everything else.
You may write Python 3 standard-library scripts in ASSEMBLY/tools/ and run them with `python3 -I -B` on the drafts,
checks and your own files (never on a legacy file, never importing legacy code) to merge each draft with its check's
verdict lines and to count IDs; then apply the corrections by editing.

## 6. evidence/A11_SOURCE_FILE_INVENTORY_2026-12-12.md (INV entries; no part statement carried)
1. The nine A11 index paths: path, baseline line count (`git show 970aabf:<path> | wc -l`) and bytes (`| wc -c`).
2. The protective and exit code in A10's files under D-52 D1: ledger rows FH-01 to FH-35 studied, FH-36 to FH-38 cited
   only, with their ranges as in ledger Revision 3.
3. Every other legacy file the parts cite: tracked path (resolve against `git ls-tree -r --name-only 970aabf`; a bare
   name only where exactly one tracked file has it), line count, and its owner from the Master System Investigation
   Index (the topic's Paths line or the Appendix A row, with the index line); where the index names no owner, say so.
4. Coverage matrix A: the 140 functions of plan annex 1, each with its part, the statements that study it and the STUDY
   section. A function with no statement: "(NOT COVERED — reported to Claude)".
5. Coverage matrix B: ledger rows FH-01 to FH-38, each with its part, statements and STUDY section.

## 7. evidence/A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md (the ledger's content as evidence, with the disposition)
1. Conventions (sources: ledger Revision 3; the parts' inherited-item statements; checks' sections C; D-52 D2/D3).
2. The 100 L1 items, 3. the 9 L2 items: ledger ID, original topic and ID, owner-row text, classification, status and
   treatment copied unchanged from Revision 3; A11 part(s), primary first; the statements holding the A11 side; the
   check's verdict on that answer; the A11-side disposition (answered, with label; stays UNKNOWN; pointer to; answer
   text corrected at check or E4, with reference).
4. The 54 M1 records (section 7 of the ledger), 5. the 6 M2 pointers, in the same form.
6. The 25 L4 Open Issues Register entries: unchanged, with their topics; A11-side statements where the parts give any.
7. The reconciliation notes M3 to M6 and section 8 (A10 closure items), as facts from the ledger.
Each item appears exactly once in its table; counts must equal the ledger's (100, 9, 54, 6, 25). Nothing is
reclassified; no earlier topic's ID, owner, classification, status or treatment changes.

## 8. A11_STUDY_2026-12-12.md (in ASSEMBLY/)
Header as A10's STUDY (title "# A11 — STUDY: Position management, protection and trade exits"; Status; Date; Revision
history: first version, assembled ...; Purpose and scope; Source; Related documents: Documents 04 to 08, the index
entries A10 to A13, A15, A19, the Decision Register D-07, D-17, D-21, D-25, D-42, D-44 P4, D-45, D-48 B1/B2, D-49,
D-52; the direction and the plan as working files, not kept, D-17; the approved A01 to A10 records; the registers);
the statement-ID key (which evidence file holds which IDs) and the abbreviations. Then:
1 Purpose, scope, exclusions, baseline and method: 1.1 purpose and scope; 1.2 exclusions and boundaries (D-52 D1,
  D-49 Q1 (b), the A04, A09, A12, A13, A15 and A19 boundaries, Live-only); 1.3 baseline; 1.4 method (section 10 below,
  as given); 1.5 assembly notes (your CONFLICT and NOT COVERED items, each "reported to Claude"); 1.6 runtime evidence
  limit; 1.7 labels (no ISSUE or MATCH; no KNOWN DEFECT; list the KNOWN DEFECT tests the parts made, with statements);
  1.8 where the 34 questions are answered (table: question A1 ... H34 -> STUDY sections -> statements; the plan's
  question map gives the parts); 1.9 security restriction.
2 A11 in brief.
3 to 8: one section per part P1 to P6 (subsections following the part's own sections).
9 The cross-part synthesis (P7): states and transitions (A4), races and sequencing (D16, E18), idempotency (E20), the
  A12 handoff (G27), sources of truth (G28).
10 Configuration (H29), 11 threads, locks and callbacks (H30), 12 restart and recovery (H31), 13 errors (H32),
  14 boundary map (H33), ending with the one lead for another topic in the Round 4 record, section 6 (the ORC
  L4088-4089 comment on alert_watcher), as a pointer citing that record and P1-S085, P3-S020 and P7-S093.
15 Inherited items, M1 records and pointers (summary; the full disposition is evidence file A11_PRIOR_TOPIC_HANDOFFS).
16 Intent sources (as the parts record them; no comparison).
17 UNKNOWN / NOT ESTABLISHED (consolidated, IDs A11-U-01 onward, each with its statements; H34).
18 Points for the AUDIT (consolidated from every part's AUDIT-point list and P7-S118 as corrected; no classification).
19 Scope questions: 19.1 OPEN FOR RAMA: P7-S129, P7-S130 and P7-S132 (P7-SQ1 to SQ3, SQ2 as corrected), nothing
  else; 19.2 answered: P7-S131 per P-6; 19.3 allocation notes (not questions for Rama): P7-S119 and P7-S120 per P-7,
  P7-S121 to P7-S128 per P-8, each with its allocation note and reference.
20 Evidence index (the nine evidence files: statement ranges, counts, lines and SHA-256 at assembly).
Every factual sentence of the STUDY cites the statements it rests on and says nothing they do not; where the STUDY
summarises a corrected statement, it follows the corrected form.

## 9. Your files, saving and the assembly log
- Write only inside /home/user/a11_fieldwork/ASSEMBLY/: A11_STUDY_2026-12-12.md, evidence/ (the nine files),
  tools/ (your scripts), A11_ASSEMBLY_LOG.md, A11_ASSEMBLY_START_LOG.md and PROGRESS_LOG.md. Nothing else, nowhere
  else, not even /tmp.
- A11_ASSEMBLY_LOG.md (a working file, not part of the STUDY): the correction ledger (section 4); the BC table; "Notes
  for Claude" (every CONFLICT, NOT COVERED item and other note, each with file:line); the self-check results (section
  11); the counts.
- Save, log ("<IST time> assembler <step> done") and run bash /home/user/a11_fieldwork/tools/backup_wip.sh "assembler
  <step>" after each evidence file is merged, after every 25 correction-ledger rows applied, after each of the
  inventory and the handoffs file, after every three STUDY sections, and in any case at least every 15 minutes. Each
  backup must print SAVED AND VERIFIED. If resumed after a stop, read PROGRESS_LOG.md, the assembly log and your saved
  files first and continue from the last saved point.

## 10. Method facts for STUDY section 1.4 (given by Claude; write them as given, in full sentences)
- D-52 D4: seven parts, each written by one read-only helper and checked statement by statement by a second, in eight
  rounds of at most two helpers (runs 1 to 14); after each round Claude checked the returns and resolved every
  checker verdict by the code (E4 records), ChatGPT reviewed each round, and Rama gave the go for the next.
- Runs (11-Dec-2026 unless stated; IST): R1 runs 1-2, P1 and P2 writers, 12:06-12:50; R2 runs 3-4, P1 and P2
  checkers, 13:39-14:32; R3 runs 5-6, P3 and P4 writers, 15:28-16:15; R4 runs 7-8, P3 and P4 checkers, 17:40-18:00;
  R5 runs 9-10, P5 and P6 writers, 19:00-19:33; R6 runs 11-12, P5 and P6 checkers, 21:00-21:25; R7 run 13, P7 writer,
  22:19-23:13; R8 run 14, P7 checker, 23:38 (11-Dec) to 00:25 (12-Dec); R9 run 15, this assembly; R10 run 16, the
  assembly check; then Claude's independent check.
- Model and effort: Claude Opus 5.5 throughout. D-52 D5 set max effort for helpers on 11 and 12 December 2026; Rounds
  1 to 3 ran at max. Rounds 4 to 8 ran at xhigh effort, each authorised by Rama before the round as a separate
  variation from D-52 D5 (11-Dec-2026: Round 4 at 17:19 and 17:39 IST; Round 5 at 18:29; Round 6 at 20:59; Round 7 at
  22:19; Round 8 at 23:37); D-52 is unchanged, and the variations are recorded in a new Decision Register entry with
  this STUDY's commit. Round 9: write "[Round 9 and 10 effort: completed by Claude at the independent check]".
- Recorded deviations: Round 2, the P1 checker's 18-minute gap between saves and a P2 checker file under /tmp
  (deleted); Round 4, both checkers saved in batches larger than 25 statements (no 15-minute gap); Round 5, two access
  slips by the P5 writer (it read the line counts of other parts' progress logs, and one unfiltered search printed
  lines of two legacy documents); Round 8, from 23:52 IST the P7 checker's progress-log lines omit the date and "IST".
  No loss of work and no change to main followed from any of them.
- Binding corrections: on ChatGPT's Round 3 review and Rama's decision (Option A, 11-Dec-2026 17:25 IST), the drafts
  stayed unchanged and two corrections (BC-01 to P3-S033, BC-02 to P4-S145, with the variants N-1 and N-2 that Rama
  adopted at 17:40 IST) are applied at assembly text for text.

## 11. Self-check before your final save (record the results in the assembly log)
- Each evidence file: every draft ID once, in order, plus the adopted MISSED IDs; counts equal section 2 plus the
  adopted MISSED items (a script count).
- Every correction-ledger row DONE or CONFLICT; BC-01 and BC-02 equal to the binding texts character for character.
- P7-S095 row 7 carries (d) FAILS with the P-2 reference; P7-M01 says "attempted"; P7-S131 per P-6; P7-S119 and
  P7-S120 per P-7 and P7-S121 to P7-S128 per P-8 (label FACT, allocation note in place of the OPEN FOR RAMA line); no
  OPEN FOR RAMA line left in P7-S119 to P7-S128 or P7-S131; STUDY 19.1 lists exactly P7-S129, P7-S130, P7-S132.
- All 34 questions mapped in STUDY 1.8; all 140 functions and 38 FH rows in the coverage matrices; 100 + 9 + 54 + 6 +
  25 items each disposed once.
- No ISSUE or MATCH classification, no KNOWN DEFECT label, no "approved" outside "not approved"; nothing written
  outside ASSEMBLY/.

## 12. Hand-back
The files written with their SHA-256; per evidence file: carried, as written, corrected, added at check, not adopted,
total; correction-ledger totals (DONE, CONFLICT); the BC table; every note for Claude (with location); coverage and
disposition completeness; any deviation from this brief; the last SAVED AND VERIFIED line.
