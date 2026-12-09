# A10 P5 CHECKER (read tools/BRIEF_COMMON.md, then tools/BRIEF_CHECK_COMMON.md)
Draft: /home/claude/a10_fieldwork/P5/A10_P5_BOUNDARY_CONFIG_CONCURRENCY_INHERITED_DRAFT.md (writer brief P5/BRIEF_P5.md).
Write /home/claude/a10_fieldwork/P5/A10_P5_CHECK.md (sections A to E).
Specific checks:
1. The A11 and A12 handoff maps: every method listed exists at the lines given, the callers are right, and no entry is
   described beyond a pointer (P5 must not become an A11/A12 investigation). The clamp/fill-time target calls must appear
   only as "EXCLUDED (P3 carve-out addendum)" (the addendum P3/A10_P3_CARVEOUT_ADDENDUM.md now holds them).
2. The consolidated configuration table: each key's readers, code default, committed value and file:line, and whether
   main.py passes it; production values labelled UNKNOWN.
3. Concurrency: each lock and thread/callback context at its lines; runtime interleaving labelled UNKNOWN.
4. Restart recovery: consistent with P3's restart statements (P3 draft section 9 and P3-S019/S096); report any
   contradiction between P5 and P3 (you may read the P3 draft).
5. The complete inherited-item map: exactly 140 rows, no duplicates, every ID and owner topic as in direction Revision 1
   section 5; the part assigned is consistent with the P1/P2/P3 drafts and the P1/P2 checkers' mapping corrections
   (P1 check: PS-09 add S050; B-36 is the IST `now` argument at OP:1077; EV-05; P2 check: C36a -> P2-S065/S108; ET-01 ->
   P2-S054/S067); items marked "P3 carve-out addendum" are A09 PD-06, PD-07, PD-10 (fill-time part) and A07 RP-09 where
   applicable. No reclassification anywhere.
6. The direction section 5 leads: each answered where P5 says, or still open.
7. The intent-source inventory: each cited source exists at the file:line given.
8. Rama's decision of 09-Dec-2026 (plan section 3b): A05 IN-07; A04 CS-10, PR-10, PR-11, CG-02, CG-05, CG-06, CG-07; A09 PD-05,
   FL-09, FL-27 are "A11 pointers, explained": check that P5 records them as A11 pointers with their handoff point and no
   substantive A11 study, and that their owner rows are quoted unchanged.
