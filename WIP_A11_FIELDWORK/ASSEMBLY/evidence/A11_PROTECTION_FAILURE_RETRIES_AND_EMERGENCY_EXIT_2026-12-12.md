# A11 evidence: protection failure, retries and emergency exit (part P2)

STATUS: IN PROGRESS

**Status:**
**Date:**
**Revision history:**
**Purpose and scope:**
**Source:**
**Related documents:**

## 0. Conventions

STATUS: IN PROGRESS

## 1. The TGT-retry manager (construction and wiring, thread and schedule, selection, retry, backoff, exhaustion, flag writes, time rules, alerts, health)

STATUS: IN PROGRESS

### 1.1 Construction and wiring (A01: call sites only)

STATUS: IN PROGRESS

### 1.2 Thread and schedule (H30)

STATUS: IN PROGRESS

### 1.3 Per-cycle guards: kill switch and market hours (time rules; ledger L1-001 and L1-006)

STATUS: IN PROGRESS

### 1.4 Candidate selection (A03: reads and predicates)

STATUS: IN PROGRESS

### 1.5 What is retried, and the backoff (E19)

STATUS: IN PROGRESS

### 1.6 Outcomes, exhaustion and the flag writes (E19; ledger L1-020, L1-090)

STATUS: IN PROGRESS

### 1.7 Errors inside the cycle, alerts and health (H32)

STATUS: IN PROGRESS

## 2. The TGT-only re-placement chain

STATUS: IN PROGRESS

### 2.1 Callers and the fresh re-read (OP.retry_tgt_for_trade, FH-18)

STATUS: IN PROGRESS

### 2.2 Side, intent and price (A09's values: call site, inputs, value, use only; FH-36 cited)

STATUS: IN PROGRESS

### 2.3 FEE and LIM (FH-19, FH-20, FH-11 and FH-12, P2 side)

STATUS: IN PROGRESS

### 2.4 After placement: persistence and fill-map registration in OP

STATUS: IN PROGRESS

### 2.5 What "re-placement" is on this chain (C10)

STATUS: IN PROGRESS

## 3. The exit-retry mechanism (state, registration, tick callback, retry, LTP-validation errors, verification at L3763)

STATUS: IN PROGRESS

### 3.1 The exit-retry state (FH-21; A3, the exit-retry map)

STATUS: IN PROGRESS

### 3.2 Which errors enter the exit retry (FH-25)

STATUS: IN PROGRESS

### 3.3 Queueing, subscription and callback registration (FH-22; ledger L2-01, L2-08, L2-09, L1-100)

STATUS: IN PROGRESS

### 3.4 The tick callback (FH-23)

STATUS: IN PROGRESS

### 3.5 The retry (FH-24, OP L3491-3777)

STATUS: IN PROGRESS

### 3.6 The verification call at OP L3763 (FH-14, P2 side)

STATUS: IN PROGRESS

## 4. Protection failure: the hard-kill path, marking the trade exiting, cancelling resting exits

STATUS: IN PROGRESS

### 4.1 The hard-kill helper (FH-26; B7 failure paths)

STATUS: IN PROGRESS

### 4.2 Marking the trade EXITING (FH-27)

STATUS: IN PROGRESS

### 4.3 Cancelling the trade's resting exits (FH-28)

STATUS: IN PROGRESS

## 5. The emergency market exit (quantity, price, order, writes, failures)

STATUS: IN PROGRESS

### 5.1 Entry, sequence and the guards it does not have

STATUS: IN PROGRESS

### 5.2 The quantity (ledger L2-02, L2-03; A04's helpers, call and contract only)

STATUS: IN PROGRESS

### 5.3 The price (ledger L1-011, L1-045, L1-084; A09's helper: call site, inputs, value, use only)

STATUS: IN PROGRESS

### 5.4 The order and its failure

STATUS: IN PROGRESS

### 5.5 After acceptance: EXITING, persistence, tracking, the alert

STATUS: IN PROGRESS

## 6. Cancels in the failure and retry paths (FH-17, P2 side)

STATUS: IN PROGRESS

### 6.1 The helper and the adapter call

STATUS: IN PROGRESS

### 6.2 P2's four calls

STATUS: IN PROGRESS

## 7. Duplicate-action and ordering guards inside P2's code (E20)

STATUS: IN PROGRESS

### 7.1 Where P2's code runs

STATUS: IN PROGRESS

### 7.2 Guards present

STATUS: IN PROGRESS

### 7.3 Guards absent, and what that leaves open

STATUS: IN PROGRESS

### 7.4 Order of broker action and local record

STATUS: IN PROGRESS

### 7.5 Restart

STATUS: IN PROGRESS

## 8. FH-35 as used, and the configuration keys read (H29)

STATUS: IN PROGRESS

### 8.1 FH-35 where P2's code uses it

STATUS: IN PROGRESS

### 8.2 Configuration keys read by P2's code (H29)

STATUS: IN PROGRESS

## 9. Locks, threads, callbacks, restart and errors for this code (H30 to H32), and precision and invalid values (C11)

STATUS: IN PROGRESS

### 9.1 Threads, callbacks and schedules (H30)

STATUS: IN PROGRESS

### 9.2 Locks (H30)

STATUS: IN PROGRESS

### 9.3 Restart and recovery (H31)

STATUS: IN PROGRESS

### 9.4 Errors (H32)

STATUS: IN PROGRESS

### 9.5 Precision and invalid values (C11)

STATUS: IN PROGRESS

## 10. The cited-only row FH-36 (pointers; any fact relied on, proved)

STATUS: IN PROGRESS

## 11. Inherited items, M1 records and the M2 pointer (ID -> statements)

STATUS: IN PROGRESS

### 11.1 Primary items (11)

STATUS: IN PROGRESS

### 11.2 P2's added side (5)

STATUS: IN PROGRESS

### 11.3 M1 records (D-42 form; A11-side facts only)

STATUS: IN PROGRESS

### 11.4 M2 pointer

STATUS: IN PROGRESS

### 11.5 Plan questions answered by this part

STATUS: IN PROGRESS

## 12. UNKNOWNs (H34) and points for the AUDIT

STATUS: IN PROGRESS

### 12.1 What static evidence cannot establish (H34)

STATUS: IN PROGRESS

### 12.2 Points for the AUDIT (static readings; each with its statements)

STATUS: IN PROGRESS

## 13. Boundary pointers met and scope questions

STATUS: IN PROGRESS

### 13.1 Boundary pointers met (H33)

STATUS: IN PROGRESS

### 13.2 Scope questions

STATUS: IN PROGRESS

