# A11 AUDIT AU3 CHECKER (read briefs/BRIEF_AUDIT_COMMON.md, then briefs/BRIEF_AUDIT_CHECK_COMMON.md; both govern)

Draft to check: /home/user/a11_audit_fieldwork/AU3/A11_AU3_SMART_TARGET_BREAKEVEN_SL_BREACH_AUDIT_DRAFT.md
(writer of Round 3, run 5; records SB-01 to SB-43; sections 1 to 12). Expected SHA-256 at your start:
c116205c487e7e541d4a4763a157f48ddf057ab7a5df0e6f1e8b51fb372f461f. If it differs, stop and report. Read only this file
in AU3/. Writer brief: briefs/BRIEF_AU3.md (scope, allocation, code ranges, focused questions; no OPEN FOR RAMA item is
allocated to AU3). Slice: inputs/allocation/AU3_ALLOCATION.txt (122 lines: A 29, B 33, D 2, E 43, F 2, G 13; C and H
none). STUDY section 5 and evidence/A11_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_2026-12-12.md (123 statements) are
leads. Your folder and output: /home/user/a11_audit_fieldwork/AU3_CHECK/A11_AU3_AUDIT_CHECK.md
(BRIEF_AUDIT_CHECK_COMMON section 2). Your check is Round 4 (where BRIEF_AUDIT_CHECK_COMMON section 2 says "Round 2"
in the header, write "Round 4"). Proposed new records: "proposed SB-44" onward.

Open points to give a verdict on (the writer's own and those the draft's results raise; evidence only):
1. SB-02 (STM receives no trade on the committed wiring) is an ISSUE; the writer names a tenable second reading,
   "MATCH with a recorded conflict", from config/expected_managers.yaml (L4, L184-190: STM "expected-dormant"; rule 3,
   L11-13). Check both readings against BRIEF_AUDIT_COMMON section 5 (which source is later-dated or naming, and
   whether the registry states intent or only a telemetry expectation).
2. SB-03 and SB-04 treat the absence of BreakevenManager and SlBreachMonitor as "MATCH with a recorded conflict"
   (registry L335-342; PATHS.md L408), with ISSUE parts for what each class would do. Check that the reading applied to
   STM (point 1) and to BEM and SBM is the same, and say which reading the evidence supports for all three.
3. KNOWN DEFECT: none given; the writer says condition (c) fails in every record where it was reached, because STM
   has no registrable trade and BEM and SBM are never constructed. Check (c) in each considered record (section 6.2
   lists 25), the (d)-contested list (SB-02, SB-05, SB-07, SB-10, SB-15, SB-24, SB-27), and whether `smart_tgt_state`
   rows recovered by STM start() (STM L161-205; SB-13, SB-33) could make any STM path reachable under the documented
   set-up (section 12 point 3).
4. Severity: "Latent" in 27 records; "not minor" bases (alerts and awareness, recovery and restart, the trail's or
   emergency exit's record, capital protection); "none at the committed wiring" in SB-03, SB-04, SB-18, SB-19, SB-20;
   "none (no behaviour)" in SB-21. "minor" is not used. Check each basis against BRIEF_AUDIT_COMMON section 5.
5. SB-11 is a static ISSUE (the trail is sent as a "regular" modify of the cover order's entry id) with the broker's
   answer left UNKNOWN / NOT ESTABLISHED (SB-31, A11-U-12). Check the static facts (STM L594-600; the adapter's modify,
   ZA L1130-1137) and whether any runtime claim is labelled FACT.
6. SB-27 calls SBM's marketable LIMIT "MATCH with a recorded conflict" against the later FIX-181 text. Check the
   sources' dates and words, and the ISSUE parts (alert wording and timing; the unreachable MARKET fallback).
7. OPEN FOR RAMA: SB-28 and SB-29 record that SBM writes its emergency order directly to the orders table and does
   not enter OP's fill map (draft section 12 point 5). Independently determine whether either record, or any other
   AU3 record, depends on P7-S129, P7-S130 or P7-S132, applying BRIEF_AUDIT_COMMON section 3 and the exact wording of
   the relevant STUDY questions (STUDY section 19.1). Record the evidence and the result. Do not answer an OPEN FOR
   RAMA question, assign an owner, or resolve the cross-topic boundary.
8. SB-38: STM's "Fast path: dict lookup" (STM L24) against a scan of `_tracked` (STM L367-370) is treated as wording
   with no behaviour difference and not recorded as an ISSUE part. Check.
9. The expected-managers registry and its consumer (core/effect_telemetry.py) are taken as A15's (section 5; SB-04).
   Check the owner against the Master System Investigation Index (/home/user/algocore_system/doc/01_PRE_PHASE/
   04_MASTER_SYSTEM_INVESTIGATION_INDEX/) and say which topic
   the evidence supports; change no other topic's record.
10. The two UNKNOWN items (D-U-12 A11-U-12 to SB-31; D-U-13 A11-U-13 to SB-32), the H34 list (section 2.2) and SB-33
    (R-07 kept UNKNOWN): check each static side checked and whether each result is the one the slice and the evidence
    support.
11. The three added-side items (L1-025 primary AU5, L1-091 primary AU1, R-09 primary AU2) are marked "disposition in
    AU<k>" with A11-side facts in SB-15 and SB-28, SB-02, and SB-27: check the marking and the facts.
12. FH-05 (P3 side, branches 1 and 2, OP L2173-2199 and L2201-2240) and FH-38 (cited only, D-49, D-52 D1; citing
    record SB-11), and the 43 functions E-001 to E-043 (STM 22, BEM 11, SBM 10): check each outcome and the records
    cited for it.
