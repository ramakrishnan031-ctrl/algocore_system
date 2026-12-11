# A11 P4 CHECKER (read briefs/BRIEF_COMMON.md, then briefs/BRIEF_CHECK_COMMON.md; both govern)

Draft to check: /home/user/a11_fieldwork/P4/A11_P4_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_DRAFT.md (P4-S001 to
P4-S193; 14 sections; AUDIT points AP-01 to AP-44; scope questions SQ-1 to SQ-3). Expected SHA-256 at your start:
2a49a0f72a751f26ffdea344e7c681d53518adcbf939e3af6afc1d3a1c41ab27. If it differs, stop and report. Writer brief:
briefs/BRIEF_P4.md. Your output: /home/user/a11_fieldwork/P4/A11_P4_CHECK.md (format: BRIEF_CHECK_COMMON item 7). Do
not edit the draft. Abbreviations: BRIEF_P4's, plus MON broker/order_monitor.py and ZA broker/zerodha_adapter.py
(as in the draft's conventions).

Ledger: use inputs/A11_INHERITED_HANDOFF_LEDGER_REV2_2026-12-11.txt in place of Revision 1, which BRIEF_COMMON names.
Check every inherited item's ID, owner, classification, status and treatment against Revision 2 and, where you doubt
Revision 2, against the register it cites in /home/user/algocore_system. FH-04: Revision 2 marks it "P4 (cited)";
D-52 D1 places FH-03 and FH-04 in A11's study for their exit-leg branches, and BRIEF_P4 scope item 2 says D-52 D1
governs. Check the draft's FH-04 statements (section 4.4) as study statements.

Labels: when you check a statement labelled KNOWN DEFECT (provisional), or a statement that describes a mechanism that
fails for certain whenever its case occurs, apply the project's KNOWN DEFECT rule as written in
doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A01_SYSTEM_ORCHESTRATION_STARTUP_RUNTIME_AND_SHUTDOWN/
A01_AUDIT_2026-11-05.md, section 1.6 (all four conditions (a) to (d)), and say in your note which conditions hold and
which fail. BRIEF_P4's rules 2 and 3 say how FACT and INTERPRETATION are separated. Give the label your verdict
supports; do not classify anything as ISSUE or MATCH (the STUDY classifies nothing; the AUDIT does).

Statements that cite P1, P2 or P3 statements: the P1 and P2 drafts and their checks, and the P3 draft, may be read as
leads only; prove every fact the P4 draft relies on from the code, never from another draft or check.

Writer's open points to check (the writer's own, from its hand-back and its draft; give a verdict on each):
1. P4-S050, P4-S051 (AP-10): the writer says the structure exit's flatten order is never put in OrderPlacer's fill map,
   so in the same process its fill closes no trade. Check SEM L412-510, every write to `_fill_map` in OP, OP L773-839
   and L1767-1786, and the comment at SEM L460-461.
2. P4-S080 (AP-19): the writer says an exception from `get_trade` escapes the fill dispatch and the monitor does not
   publish the fill again. Check OP L2314, core/events.py L325-345, MON L618-630, L985-1020 and L1252-1262.
3. P4-S059, P4-S070, P4-S071 (AP-12): the writer says the trail compares its proposal with the stored stop and never
   writes the new stop back, so a later, lower zone can lower the broker's stop. Check SEM L514-611 and every
   "UPDATE orders" in non-test code.
4. P4-S052 (AP-09): the writer says the flatten order is tracked before its row is inserted. Check SEM L462-501, OM
   L148-171 and L726-752.
5. P4-S064, P4-S065 (AP-14): the writer says the trail's limit price can come out 0.0 and is not checked before the
   modify. Check orders/price_math.py L162-217, SEM L536-567 and ZA L1109-1114.
6. P4-S159 (L1-008): the writer says no import in SEM is unused and that the unused import A01 M-31 names is in
   orders/shadow_tracker.py L56. Check SEM L55-70 and the A01 record the ledger cites.
7. P4-S173, P4-S175, P4-S176 (AP-37): the writer says a structure-exit flatten row still 'OPEN' at a restart is put
   back in the fill map and that its fill would then close the trade as EOD_SQUAREOFF. Check OP L773-839,
   core/state_store.py L1057-1077 and OP L2275-2526 (the monitor's own re-tracking is FH-37's, cited only).
8. P4-S106, P4-S107 (AP-28, AP-42): the writer says one WARNING covers three ValueError causes, and that OM L562's
   reference "order_placer.py:2249" is OP L2379 at the baseline. Check OM L508-694 and OP L2369-2392.
9. P4-S090 (AP-21): the writer says nothing ends an exit leg that stays PARTIAL: no timeout, cancel, re-placement or
   alert. Check MON L828-829, L895-979, L1085-1086 and L1149-1150, and P4's own code.
The writer also raised three scope questions (draft section 14.3, SQ-1 to SQ-3, P4-S191 to P4-S193). Do not answer
them as scope questions; check only the facts the draft cites for them.
