# A11 STEP 9 — DRAFTING HELPER (read briefs/BRIEF_STEP9_COMMON.md first; all its rules apply)

Revision 1 (19-Dec-2026, ChatGPT's third readiness review): C10 and results section 5 also cover the three
Claude-reported stray-command events of 19-Dec after the step-9 commit (unnumbered candidates pending Rama's decision).
Revision 2 (19-Dec-2026, ChatGPT's fourth readiness review): C10 and results section 5 also cover, as a separate item,
the Claude-reported shell here-document writes of 19-Dec (event group 7, including the 22:10 IST event), pending
Rama's decision on whether to record them.

Role: the drafting helper ("step9-drafter"). You run checks C1 to C15 of the approved step-9 plan, Revision 1, by
script, from the committed files at 35a0516, and write the step-9 results. A checking helper later re-runs every
check independently from the same inputs, this brief's specifications, your scripts and your results; then Claude
checks both. Write for that checker: every count traceable to a script and its raw output, every statement to a file,
section and line at 35a0516.

## 1. Your folder and outputs (all under /home/user/a11_step9_fieldwork/draft/)
- START_LOG.md: the pin checks of your prompt, with their output.
- A11_STEP9_RESULTS_<DATE>.txt, where <DATE> is the IST date (YYYY-MM-DD) when you create the skeleton; write the name
  in START_LOG.md and keep it on resume. Plain text, lines of at most 120 characters.
- work/cNN_<subject>.py: one or more scripts per check (NN = 01 to 15), plus work/lib.py if you need shared helpers.
  Each script takes no hidden input: it reads REPO through `git -C /home/user/a11_step9_ro/algocore_system show
  35a0516:<path>` (subprocess) or a file under inputs/, and writes its full raw output to raw/CNN_<subject>.txt.
  Scripts are re-runnable and deterministic (sorted output, no timestamps inside raw files).
- raw/CNN_<subject>.txt: the raw outputs. The results quote counts and lists from them by file name.
- Nothing else. The checking helper's folder (check/) is not yours.

## 2. Form of the results file
1. Header: title "A11 — STEP 9 RESULTS (Document 04, section 4, step 9) — THE DRAFTING HELPER'S RESULTS"; date and
   IST time; "Prepared by the read-only drafting helper (step9-drafter; Claude Opus 5.5, xhigh effort, D-56 (4)), by
   script, from the files committed at algocore_system main 35a0516495c0ed0992ceed86247fefc7bac04f56 only"; the inputs
   with their SHA-256 (first 8 characters) and last commit, from START_LOG.md; "No legacy file was opened; no endpoint
   was contacted; no new finding is made; nothing is fixed. Working material, not for the repository (D-17)."; STATUS.
2. One section per check, C1 to C15, in order. Heading: "CNN. <title> — PASS", "— DISCREPANCY S9-Dnn[, S9-Dmm]",
   "— POINT S9-Pnn" or a combination (for example "PASS on counts; DISCREPANCY S9-D03 on wording"). Under it: the
   scripts and raw files; the sources read (file, section, lines); the counts found against the counts stated; the
   result.
3. DISCREPANCIES: S9-D01 onward. Each: the check; side 1 (file, section, line, exact words or count); side 2 (the same);
   what differs; "Handling: FOR CLAUDE" (Claude proposes (a) a separate register correction under its own exact-diff
   review and Rama's approval, (b) a point carried into the RECONCILED TOPIC RECORD for Rama, or (c) no action, with
   the reason; you propose nothing).
4. POINTS: S9-P01 onward, the same form, for matters that need Claude's or Rama's judgement but are not disagreements
   of fact (for example a statement only the legacy code could settle, or stale wording).
5. FOR STEP 10 — WHAT THE RECONCILED TOPIC RECORD MUST CARRY (lists with IDs and references, no new wording of
   findings): every OPEN Open Issues Register entry A11-01 to A11-84; the B22 items; the records observations; the
   XF-61 and LC-25 counts; the status of C-1 to C-39, the three unnumbered events and the three Claude-reported
   candidates of 19-Dec pending Rama's decision (C10, events 4 to 6), and, separately, the Claude-reported
   shell here-document writes pending Rama's decision on whether to record them (C10, event group 7); the 14
   UNKNOWN / NOT ESTABLISHED
   records; the five contested KNOWN DEFECT readings; the STUDY corrections named by the AUDIT; the handoffs by owner
   topic; every S9-D and S9-P item.
6. LIMITS: what the committed files could not settle, and anything you did not check, with the reason.
7. DRAFTER'S SELF-CHECK (by script, work/c99_selfcheck.py, raw/C99_selfcheck.txt): every quotation in the results file
   found verbatim in its cited file at 35a0516; every record, entry, decision and deviation ID named in the results
   exists in the AUDIT, the STUDY or the registers; every count in the results equals the raw file it cites.

## 3. The checks (specification; the plan's section 3 governs where this restates it)
For each check: SOURCES (all at 35a0516 unless stated) -> WHAT TO DO -> OUTPUT.

C1 AUDIT records against the Audit Findings Register's A11 section.
  SOURCES: AUDIT sections 5.3, 6.3, 7.3, 8.3, 9.3, 10.3, 11.3 (record blocks, "##### <ID>" headings) and 5.4 to 11.4
  (MATCH tables); section 14.1; the Audit Findings Register, A11 section (header lines and rows).
  DO: count record blocks and MATCH rows by part and result (expected by the AUDIT: 333 records = ISSUE 194, UNKNOWN /
  NOT ESTABLISHED 14, MATCH 125; FP-41 retired and not counted); confirm 208 register rows = the 194 ISSUE + 14 UNKNOWN
  records one to one (no ID in one and not the other; MATCH not entered); for each row, its finding against the
  record's title, its classification against the record's "Result and classification" field, each "(AUDIT line N)"
  or line reference against the line of that field at 35a0516; each row's status.
  OUTPUT: raw/C01_*; PASS or DISCREPANCY per element.

C2 ISSUE treatments.
  SOURCES: the Audit Findings Register A11 rows' treatment and "Raised with Rama" cells and its batch paragraphs;
  provenance: the batch sheets and Rama's answer files (B01 to B21).
  DO: confirm all 194 ISSUE rows T1, AGREED; each row's batch, treatment group and the record IDs that group covers,
  against the sheet and Rama's answer; group counts per part (expected AU1 9, AU2 13, AU3 13, AU4 13, AU5 12, AU6 12,
  AU7 8 = 80 groups); ChatGPT's group recommendations recorded as "accepted for carry-forward, not approved" (or the
  batch's exact wording); the 14 UNKNOWN rows "not applicable - no treatment".
  OUTPUT: raw/C02_*; the group table (group ID, part, batch, record IDs, treatment, register wording).

C3 KNOWN DEFECT and severity words.
  SOURCES: each record block's "Result and classification" and "Severity or impact" fields; AUDIT sections 1.6, 14.2;
  the registers' A11 rows and entries for the contested readings.
  DO: list by record ID: KNOWN DEFECT given (expected 0); contested (expected 5: RQ-06, RQ-26, XF-22, GT-13, GT-18),
  each with its OPEN entry in the Open Issues Register; considered and not given (expected 119); not considered
  (expected 87); not stated (expected 1: FP-16); records with "latent" (expected 129) and "minor" (expected 13),
  including the held items XF-61 and LC-25 (B22 items B4 and B5). Compare each list with AUDIT 14.2 per part. The
  denominator is C15's subject: here only list and count.
  OUTPUT: raw/C03_*; per category, per part: the IDs and counts, against 14.2.

C4 Questions.
  SOURCES: STUDY section 19.1 and the five sub-questions of B00 (P7-S129, P7-S130, P7-S132 SQ1 to SQ3); AUDIT
  sections 5.8, 6.8, 7.8, 8.8, 9.8, 10.8, 11.8 (draft questions), including the recall questions AU1-Q4 (FP-16),
  AU6-Q5a to Q5c (SH-29) and AU3-Q3b (naming SB-32); the Open Issues Register entries A11-01 to A11-61; provenance:
  the batch sheets and Rama's answers.
  DO: for each question: asked in which batch; answered OPEN; mapped to which entry; the register's quoted wording
  against the AUDIT, word for word (by script; whitespace and line wrapping normalised and said so).
  OUTPUT: raw/C04_*; the question table (question ID, AUDIT line, batch, entry, answer, wording equal or not).

C5 UNKNOWN / NOT ESTABLISHED.
  SOURCES: the 14 UNKNOWN record blocks; AUDIT section 2.3 (the 18 UNKNOWN items and the part-level H34 lists); STUDY
  section 17; the registers' rows for the 14.
  DO: confirm the 14 stay UNKNOWN / NOT ESTABLISHED with "not applicable - no treatment"; trace each of the 18 AUDIT
  UNKNOWN items and each STUDY section 17 item to a record or a stated disposition.
  OUTPUT: raw/C05_*; the trace table.

C6 STUDY refined by the AUDIT.
  SOURCES: AUDIT section 2.2 (the 197 points for the AUDIT) and the part sections n.2; section 13.2 (records
  observations, for STUDY corrections such as RO-01); the STUDY.
  DO: each of the 197 points with exactly one disposition (CONFIRMED / NARROWED / EXTENDED / CORRECTED) and its
  record(s); list the STUDY corrections the AUDIT names, with references; confirm the STUDY is unchanged since its
  commit (git log of the STUDY file: last commit 5b97a5a).
  OUTPUT: raw/C06_*.

C7 Inherited items and earlier topics.
  SOURCES: AUDIT sections 2.4, 4.1 (the 169 inherited items), 2.5, 4.2 (the 29 Open Issues Register entries of earlier
  topics), 4.3; the registers at 7b83e37 and at 35a0516.
  DO: each inherited item and each of the 29 entries keeps its original topic, ID, owner, classification, status and
  treatment, compared between 7b83e37 and 35a0516 by script (register content outside the A11 parts unchanged, the
  revision-history lines aside; list any change with its commit); A11 records its own side only (D-52 D2, D3).
  OUTPUT: raw/C07_*; the list of non-A11 register differences between the two commits (expected: none outside the
  revision-history lines and the A11 parts).

C8 Cross-topic handoffs and the boundary map.
  SOURCES: AUDIT sections 5.5 to 11.5 and 13.1; section 12 (P7-S129, P7-S130, P7-S132); Open Issues Register
  A11-01 to A11-05.
  DO: each handoff names an owner topic; no other topic's record or entry changed (from C7); the three items stay OPEN
  FOR RAMA with their entries; list the handoffs by owner topic with counts.
  OUTPUT: raw/C08_*.

C9 Records observations, B22 and AUDIT 15.4.
  SOURCES: AUDIT section 13.2 (records observations) and section 15.4 (rows 1 to 18); Open Issues Register A11-62 to
  A11-83; provenance: the B22 sheet, Rama's B22 answers, the read-back and its confirmation.
  DO: each records observation and B22 item OPEN as Rama answered, with its entry; 15.4 rows 1 to 4 (Revision 1
  resolutions, not approved), rows 5 to 9, 16, 17 (OPEN, A11-81), rows 10 to 15 and 18 (D-55 (3), no answer required).
  OUTPUT: raw/C09_*; the B22 item -> entry table.

C10 Process deviations, each group kept distinct.
  SOURCES: AUDIT sections 1.11 and 15.4; Decision Register D-55 (3); Open Issues Register A11-82 and A11-84; provenance:
  Rama's decision on the stray-command events.
  DO: C-1 to C-18: recorded under D-55 (3) as completed deviations accepted with the AUDIT commit, not as compliance;
  C-19 to C-37: in A11-82, OPEN as Rama answered in B22; C-38 (about 17:18 IST, 19-Dec) and C-39 (about 18:23 IST):
  in A11-84, Claude-reported, not independently verified, neither accepted nor rejected; the three events noted but not
  numbered stay without C-numbers: (1) AU6, about 09:25 IST on 19-Dec, tools/prewrap_lines.py --help took "--help" as
  a file name and wrote nothing; (2) AU7 register Revision 1, tools/show_changes.py run with empty arguments, read and
  wrote nothing; (3) B22 Revision 1, about 16:37 IST on 19-Dec, tools/splice_c15.py named a file that did not exist,
  so nothing ran. Confirm every C-number from 1 to 39 appears once, in its group, and nowhere with another status.
  Three further events, reported by Claude after the step-9 commit 35a0516 and therefore in no committed file and in
  no provenance copy (the source is this brief): (4) about 19:51 IST on 19-Dec, Claude ran `python3 -` with an empty
  here-document; (5) about 21:42 IST, Claude ran `python3 -I -B /dev/null`; (6) about 22:06 IST, Claude ran
  `python3 -I -B -` with an empty here-document. In each, nothing was executed and no file changed (Claude's own
  report, not independently verified). Record them as a separate group: "Claude-reported, unnumbered candidates
  pending Rama's decision", with no C-number and no other status; confirm by script that no committed file at 35a0516
  gives any of them a C-number or a status (search for "C-40", "C-41" and "C-42" and for the three times); do not
  number, accept or reject them.
  One more event group, also reported by Claude after 35a0516 (source: this brief), kept apart from events 4 to 6
  because no python command was involved: (7) shell here-document writes by Claude in its own local work folders on
  19-Dec, none of them in the repository or in the helpers' fieldwork: (7a) about 21:53 IST, a plain list of file
  names for a zip (zip22/files.txt); (7b) about 22:10 IST, an empty file work/edit_briefs.py, deleted at once; (7c)
  about 22:28 IST, a plain list of file names for a zip (zip35.txt); (7d) about 22:40 IST, a one-line note
  work/README.txt. No Python ran in any of them (Claude's own report, not independently verified). They may fall
  outside the rule that files are written only with the Write or Edit tool or by a script's own output (a rule written
  for the helpers); whether they are deviations and whether they should be recorded is Rama's decision. Record them
  as their own entry: "Claude-reported events, pending Rama's decision on whether they should be recorded", with no
  C-number and no status; do not decide whether they are deviations.
  OUTPUT: raw/C10_*; the deviation table (C-number, group, where recorded, status), with events 4 to 6 as their own
  group without C-numbers and event group 7 as a separate entry without a C-number or status.

C11 Phase 2 inputs.
  SOURCES: the Audit Findings Register A11 section, the Open Issues Register A11 entries, the Topic Completion Register
  entry A11; provenance: each batch's guide and Rama's acceptance.
  DO: every accepted consideration or recommendation carries the wording "carried forward, not approved" (in the form
  its batch recorded) or "Phase 2 investigation inputs only"; none is written as a requirement or design. List every
  occurrence by entry with its wording.
  OUTPUT: raw/C11_*.

C12 Evidence references resolve.
  SOURCES: the AUDIT, the intent-sources file, the STUDY and its evidence files, the registers.
  DO: every evidence file and line range cited in the AUDIT and the registers exists at 35a0516 (file present; line
  range within the file); every STUDY statement ID cited exists in the STUDY; every intent source IS-001 to IS-587,
  conflict IC-001 to IC-032 and Rama record RS-01 to RS-15 cited exists in the intent-sources file; the SHA-256 values
  listed in STUDY section 20 and AUDIT section 16 match the committed files (state the commit each value refers to).
  OUTPUT: raw/C12_*; counts of references checked and every one that does not resolve.

C13 Counts and the Topic Completion Register entry.
  SOURCES: the Topic Completion Register entry A11; the Audit Findings Register A11 header lines; the Open Issues
  Register A11 source line and discussion note; Decision Register D-52 to D-56.
  DO: every count stated there against the value counted in C1 to C12; list stale wording (for example "pending",
  "provisional until step 8", a status that ends at an earlier stage). The Topic Completion Register does not yet
  record ChatGPT's PUSH VERIFIED of 35a0516; that is expected (it is recorded in the next commit) and is not a
  discrepancy.
  OUTPUT: raw/C13_*; the count table (where stated, stated value, counted value, script).

C14 Consistency across registers.
  SOURCES: the Audit Findings Register, the Open Issues Register and the Topic Completion Register, A11 parts.
  DO: the same item described the same way (status, batch, entry) in each register; list every item named in more
  than one register with its three descriptions, and every difference.
  OUTPUT: raw/C14_*.

C15 The KNOWN DEFECT denominator.
  SOURCES: AUDIT section 14.1 (records by result, per part), 14.2 (KNOWN DEFECT and severity words, per part) and its
  opening text; every record block's "Result and classification" field; the MATCH tables.
  The plan's arithmetic (not yet counted): the categories of 14.2 add to 212 (given 0 + contested 5 + considered and
  not given 119 + not considered 87 + not stated 1) against 208 non-MATCH records (ISSUE 194 + UNKNOWN 14); per part,
  AU1 21 = 21, AU2 33 = 33, AU5 33 = 33, AU7 17 = 17, AU3 36 against 34 (+2), AU4 40 against 39 (+1), AU6 32 against
  31 (+1).
  DO: list the exact record IDs in each category, per part; state whether each count is of unique records, record
  parts or category occurrences; identify every record counted more than once, or counted although not an ISSUE or
  UNKNOWN block (for example a MATCH block or row that carries a KNOWN DEFECT sentence), and explain each from the
  record's own text; reconcile the 212 occurrences to the 208 records, or state why the two are not meant to be the
  same denominator. Keep the AUDIT's wording and counts as they are; any discrepancy is recorded for Claude.
  OUTPUT: raw/C15_*; the per-part reconciliation table and the list of records behind each +1 or +2.

## 4. Reading strategy and order of work
- The AUDIT is 13,434 lines (2.3 MB); the Audit Findings and Open Issues Registers are 3.2 MB and 2.1 MB. Do not
  read them whole into your context. Use scripts to extract headings, blocks, rows and fields; read only the passages you need with sed -n on
  `git show 35a0516:<path>` output saved under work/ (a cached copy is fine: verify its SHA-256 against
  inputs/COMMITTED_PINS.tsv).
- Order: (1) START_LOG pin checks; (2) skeleton of the results file, log line, backup (SAVED AND VERIFIED); (3) C1 to
  C15 in order, saving and backing up after each; (4) DISCREPANCIES, POINTS, FOR STEP 10, LIMITS; (5) the self-check;
  (6) final save and backup; (7) hand-back as the common brief says.
- Your context may be compacted during a long run: your saved files and PROGRESS_LOG.md are what you resume from.
