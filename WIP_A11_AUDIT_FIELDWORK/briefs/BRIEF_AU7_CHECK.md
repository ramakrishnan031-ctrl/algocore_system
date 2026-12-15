# A11 AUDIT AU7 CHECKER (read briefs/BRIEF_AUDIT_COMMON.md, then briefs/BRIEF_AUDIT_CHECK_COMMON.md; both govern)

Draft to check: /home/user/a11_audit_fieldwork/AU7/A11_AU7_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_AUDIT_DRAFT.md
(writer of Round 7, run 13; records LC-01 to LC-24: section 3 blocks LC-01 to LC-16, section 4 rows LC-17 to LC-24;
sections 1 to 12; 1388 lines). Expected SHA-256 at your start:
b93f445afe120ff22fed853dce22d9be2f469eb2c2430bd760db6d1ab126061d. If it differs, stop and report. Read only this file in
AU7/ (never AU7/START_LOG.md, AU7/PROGRESS_LOG.md, AU7/WORKING_NOTES.md or AU7/tools/: they are the writer's notes).
Writer brief: briefs/BRIEF_AU7.md (the map of the six checked parts, allocation, what AU7 audits, focused questions Q7,
Q8 and Q1's A10/A11 side, OPEN FOR RAMA in section 5, the row-key rule and tables 2.6.1 to 2.6.5 in section 6). Slice:
inputs/allocation/AU7_ALLOCATION.txt (108 lines: A 18, B 29, C 29, D 14, F 1, G 14, H 3; E none). STUDY sections 9 to
14 and evidence/A11_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_2026-12-12.md (135 statements) are leads; EV-HO
(evidence/A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md) holds the inherited items and Open Issues Register entries as quoted.
Your folder and output: /home/user/a11_audit_fieldwork/AU7_CHECK/A11_AU7_AUDIT_CHECK.md (BRIEF_AUDIT_CHECK_COMMON
section 2). Your check is Round 8 (where BRIEF_AUDIT_CHECK_COMMON section 2 says "Round 2" in the header, write "Round
8"). Proposed new records: "proposed LC-25" onward; your intent sources AU7C-IS-001 onward. The five existing legacy
technical records are in /home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/00_EXISTING_LEGACY_TECHNICAL_
RECORDS/ (read only).

## 1. The six checked parts (read-only inputs of AU7; pinned in your prompt)
AU7 is the cross-part part: its writer read the six checked parts (BRIEF_AU7 section 1). You may read the same twelve
files, and only these, read-only: AU1/A11_AU1_FIRST_PROTECTION_AUDIT_DRAFT.md, AU2/A11_AU2_PROTECTION_FAILURE_RETRIES_
EMERGENCY_EXIT_AUDIT_DRAFT.md, AU3/A11_AU3_SMART_TARGET_BREAKEVEN_SL_BREACH_AUDIT_DRAFT.md, AU4/A11_AU4_STRUCTURE_EXITS_
EXIT_FILLS_POSITION_CLOSE_AUDIT_DRAFT.md, AU5/A11_AU5_CNC_GTT_PROTECTION_AUDIT_DRAFT.md, AU6/A11_AU6_SLIPPAGE_AND_
SHADOW_RECORDS_AUDIT_DRAFT.md and the six AU<n>_CHECK/A11_AU<n>_AUDIT_CHECK.md files. Never any other file in AU1/ to
AU6/ or AU1_CHECK/ to AU6_CHECK/. The same rules as BRIEF_AU7 section 1 apply to you:
- A check's CORRECTED verdict applies over the draft; a CONFIRMED verdict leaves the draft's text.
- A checker's proposed records, contested KNOWN DEFECT readings, owner notes and scope notes are NOT resolved (Claude
  resolves them for all seven parts after this round). You do not resolve them either, and you do not decide between a
  writer and a checker of another part.
- You check AU7's use of the parts; you do not re-check the parts' records. If your evidence at 970aabf contradicts a
  checked part record, record the code fact in section H or I for Claude and leave the part record as it stands.
- Read selectively, to keep your working context small: never read the AU7 draft, a part draft or a check in full in
  one step. Use `grep -n` for IDs and subjects, then read only the line ranges you need (`sed -n` or the Read tool with
  an offset and limit). Where the AU7 draft's subjects sit: 1.1 clone checks, inputs and searches (L19); 1.3 intent-
  source search (L81); 1.4 focused questions (L96); 2.1 points (L116); 2.2 UNKNOWN items (L139); 2.3 inherited items
  and OIR entries (L169); 2.4 and 2.5 (L252, L257); 2.6 coverage and tables 2.6.1 to 2.6.5 (L263 to L459); section 3
  records LC-01 to LC-16 (L460 to L1147); section 4 MATCH rows (L1148); sections 5 to 12 (L1167 onward).

## 2. Open points to give a verdict on (evidence only; each asks whether, and none presumes the answer)
1. Cross-part form (BRIEF_AU7 section 1): for each of LC-01 to LC-16, whether it is cross-part (two or more parts, or
   a part and another topic) or covers an allocated item that no part record covers; whether any LC record restates a
   part record or a checker's proposal as its own finding; and whether each part record it cites as covering a subject
   is cited with the check's verdict applied (CORRECTED text where the check corrected it, and only there).
2. Pointer dispositions (sections 2.1 to 2.3): for each disposition by pointer, whether the named part record covers
   the subject in full, as the pointer states.
3. Unresolved proposals: whether the draft relies anywhere on a checker's proposed record or contested reading as a
   disposition or a fact (for example LC-05 against FP-16 and the AU1 check's proposal, 2.6.2 row 2 against proposed
   SH-57, 2.6.4 row 7 and section 12 item 5 against proposed GT-51); and whether the facts the draft states on those
   subjects are established from the code at 970aabf.
4. Thread facts (BRIEF_AU7 section 3 item 9): from the registration and dispatch code, whether OP's exit-retry tick
   callback and the tick dispatcher that calls ST.on_tick run on the same LiveFeed consumer thread (the draft cites
   data/live_feed.py L594-618 and main.py), recorded as facts only.
5. ORC's use of CGM's reconcile return (BRIEF_AU7 section 3 item 5; ORC call site only, A12's file): whether both ORC
   call sites discard the returned list (draft: ORC L437, L687; CGM L108-110) and whether a broker-gather failure
   raises an alert inside CGM (draft: CGM L441-445).
6. KNOWN DEFECT: none given and none contested; 15 records considered and not given (LC-01 to LC-07, LC-09 to LC-16);
   LC-08 not considered because (a) fails. Check each against all four conditions of the A01 AUDIT section 1.6 rule,
   and whether LC-08 or any MATCH row shows a mechanism that should have been considered.
7. Severity: "latent" with a stated basis in 12 records and "not minor" in others. Check each basis against the full
   definition of BRIEF_AUDIT_COMMON section 5 (alerts or awareness, detection of an unprotected position, recovery or
   restart, audit-trail integrity), and whether each "latent" is supported by the committed configuration.
8. Reachability (BRIEF_AU7 section 3 item 1; STUDY 9.1): whether every record and table row states, for each path it
   relies on, whether the path is reached at the committed configuration, and whether those statements agree with
   main.py's wiring and SYS at 970aabf.
9. Section 12 item 3 (an open point, not a record): check the static facts the draft gives (SS L2433; OM L661; SS
   L1818; CGM L549-556), whether the draft's treatment as an open point rather than a record follows BRIEF_AU7, and
   whether LC-24's MATCH result is consistent with those facts.
10. LC-16 (a DELIVERY trade closed through an OP exit leg costed as MIS and released as INTRADAY): check the facts on
    both paths, the result, and whether its owner and cross-references respect the boundary with the topics that own
    the cost and capital logic (their records not changed or reclassified).
11. R-11 (LC-17): search every form yourself, with the D-07 exclusions, for whether any A11 code calls or relies on the
    adapter's open-order list, and say whether the draft's searches and result hold.
12. OPEN FOR RAMA: the draft gives three dependent records (LC-03 on P7-S130, its GTT-route MATCH part; LC-07 on
    P7-S132 SQ2; LC-11 on P7-S132 SQ1, its A12-placed-exit part). Determine independently, from the exact wording of
    STUDY section 19.1, whether any other LC record or table row depends on P7-S129, P7-S130 or P7-S132, and whether
    section 10's pointer lists for the parts match the lists as the parts' checks correct them. Do not answer an OPEN
    FOR RAMA question or assign an owner.
13. Consolidated tables 2.6.1 to 2.6.5: check every row's file:lines and record citations; whether 2.6.1 has a row for
    every key that any A11 path reads, with the committed value as a FACT about the file and the production value
    UNKNOWN / NOT ESTABLISHED; whether 2.6.3 matches main.py's start-up and shutdown order; whether 2.6.4 names the
    classes each final handler catches (broker/rate_limiter.py; core/exceptions.py); whether 2.6.5's owners cite the
    Master System Investigation Index; and that no table row carries a result.
14. UNKNOWN items (2.2; slice D): whether each of the 14 stays UNKNOWN / NOT ESTABLISHED on the evidence, whether the
    static side recorded for each is right, and the H34 list (P7-S116, P7-S117).
15. Inherited items (2.3; slice B, 29 primary, plus the added sides B-028 and B-125 marked "disposition in AU4") and
    Open Issues Register entries (slice C: C-01 to C-25 on A11's side; C-b1 to C-b4 reference only): check every
    quote against EV-HO and the original record or register entry in /home/user/algocore_system, and whether anything
    is answered, re-asked, closed, re-owned or reclassified.
16. Focused questions (1.4): whether every sub-question of Q7, Q8 and Q1's A10/A11 side is mapped to records that
    answer it, and whether each mapping holds.
17. Records observations O-01 to O-04 and section 12 items 1 to 9: check each; for O-04, whether the existing technical
    record's teardown order and line numbers differ from main.py at 970aabf as stated.

## 3. Row form in sections A and B (Claude's return check counts these rows by script)
- Section A: one row per writer record, LC-01 to LC-24, in one main table: the first cell is exactly the record ID
  ("LC-07"), and a later cell begins with the verdict word (CONFIRMED, CORRECTED, NOT SUPPORTED or OUT OF SCOPE).
  If you later revise a verdict already saved, do not add a second main row: add one row for that record under a
  subsection headed "### A.2 Addenda" (one addendum row at most per record), saying what it supersedes.
- Section B: one row per slice line, in the main table: the first cell begins with the slice line's key as BRIEF_AU7
  section 6 writes it (for example "A-001", "B-002 L1-002", "C-01 A03-03", "C-b1", "D-U-01", "FH-37", "STUDY 9.1",
  "STUDY section 10", "P7-S001..P7-S133", "EV-HO", "P7-S129", "P7-S131", "P7-S119"), and a later cell begins with
  CONFIRMED or CORRECTED. A line that needs branch notes keeps one row and gives the branches inside it. A later
  revision goes under "### B.2 Addenda" (one row at most per line). The E-ID and FH outcome check follows the table.
- Rows for proposed records ("proposed LC-25") go in section C, not in section A's table.
