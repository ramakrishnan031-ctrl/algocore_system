# A11 evidence: structure exits, exit-leg events, exit fills and position close (part P4)

STATUS: IN PROGRESS

**Status:**
**Date:**
**Revision history:**
**Purpose and scope:**
**Source:**
**Related documents:**

## 0. Conventions

STATUS: IN PROGRESS

## 1. The structure-exit manager: construction, wiring, reachability at the committed configuration, inputs

STATUS: IN PROGRESS

### 1.1 The switches, the boot guard and the zone infrastructure (main.py, call sites only)

STATUS: IN PROGRESS

### 1.2 Reachability at the committed configuration

STATUS: IN PROGRESS

### 1.3 The constructor and the configuration it reads

STATUS: IN PROGRESS

### 1.4 Start, stop and the callback context

STATUS: IN PROGRESS

## 2. The break decision and the structure exit (marking, resting-exit cancel, flatten) (E17)

STATUS: IN PROGRESS

### 2.1 The 1-minute close and the trade it acts on

STATUS: IN PROGRESS

### 2.2 The S&R values consumed and the zone selection (A08 outputs as consumed)

STATUS: IN PROGRESS

### 2.3 The break decision (E17)

STATUS: IN PROGRESS

### 2.4 The exit: EXITING, the resting-exit cancel, the flatten and the alert

STATUS: IN PROGRESS

## 3. The structure trail of the stop-loss (C10)

STATUS: IN PROGRESS

### 3.1 When the trail runs, the new stop, the stop it is compared with, and the guards

STATUS: IN PROGRESS

### 3.2 The modification, its rounding, its result, and what is recorded

STATUS: IN PROGRESS

## 4. The exit-fill dispatcher and the exit-leg branches (FH-02, FH-03, FH-04)

STATUS: IN PROGRESS

### 4.1 The events that carry an exit leg, their subscribers and their thread

STATUS: IN PROGRESS

### 4.2 FH-02: the fill dispatcher

STATUS: IN PROGRESS

### 4.3 FH-03: the exit-leg branches of A10's handlers

STATUS: IN PROGRESS

### 4.4 FH-04: OM._on_order_status_changed for exit-leg orders rows

STATUS: IN PROGRESS

## 5. The exit-fill handler and the trade close (FH-30, FH-33, FH-31)

STATUS: IN PROGRESS

### 5.1 The handler's start, the trade read, and the product and intent (FH-35 as used)

STATUS: IN PROGRESS

### 5.2 The values consumed for P&L and charges

STATUS: IN PROGRESS

### 5.3 The close (FH-33) and the double fire

STATUS: IN PROGRESS

### 5.4 After the close: alert, release, publication and unregistration (the OCO cancel is section 6)

STATUS: IN PROGRESS

## 6. The OCO sibling cancel (FH-32)

STATUS: IN PROGRESS

## 7. Later exit-leg events: partial, cancelled, rejected, failed, expired (B7)

STATUS: IN PROGRESS

## 8. Partial versus full exit, the close and the handoff to A12 (G27); the status writes in this code (A4 input)

STATUS: IN PROGRESS

### 8.1 How a full and a partial exit are represented, and what closes the trade

STATUS: IN PROGRESS

### 8.2 The handoff to A12 (pointers at the point of handoff)

STATUS: IN PROGRESS

### 8.3 Status writes in this code, in execution order (input to A4)

STATUS: IN PROGRESS

## 9. Sequencing and guards against the other exit paths (E18, its own side)

STATUS: IN PROGRESS

### 9.1 The structure exit

STATUS: IN PROGRESS

### 9.2 The exit-fill handler

STATUS: IN PROGRESS

## 10. FH-35 as used, and the configuration keys read (H29)

STATUS: IN PROGRESS

### 10.1 FH-35: the placer's maps and settings where this code uses them

STATUS: IN PROGRESS

### 10.2 H29: the configuration keys this code reads

STATUS: IN PROGRESS

## 11. Locks, threads, callbacks, restart and errors for this code (H30 to H32), and precision and invalid values (C11)

STATUS: IN PROGRESS

### 11.1 Threads, callbacks and locks (H30)

STATUS: IN PROGRESS

### 11.2 Restart and recovery (H31)

STATUS: IN PROGRESS

### 11.3 Errors (H32): every exception path in this code, with its end

STATUS: IN PROGRESS

### 11.4 Precision, tick size and invalid values (C11)

STATUS: IN PROGRESS

## 12. Inherited items, M1 records and the M2 pointers (ID -> statements)

STATUS: IN PROGRESS

### 12.0 Facts recorded for this section

STATUS: IN PROGRESS

### 12.1 Primary items (27)

STATUS: IN PROGRESS

### 12.2 P4's added side (5; another part answers first)

STATUS: IN PROGRESS

### 12.3 M1 records, P4 first (8)

STATUS: IN PROGRESS

### 12.4 M1 records, P4's added side (5)

STATUS: IN PROGRESS

### 12.5 M2 pointers (plan annex 3)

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

### 14.2 Pointers inside A11 (P1 to P3, P5 to P7) and the leads named in BRIEF_P4

STATUS: IN PROGRESS

### 14.3 Scope questions

STATUS: IN PROGRESS

