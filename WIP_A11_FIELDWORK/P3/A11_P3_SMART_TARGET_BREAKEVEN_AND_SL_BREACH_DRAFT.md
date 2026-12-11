# A11 P3 DRAFT — SMART TARGET, BREAKEVEN AND STOP-LOSS BREACH (writer draft, Round 3, run 5 of 16)

Part: P3 (writer). Topic: A11 (Phase 1). Baseline: legacy snapshot commit 970aabf3c78d777d9d34549e021f7c8e756c7bdb;
project records main at 1c164c94082b37d2eb473807416bcba953c5b878. Brief: briefs/BRIEF_P3.md (SHA-256 bbcdf4f2...cc72f9,
MATCH); ledger: inputs/A11_INHERITED_HANDOFF_LEDGER_REV2_2026-12-11.txt (SHA-256 d24dceb6...9b0cba, MATCH).
This is fieldwork for Claude (the lead): no finding classification, no V2 proposal, no recommendation.
Abbreviations: OP orders/order_placer.py; OM orders/order_manager.py; CO orders/order_protocol_co.py; STM
orders/smart_tgt_manager.py; BEM orders/breakeven_manager.py; SBM orders/sl_breach_monitor.py.

## 1. Construction, wiring and reachability of the three components at the committed configuration
STATUS: IN PROGRESS

## 2. SmartTgtManager: state, start-up recovery, registration, trailing, the CO stop modification, reconnect, alerts
STATUS: IN PROGRESS

## 3. BreakevenManager: triggers, values, submission, persistence
STATUS: IN PROGRESS

## 4. SlBreachMonitor: price source and timing, exposed trades, the emergency order, writes, de-duplication
STATUS: IN PROGRESS

## 5. Guards against pending, rejected, cancelled, partially filled or executing protection and against other exit paths (D15, D16, each manager's own side)
STATUS: IN PROGRESS

## 6. Tracking and restore (A3, P3 side)
STATUS: IN PROGRESS

## 7. Configuration keys read (H29)
STATUS: IN PROGRESS

## 8. Locks, threads, callbacks, restart and errors (H30 to H32); precision and invalid values (C11)
STATUS: IN PROGRESS

## 9. Cited-only row FH-38 (CO L123-L133; any fact relied on, proved)
STATUS: IN PROGRESS

## 10. Inherited items, M1 records and the M2 pointer (ID -> statements)
STATUS: IN PROGRESS

## 11. UNKNOWNs (H34) and points for the AUDIT (no ISSUE or MATCH classification)
STATUS: IN PROGRESS

## 12. Boundary pointers met (A01 to A10, A12, A13; P1, P2, P4 to P7 inside A11) and scope questions
STATUS: IN PROGRESS
