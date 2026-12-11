# A11 evidence: CNC GTT protection (part P5)

STATUS: IN PROGRESS

**Status:**
**Date:**
**Revision history:**
**Purpose and scope:**
**Source:**
**Related documents:**

## 0. Conventions

STATUS: IN PROGRESS

## 1. Construction, wiring and reachability of the placer and the monitor; selection of the GTT route (F22, B6, B8)

STATUS: IN PROGRESS

### 1.1 The placer's construction and boot hydration

STATUS: IN PROGRESS

### 1.2 The monitor's construction and its callers

STATUS: IN PROGRESS

### 1.3 Selection of the GTT route (F22) and its reachability at the committed configuration

STATUS: IN PROGRESS

## 2. The placer: prices, place or modify, validation, broker calls, result, cache and durable state

STATUS: IN PROGRESS

### 2.1 Inputs, tick and prices (A09's helpers at their call sites)

STATUS: IN PROGRESS

### 2.2 The mandatory LTP and the distance validation

STATUS: IN PROGRESS

### 2.3 Place or modify, the broker calls and the result

STATUS: IN PROGRESS

### 2.4 The hot cache and the durable gtt_state writes (A03's store methods at their call sites)

STATUS: IN PROGRESS

## 3. The hand-back to A10's code: FH-08's DELIVERY branch and FH-34 at their callers

STATUS: IN PROGRESS

### 3.1 FH-08's DELIVERY branch (FEE L146-177; the file stays A10's)

STATUS: IN PROGRESS

### 3.2 What each caller does with an `is_gtt` result and with an exception

STATUS: IN PROGRESS

### 3.3 FH-34: OP._finalize_cnc_gtt (OP L2530-2552) at its calls OP L2952 and OP L3653

STATUS: IN PROGRESS

## 4. The monitor: each reconcile pass, gathering, matching and every outcome (F21, F23, F24)

STATUS: IN PROGRESS

### 4.1 One reconcile pass, in execution order

STATUS: IN PROGRESS

### 4.2 Gathering (A04's reads at their call sites)

STATUS: IN PROGRESS

### 4.3 Matching a gtt_state row with the broker (F23)

STATUS: IN PROGRESS

### 4.4 Every outcome of `_handle_row` (F21, F24), in the order of the code

STATUS: IN PROGRESS

## 5. The GTT exit finalization: close, price, financials, capital release, publication, writes

STATUS: IN PROGRESS

## 6. Recreate, re-protect, pre-open queue, adoption of orphan GTTs, orphan sweep and cap, soft kill and alerts

STATUS: IN PROGRESS

### 6.1 Re-protect and recreate

STATUS: IN PROGRESS

### 6.2 The pre-open queue

STATUS: IN PROGRESS

### 6.3 Adoption of orphan GTTs (FIX-183 prepass)

STATUS: IN PROGRESS

### 6.4 The orphan sweep and the 50-GTT cap

STATUS: IN PROGRESS

### 6.5 Deletion, quantity mismatch, soft kill, alerts and forensic logs

STATUS: IN PROGRESS

## 7. Guards and status writes in this code (from-state predicates; A4 input)

STATUS: IN PROGRESS

## 8. Tracking and restart (A3, H31, P5 side)

STATUS: IN PROGRESS

## 9. Configuration keys read (H29)

STATUS: IN PROGRESS

## 10. Locks, threads, callbacks and errors (H30, H32); precision and invalid values (C11)

STATUS: IN PROGRESS

### 10.1 Threads and locks (H30)

STATUS: IN PROGRESS

### 10.2 Errors (H32): every except clause of P5 code and every unguarded call

STATUS: IN PROGRESS

### 10.3 Precision, tick size and invalid values at P5 call sites (C11)

STATUS: IN PROGRESS

## 11. The A19 boundary (F25)

STATUS: IN PROGRESS

## 12. Inherited items, M1 records and the M2 pointer (ID -> statements)

STATUS: IN PROGRESS

### 12.1 Primary items (20) and the added side of L1-040

STATUS: IN PROGRESS

### 12.2 M1 records (ledger section 7)

STATUS: IN PROGRESS

### 12.3 M2 pointer (plan annex 3)

STATUS: IN PROGRESS

## 13. UNKNOWNs (H34) and points for the AUDIT

STATUS: IN PROGRESS

### 13.1 What static evidence cannot establish (H34)

STATUS: IN PROGRESS

### 13.2 Points for the AUDIT (listed, not classified)

STATUS: IN PROGRESS

## 14. Boundary pointers met and scope questions

STATUS: IN PROGRESS

### 14.1 Boundary pointers met: other topics

STATUS: IN PROGRESS

### 14.2 Pointers inside A11 (P1 to P4, P6, P7) and the leads named in BRIEF_P5

STATUS: IN PROGRESS

### 14.3 Scope questions

STATUS: IN PROGRESS

