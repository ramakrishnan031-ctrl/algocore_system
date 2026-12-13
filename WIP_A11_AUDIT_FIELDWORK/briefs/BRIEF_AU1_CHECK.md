# A11 AUDIT AU1 CHECKER (read briefs/BRIEF_AUDIT_COMMON.md, then briefs/BRIEF_AUDIT_CHECK_COMMON.md; both govern)

Draft to check: /home/user/a11_audit_fieldwork/AU1/A11_AU1_FIRST_PROTECTION_AUDIT_DRAFT.md (writer of Round 1, run 1;
records FP-01 to FP-39; sections 1 to 12). Expected SHA-256 at your start:
746fd9847deb6c56fe4e5efa42100717db4912ef765c8498c51690a20e207704. If it differs, stop and report. Read only this file
in AU1/. Writer brief: briefs/BRIEF_AU1.md (scope, allocation, code ranges, focused questions Q1, Q2, Q7, Q8).
Slice: inputs/allocation/AU1_ALLOCATION.txt (54 lines: A 17, B 7, F 17, G 13). STUDY section 3 and
evidence/A11_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_2026-12-12.md (168 statements) are leads.
Your folder and output: /home/user/a11_audit_fieldwork/AU1_CHECK/A11_AU1_AUDIT_CHECK.md (BRIEF_AUDIT_CHECK_COMMON
section 2). Proposed new records: "proposed FP-40" onward.

Open points to give a verdict on (the writer's own and those the draft's results raise; evidence only):
1. FP-09: the writer finds the STUDY's KNOWN DEFECT (provisional) label for the one-argument cancel at OP L3267
   (P1-S055) not supported: conditions (a), (b) and (d) hold, (c) fails. Check the call, the signature, the
   reachability on the committed wiring and each condition.
2. FP-13: the PARTIAL FILL alert at OP L1906-1910 is never sent (the call omits the required `severity` argument of
   alerts/telegram_notifier.py send) and its "SL placed" text is wrong whatever the outcome; with RO-01 (P1-S021 and
   P1-S145 say the alert is sent). Check the call, the signature, the handler and the text.
3. FP-20 "MATCH with a recorded conflict": the target-failure "raise" texts (LIM OPL3, the place_exits docstring) are
   said to be replaced by later-dated sources that name them (docs/locked_decisions.yaml L669-675; OP L45-52). Check the
   dates, the naming and whether the replacement is as stated.
4. FP-19 records two tenable readings of OP-LM3's CO_PLUS_TGT target rule (docs/locked_decisions.yaml L686-688) against
   CO's comments (CO L220, L222) and OP's CO-exit docstring (OP L3148-3155), and gives no reading. Check both readings
   and whether either is excluded by a source the writer did not cite.
5. FP-16 (UNKNOWN / NOT ESTABLISHED: what protects an entry that fills after a restart): check the static side
   (OP L773-839 fill-map rehydration, FH-37 cited only; main.py L3952, L3955) and whether any static ISSUE should be
   separated from the UNKNOWN.
6. Severity words: "minor" in FP-10 parts (ii) and (iii) and in FP-11; "latent" in FP-01, FP-02, FP-03 (route i),
   FP-05, FP-09, FP-10 (i), FP-14, FP-15, FP-17, FP-19. Check each basis against BRIEF_AUDIT_COMMON section 5.
7. FP-07: the hard-kill docstring's claim that an emergency exit always runs first holds for 1 of P1's 10 hard-kill
   calls (OP L2579, L2611, L2944, L2988, L3042, L3101, L3219, L3229, L3268, L3305). Check the count and each call.
8. FP-04 (the after-check reads only local rows written before the adapter's tick snap; focused question Q2): check
   the after-check's reads and the adapter's snapping (A04: call and contract only).
9. SN-02: whether OP-BL8e (OP L77-81) covers the exit side; if it does, FP-07 and FP-19 would gain a conflicting
   source. Give the evidence either way.
10. SN-01: the writer read the five existing legacy technical records (doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/
    00_EXISTING_LEGACY_TECHNICAL_RECORDS/) as an intent family under BRIEF_AUDIT_COMMON section 4 step 2. Include
    them in your own family re-search (they are in scope) and check RO-04 (02_REPOSITORY_AND_FILE_MAP.md L1896).
11. SN-09 and the added-side items (R-15, R-49, R-52, R-53: dispositions in AU3 or AU5): check the A11-side facts
    recorded in section 2.3 (for R-15: LIM L374-379; main.py L3021).
12. FP-02 is the only record marked "Depends on: P7-S132 (OPEN FOR RAMA)". Check whether any other record (for example
    FP-01, on exceptions other than BrokerError from the target call) depends on P7-S129, P7-S130 or P7-S132.
