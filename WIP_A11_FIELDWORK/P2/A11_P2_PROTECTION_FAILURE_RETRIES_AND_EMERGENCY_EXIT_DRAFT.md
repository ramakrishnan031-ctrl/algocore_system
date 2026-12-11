# A11 PART P2 — PROTECTION FAILURE, RETRIES AND EMERGENCY EXIT (STUDY DRAFT, Round 1, P2 writer)

Topic: A11 (position management, protection and trade exits), Phase 1. Part P2 of plan Revision 1, section D.
Baseline: legacy clone at 970aabf3c78d777d9d34549e021f7c8e756c7bdb (static reading only). Project records at
1c164c94082b37d2eb473807416bcba953c5b878 (main). Writer: P2 writer helper. Date: 11-Dec-2026 (IST).
Labels: FACT, INTERPRETATION, UNKNOWN / NOT ESTABLISHED, HISTORICAL, KNOWN DEFECT (provisional), OPEN QUESTION.
A10 records are leads only ("lead: A10 <ID>"); every fact is proved from the baseline with file:line.
No ISSUE / MATCH classification, no V2 design, no recommendation, no fix.

## 1. The TGT-retry manager (construction and wiring, thread and schedule, selection, retry, backoff, exhaustion, flag writes, time rules, alerts, health)
STATUS: IN PROGRESS

## 2. The TGT-only re-placement chain
STATUS: IN PROGRESS

## 3. The exit-retry mechanism (state, registration, tick callback, retry, LTP-validation errors, verification at L3763)
STATUS: IN PROGRESS

## 4. Protection failure: the hard-kill path, marking the trade exiting, cancelling resting exits
STATUS: IN PROGRESS

## 5. The emergency market exit (quantity, price, order, writes, failures)
STATUS: IN PROGRESS

## 6. Cancels in the failure and retry paths (FH-17, P2 side)
STATUS: IN PROGRESS

## 7. Duplicate-action and ordering guards inside P2's code (E20)
STATUS: IN PROGRESS

## 8. FH-35 as used, and the configuration keys read (H29)
STATUS: IN PROGRESS

## 9. Locks, threads, callbacks, restart and errors for this code (H30 to H32), and precision and invalid values (C11)
STATUS: IN PROGRESS

## 10. The cited-only row FH-36 (pointers; any fact relied on, proved)
STATUS: IN PROGRESS

## 11. Inherited items, M1 records and the M2 pointer (ID -> statements)
STATUS: IN PROGRESS

## 12. UNKNOWNs (H34) and points for the AUDIT
STATUS: IN PROGRESS

## 13. Boundary pointers met and scope questions
STATUS: IN PROGRESS
