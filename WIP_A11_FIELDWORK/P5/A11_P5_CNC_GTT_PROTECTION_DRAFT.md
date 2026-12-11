# A11 PART P5 — CNC GTT PROTECTION — WRITER DRAFT (Round 5)

Part: P5 (CNC GTT protection). Role: writer. Baseline: legacy clone at 970aabf3c78d777d9d34549e021f7c8e756c7bdb;
project records at algocore_system main 1c164c94082b37d2eb473807416bcba953c5b878. Ledger: Revision 3.
Abbreviations: OP orders/order_placer.py; OM orders/order_manager.py; FEE orders/full_entry_engine.py; LIM
orders/order_protocol_limit.py; CG orders/cnc_gtt.py; CGM orders/cnc_gtt_monitor.py; ORC orders/order_reconciler.py;
ZA broker/zerodha_adapter.py; SS core/state_store.py; SYS config/system_config.yaml.
Labels: FACT, INTERPRETATION, UNKNOWN / NOT ESTABLISHED, HISTORICAL, KNOWN DEFECT (provisional), OPEN QUESTION.
No ISSUE / MATCH classification is made in this STUDY draft.

## 1. Construction, wiring and reachability of the placer and the monitor; selection of the GTT route (F22, B6, B8)
STATUS: IN PROGRESS

## 2. The placer: prices, place or modify, validation, broker calls, result, cache and durable state
STATUS: IN PROGRESS

## 3. The hand-back to A10's code: FH-08's DELIVERY branch and FH-34 at their callers
STATUS: IN PROGRESS

## 4. The monitor: each reconcile pass, gathering, matching and every outcome (F21, F23, F24)
STATUS: IN PROGRESS

## 5. The GTT exit finalization: close, price, financials, capital release, publication, writes
STATUS: IN PROGRESS

## 6. Recreate, re-protect, pre-open queue, adoption of orphan GTTs, orphan sweep and cap, soft kill and alerts
STATUS: IN PROGRESS

## 7. Guards and status writes in this code (from-state predicates; A4 input)
STATUS: IN PROGRESS

## 8. Tracking and restart (A3, H31, P5 side)
STATUS: IN PROGRESS

## 9. Configuration keys read (H29)
STATUS: IN PROGRESS

## 10. Locks, threads, callbacks and errors (H30, H32); precision and invalid values (C11)
STATUS: IN PROGRESS

## 11. The A19 boundary (F25)
STATUS: IN PROGRESS

## 12. Inherited items, M1 records and the M2 pointer (ID -> statements)
STATUS: IN PROGRESS

## 13. UNKNOWNs (H34) and points for the AUDIT
STATUS: IN PROGRESS

## 14. Boundary pointers met and scope questions
STATUS: IN PROGRESS
