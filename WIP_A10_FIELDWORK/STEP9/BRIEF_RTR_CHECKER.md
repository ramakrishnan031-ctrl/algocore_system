# A10 STEPS 9 AND 10 — CHECKING HELPER (read STEP9/BRIEF_RTR_COMMON.md first; all its rules apply)

Role: the checking helper. You did not write the draft. Check it statement by statement against the committed sources
(the common brief's source list only, at commit 0899107) and correct what the sources do not support. You make no project
decision; where the sources do not settle a point, do not settle it: report it to Claude.

## Inputs
- The draft record: STEP9/draft/A10_RECONCILED_TOPIC_RECORD_2026-12-10.md (780 lines; built by STEP9/draft/work/
  assemble.py from sec_*.md parts; you may read the parts and scripts, but do not edit anything in STEP9/draft/).
- The drafter's step-9 results: STEP9/draft/A10_STEP9_RECONCILIATION_RESULTS_2026-12-10.txt (checks C1 to C10,
  discrepancies D1 and D2, points R1 to R11, the drafter's self-check).
- The drafter's brief (STEP9/BRIEF_RTR_DRAFTER.md) for what was asked. Note one error in that brief: it cites an
  "Appendix A" of the AUDIT; the A10 AUDIT has none (its STUDY points are in section 2.2, its UNKNOWN items in 2.3, its
  STUDY corrections in section 13). The record must cite the sections that exist.

## Outputs (write only in STEP9/check/)
1. STEP9/check/A10_RECONCILED_TOPIC_RECORD_2026-12-10.md — the checked record: a copy of the draft with your corrections
   applied. Change only what a committed source shows to be wrong, unsupported, mis-cited, mis-quoted, miscounted,
   missing (an open item, count, ID or handoff the sources hold and the record omits) or worded so as to decide something
   that is not decided. Keep the structure. Do not restyle, shorten or reword for taste.
2. STEP9/check/A10_RTR_CHECK_REPORT_2026-12-10.txt — numbered corrections (K-01, K-02, ...), each: section and line of the
   draft; the draft wording; the corrected wording; the source that requires the change (file, section, line or ID); and
   whether it changes any result, classification, severity word, latent label, KNOWN DEFECT disposition, treatment,
   status, count or ID (it should not: if a correction would, do not make it; report it as a point for Claude). Then:
   - your independent re-check of the step-9 results (C1 to C10; D1 and D2; R1 to R11): CONFIRMED, CORRECTED (with the
     correction) or NOT CONFIRMED (with the evidence), by your own scripts, not by re-running the drafter's;
   - points for Claude (anything you could not settle from the committed files; anything that needs Rama or ChatGPT);
   - a statement count: sections checked, statements checked, corrections made.

## What to check in particular
- Every factual sentence against its cited source (STUDY statement IDs, AUDIT records and sections, register entries,
  decisions). Every quotation verbatim (by your own script). Every ID exists and is the right one. Every count agrees
  with AUDIT section 14 and the registers (40 ISSUE, 5 UNKNOWN / NOT ESTABLISHED, MATCH and not-counted records, 24
  UNKNOWN items, 40 points for the AUDIT, 140 inherited items, 41 Open Issues Register entries, twelve intent questions).
- Part separation: no audit conclusion stated as a study finding, no decision of Rama's stated where none was made.
- Rama's answers and treatments exactly as recorded (every question OPEN; AE-16's reading OPEN; AS-08 part (i) as
  recorded; every treatment T3; each consideration's text identical to the registers, with its batch's carry-forward
  wording; never "AGREED in part").
- The AE-16 / AE-36 "latent" point: both positions stated with exact references; nothing chosen or normalised.
- Section 22.1's points put to Rama: each grounded in a committed source, neutrally worded, with options and none
  preselected; nothing that the sources already settle presented as open, and nothing open presented as settled.
- Part D's unresolved items carry the Document 05, section 11.2 fields as the approved A09 record's Part D does.
- Section 15.2 (A10 items handed to other topics): complete against AUDIT section 10, in A09 section 15.2's form.
- Section 24: recompute each SHA-256 with `git -C /home/claude/algocore_system show 0899107:<path> | sha256sum`.
- Security: no identifier of the kinds the common brief forbids.

## Order of work and saving
1. FIRST ACTION: copy the draft to STEP9/check/ unchanged, create the report skeleton, log, back up (SAVED AND VERIFIED).
2. Check section by section; record each correction in the report as you make it; save, log and back up after each
   section and at least every 15 minutes.
3. Re-check the step-9 results; final self-check by your own script (quotations, IDs, counts, forbidden content) on the
   checked record; record the results in the report.
4. Final backup; hand back as the common brief says (corrections count, points for Claude, last SAVED AND VERIFIED line).
