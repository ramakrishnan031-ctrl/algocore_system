# A11 evidence: smart target, breakeven and stop-loss breach (part P3)

STATUS: IN PROGRESS

**Status:**
**Date:**
**Revision history:**
**Purpose and scope:**
**Source:**
**Related documents:**

## 0. Conventions

STATUS: IN PROGRESS

## 1. Construction, wiring and reachability of the three components at the committed configuration

STATUS: IN PROGRESS

### 1.1 SmartTgtManager (STM): constructed, wired, started, stopped

STATUS: IN PROGRESS

### 1.2 BreakevenManager (BEM) and SlBreachMonitor (SBM): not constructed in non-test code

STATUS: IN PROGRESS

### 1.3 What feeds SmartTgtManager trades and candles

STATUS: IN PROGRESS

## 2. SmartTgtManager: state, start-up recovery, registration, trailing, the CO stop modification, reconnect, alerts

STATUS: IN PROGRESS

### 2.1 State and lifecycle

STATUS: IN PROGRESS

### 2.2 Start-up LTP check (ST8)

STATUS: IN PROGRESS

### 2.3 Registration, unregistration, stop and disable

STATUS: IN PROGRESS

### 2.4 Trailing (C12): candle callback, best price and the target SL

STATUS: IN PROGRESS

### 2.5 The cover order's stop modification (`_modify_co_sl`, ST5) and FH-38's cited CO entry

STATUS: IN PROGRESS

### 2.6 Reconnect (ST7, ST13)

STATUS: IN PROGRESS

### 2.7 Asynchronous modify (B.4): executor and coalescing

STATUS: IN PROGRESS

### 2.8 Database accesses in execution order (A03: the call, its order and its predicate), and the alerts

STATUS: IN PROGRESS

## 3. BreakevenManager: triggers, values, submission, persistence

STATUS: IN PROGRESS

### 3.1 Constructor and state

STATUS: IN PROGRESS

### 3.2 Registration and unregistration

STATUS: IN PROGRESS

### 3.3 The trigger: candle close and the milestone test (D13)

STATUS: IN PROGRESS

### 3.4 Submission (`_advance_sl`) and the A04 modify contract

STATUS: IN PROGRESS

### 3.5 The SL-order lookup and persistence

STATUS: IN PROGRESS

## 4. SlBreachMonitor: price source and timing, exposed trades, the emergency order, writes, de-duplication

STATUS: IN PROGRESS

### 4.1 Constructor, state, price source and timing

STATUS: IN PROGRESS

### 4.2 Exposed trades and the breach test

STATUS: IN PROGRESS

### 4.3 The emergency order

STATUS: IN PROGRESS

### 4.4 Writes

STATUS: IN PROGRESS

### 4.5 De-duplication

STATUS: IN PROGRESS

## 5. Guards against pending, rejected, cancelled, partially filled or executing protection and against other exit paths (D15, D16, each manager's own side)

STATUS: IN PROGRESS

### 5.1 SmartTgtManager

STATUS: IN PROGRESS

### 5.2 BreakevenManager

STATUS: IN PROGRESS

### 5.3 SlBreachMonitor

STATUS: IN PROGRESS

### 5.4 The five protection conditions (D15) and other exit paths (D16), by manager

STATUS: IN PROGRESS

## 6. Tracking and restore (A3, P3 side)

STATUS: IN PROGRESS

## 7. Configuration keys read (H29)

STATUS: IN PROGRESS

## 8. Locks, threads, callbacks, restart and errors (H30 to H32); precision and invalid values (C11)

STATUS: IN PROGRESS

### 8.1 Threads and locks (H30)

STATUS: IN PROGRESS

### 8.2 Callbacks and their order

STATUS: IN PROGRESS

### 8.3 Restart (H31, P3 side)

STATUS: IN PROGRESS

### 8.4 Errors (H32): caught, logged, alerted, retried, swallowed or propagated

STATUS: IN PROGRESS

### 8.5 Precision and invalid values (C11)

STATUS: IN PROGRESS

## 9. Cited-only row FH-38 (CO L123-L133; any fact relied on, proved)

STATUS: IN PROGRESS

## 10. Inherited items, M1 records and the M2 pointer (ID -> statements)

STATUS: IN PROGRESS

### 10.1 New statements needed for the items

STATUS: IN PROGRESS

### 10.2 Primary items (21)

STATUS: IN PROGRESS

### 10.3 Added side only (another part answers first)

STATUS: IN PROGRESS

### 10.4 Table L3 row with a P3 side

STATUS: IN PROGRESS

### 10.5 M1 records (each keeps its topic, ID, owner, classification and status)

STATUS: IN PROGRESS

### 10.6 M2 pointer and Open Issues Register entries met

STATUS: IN PROGRESS

## 11. UNKNOWNs (H34) and points for the AUDIT (no ISSUE or MATCH classification)

STATUS: IN PROGRESS

### 11.1 What static repository evidence cannot establish (H34)

STATUS: IN PROGRESS

### 11.2 Points for the AUDIT (actual against intended; no classification)

STATUS: IN PROGRESS

## 12. Boundary pointers met (A01 to A10, A12, A13; P1, P2, P4 to P7 inside A11) and scope questions

STATUS: IN PROGRESS

### 12.1 Other topics (pointers only; their IDs, owners and classifications unchanged)

STATUS: IN PROGRESS

### 12.2 Other parts inside A11

STATUS: IN PROGRESS

### 12.3 Scope questions

STATUS: IN PROGRESS

