# A11 evidence: handoff receipt and first protection (part P1)

STATUS: IN PROGRESS

**Status:**
**Date:**
**Revision history:**
**Purpose and scope:**
**Source:**
**Related documents:**

## 0. Conventions

STATUS: IN PROGRESS

## 1. The handoff receipt (the six calls; A1, A2)

STATUS: IN PROGRESS

### 1.1 The events and the publishing thread (A1)

STATUS: IN PROGRESS

### 1.2 The caller chains and the six calls (A1)

STATUS: IN PROGRESS

### 1.3 The identity and status of the trade at the call (A2)

STATUS: IN PROGRESS

### 1.4 Guards, deduplication and ownership before protection starts (A2)

STATUS: IN PROGRESS

### 1.5 What the handlers do with the outcome (A1)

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

### 4.1 OP._persist_sl_only_protected (FH-13)

STATUS: IN PROGRESS

### 4.2 OP._verify_exits_placed at its first-placement callers (FH-14, P1 side)

STATUS: IN PROGRESS

### 4.3 OP._exit_price_mismatch and OP._explained_by_clamp (FH-15)

STATUS: IN PROGRESS

### 4.4 The verdict, OM.record_exits_verification (FH-16) and what the code treats as protected (B8)

STATUS: IN PROGRESS

## 5. Cancels at the first protection (FH-17, P1 side)

STATUS: IN PROGRESS

## 6. Tracking after the first protection (A3, the receipt side)

STATUS: IN PROGRESS

## 7. FH-35 as used, and the configuration keys read (H29)

STATUS: IN PROGRESS

### 7.1 FH-35 where P1's code uses it

STATUS: IN PROGRESS

### 7.2 Configuration keys read on P1's routes (H29)

STATUS: IN PROGRESS

### 7.3 Code-level settings on P1's routes (not configuration keys)

STATUS: IN PROGRESS

## 8. Locks, threads, callbacks, restart and errors (H30 to H32); precision and invalid values (C11)

STATUS: IN PROGRESS

### 8.1 Locks, threads and callbacks (H30)

STATUS: IN PROGRESS

### 8.2 Restart and recovery (H31)

STATUS: IN PROGRESS

### 8.3 Errors (H32)

STATUS: IN PROGRESS

### 8.4 Precision, tick size and invalid values (C11)

STATUS: IN PROGRESS

## 9. The cited-only rows FH-36 and FH-38 (pointers; any fact relied on, proved)

STATUS: IN PROGRESS

## 10. Inherited items and M1 records (ID -> statements)

STATUS: IN PROGRESS

### 10.1 Primary items (7)

STATUS: IN PROGRESS

### 10.2 M1 records, P1's added side (4)

STATUS: IN PROGRESS

### 10.3 Direction questions for P1's code -> statements

STATUS: IN PROGRESS

## 11. UNKNOWNs (H34) and points for the AUDIT (no ISSUE or MATCH classification)

STATUS: IN PROGRESS

### 11.1 What static evidence cannot establish (H34)

STATUS: IN PROGRESS

### 11.2 Points for the AUDIT (descriptive; no classification)

STATUS: IN PROGRESS

## 12. Boundary pointers met (A03, A04, A09, A10, A12, A13; P2 to P7 inside A11) and scope questions

STATUS: IN PROGRESS

### 12.1 Boundary pointers met (H33, P1's code)

STATUS: IN PROGRESS

### 12.2 Scope questions

STATUS: IN PROGRESS

### 12.3 Open points for Claude (range and record notes; nothing here changes a record)

STATUS: IN PROGRESS

