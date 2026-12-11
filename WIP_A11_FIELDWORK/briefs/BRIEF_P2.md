# A11 PART P2 — PROTECTION FAILURE, RETRIES AND EMERGENCY EXIT (writer brief; read briefs/BRIEF_COMMON.md first)

Plan Revision 1, section D, part P2: about 1,450 lines (orders/tgt_retry_manager.py and A10-owned files; those files
stay A10's). Abbreviations: OP orders/order_placer.py; FEE orders/full_entry_engine.py; LIM
orders/order_protocol_limit.py. Line ranges are at the baseline; confirm each one before relying on it.

## Scope
1. orders/tgt_retry_manager.py, all 15 functions (394 lines; plan annex 1): TGTRetryManager.__init__ L53-L98, start
   L102-L120, stop L122-L127, _loop L129-L138, _record_cycle_success L142-L162, _record_cycle_failure L164-L181,
   _crash_alert_due L183-L192, _fire_crash_alert L194-L214, health_snapshot L216-L240, _backoff_for L244-L246, _is_due
   L248-L258, run_once L260-L267, _run_once_locked L269-L324, _apply_outcome L326-L383, _notify L385-L394. Record: its
   construction and wiring (main.py L3144 and around it: call sites only, A01); its thread and schedule; what it selects
   from the database (A03: the reads and their predicates); what it retries, under which conditions, with which limits,
   backoff and state checks, and what happens when the retries are exhausted (E19); its flag writes (L330-L358) and
   their predicates; its market-hours, holiday and time rules beside the shared core.market_windows derivation (ledger
   L1-001 and L1-006); its alerts and health reporting; every exception path.
2. The TGT-only re-placement chain (C10, the re-placement; E19): OP.retry_tgt_for_trade L2660-L2823 (FH-18);
   FEE.place_deferred_tgt_only L213-L236 (FH-19); LIM.place_tgt_only L527-L622 (FH-20); LIM.TgtOnlyResult L113-L133
   (FH-11, P2 side); LIM._circuit_limits L252-L268 at its caller L557 (FH-12, P2 side). A09's values at the carve-out
   calls are CITED ONLY (FH-36: LIM L560, OP L3565 and L2715, with OP._resolve_fill_rr at OP L2720 and L3570): the call
   site, the inputs, the returned value and its use.
3. The exit-retry mechanism (E19, E20 and A3 for the exit-retry map): the exit-retry state (FH-21: _EXIT_RETRY_TTL_SEC
   OP L450, _ExitRetryParams OP L454-L477, the map and lock OP L650-L651, _live_feed and _ltp_callback_registered OP
   L652-L653); OP._add_to_exit_retry L3361-L3429 (FH-22, including the live-feed subscription L3404 and the callback
   registration L3407-L3409); OP._on_ltp_tick_for_retry L3431-L3489 (FH-23); OP._retry_limit_triple_exits
   L3491-L3778 (FH-24) with OP._verify_exits_placed at its caller L3763 (FH-14, P2 side); OP._is_ltp_validation_error
   L3330-L3359 (FH-25).
4. Protection failure and the emergency exit (B7, the failure paths; D15, the emergency exit's side):
   OP._fire_hard_kill_for_unprotected_position L3780-L3815 (FH-26: every caller, the call and its consequence for the
   position; the kill switch itself is A13's); OP._mark_trade_exiting L3817-L3829 (FH-27); OP._cancel_trade_resting_exits
   L3831-L3858 (FH-28); OP._emergency_market_exit L3860-L4024 with OP._fetch_ltp L4036-L4064 and OP._tick_for
   L4026-L4034 at its calls L3901-L3902 (FH-29). For the emergency exit: how the quantity to flatten is decided (A04's
   positions helpers and broker_net_qty: the call, the arguments and the return contract relied on, including a failed
   positions read), how the price is obtained (A09's marketable_limit_price: call site, inputs, returned value, use), the
   order placed, the state writes, the alerts and every failure path.
5. Cancels in the failure and retry paths: OP._cancel_broker_orders L4576-L4635 at its calls L2753, L2776, L3698 and
   L3856 (FH-17, P2 side; the calls L2608, L3038 and L3267 are P1's).
6. Row FH-35 where this code uses it (OP L415-L419, L425-L428, L435-L437; emergency_exit_buffer_pct and the others
   listed in the ledger).
7. Duplicate-action and ordering guards inside P2's code (E20, the retry side): can the exit retry, the TGT-retry
   manager, the hard-kill path and the emergency exit act twice on one trade (repeated ticks, concurrent callbacks, a
   restart)? Record the guards that exist and those that are absent, from the code only; infer no runtime guarantee.
   P7 consolidates the races across parts.
8. Questions for this code: B7 (the failure paths), C10 (the re-placement), D15 (the emergency exit's side), E19, E20
   (the retry side), A3 (the exit-retry map); C11 and H29 to H34 for this code.

## Inherited items (ledger; answer each item's "A11 receiving-side question")
- Primary (11): L1-001 A01 C11 [P2]; L1-006 A01 B-36 [P2]; L1-020 A03 P-05 [P2]; L1-090 A09 GA-02 [P2]; L1-096 A10
  AL-09 [P2]; L1-100 A10 AX-09 [P2]; L2-01 A05 IN-07 [P2]; L2-02 A04 PR-10 [P2]; L2-03 A04 PR-11 [P2]; L2-08 A05 LF-13
  [P2]; L2-09 A05 LF-17 [P2].
- P2's added side only (another part answers first): L1-011 A02 K-07 [P4, P2]; L1-045 A04 CS-10 [P4, P2]; L1-084 A09
  PD-05 [P5, P2]; L1-097 A10 AL-15 [P1, P2]; L1-099 A10 AL-20 [P1, P2].
- M1 records (ledger section 7), P2 first: R-09 A04 OA-16 (P3 and P4 add their sides); R-21 A02 K-59; R-28 A03 P-36;
  R-29 A03 P-37. P2's added side only: R-38 A04 RD-34 (P6 first); R-49 A09 PD-19 (P5 first; P2 cites the carve-out
  calls).
- M2 pointer (plan annex 3): A04 OA-07: list it with a pointer to your statements if your code touches its subject; no
  extra fieldwork.

## Output
/home/user/a11_fieldwork/P2/A11_P2_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_DRAFT.md, with numbered statements
P2-S001, P2-S002 ..., each labelled and with file:line evidence. Sections:
1 the TGT-retry manager (construction and wiring, thread and schedule, selection, retry, backoff, exhaustion, flag
  writes, time rules, alerts, health);
2 the TGT-only re-placement chain;
3 the exit-retry mechanism (state, registration, tick callback, retry, LTP-validation errors, verification at L3763);
4 protection failure: the hard-kill path, marking the trade exiting, cancelling resting exits;
5 the emergency market exit (quantity, price, order, writes, failures);
6 cancels in the failure and retry paths (FH-17, P2 side);
7 duplicate-action and ordering guards inside P2's code (E20);
8 FH-35 as used, and the configuration keys read (H29: key, reader file:line, code default or fallback, committed
  value where quoted, production value UNKNOWN / NOT ESTABLISHED);
9 locks, threads, callbacks, restart and errors for this code (H30 to H32), and precision and invalid values (C11);
10 the cited-only row FH-36 (pointers; any fact relied on, proved);
11 inherited items, M1 records and the M2 pointer (ID -> statements);
12 UNKNOWNs (H34) and points for the AUDIT (no ISSUE or MATCH classification);
13 boundary pointers met (A01, A03, A04, A05, A09, A10, A12, A13; and P1, P3 to P7 inside A11) and scope questions.
Save, log and back up after every section and sub-section, and at least every 15 minutes.
