# A11 AUDIT AU2 CHECKER (read briefs/BRIEF_AUDIT_COMMON.md, then briefs/BRIEF_AUDIT_CHECK_COMMON.md; both govern)

Draft to check: /home/user/a11_audit_fieldwork/AU2/A11_AU2_PROTECTION_FAILURE_RETRIES_EMERGENCY_EXIT_AUDIT_DRAFT.md
(writer of Round 1, run 2; records RQ-01 to RQ-49; sections 1 to 12). Expected SHA-256 at your start:
09d9f2de712acd586f61549093cec01850d28da83dd7c7245c9379cc483c0ff8. If it differs, stop and report. Read only this file
in AU2/. Writer brief: briefs/BRIEF_AU2.md (scope, allocation, code ranges, focused questions Q2, Q7, Q8, OPEN FOR
RAMA P7-S130 and P7-S132 SQ2). Slice: inputs/allocation/AU2_ALLOCATION.txt (93 lines: A 29, B 16, E 15, F 18, G 14,
H 1). STUDY section 4 and evidence/A11_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_2026-12-12.md (214 statements)
are leads. Your folder and output: /home/user/a11_audit_fieldwork/AU2_CHECK/A11_AU2_AUDIT_CHECK.md
(BRIEF_AUDIT_CHECK_COMMON section 2). Proposed new records: "proposed RQ-50" onward.

Open points to give a verdict on (the writer's own and those the draft's results raise; evidence only):
1. RQ-07 gives KNOWN DEFECT (provisional): a queued exit retry whose symbol is missing from the instrument cache stops
   every queued exit retry (core/instrument_cache.py get_by_symbol; OP L3401-3402, L3449-3453; the feed's handling).
   EV-P2's check had left condition (c) not established; the writer's evidence for (c) is ZA L1383-1390, docs/
   SYSTEM_MAP.md L1415 and OP L555, L961, and the trigger route OP L3330-3359. Check every code fact and each of the
   four conditions, and whether the case can arise under the documented set-up.
2. RQ-06 (place_tgt_only "NEVER raises" but catches only BrokerError) and RQ-26 (the stored TGT price is the value
   before the adapter's tick snap) are left "contested" on condition (d), with no classification. Check both readings
   of each and whether a source the writer did not cite settles either.
3. Record IDs: the writer reports that, before any MATCH row was written, the planned MATCH IDs were moved up by one
   (RQ-31..48 to RQ-32..49) when RQ-31 was found. Check that every ID cited in sections 1, 2, 5 to 12 points to the
   record that carries that subject, and list any reference that does not.
4. RQ-30 (from P2-S031) and RQ-31 (from P2-S119 and P2-S120) are findings outside the 29 points: check each.
5. A-051 is dispositioned NARROWED: no code writes a REJECTED SL or TGT row, because the order monitor maps REJECTED to
   FAILED (broker/order_monitor.py L782-783). Check the mapping and every writer of those rows' statuses.
6. Severity words: "minor" in RQ-12 and RQ-30; "latent" in RQ-02, RQ-05, RQ-18, RQ-19, RQ-25, RQ-27, RQ-28, RQ-29;
   RQ-15 has none; every other ISSUE is "not minor". Check each basis against BRIEF_AUDIT_COMMON section 5.
7. OPEN FOR RAMA marking: RQ-27 depends on P7-S130; RQ-06 and RQ-29 on P7-S132 SQ2. Check these, and whether any other
   record (for example RQ-13, RQ-14, RQ-22 or RQ-31, on the emergency exit and the hard kill) depends on P7-S129,
   P7-S130 or P7-S132.
8. The writer's corrected line references: A-062 cites ZA L567-569; AU2-IS-045 cites docs/SYSTEM_MAP.md L1408-1409.
   Check both. Check the records observations on config/expected_managers.yaml (L193: constructor at main.py L3144 not
   L2722; L195: effect point tgt_retry_manager.py L312 not L306).
9. Section 12 point 1 (sources of truth and divergence on the failure paths, focused question Q7, AU2's share): check
   each statement and its record references.
10. RQ-01 (the TGT retry skips under SOFT_KILL as well as HARD_KILL) and RQ-13 (the exit retry and the emergency exit
    make no kill-switch check): check the kill-state reads (A13: call and consequence only) and the intent sources.
11. The 15 TRM functions E-063 to E-077: check each outcome and the records cited for it.
