# A11 PART P3 — SMART TARGET, BREAKEVEN AND STOP-LOSS BREACH (writer brief; read briefs/BRIEF_COMMON.md first)

Plan Revision 1, section D, part P3: about 1,610 lines (three A11 index files; the managers' side of FH-05; FH-38's
CO L123-L133 cited only). Abbreviations: OP orders/order_placer.py; OM orders/order_manager.py; CO
orders/order_protocol_co.py; STM orders/smart_tgt_manager.py; BEM orders/breakeven_manager.py; SBM
orders/sl_breach_monitor.py. Line ranges are at the baseline; confirm each one before relying on it.

## Ledger (overrides BRIEF_COMMON section 2)
Read inputs/A11_INHERITED_HANDOFF_LEDGER_REV2_2026-12-11.txt wherever BRIEF_COMMON names the Revision 1 file. Revision
1 is superseded (kept in inputs/superseded/; do not use it). Copy each item's fields from Revision 2 and cite ledger
items by their IDs (L1-nnn, L2-nn, FH-nn, R-nn), never by ledger line numbers.

## Scope
1. STM, all 22 functions (896 lines; plan annex 1): __init__ L86-L151, set_instrument_cache L153-L155, start
   L161-L204, stop L206-L226, disable L228-L231, register_trade L237-L300, unregister_trade L302-L318,
   tracked_trade_ids L320-L323, size L325-L328, on_reconnect L334-L352, _on_candle_close L358-L373, _process_candle
   L379-L423, _submit_modify L425-L458, _drain_modify L460-L478, _flush_inflight L480-L492, _compute_target_sl
   L494-L530, _modify_co_sl L536-L697, _is_terminal_order_error L699-L725, _round_sl_to_tick L727-L765,
   _maybe_fire_critical L767-L783, _recompute_on_reconnect L789-L828, _startup_ltp_check L834-L896. Record: its
   construction, start and stop (main.py L2973-L2989, the start call at L3976 and the stop in _shutdown: call sites
   only, A01), including the constructor's `enabled` argument as main.py passes it; the candle-close registration and
   every thread or executor it uses (async modify); the start-up recovery from its stored state and the start-up LTP
   check; registration and unregistration (the callers in OP are P1's and P4's: record only what the manager does with
   them); the trailing logic (_process_candle, _compute_target_sl) and the values it consumes (A09's formulas, where it
   calls one: call site, inputs, returned value, use); the modification of the cover order's stop-loss
   (_modify_co_sl), with FH-38's CO L123-L133 (the CO entry call and its built-in stop, trigger_price=sl_price) cited
   only; terminal-error detection, tick rounding, the reconnect path, the CRITICAL alert, every database read and
   write (A03: the call, its order and predicate) and every exception path.
2. BEM, all 11 functions (419 lines): _TradeInfo L46-L57, __init__ L72-L98, set_instrument_cache L100-L102, _tick_for
   L104-L112, register_trade L116-L157, unregister_trade L159-L166, on_candle_close L168-L180, tracked_ids L182-L184,
   _process_trade L188-L242, _compute_partial_lock_sl L244-L252, _advance_sl L254-L385, _get_sl_broker_order_id
   L387-L419. Record what triggers a breakeven or partial-lock move, the exact values changed, how the change is
   submitted (A04's modify: the call, the arguments and the return or exception contract relied on) and persisted, and
   every exception path (D13).
3. SBM, all 10 functions (295 lines): __init__ L42-L67, set_token_map L69-L70, _tick_for L72-L80, on_tick L82-L100,
   _check_breaches L102-L131, _get_exposed_trades L133-L159, _fire_emergency_exit L161-L248, _update_trade_exit
   L250-L288, fired_count L291-L292, reset_fired L294-L295. Record the price source and timing of the breach test, the
   trades it reads (query and predicates), the order it places on a breach, the writes, the de-duplication of repeated
   firing, and every exception path (D14, D15).
4. For each of the three: whether it is constructed, started, wired to its event source and given trades at the
   committed configuration (main.py call sites; a git grep of all non-test code, with the D-07 exclusions; the
   registration gates on the call side are P1's: OP L2172-L2240). Say plainly, with evidence, when a manager is
   constructed nowhere in non-test code, or receives no trades, and keep its own logic study in that light (what the
   code would do, labelled as such).
5. Guards inside P3's code (D15, D16 for each manager's own side): what stops each manager acting on a trade whose
   protective order is pending, rejected, cancelled, partially filled or already executing, or that another path is
   closing (status checks, order-state checks, locks, in-flight maps). Record the guards present and absent from the
   code only; P7 consolidates the races across parts.
6. Tracking (A3, P3 side): the in-memory maps and stored state that associate a trade with these managers, and how
   they are restored after a restart (P7 consolidates H31).
7. Questions for this code: C9, C10 (the managers' moves), C12, D13, D14, D15, D16 (each manager's own guards), A3
   (tracking); C11 and H29 to H34 for this code.

## Leads from the checked parts P1 and P2 (prove every fact again from the code)
- The call side of the registrations: P1-S026 to P1-S030, P1-S120 to P1-S124, P1-S143 and the P1 checker's P1-M03 (in
  P1/A11_P1_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_DRAFT.md; the checker's verdicts in P1/A11_P1_CHECK.md correct some of
  them, and the corrections apply). Pointers to P3: P1-S161.
- M1 records answered first by P3 (R-15, R-52, R-53) were also met by P1 (P1-S152, P1-S154, P1-S155, as checked).

## Inherited items (ledger Revision 2; answer each item's "A11 receiving-side question")
- Primary (21): L1-004 A01 C36a; L1-005 A01 C37; L1-009 A01 M-44; L1-010 A02 T-14 [P3, P6]; L1-015 A02 K-28; L1-026
  A03 Q-12; L1-030 A03 R-34; L1-031 A03 U-06; L1-035 A04 OA-22; L1-040 A04 RD-12 [P3, P5]; L1-044 A04 CS-04; L1-047
  A04 RL-04; L1-053 A04 CG-11; L1-058 A05 CA-01; L1-059 A05 CA-05 [P3, P4]; L1-060 A05 CA-11; L1-062 A05 IN-03; L1-068
  A05 XC-06; L1-083 A09 PD-02; L1-087 A09 PD-28; L1-094 A10 AL-06.
- P3's added side only (another part answers first): L1-025 A03 Q-09 [P5, P6, P3]; L1-091 A10 AS-01 [P1, P3].
- M1 records (ledger section 7), P3 first: R-07 A03 R-14 (P4 adds); R-13 A05 CA-14; R-15 A09 PD-04 (P4, P1 add);
  R-24 A02 K-67; R-30 A03 Q-32; R-40 A04 CS-28; R-42 A04 CG-27; R-43 A05 CA-25 (P4 adds); R-44 A07 XS-19; R-52 A10
  AX-04 (P1 adds); R-53 A10 AX-07 (P1 adds). P3's added side only: R-09 A04 OA-16 (P2 first).
- M2 pointer (plan annex 3): A05 HA-03 (P3, P4): list it with a pointer to your statements if your code touches its
  subject; no extra fieldwork.

## Rules confirmed in Rounds 1 and 2 (apply them to every statement)
1. Absence claims ("no code reads, calls or writes X"): search every form before writing one: attribute access;
   getattr, hasattr or setattr with the name as a string; dictionary reads of configuration (.get("key"), ["key"]) in
   all non-test files, ops_dashboard/, scripts/ and reports/ included; keyword arguments at constructions; SQL text.
   State the scope of the search in the statement. (Round 1 missed a getattr string read, OP L1749.)
2. Labels: what the code text shows (a call, a signature, a raise statement, the except clauses on a path, a literal,
   a wiring argument) is FACT; a consequence that rests only on Python, standard-library or SQLite semantics (a call
   that cannot bind its arguments raising TypeError, float(None), a comparison with None, naive against aware
   datetimes, Decimal behaviour) is INTERPRETATION (A01_AUDIT_2026-11-05.md section 1.6, L44).
3. KNOWN DEFECT (provisional) only when all four conditions (a) to (d) of the A01 rule (section 1.6, L45-L50) hold;
   state each condition. A case reachable only through an option, protocol or configuration that the committed wiring
   does not select and no documented option sets fails (c) (precedent: A01 C7c); a requirement that the code simply
   does not implement fails (a). If a condition fails, use FACT and INTERPRETATION and say which condition failed.
4. Threads: name the thread on which each path runs, from its caller chain (candle-close callbacks, tick callbacks,
   executors, manager threads, the order monitor's poll thread, the main thread during shutdown).
5. Exceptions: follow every escaping exception to the handler that finally catches it (for example a candle-store or
   tick-dispatch catch, or EventBus.publish's collect-and-raise, core/events.py L325-L345) and record what is lost on
   the way. Check which classes each handler catches: the rate limiter's acquire, outside the adapter's try, raises
   BrokerRateLimitError (a BrokerError) on capacity or timeout and, once the shutdown event is set,
   RateLimitAbortedError (a TradingSystemError, not a BrokerError) (broker/rate_limiter.py L177-L246;
   core/exceptions.py L243, L284).
6. Line references: cite the line of the test, call or statement itself, not the comment above it; a range starts at
   the decorator, if any, and ends at the last line of the body.
7. Paper mode: a paper-only behaviour is out of scope (Document 08, section 2): name it where met in one line and do
   not trace it.

## Output
/home/user/a11_fieldwork/P3/A11_P3_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_DRAFT.md, with numbered statements P3-S001,
P3-S002 ..., each labelled and with file:line evidence. Sections:
1 construction, wiring and reachability of the three components at the committed configuration;
2 SmartTgtManager: state, start-up recovery, registration, trailing, the CO stop modification, reconnect, alerts;
3 BreakevenManager: triggers, values, submission, persistence;
4 SlBreachMonitor: price source and timing, exposed trades, the emergency order, writes, de-duplication;
5 guards against pending, rejected, cancelled, partially filled or executing protection and against other exit paths
  (D15, D16, each manager's own side);
6 tracking and restore (A3, P3 side);
7 the configuration keys read (H29: key, reader file:line, code default or fallback, committed value where quoted,
  production value UNKNOWN / NOT ESTABLISHED);
8 locks, threads, callbacks, restart and errors for this code (H30 to H32), and precision and invalid values (C11);
9 the cited-only row FH-38 (CO L123-L133; any fact relied on, proved);
10 inherited items, M1 records and the M2 pointer (ID -> statements);
11 UNKNOWNs (H34) and points for the AUDIT (no ISSUE or MATCH classification);
12 boundary pointers met (A01 to A10, A12, A13; and P1, P2, P4 to P7 inside A11) and scope questions.
Save, log and back up after every section and sub-section, and at least every 15 minutes.
