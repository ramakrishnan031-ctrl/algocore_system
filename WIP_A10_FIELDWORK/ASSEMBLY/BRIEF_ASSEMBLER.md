# A10 STUDY ASSEMBLER (read tools/BRIEF_COMMON.md first; its security, saving and evidence rules apply)
Authority: proposed D-49 (assembly), effective only after Rama's approval. You assemble; you decide nothing.

## Inputs (read in full)
- Plan: A10_STUDY_PART_PLAN_FOR_RAMA_2026-12-09.txt (Revision 2 with sections 3, 3a, 3b); direction:
  A10_INVESTIGATION_DIRECTION_REV1_2026-12-09.txt (questions 1-28; section 5).
- Parts (draft + check; the check governs where it corrects or adds):
  P1/A10_P1_ENTRY_HANDOFF_AND_CONSTRUCTION_DRAFT.md + P1/A10_P1_CHECK.md
  P2/A10_P2_ENTRY_PROTOCOLS_AND_SUBMISSION_DRAFT.md + P2/A10_P2_CHECK.md
  P3/A10_P3_FILL_AND_ENTRY_LIFECYCLE_DRAFT.md + P3/A10_P3_CARVEOUT_ADDENDUM.md + P3/A10_P3_CHECK.md (sub-tables A1, A2)
  P5/A10_P5_BOUNDARY_CONFIG_CONCURRENCY_INHERITED_DRAFT.md + P5/A10_P5_CHECK.md
- Model only (format, not content): the approved A09 STUDY and one A09 evidence file in /home/claude/algocore_system/doc/
  02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A09_ENTRY_PRICE_RR_SIZING_RISK_AND_CAPITAL_ALLOCATION/.

## Outputs (in /home/claude/a10_fieldwork/ASSEMBLY/; topic folder name A10_ORDER_CREATION_PLACEMENT_AND_ENTRY_PROTOCOLS)
Evidence files (evidence/), each with the A09-style header block (Status: DRAFT — evidence for the A10 STUDY, for ChatGPT's
review; Date 2026-12-09; Revision history; Purpose and scope; Source: baseline 970aabf, read-only clone, exclusions; Related
documents incl. D-21, D-25, D-28, D-44 P4, D-48, D-49) and a "0. Conventions" section:
 1. A10_ENTRY_HANDOFF_AND_ORDER_CONSTRUCTION_2026-12-09.md  — part P1
 2. A10_ENTRY_PROTOCOLS_AND_BROKER_SUBMISSION_2026-12-09.md — part P2
 3. A10_FILL_ACKNOWLEDGEMENT_AND_ENTRY_LIFECYCLE_2026-12-09.md — part P3, with the carve-out addendum as its own final
    section ("Caller-side facts at the clamp and fill-time target calls (D-44 P4; D-49 carve-out)")
 4. A10_BOUNDARY_MAP_CONFIGURATION_CONCURRENCY_AND_RECOVERY_2026-12-09.md — part P5 sections 1-5 and 7-9
 5. A10_PRIOR_TOPIC_HANDOFFS_2026-12-09.md — the 140-row map (P5 section 6 with all check corrections), with every row
    citing the A10 statements that hold its A10 side; the eleven D-49 items rows: owner text quoted verbatim with its AUDIT
    line (P5 check section D point 8), the A10 handoff point (P5-S001 for IN-07, CS-10, PR-10, PR-11, PD-05; P5-S006 for
    CG-02, CG-05, CG-06, CG-07, FL-09, FL-27) and the sentence "the code is exit work that D-48 B2 and Q1 (D-49) give to
    A11; A11 records its substance"; plus the 26 + 8 Open Issues Register entries naming A10 (unchanged, under their topics)
 6. A10_SOURCE_FILE_INVENTORY_2026-12-09.md — every legacy file cited, with its line count at the baseline and the parts
    citing it (use `wc -l` and grep on the clone; no execution)
Rules for evidence files: carry EVERY statement with its original ID and label, in part order; a statement the check
CORRECTED is carried in its corrected form with "(corrected at check: <check ref>)" and the original wording kept below it
as "Draft wording:"; a statement SUPERSEDED (P5-S090) is carried with "(superseded by D-49)"; every MISSED item (P1-M01..M07,
P2-M01..M07, P3-M01..M06, P3A-M01, P5-M01..M07; 28 in total) is carried as a statement under its own ID in the section it
belongs to, marked "(added at check)". Nothing is dropped, merged or renumbered. Counts per file must reconcile: drafts
131/144/134/21/92 statements + 28 additions.

STUDY: A10_STUDY_2026-12-09.md, A09 STUDY header form (Status: DRAFT — the STUDY of topic A10, for ChatGPT's review; Date
2026-12-09; Revision history "First version, 2026-12-09: assembled from the four checked parts ... (D-49)"; Purpose and scope;
Source; Related documents). Sections:
 1 Purpose, scope, exclusions, fixed baseline (D-21), method (D-48; D-49: Q1, carve-out, eleven items, assembly), runtime
   evidence limit (Document 06, 4.2), labels, where each direction question 1-28 is answered (table: question -> sections and
   statement IDs), security restriction (D-07; credential names only)
 2 A10 in brief (short; every sentence cited)
 3 Entry routes and order construction (from P1)
 4 Entry protocols, engines and broker submission (from P2)
 5 Acknowledgement, fill and the entry lifecycle (from P3), with 5.x B1 entry cancels (entry side only), 5.x the
   protective-placement handoff (handoff point only), 5.x the carve-out facts (from the addendum)
 6 Boundary map: A11 and A12 pointers (from P5 section 1-2; pointers only)
 7 Configuration consumed (consolidated table, with the check additions P5-M04/M05/M06)
 8 Concurrency and restart recovery (from P5 sections 4-5 and P3 section 9, with check additions)
 9 Inherited items and Open Issues Register entries (summary; the full map is evidence file 5)
 10 Intent sources (summary; inventory in evidence file 4) — no comparison
 11 UNKNOWN / NOT ESTABLISHED items (consolidated, numbered A10-U-01 ...)
 12 Points for the AUDIT (consolidated, numbered A10-AP-01 ...; no ISSUE/MATCH/KNOWN DEFECT)
 13 Evidence index (the six files with line counts; SHA-256 left as "to be computed at commit")
Rules for the STUDY: every factual sentence cites the statement IDs it rests on (e.g. "(P1-S055; P2-S016)"); no new fact; no
classification; boundaries as plan 3, 3a, 3b; interpretations stay INTERPRETATION; UNKNOWNs stay UNKNOWN.

## Corrections and conflicts (hierarchy; ChatGPT's review of 09-Dec-2026)
1. An unambiguous checker correction or addition is applied as stated above (the check governs).
2. Where the check itself is ambiguous, conflicts with another checked part, or lacks evidence: do NOT apply or harmonise
   anything for that item; carry the draft statement unchanged with the marker "(CONFLICT — reported to Claude)" and list it
   in your hand-back with both wordings and their references. Never invent or silently harmonise wording.
3. Claude resolves each reported item only by reference to the supplied evidence and the baseline code, records the
   resolution in the working log, and, where the evidence does not settle it, preserves the conflict and reports it to
   ChatGPT/Rama.

## Saving
FIRST ACTION: create the six evidence skeletons and the STUDY skeleton, log in ASSEMBLY/PROGRESS_LOG.md, back up
("ASSEMBLY assembler <step>"). Save, log and back up after each file and at least every 15 minutes. If resumed, read the log
and continue. Not complete until the final backup prints SAVED AND VERIFIED. Hand-back: files, line counts, statement counts
per evidence file reconciled against the parts, anything you could not place or that conflicts between a draft and its
check or between parts (for Claude; never resolve it by assumption), last SAVED AND VERIFIED line.
