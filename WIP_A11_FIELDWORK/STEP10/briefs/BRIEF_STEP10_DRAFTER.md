# A11 STEP 10 — DRAFTING HELPER (read briefs/BRIEF_STEP10_COMMON.md first; all its rules apply)

First version (20-Dec-2026).

Role: the drafting helper ("step10-drafter"). You write the A11 RECONCILED TOPIC RECORD, a DRAFT, from the files
committed at 10a51ac, in the structure of the step-10 plan, Revision 1, section 3 (restated in section 2 below). The
lists of records and entries are made by your scripts; the prose is yours. A checking helper later checks the record
independently against the committed files (plan section 4, checks R1 to R10); then Claude checks both. Write for that
checker: every list traceable to a script and its raw output, every statement to a file, section and line (or an ID)
at 10a51ac.

## 1. Your folder and outputs (all under /home/user/a11_step10_fieldwork/draft/)
- START_LOG.md: the pin checks of your prompt, with their output, and the record's file name.
- A11_RECONCILED_TOPIC_RECORD_<DATE>.md, where <DATE> is the IST date (YYYY-MM-DD) on which you create the skeleton.
  Keep the name on resume and never rename the file. The plan names the record by the date its first complete
  version is finished: the header's Date field gives that date, and Claude applies the final file name when the
  record goes into the topic package (step 11). Markdown, in the A10 record's style (bold field names in the header,
  numbered sections, tables).
- work/lNN_<subject>.py: the scripts that make the record's lists and counts (NN = 00 to 98), work/lib.py if you need
  shared helpers, and work/l99_selfcheck.py. Each script takes no hidden input: it reads REPO through
  `git -C /home/user/a11_step10_ro/algocore_system show 10a51ac:<path>` (subprocess) or a file under inputs/, and
  writes its full raw output to raw/LNN_<subject>.txt. Scripts are re-runnable and deterministic (sorted or
  source-ordered output, no timestamps inside raw files).
- raw/LNN_<subject>.txt: the raw outputs. The record's lists and tables are taken from them.
- DRAFTER_SELF_CHECK_<DATE>.txt: your self-check (section 4), plain text, lines of at most 120 characters.
- Nothing else. The checking helper's folder (check/) is not yours.

## 2. Structure and content of the record (the plan's section 3 governs)
Header, in the A10 record's form:
- **Status:** DRAFT (A11 step 10; Decision Register D-58): prepared by the read-only drafting helper from the files
  committed at algocore_system main 10a51ac only; not yet checked; not approved; A11 is not closed.
- **Date:** the IST date on which the first complete version is finished. **Revision history:** first version.
- **Purpose and scope**, **Sources** (each source file with its SHA-256, first 8 characters, and last commit, from
  START_LOG.md; the baseline trading-system-prod-snapshot 970aabf (D-21), through the STUDY and the AUDIT only, not
  opened), **Related documents**.
Sections:
- 1 How to read: 1.1 parts and labels; 1.2 the baseline 970aabf and the runtime evidence limitation; 1.3 security.
- 2 Scope and coverage: the index entry A11; D-52 to D-58; the STUDY, the AUDIT, the issue discussion B00 to B22 and
  step 9; how this record was made (this helper, its scripts, the checks still to come, and the working material
  used, named as such); what could not be covered.
- Part A, study findings (reconciled):
  3 A11 in brief (STUDY 2).
  4 Key facts by area: the STUDY's parts P1 to P7 (STUDY 3 to 9) and its sections 10 to 14, each fact cited to its
  STUDY section and statement ID.
  5 Cross-topic boundaries: the boundary map (STUDY 14); the A10 and A12 lines as D-52 and the STUDY record them.
  6 Refinements the AUDIT made to the STUDY: the 197 points for the AUDIT (AUDIT 2.2) as disposed of there, A-137
  CORRECTED, and the AUDIT 13.2 rows that name a STUDY statement; where Part A states a refined fact, mark it
  "[refined: ...]" with the AUDIT reference.
  7 The existing technical records, as the AUDIT used them.
  8 What the study could not establish (STUDY 17 and 19).
- Part B, audit conclusions:
  9 Method and totals (AUDIT 1.5, 14.1): the records by result, with FP-41 shown as retired and not counted; the
  MATCH records by ID, per part.
  10 KNOWN DEFECTs and severity words (AUDIT 1.6, 14.2): each category with its count, its unit and the record IDs
  behind it (S9-P04); the "latent" and "minor" counts; XF-61 and LC-25 shown as OPEN, A11-72 and A11-73 (S9-X03).
  11 The ISSUEs by part: one row per ISSUE record: ID, result as the AUDIT heads it, title in the AUDIT's words,
  treatment group (Audit Findings Register), Open Issues Register entry where there is one.
  12 The UNKNOWN / NOT ESTABLISHED items: one row per UNKNOWN record, and AUDIT 2.3's items.
  13 Intent-source conflicts (AUDIT 3 and the intent-sources evidence file), one row each.
  14 The STUDY's and the AUDIT's questions (for example STUDY 19; AUDIT 5.8 to 11.8 and 12) and their Open Issues
  Register entries.
  15 Cross-topic handoffs: the inherited items and the earlier-topic Open Issues Register entries, A11's side only
  (AUDIT 2.4, 2.5 and 4); A11's items by owner topic (AUDIT 13.1); earlier topics' items by their existing IDs.
- Part C, Rama's decisions:
  16 How the decisions were made: batches B00 to B22, the register commits and the read-backs, as the registers record
  them.
  17 Rama's statements about the legacy system (RS rows), as recorded.
  18 The treatments: every ISSUE finding's treatment and group, from the Audit Findings Register; ChatGPT's
  recommendations "carried forward, not approved"; the B22 suggestions "Phase 2 investigation inputs only"; each in
  the wording recorded.
- Part D, unresolved OPEN items:
  19 Questions and readings OPEN (A11-01 to A11-61), by kind, each with its status as recorded.
  20 The B22 entries (A11-62 to A11-83) and the records observations (AUDIT 13.2 and 15.4), as recorded.
  21 UNKNOWN items carried forward.
  22 Process deviations: one table, each group and event as the common brief's section 3 lists them (exact ID or
  "unnumbered", a short label with its time, its status and grouping as recorded, a pointer to where the committed
  files keep the detail); nothing renumbered, merged, accepted or rejected.
  23 Points carried forward: 23.1 points put to Rama with the package; 23.2 other points.
  24 Closure position (Document 04, section 11; Document 05, section 11.2), as a table: what is complete, what stays
  OPEN and where each item is tracked. Each OPEN item points to its Open Issues Register entry, which carries the
  question, impact, evidence, owner and next action; a missing field is listed as a POINT, not filled in.
  25 Evidence index: the committed files used (SHA-256, first 8, and last commit); one row per script (name, SHA-256,
  exact command, input commit, input files with SHA-256, raw output file, output count); the working material, named
  as such.
- 23.1 holds exactly one decision point, on the five AUDIT correction candidates N1 to N5 (D-58 (3)): each cell as
  committed (AUDIT line, section, cell, committed value); its candidate value from Claude's step-10 notes (working
  material, named as such); what the five change and do not change, as D-58 (3) records it; Rama's two options at
  package approval, (a) the AUDIT left as committed and the five listed as unresolved points, or (b) the five cells
  corrected in the AUDIT's approval revision under the same exact-diff review and approval, with no recommendation
  of yours;
  and, by script, every place in this record that quotes or counts one of the five cells. Any other matter you think
  Rama must decide goes into 23.2, marked "candidate for 23.1 (for Claude)"; Claude decides what is put to Rama.
- 23.2 holds the step-9 carry-over (S9-P01 and S9-P04 stated with their counts; S9-X02, where the actual-behaviour
  cell of SB-45 begins in the Audit Findings Register, with no action proposed; S9-X03 as A11-72 and A11-73, OPEN) and
  your POINTS, P-01 onward: two committed sources that disagree (both sides, with references); a figure in the plan
  or this brief that your scripts do not reproduce; anything only the legacy code or Rama could settle.
- The figures in the plan and in this brief (for example 333 records, 194 ISSUE, 14 UNKNOWN, 125 MATCH, 197 points,
  169 inherited items, 29 earlier-topic entries, 208 Audit Findings Register entries, 129 "latent", 13 "minor",
  IC-001 to IC-032, RS-01 to RS-15, A11-01 to A11-85) are the plan's. The record states the counts your scripts make;
  a difference from a figure in the plan or this brief is a POINT in 23.2, never adjusted either way.
- When a section is finished, its "STATUS: IN PROGRESS" line is replaced by its content; the finished record has no
  STATUS lines.

## 3. Script-made lists and counts (plan section 3; checks R1 to R3 and R10)
- Made by script from the committed files, at least: the MATCH IDs per part (9); the KNOWN DEFECT and severity-word
  counts with the IDs behind each (10); the ISSUE rows (11); the UNKNOWN rows (12); the conflict rows (13); the
  question-to-entry map (14); the handoff lists (15); the treatments and groups of the Audit Findings Register's A11
  entries (18); the Open Issues Register's A11 entries with their status (19, 20); the deviations table (22); the
  places that quote or count the five cells (23.1); the evidence index's file hashes (25). The prose is yours.
- Each list's rows come from its raw file unchanged in content (setting them out as a Markdown table is fine; each
  cell's text is the source's text). Under each list, a one-line pointer to its row in section 25.
- Each list's raw output shows uniqueness (no ID twice), completeness (each ID of the source set once, none added) and
  the mapping of each field to its source (where each cell's text was read), as R1 and R2 require.
- Run each list script twice and compare the SHA-256 of its raw output (R10); record the result in the self-check.
- Read the AUDIT (13,434 lines, 2.3 MB) and the Audit Findings and Open Issues Registers (over 2 MB each) by script.
  Read passages with sed -n on a cached copy that a script of yours wrote from `git show` (its SHA-256 checked
  against inputs/COMMITTED_PINS.tsv). Do not read these files whole into your context.

## 4. Self-check (before the final backup)
By script where a check can be scripted (work/l99_selfcheck.py, raw/L99_selfcheck.txt) and by reading where it
cannot, written up in DRAFTER_SELF_CHECK_<DATE>.txt, one entry per check of the plan's section 4, each PASS or the
POINT IDs it raised:
R1 each AUDIT record once, with result, classification, severity word, latent label and KNOWN DEFECT position as in
the AUDIT, FP-41 retired (uniqueness, completeness, field mapping); R2 each Open Issues Register and Audit Findings
Register A11 entry once, with status, treatment and group as recorded; R3 every count against its raw file, with its
unit; R4 every citation resolves at 10a51ac and every quotation is word for word; R5 the parts kept distinct; R6
labels, the runtime limit, the Phase 2 wording, no "approved" for what Rama has not approved; R7 each OPEN item
points to an entry with the five fields of Document 05, section 11.2; R8 the step-9 carry-over, and each deviation
pointer resolving to one place; R9 every save scanned with exit 0 (the backup's scan); R10 every list script re-run,
same bytes.
The self-check is yours; the checking helper repeats every check independently. Never change a count, a status or an
ID to make a check pass: record a POINT.

## 5. Order of work and saving
(1) START_LOG pin checks; (2) the skeleton (header and every heading of section 2, each followed by "STATUS: IN
PROGRESS"), a log line and a backup (SAVED AND VERIFIED); (3) the header with sections 1 and 2; (4) Part A, sections
3 to 8; (5) Part B, 9 to 15; (6) Part C, 16 to 18; (7) Part D, 19 to 25; (8) the self-check; (9) the final save and
backup; (10) the hand-back, as the common brief says.
Save, log and back up after the header with sections 1 and 2, after each of sections 3 to 25, and after the
self-check; and in any case at least every 15 minutes.
Your context may be compacted during a long run: your saved files and PROGRESS_LOG.md are what you resume from.
