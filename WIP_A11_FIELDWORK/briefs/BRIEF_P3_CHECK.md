# A11 P3 CHECKER (read briefs/BRIEF_COMMON.md, then briefs/BRIEF_CHECK_COMMON.md; both govern)

Draft to check: /home/user/a11_fieldwork/P3/A11_P3_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_DRAFT.md (P3-S001 to P3-S118;
12 sections; AUDIT points P3-AP01 to P3-AP29; scope questions P3-SQ1 to P3-SQ5). Expected SHA-256 at your start:
0e70458c50677471b364ad0da80382cf5f90c96b59fd6d8e148a51917fac2fa4. If it differs, stop and report. Writer brief:
briefs/BRIEF_P3.md. Your output: /home/user/a11_fieldwork/P3/A11_P3_CHECK.md (format: BRIEF_CHECK_COMMON item 7). Do
not edit the draft.

Ledger: use inputs/A11_INHERITED_HANDOFF_LEDGER_REV2_2026-12-11.txt in place of Revision 1, which BRIEF_COMMON names.
Check every inherited item's ID, owner, classification, status and treatment against Revision 2 and, where you doubt
Revision 2, against the register it cites in /home/user/algocore_system.

Labels: when you check a statement labelled KNOWN DEFECT (provisional), or a statement that describes a mechanism that
fails for certain whenever its case occurs, apply the project's KNOWN DEFECT rule as written in
doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A01_SYSTEM_ORCHESTRATION_STARTUP_RUNTIME_AND_SHUTDOWN/
A01_AUDIT_2026-11-05.md, section 1.6 (all four conditions (a) to (d)), and say in your note which conditions hold and
which fail. BRIEF_P3's rules 2 and 3 say how FACT and INTERPRETATION are separated. Give the label your verdict
supports; do not classify anything as ISSUE or MATCH (the STUDY classifies nothing; the AUDIT does).

Statements that cite P1, P2 or P4 statements: the P1 and P2 drafts and their checks, and the P4 draft, may be read as
leads only; prove every fact the P3 draft relies on from the code, never from another draft or check.

Writer's open points to check (the writer's own, from its hand-back and its draft; give a verdict on each):
1. P3-S032, P3-S033: `_compute_target_sl` measures `abs(best_price - entry_price) / entry_price` (STM L508); the
   writer says an adverse move can therefore arm the trail. Check the formula, every guard before and after it and the
   direction handling (STM L379-423, L494-530, L536-574).
2. P3-S037, P3-S112: the writer says the cover order's stop is changed through the adapter's modify_order with variety
   "regular" against the CO entry row's order id, and that the broker's acceptance needs broker evidence. Check STM
   L547-560, L596-600 and the adapter's modify_order (broker/zerodha_adapter.py L1084-1155).
3. P3-S055: the writer says OP's breakeven-registration gate reads `strategy_obj`, which `_FillEntry` does not hold, so
   the gate never opens. Check OP L498-503 and L2173-2199.
4. P3-S080, P3-S081: the writer says SBM's orders row ('EOD', 'MARKET', 'MIS', 'PENDING') matches the reconciler's
   check9 guard. Check SBM L250-288 and orders/order_reconciler.py L2884-2891 (facts only; the ownership question is
   P3-SQ2).
5. P3-S097: the writer says `smart_tgt.enabled` does not gate SmartTgtManager's registration. Check OP L2204-2208,
   main.py L2979 and every reader of the key in non-test code (the draft records the P1 check's correction, P1-M03).
6. P3-S049: the writer says two modifies of one trade can run at the same time. Check STM L144-147, L425-478 and
   L536-697.
7. P3-S058, P3-S059: the writer says BEM's candle callback has no instrument filter. Check BEM L168-180 and L188-242.
8. P3-S075: the writer says SBM tests the breach against `sl_initial`, not against a trailed stop. Check SBM L102-159.
9. P3-S041, P3-S107: the writer says STM rounds a LONG stop down and a SHORT stop up, while `_modify_co_sl`'s
   docstring says the reverse (STM L542-544, L727-765). Check both and the adapter's own snapping
   (broker/zerodha_adapter.py L1109-1114).
The writer also raised five scope questions (draft section 12.3, P3-SQ1 to P3-SQ5). Do not answer them as scope
questions; check only the facts the draft cites for them.
