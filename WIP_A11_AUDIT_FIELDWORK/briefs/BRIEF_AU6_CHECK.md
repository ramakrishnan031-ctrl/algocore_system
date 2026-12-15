# A11 AUDIT AU6 CHECKER (read briefs/BRIEF_AUDIT_COMMON.md, then briefs/BRIEF_AUDIT_CHECK_COMMON.md; both govern)

Draft to check: /home/user/a11_audit_fieldwork/AU6/A11_AU6_SLIPPAGE_AND_SHADOW_RECORDS_AUDIT_DRAFT.md
(writer of Round 5, run 10; records SH-01 to SH-56; sections 1 to 12). Expected SHA-256 at your start:
f36cac56153828c9dd669bc31418ef651ec3fda5a35ff4d0fdaed331b24f7f52. If it differs, stop and report. Read only this file
in AU6/. Writer brief: briefs/BRIEF_AU6.md (scope, allocation, code ranges, focused questions; no OPEN FOR RAMA item is
allocated to AU6). Slice: inputs/allocation/AU6_ALLOCATION.txt (94 lines: A 30, B 18, D 1, E 31, G 14; C, F and H
none). STUDY section 8 and evidence/A11_SLIPPAGE_AND_SHADOW_RECORDS_2026-12-12.md (146 statements) are leads. Your
folder and output: /home/user/a11_audit_fieldwork/AU6_CHECK/A11_AU6_AUDIT_CHECK.md (BRIEF_AUDIT_CHECK_COMMON section 2).
Your check is Round 6 (where BRIEF_AUDIT_CHECK_COMMON section 2 says "Round 2" in the header, write "Round 6").
Proposed new records: "proposed SH-57" onward. The five existing legacy technical records are in
/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/00_EXISTING_LEGACY_TECHNICAL_RECORDS/ (read only).

Open points to give a verdict on (the writer's own and those the draft's results raise; evidence only; each asks
whether, and none presumes the answer):
1. SH-22 (target slippage measured against `tgt_initial`; stop slippage against `sl_initial`) is the one ISSUE the
   draft states is not latent at the committed values. Check the static facts (SR L195-210; OP L1005, L2870-2878,
   L3164-3172), whether every committed placement path places a target recalculated from the fill, whether the record
   separates its target part from its stop part (section 7: whether stops move after entry is not established), and
   whether the stated size of the effect is labelled as interpretation.
2. SH-17 (a broker 429 on the recorder's post-fill quote read) lies across A04 RD-01's KNOWN DEFECT (provisional).
   Check the A11-side facts (SR L159; ZA L1818, L1821-1825, L2053-2056), whether the record cites A04's record
   unchanged, whether its "latent" basis holds at the committed wiring (the recorder is built and subscribed whatever
   `shadow_tracker.enabled` says), and its KNOWN DEFECT consideration.
3. SH-01 to SH-15 are "latent" because `shadow_tracker.enabled: false` (SYS L504). Check what main.py builds,
   subscribes and calls whatever the flag says (BRIEF_AU6 section 2.1), and whether any tracker route, SH-10's
   dispatcher-batch effect included, is reachable at the committed values.
4. SH-06 (nothing subscribes the innings' symbols; the `live_feed` argument is never used): check the static facts and
   whether the result and labels follow from what is established.
5. KNOWN DEFECT: none given; 9 records considered and not given (SH-03, SH-04, SH-05, SH-07, SH-08, SH-09, SH-11, SH-17,
   SH-26); the other 19 ISSUE records "not considered: (a) fails". Check each against all four conditions of the A01
   AUDIT section 1.6 rule, and whether any record not considered shows a mechanism that should have been considered.
6. Severity: "minor" in SH-02, SH-12, SH-13, SH-20 and SH-28, each with a basis; no severity word in SH-26 and SH-27.
   Check each basis against the full definition of BRIEF_AUDIT_COMMON section 5 (alerts or awareness, detection of an
   unprotected position, recovery or restart, audit-trail integrity).
7. SH-14 (lead P6-S072) and SH-15 (lead P6-S069, E-101) are ISSUE records with no allocated point. Check whether each
   is within AU6's scope and correctly placed.
8. SH-31 is a MATCH row that "carries a recorded difference of reading". Check whether that form is one BRIEF_AUDIT_
   COMMON section 5 provides, and which result the evidence supports.
9. UNKNOWN items: SH-29 (A11-U-15, the H34 list P6-S137 (a) to (m), the runtime point of L1-027). Check each static
   side and whether each result is the one the slice and the evidence support.
10. The 18 primary inherited items (12 L1, 6 M1) and the two added sides (L1-010, disposition in AU3, SH-11; L1-025,
    disposition in AU5, SH-03): check the quotes against the original records, the marking and the A11-side facts.
11. The 31 functions E-078 to E-108 (SR 14, ST 17) and STUDY 8.1 to 8.13: check each outcome and the records cited.
12. Intent sources: draft section 1.3 and section 12 point 6 state that the five existing legacy technical records were
    not opened. Search the folder above yourself for the part's components and keys (BRIEF_AUDIT_COMMON section 4 step
    2) and record whether it holds intent or facts the draft did not use, and which records they affect.
13. OPEN FOR RAMA: the draft states that no AU6 record depends on P7-S129, P7-S130 or P7-S132 (section 10). Determine
    independently, from the exact wording of STUDY section 19.1, whether any AU6 record depends on one of them. Do not
    answer an OPEN FOR RAMA question or assign an owner.
14. Records observations (section 11): check each item and whether any other STUDY statement relied on is wrong at
    the baseline.
