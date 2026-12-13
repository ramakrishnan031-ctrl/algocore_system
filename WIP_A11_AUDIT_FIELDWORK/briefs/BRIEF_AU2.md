# A11 AUDIT PART AU2 — PROTECTION FAILURE, RETRIES AND THE EMERGENCY EXIT (writer brief; read briefs/BRIEF_AUDIT_COMMON.md first)

Part AU2 audits what STUDY part P2 studied: STUDY section 4 and evidence file
evidence/A11_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_2026-12-12.md (214 statements: P2-S001 to P2-S210 and P2-M01,
P2-M02, P2-M04 and P2-M05; P2-M03 is named in the file but was not adopted), in orders/tgt_retry_manager.py and in
A10-owned files (those files stay A10's). Abbreviations: TRM orders/tgt_retry_manager.py; OP orders/order_placer.py;
FEE orders/full_entry_engine.py; LIM orders/order_protocol_limit.py. Line ranges below are leads at the baseline;
confirm each before relying on it. Record prefix: RQ. Your allocation: inputs/allocation/AU2_ALLOCATION.txt.

## 1. Allocation (every line of your slice gets a disposition or an outcome)
- Points for the AUDIT: 29 (P2-S208 points 1 to 29).
- Inherited items, primary: 16: L1-001 A01 C11; L1-006 A01 B-36; L1-020 A03 P-05; L1-090 A09 GA-02; L1-096 A10 AL-09;
  L1-100 A10 AX-09; L2-01 A05 IN-07; L2-02 A04 PR-10; L2-03 A04 PR-11; L2-08 A05 LF-13; L2-09 A05 LF-17; M1 R-09 A04
  OA-16 (AU3 and AU4 add their sides later), R-21 A02 K-59, R-28 A03 P-36, R-29 A03 P-37; M2 A04 OA-07 (list with a
  pointer to your records if your code touches its subject; no extra fieldwork, the D-42 (2) form). Added side only
  (manifest "also: AU2"; primary elsewhere): L1-011 A02 K-07 (AU4), L1-045 A04 CS-10 (AU4), L1-084 A09 PD-05 (AU5),
  L1-097 A10 AL-15 (AU1), L1-099 A10 AL-20 (AU1), R-38 A04 RD-34 (AU6), R-49 A09 PD-19 (AU5): record your A11-side
  facts and records, marked "disposition in AU<k>".
- UNKNOWN items: none allocated; your part-level H34 list is P2-S206 (a) to (k) and the HISTORICAL legacy texts of
  P2-S207 (section 2.2 of your draft).
- Functions of the nine A11 paths: the 15 functions of TRM (E-063 to E-077 in your slice).
- FH rows: FH-11 (P2 side: TgtOnlyResult), FH-12 (P2 side: caller L557), FH-14 (caller L3763), FH-17 (calls L2753,
  L2776, L3698, L3856), FH-18 to FH-29, FH-35 (where P2's code uses it); FH-36 (LIM L560; OP L3565, L2715): cited only.
- STUDY coverage: subsections 4.1 to 4.13; every statement of the evidence file read.
- STUDY section 19: the line naming P7-S129, P7-S130 and P7-S132 (section 4 below).

## 2. Code to audit (leads from the STUDY's P2 scope; confirm at 970aabf)
1. TRM, all 15 functions (L53-L394): construction and wiring (main.py call sites only), thread and schedule, the
   kill-switch and market-hours guards, candidate selection and its predicates, backoff, outcomes and exhaustion, the
   flag writes (L330-L358) and predicates, time rules beside core.market_windows (L1-001, L1-006), alerts, health,
   every exception path.
2. The TGT-only re-placement chain: OP.retry_tgt_for_trade L2660-L2823 (FH-18); FEE.place_deferred_tgt_only L213-L236
   (FH-19); LIM.place_tgt_only L527-L622 (FH-20); LIM.TgtOnlyResult L113-L133 (FH-11); LIM._circuit_limits at L557
   (FH-12). A09's values at FH-36 (LIM L560; OP L3565, L2715; OP._resolve_fill_rr at L2720, L3570): call site, inputs,
   value and use only.
3. The exit retry: state (FH-21: OP L450, L454-L477, L650-L653); OP._add_to_exit_retry L3361-L3429 (FH-22);
   OP._on_ltp_tick_for_retry L3431-L3489 (FH-23); OP._retry_limit_triple_exits L3491-L3778 (FH-24) with
   OP._verify_exits_placed at L3763 (FH-14); OP._is_ltp_validation_error L3330-L3359 (FH-25).
4. Protection failure and the emergency exit: OP._fire_hard_kill_for_unprotected_position L3780-L3815 (FH-26, call and
   consequence; A13 owns the kill switch); OP._mark_trade_exiting L3817-L3829 (FH-27); OP._cancel_trade_resting_exits
   L3831-L3858 (FH-28); OP._emergency_market_exit L3860-L4024 with OP._fetch_ltp L4036-L4064 and OP._tick_for
   L4026-L4034 (FH-29): quantity (A04's helpers: call and contract), price (A09's marketable_limit_price: call, inputs,
   value, use), order, writes, alerts, every failure path.
5. Cancels: OP._cancel_broker_orders L4576-L4635 at L2753, L2776, L3698, L3856 (FH-17, P2 side).
6. Duplicate-action and ordering guards inside P2's code (repeated ticks, concurrent callbacks, restart): guards present
   and absent, from the code only; AU7 consolidates the races across parts.
7. FH-35 where used; the tgt_retry keys and every other key P2's code reads (Q8 for your keys).

## 3. Focused questions for AU2 (direction, FOCUSED AUDIT QUESTIONS; section 1.4 of your draft)
- Q2, all sub-questions: for every failure branch, what protection can remain live at the broker, what is persisted
  locally, and what the emergency exit or kill switch can observe; retry eligibility, queueing, persistence, delivery,
  cancellation and stale-item handling across the SL and target paths; whether an exception can lose a batch, suppress
  later retry entries, prevent redelivery or leave an untracked order; soft-kill and hard-kill routes, intent
  arguments, rate limits, shutdown and emergency-exit paths against their documented intent; whether prices and
  quantities are recorded before or after the adapter's snapping and whether the recorded value is the effective
  broker order value.
- Q7, your part's share: the failure-path states and transitions, the sources of truth (memory-only exit-retry map,
  orders rows, trades flags, broker positions) and where broker and local state can diverge; AU7 consolidates.
- Q8, for the keys your code reads.

## 4. OPEN FOR RAMA in AU2 (audit the A11-side facts; decide nothing)
- P7-S130 (P5 SQ-3): the memory-only exit-retry queue (OP L650) and a DELIVERY trade queued at a stop: audit the queue's
  facts on your side (CGM's adoption prepass and orphan sweep are AU5's; A12's _check_cnc_overnight_positions stays a
  pointer). Mark dependent records "Depends on: P7-S130 (OPEN FOR RAMA)".
- P7-S132, SQ2: the shutdown-window rate-limit abort route to the emergency exit and the hard kill (main.py L1629 to
  L1773-1776 as call sites; P7-S092): audit the A11-side facts of the route in your code. Mark dependent records
  "Depends on: P7-S132 (OPEN FOR RAMA)". Which topic examines it is not decided.

## 5. Output
/home/user/a11_audit_fieldwork/AU2/A11_AU2_PROTECTION_FAILURE_RETRIES_EMERGENCY_EXIT_AUDIT_DRAFT.md, structured
exactly as BRIEF_AUDIT_COMMON section 9 (sections 1 to 12), records RQ-01 onward; with AU2/START_LOG.md and
AU2/PROGRESS_LOG.md.
