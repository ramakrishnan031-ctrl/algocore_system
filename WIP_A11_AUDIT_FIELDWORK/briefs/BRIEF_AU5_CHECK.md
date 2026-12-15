# A11 AUDIT AU5 CHECKER (read briefs/BRIEF_AUDIT_COMMON.md, then briefs/BRIEF_AUDIT_CHECK_COMMON.md; both govern)

Draft to check: /home/user/a11_audit_fieldwork/AU5/A11_AU5_CNC_GTT_PROTECTION_AUDIT_DRAFT.md
(writer of Round 5, run 9; records GT-01 to GT-50; sections 1 to 12). Expected SHA-256 at your start:
84fe85d81667d45966e626dc4a718bd3e0a322f3dd3602d2b096bc8b62d21059. If it differs, stop and report. Read only this file
in AU5/. Writer brief: briefs/BRIEF_AU5.md (scope, allocation, code ranges, focused questions, OPEN FOR RAMA in section
4). Slice: inputs/allocation/AU5_ALLOCATION.txt (111 lines: A 30, B 30, E 32, F 2, G 15, H 2; C and D none). STUDY
section 7 and evidence/A11_CNC_GTT_PROTECTION_2026-12-12.md (128 statements) are leads. Your folder and output:
/home/user/a11_audit_fieldwork/AU5_CHECK/A11_AU5_AUDIT_CHECK.md (BRIEF_AUDIT_CHECK_COMMON section 2). Your check is
Round 6 (where BRIEF_AUDIT_CHECK_COMMON section 2 says "Round 2" in the header, write "Round 6"). Proposed new
records: "proposed GT-51" onward. The five existing legacy technical records are in /home/user/algocore_system/doc/
02_PHASE1_LEGACY_STUDY_AND_AUDIT/00_EXISTING_LEGACY_TECHNICAL_RECORDS/ (read only).

Open points to give a verdict on (the writer's own and those the draft's results raise; evidence only; each asks
whether, and none presumes the answer):
1. KNOWN DEFECT: none given; GT-13 and GT-18 are recorded as contested on condition (d); 19 records as considered and
   not given; GT-08, GT-12, GT-17, GT-20 and GT-24 as not considered because (a) fails. Check each against all four
   conditions of the A01 AUDIT section 1.6 rule, and whether any record not considered shows a mechanism that should
   have been considered.
2. OPEN FOR RAMA: the draft marks GT-03 as depending on P7-S129 and GT-02 (exit-retry half), GT-04, GT-06 (part 4),
   GT-08, GT-23, GT-32, GT-43 and GT-47 as depending on P7-S130 (section 10; section 12 point 2). Independently
   determine, from the exact wording of STUDY section 19.1 and BRIEF_AU5 section 4, whether each mark is supported,
   whether any part of a marked record stands without the open item, and whether any other AU5 record depends on
   P7-S129, P7-S130 or P7-S132. Record the evidence and the result. Do not answer an OPEN FOR RAMA question, assign an
   owner, or resolve the cross-topic boundary.
3. GT-09 (empty broker answers used as data, against the Y4 no-data texts of CGM L24-26 and L435-436): check the
   static facts at CGM L434-445 and every route the empty lists reach, whether the intent sources are stated intent
   for this case, and whether the broker's own answer semantics are labelled UNKNOWN / NOT ESTABLISHED.
4. GT-04 (the returned id not checked; persist and leg-update failures; `exits_verified` written whether or not the
   gtt_state row was saved): check each failure route and its consequence, and whether the record keeps the adoption
   case apart from the stale-row and quantity cases.
5. GT-20 (`needs_review` latched with no clearing call): check every call of set_gtt_state_needs_review and every
   other write of the column at 970aabf, whether any route clears the latch, and whether the ops dashboard reader
   (db_reader L972) is rightly left as a pointer.
6. GT-13 and GT-17 (closure source and axes on the GTT route) rest partly on whether docs/closure_source_contract.md
   (created 2026-07-26) applies to the GTT monitor. Check what the sources state about the contract's scope, and
   whether each record's result, KNOWN DEFECT consideration and labels follow from what is established.
7. GT-33 is "MATCH with a recorded conflict" (the delivery gate texts of P1 against those of P2). Check the sources'
   dates and words against BRIEF_AUDIT_COMMON section 5, and whether that result or another one is supported.
8. Severity: "latent" in 16 records and "not minor" stated with a basis in all 26 ISSUE records; "minor" is not used.
   Check each basis against BRIEF_AUDIT_COMMON section 5, including whether each "latent" case truly needs a value,
   switch or wiring other than the committed one.
9. UNKNOWN items: GT-26 (new) and GT-27 to GT-31 (inherited L1-016, L1-032, L1-039, L1-041, L1-055 kept UNKNOWN), the
   two ISSUE records with a runtime part kept UNKNOWN (GT-06, GT-22) and the H34 list P5-S117 (a) to (m) (section 2.2):
   check each static side and whether each result is the one the slice and the evidence support.
10. The 30 primary inherited items (20 L1, 9 M1, M2 A04 CL-10 in the D-42 (2) form) and the two added sides (L1-040,
    disposition in AU3, GT-49; R-10, disposition in AU4, GT-09): check the quotes against the original records, the
    marking and the A11-side facts.
11. FH-08's DELIVERY branch (four parts: GT-37, GT-35, GT-02, GT-04, GT-08, GT-03), FH-34 (GT-07), FH-36 and FH-37
    (cited only, D-49, D-52 D1; GT-46, GT-03) and the 32 functions E-109 to E-140 (CG 9, CGM 23): check each outcome
    and the records cited for it.
12. Intent sources: section 1.3's row for documents and legacy technical records names docs/ and "the existing
    technical records" without naming the folder above. Search that folder yourself for the part's components and
    keys (BRIEF_AUDIT_COMMON section 4 step 2) and record whether it holds intent or facts the draft did not use.
13. Records observations (section 11): check items 1 to 3 (EV-P5's header range for FH-08's DELIVERY branch; STUDY
    L448's file name `orders/cnc_gtt_placer.py` against the file at 970aabf; the CGM L472 line citation) and whether
    any other STUDY statement relied on is wrong at the baseline.
