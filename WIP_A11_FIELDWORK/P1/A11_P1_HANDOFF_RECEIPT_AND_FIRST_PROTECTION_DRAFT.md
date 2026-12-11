# A11 PART P1 — HANDOFF RECEIPT AND FIRST PROTECTION (writer draft, Round 1)

Topic: A11 (position management, protection and trade exits), Phase 1 legacy study. Part P1, writer role.
Legacy baseline: trading-system-prod-snapshot @ 970aabf3c78d777d9d34549e021f7c8e756c7bdb (read-only, static reading only).
Project records: algocore_system @ main 1c164c94082b37d2eb473807416bcba953c5b878 (read-only).
Abbreviations: OP orders/order_placer.py; OM orders/order_manager.py; FEE orders/full_entry_engine.py;
CO orders/order_protocol_co.py; LIM orders/order_protocol_limit.py. All line numbers are at the baseline.
Labels: FACT, INTERPRETATION, UNKNOWN / NOT ESTABLISHED, HISTORICAL, KNOWN DEFECT (provisional), OPEN QUESTION.
A10 records are leads only ("lead: A10 <ID>"); every fact below is proved from the baseline code.
No ISSUE / MATCH classification, no V2 design, no recommendation, no fix.

## 1. The handoff receipt (the six calls; A1, A2)
STATUS: IN PROGRESS

## 2. The manager registrations (the call side; FH-05)
STATUS: IN PROGRESS

## 3. The first protective placement (sub-sections per function, in call order)
STATUS: IN PROGRESS

### 3.1 OP._place_limit_triple_exits (FH-06)
STATUS: IN PROGRESS

### 3.2 OP._place_co_tgt_exit (FH-07)
STATUS: IN PROGRESS

### 3.3 FEE.place_deferred_exits (FH-08; DELIVERY branch is P5's)
STATUS: IN PROGRESS

### 3.4 CO.place_exits with CO._exit_side (FH-09)
STATUS: IN PROGRESS

### 3.5 LIM.place_exits with _partial_sl_only and LIM._exit_side (FH-10)
STATUS: IN PROGRESS

### 3.6 LIM.ExitLegsResult (FH-11, P1 side) and LIM._circuit_limits at its caller (FH-12, P1 side)
STATUS: IN PROGRESS

## 4. Proof of protection: persistence and verification (B8)
STATUS: IN PROGRESS

## 5. Cancels at the first protection (FH-17, P1 side)
STATUS: IN PROGRESS

## 6. Tracking after the first protection (A3, the receipt side)
STATUS: IN PROGRESS

## 7. FH-35 as used, and the configuration keys read (H29)
STATUS: IN PROGRESS

## 8. Locks, threads, callbacks, restart and errors (H30 to H32); precision and invalid values (C11)
STATUS: IN PROGRESS

## 9. The cited-only rows FH-36 and FH-38 (pointers; any fact relied on, proved)
STATUS: IN PROGRESS

## 10. Inherited items and M1 records (ID -> statements)
STATUS: IN PROGRESS

## 11. UNKNOWNs (H34) and points for the AUDIT (no ISSUE or MATCH classification)
STATUS: IN PROGRESS

## 12. Boundary pointers met (A03, A04, A09, A10, A12, A13; P2 to P7 inside A11) and scope questions
STATUS: IN PROGRESS
