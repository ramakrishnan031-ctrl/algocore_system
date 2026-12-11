# A11 evidence: lifecycle, concurrency, restart and boundary map (cross-part synthesis) (part P7)

STATUS: IN PROGRESS

**Status:**
**Date:**
**Revision history:**
**Purpose and scope:**
**Source:**
**Related documents:**

## 0. Conventions

STATUS: IN PROGRESS

## 1. Inputs used and reachability of every A11 component at the committed configuration

STATUS: IN PROGRESS

### 1.1 Inputs used

STATUS: IN PROGRESS

### 1.2 Reachability at the committed configuration

STATUS: IN PROGRESS

## 2. States and transitions (A3, A4)

STATUS: IN PROGRESS

### 2.1 trades.status: every write on an A11 path, and the other topics' writers of the same rows

STATUS: IN PROGRESS

### 2.2 trades: exit columns and the A11 flags

STATUS: IN PROGRESS

### 2.3 orders rows of the exit legs

STATUS: IN PROGRESS

### 2.4 gtt_state rows (GTT route; P5)

STATUS: IN PROGRESS

### 2.5 In-memory state (A3)

STATUS: IN PROGRESS

### 2.6 What the terminal-state trigger does on A11 paths (A3's schema, as consumed)

STATUS: IN PROGRESS

## 3. Races, duplicate actions and sequencing between the paths (D16, E18)

STATUS: IN PROGRESS

### 3.1 The shared guards that exist

STATUS: IN PROGRESS

### 3.2 Pairs of paths (D16, E18)

STATUS: IN PROGRESS

### 3.3 What D16 and E18 leave to the AUDIT

STATUS: IN PROGRESS

## 4. Idempotency across paths (E20)

STATUS: IN PROGRESS

## 5. The consolidated handoff to A12 (G27)

STATUS: IN PROGRESS

### 5.1 Every point where A12 code acts on A11 state, or A11 code hands a trade, an order or a GTT to A12

STATUS: IN PROGRESS

### 5.2 What the handoff means for the A11 side

STATUS: IN PROGRESS

## 6. Sources of truth and divergent updates (G28)

STATUS: IN PROGRESS

### 6.1 What each A11 decision reads

STATUS: IN PROGRESS

### 6.2 State updated by more than one path, from different sources

STATUS: IN PROGRESS

## 7. Configuration table (H29), with L1-012 and L1-013

STATUS: IN PROGRESS

### 7.1 The table

STATUS: IN PROGRESS

### 7.2 L1-012 and L1-013

STATUS: IN PROGRESS

## 8. Locks, threads, callbacks, schedulers and event ordering (H30)

STATUS: IN PROGRESS

### 8.1 Threads, the A11 work each runs, and the locks taken

STATUS: IN PROGRESS

### 8.2 Callbacks, schedulers and dispatch mode

STATUS: IN PROGRESS

### 8.3 What the locks do and do not cover

STATUS: IN PROGRESS

## 9. Restart, recovery, start-up and shutdown order (H31), with L1-002 and L1-003

STATUS: IN PROGRESS

### 9.1 Start-up order, as it touches A11

STATUS: IN PROGRESS

### 9.2 L1-002 and L1-003 (A11 receiving side)

STATUS: IN PROGRESS

### 9.3 Shutdown order, as it touches A11

STATUS: IN PROGRESS

### 9.4 Restart and recovery per A11 state

STATUS: IN PROGRESS

## 10. Errors: escaping exceptions and their final handlers (H32)

STATUS: IN PROGRESS

### 10.1 Escaping paths and what each loses

STATUS: IN PROGRESS

### 10.2 Backstops for the losses

STATUS: IN PROGRESS

### 10.3 Tests and limits

STATUS: IN PROGRESS

## 11. Precision, tick sources, quote keys and invalid or non-finite values (C11), with L1-054, L1-067 and L1-085

STATUS: IN PROGRESS

### 11.1 Tick sources and fallbacks (L1-054)

STATUS: IN PROGRESS

### 11.2 Quote keys and tick literals (L1-067)

STATUS: IN PROGRESS

### 11.3 Non-finite prices on the A11 exit paths (L1-085)

STATUS: IN PROGRESS

### 11.4 Tests and limits

STATUS: IN PROGRESS

## 12. The boundary map (H33)

STATUS: IN PROGRESS

## 13. Inherited items, M1 records and M2 pointers (ID -> statements)

STATUS: IN PROGRESS

### 13.1 New facts needed for the items

STATUS: IN PROGRESS

### 13.2 Answers (fields copied unchanged from ledger Revision 3; nothing reclassified)

STATUS: IN PROGRESS

## 14. What static evidence cannot establish (H34) and points for the AUDIT

STATUS: IN PROGRESS

### 14.1 What static evidence cannot establish (H34), consolidated across parts

STATUS: IN PROGRESS

### 14.2 Points for the AUDIT (cross-part; listed, not classified)

STATUS: IN PROGRESS

## 15. Cross-part scope questions and open points

STATUS: IN PROGRESS

### 15.1 The parts' scope questions

STATUS: IN PROGRESS

### 15.2 New scope questions from the synthesis

STATUS: IN PROGRESS

### 15.3 Open points for Claude

STATUS: IN PROGRESS

