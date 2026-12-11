# A11 evidence: slippage and shadow records (part P6)

STATUS: IN PROGRESS

**Status:**
**Date:**
**Revision history:**
**Purpose and scope:**
**Source:**
**Related documents:**

## 0. Conventions

STATUS: IN PROGRESS

## 1. Construction, wiring and reachability at the committed configuration

STATUS: IN PROGRESS

### 1.1 The two files

STATUS: IN PROGRESS

### 1.2 The shadow tracker's construction and wiring (main.py, A01's call sites)

STATUS: IN PROGRESS

### 1.3 The slippage recorder's construction (main.py, A01's call site)

STATUS: IN PROGRESS

### 1.4 Order of wiring and reachability at the committed configuration

STATUS: IN PROGRESS

## 2. The slippage recorder

STATUS: IN PROGRESS

### 2.1 Subscriptions and dispatch

STATUS: IN PROGRESS

### 2.2 The OrderFilled path: event fields, enrichment reads, the row written

STATUS: IN PROGRESS

### 2.3 The quote read and the market-context row

STATUS: IN PROGRESS

### 2.4 The PositionClosed roll-up

STATUS: IN PROGRESS

### 2.5 The arithmetic (sign conventions, price band, reward-to-risk damage)

STATUS: IN PROGRESS

### 2.6 The substituted-fill case (L1-048, P6 side)

STATUS: IN PROGRESS

## 3. The shadow tracker

STATUS: IN PROGRESS

### 3.1 Subscriptions, dispatch and the `enabled` flag

STATUS: IN PROGRESS

### 3.2 The PositionClosed path (inning 1)

STATUS: IN PROGRESS

### 3.3 Ticks, the hit test and the price used (L1-057, P6 side)

STATUS: IN PROGRESS

### 3.4 Inning start (innings 2 onwards)

STATUS: IN PROGRESS

### 3.5 Inning close

STATUS: IN PROGRESS

### 3.6 The EOD completion

STATUS: IN PROGRESS

### 3.7 The stop and target derivation (L1-010 and L1-082, P6 side)

STATUS: IN PROGRESS

### 3.8 Alerts and effect telemetry

STATUS: IN PROGRESS

### 3.9 Time and market-hours reads

STATUS: IN PROGRESS

## 4. Events: publishers reaching these handlers, thread and dispatch mode (G26)

STATUS: IN PROGRESS

## 5. Decisions influenced (G26)

STATUS: IN PROGRESS

### 5.1 `is_tracking` at the signal processor (L1-069, L1-070)

STATUS: IN PROGRESS

### 5.2 `get_price_band` at the order placer

STATUS: IN PROGRESS

### 5.3 Other readers, and the records that influence no decision

STATUS: IN PROGRESS

## 6. Writes and status setters, predicates and sources of written figures (G28 input; A4 input)

STATUS: IN PROGRESS

### 6.1 Every write, in execution order per path

STATUS: IN PROGRESS

### 6.2 Status setters on innings (L1-025, P6 side; A4 input)

STATUS: IN PROGRESS

### 6.3 Sources of each written figure, and where two sources can disagree (G28 input)

STATUS: IN PROGRESS

## 7. Tracking and restart (A3, H31, P6 side)

STATUS: IN PROGRESS

### 7.1 In-memory and durable state

STATUS: IN PROGRESS

### 7.2 What start-up restores (H31)

STATUS: IN PROGRESS

### 7.3 Lost and repeated events across a stop (H31)

STATUS: IN PROGRESS

## 8. Configuration keys read (H29)

STATUS: IN PROGRESS

### 8.1 How the keys reach the two components

STATUS: IN PROGRESS

### 8.2 The keys, one row each (reader file:line; code default or fallback; committed value; production value)

STATUS: IN PROGRESS

### 8.3 Settings these modules do not read (L1-056, A11 side)

STATUS: IN PROGRESS

### 8.4 The schema comment against the innings cap (L1-017 item 8)

STATUS: IN PROGRESS

## 9. Locks, threads, callbacks and errors (H30, H32); precision and invalid values (C11)

STATUS: IN PROGRESS

### 9.1 Threads per path (H30)

STATUS: IN PROGRESS

### 9.2 Locks (H30)

STATUS: IN PROGRESS

### 9.3 Exceptions and their final handlers (H32)

STATUS: IN PROGRESS

### 9.4 Precision (C11)

STATUS: IN PROGRESS

### 9.5 Invalid and missing values (C11)

STATUS: IN PROGRESS

## 10. The A15 boundary

STATUS: IN PROGRESS

## 11. Inherited items and M1 records (ID -> statements)

STATUS: IN PROGRESS

### 11.1 Statements added for this section

STATUS: IN PROGRESS

### 11.2 Primary items (12)

STATUS: IN PROGRESS

### 11.3 Added sides (2)

STATUS: IN PROGRESS

### 11.4 M1 records (ledger section 7), P6 first

STATUS: IN PROGRESS

## 12. UNKNOWNs (H34) and points for the AUDIT

STATUS: IN PROGRESS

### 12.1 What static evidence cannot establish (H34)

STATUS: IN PROGRESS

### 12.2 Points for the AUDIT (listed, not classified)

STATUS: IN PROGRESS

## 13. Boundary pointers met and scope questions

STATUS: IN PROGRESS

### 13.1 Boundary pointers met: other topics (call sites only; not studied)

STATUS: IN PROGRESS

### 13.2 Pointers inside A11 (P1 to P5, P7) and the leads named in BRIEF_P6

STATUS: IN PROGRESS

### 13.3 Scope questions

STATUS: IN PROGRESS

