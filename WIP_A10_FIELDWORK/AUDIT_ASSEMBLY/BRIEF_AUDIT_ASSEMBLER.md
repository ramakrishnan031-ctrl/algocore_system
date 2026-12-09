# A10 AUDIT ASSEMBLER (read tools/BRIEF_COMMON.md and tools/BRIEF_AUDIT_COMMON.md first; their security, saving and evidence rules apply)
Authority: the A10 AUDIT part plan, Revision 3 (passed by ChatGPT, approved by Rama 09-Dec-2026), section 3 Round 5; the method
is to be recorded as D-50 with the AUDIT commit. You assemble; you decide nothing.

## Inputs (read in full)
- Plan: A10_AUDIT_PART_PLAN_FOR_CHATGPT_AND_RAMA_2026-12-09.txt; manifest AUDIT_PLAN/A10_AUDIT_ALLOCATION_MANIFEST.tsv (204 rows).
- Parts (draft + check; the check governs where it corrects or adds):
  AUDIT_AE/A10_AUDIT_AE_DRAFT.md + AUDIT_AE/A10_AUDIT_AE_CHECK.md
  AUDIT_AS/A10_AUDIT_AS_DRAFT.md + AUDIT_AS/A10_AUDIT_AS_CHECK.md
  AUDIT_AL/A10_AUDIT_AL_DRAFT.md + AUDIT_AL/A10_AUDIT_AL_CHECK.md
  AUDIT_AX/A10_AUDIT_AX_DRAFT.md + AUDIT_AX/A10_AUDIT_AX_CHECK.md
- The committed A10 STUDY and six evidence files in /home/claude/algocore_system (main 2a43913), topic folder
  doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A10_ORDER_CREATION_PLACEMENT_AND_ENTRY_PROTOCOLS/.
- Model only (format, not content): the approved A09 AUDIT (A09_AUDIT_2026-12-06.md) and its
  evidence/A09_AUDIT_INTENT_SOURCES_2026-12-06.md in the A09 topic folder.

## Outputs (in /home/claude/a10_fieldwork/AUDIT_ASSEMBLY/; <DATE> = the IST date on which you finish, from `TZ=Asia/Kolkata date +%F`)
1. A10_AUDIT_<DATE>.md, A09 AUDIT header form: Status: DRAFT — the AUDIT of topic A10 (Document 04, section 4, step 6), for
   ChatGPT's review; Date; Revision history ("First version, <DATE>: fieldwork of 09-Dec-2026 in four parts (AE, AS, AL, AX), each
   written by one read-only helper and checked by a second; assembled by a read-only helper and checked by a second; Claude's
   independent check" — Claude completes it); Purpose and scope; Source (970aabf read-only clone, no execution, no endpoint, the
   four credential-holding patterns excluded; project records at 2a43913); Related documents (Documents 04-08, 10; D-07, D-12,
   D-17, D-21, D-23 to D-25, D-44 P4, D-45, D-48, D-49; D-50 to be recorded; the A10 STUDY Revision 3 and six evidence files;
   evidence/A10_AUDIT_INTENT_SOURCES_<DATE>.md). Sections:
    1 Purpose, scope, exclusions and boundaries (B1, B2, Q1 (b), carve-out (ii), the eleven items, receiving-side rule),
      baseline, method (plan Revision 3; four parts; six rounds; intent-source completeness at three levels), results and the
      KNOWN DEFECT rule (A01 AUDIT section 1.6, conditions (a)-(d)), record fields and IDs, points for ChatGPT's review (left as
      a heading for Claude), runtime evidence limit, security restriction
    2 Audit coverage matrix: by part; the 40 AUDIT points (A10-AP-01..40 -> record); the 24 UNKNOWNs (A10-U-01..24 -> record);
      the 140 inherited items (-> part, record or pointer); items one part cites to another, and the pointers
    3 Intended-behaviour sources and conflicts (summary; the full list is the evidence file)
    4 Inherited items and the register entries: 4.1 the 140 items, A10's side (by part, with the disposition); 4.2 the 26 + 6
      Open Issues Register entries naming or mentioning A10; 4.3 what stays as recorded
    5 Part AE; 6 Part AS; 7 Part AL; 8 Part AX — each with n.1 scope and method, n.2 dispositions, n.3 ISSUE and UNKNOWN
      records, n.4 MATCH records, n.5 handoffs, n.6 totals, n.7 could not establish, n.8 questions about intent for Rama (not
      asked), n.9 sources cited (by IS number from the evidence file)
    9 Records observations (not counted)
    10 Cross-topic ownership and handoffs (consolidated, by owner topic)
    11 Findings for discussion with Rama (every ISSUE and UNKNOWN record, listed by part, one line each, and the draft
       questions; neutral; nothing decided)
    12 Evidence index (the AUDIT's evidence file and the STUDY's six files; SHA-256 "to be computed at commit")
    13 STUDY corrections for a later STUDY revision (every place a part or check found a STUDY statement wrong or incomplete,
       with the statement ID, the correction and the evidence; e.g. P2-S066's unstudied body)
    14 Totals (by part and overall: items 204; record IDs by result; minor / latent tallies; KNOWN DEFECT given; not counted)
    15 Coverage gaps, the independent check and the points for ChatGPT's review (left with a heading and the assembler's list of
       conflicts for Claude)
2. evidence/A10_AUDIT_INTENT_SOURCES_<DATE>.md, A09 intent-sources header form (Status DRAFT — evidence for the A10 AUDIT):
   1 Scope and method (clone checks; what was read; kinds, dates and labels; short names); 2 Sources by part (2.1 all parts,
   2.2 AE, 2.3 AS, 2.4 AL, 2.5 AX; each row: IS-nnn, family, file:line, date if known, what it states, label, parts citing it);
   2.6 sources added at the checks (by IS number, with the check reference); 3 Conflicts between sources (IC-nnn); 4 Rama's
   recorded intent (RS-nnn, with the record and line); 5 Coverage of the Document 04 section 5.1 families across the four parts
   (one row per family, environment variables by key included: what was searched, by which part, what was found; environment
   variables by NAME only, never a value). Every source cited in any part or check gets exactly one IS number; the parts' n.9
   sections cite IS numbers.

## Rules
- Carry EVERY record of the four drafts with its original ID, result, classification and fields; nothing dropped, merged or
  renumbered. A record or field the check CORRECTED is carried in its corrected form with "(corrected at check: <check ref>)" and
  the draft wording kept below it as "Draft wording:". A check's verdict NOT SUPPORTED or OUT OF SCOPE: carry the record with the
  verdict and the check's reasons, marked "(CONFLICT — reported to Claude)"; do not delete it.
- Missed issues (AE-M01, AS-M01, AL-M.., AX-M..): carry each as a new record in its part under the next free record ID, marked
  "(added at check: <part>-Mnn)", with the result and classification the check proposes; a missed item the check names as another
  topic's (e.g. AS-M01, A15) goes to the part's n.5 handoffs and section 10, not counted.
- Pointer placeholders: fill each part's pointers to another part's record with the real record ID (e.g. AS's pointers to AX's
  records for A10-AP-04 and A10-AP-24). Record a pointer that does not resolve as a CONFLICT.
- Count each finding once: AE-12 holds the liquidity and drift wiring half of A10-AP-04 (AX counts only the rest); AS-11 (iii)
  holds the "Smart TGT monitoring: ACTIVE" alert text; AE-08 holds the update_order_status / record_entry_fill method facts (AL
  cites it). Where two parts still count the same finding, mark both "(CONFLICT — reported to Claude)".
- The eleven D-49 items: ten are disposed in part AX, A04 CG-02 in part AL (manifest allocation); sections 1 and 2 state this
  split (the plan's "incl. the eleven D-49 items" for AX was inexact; corrected by Claude during the work).
- Contested or undecided points the checks leave to Claude (e.g. AE-16's KNOWN DEFECT reading and AE-M01; AS-08 (i) condition
  (b); A04 CL-17's count; RD-01's A10 side; AL-04 (i)'s KNOWN DEFECT, given by the writer, condition (c) disputed by the
  check: carry it as given-provisional with the check's reasons and "(OPEN POINT — for Claude)"; AL-07's KNOWN DEFECT wording
  (A03 R-04 on A10's side); AL-M02 (PENDING handoff); AX-01's KNOWN DEFECT basis under the A09 reading of (b)): carry the writer's text with the check's correction and add "(OPEN POINT — for
  Claude)"; never decide.
- Hierarchy (as the STUDY assembly): an unambiguous checker correction or addition is applied; where the check is ambiguous,
  conflicts with another checked part, or lacks evidence, do NOT apply or harmonise; carry the draft unchanged with
  "(CONFLICT — reported to Claude)" and list both wordings and references in the hand-back.
- D-17 and S3: no working paths (no /home/..., no "working copy" paths), no helper names, prompts, briefs, round numbers as
  procedure text beyond the method summary, no review discussion. Legacy files by repo-relative path and line at 970aabf.
  Run tools/scan_identifiers.py on both outputs and grep them for "/home/" before your final backup.
- Recompute every count by script from the assembled files (records by result per part and overall; 204 items exactly once).

## Saving
FIRST ACTION: create both skeletons (every section heading), log in AUDIT_ASSEMBLY/PROGRESS_LOG.md, back up ("AUDIT assembler
<step>"). Save, log and back up after each section and at least every 15 minutes. If resumed, read the log and continue. Not
complete until the final backup prints SAVED AND VERIFIED. Hand-back: files, line counts, counts reconciled against the parts,
every CONFLICT and OPEN POINT with both wordings and references (for Claude; never resolved by assumption), last SAVED AND
VERIFIED line.
