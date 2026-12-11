# A11 PART P4 — STRUCTURE EXITS, EXIT-LEG EVENTS, EXIT FILLS AND POSITION CLOSE (writer brief; read BRIEF_COMMON.md)

Plan Revision 1, section D, part P4: about 1,340 lines (orders/structure_exit_manager.py and A10-owned files; those
files stay A10's). Abbreviations: OP orders/order_placer.py; OM orders/order_manager.py; SEM
orders/structure_exit_manager.py. Line ranges are at the baseline; confirm each one before relying on it.

## Ledger (overrides BRIEF_COMMON section 2)
Read inputs/A11_INHERITED_HANDOFF_LEDGER_REV2_2026-12-11.txt wherever BRIEF_COMMON names the Revision 1 file. Revision
1 is superseded (kept in inputs/superseded/; do not use it). Copy each item's fields from Revision 2 and cite ledger
items by their IDs (L1-nnn, L2-nn, FH-nn, R-nn), never by ledger line numbers. Revision 2 corrects row FH-03's ranges
(its revision note (2)); the plan's older FH-03 ranges are superseded.

## Scope
1. SEM, all 19 functions (672 lines; plan annex 1): __init__ L97-L140, start L144-L161, stop L163-L171, on_1m_close
   L175-L185, _process_close L187-L225, _find_open_limit_triple_trade L229-L254, _select_zone L256-L277,
   _is_confirmed_break L281-L298, _exit_on_break L300-L347, _mark_exiting L349-L363, _cancel_trade_resting_exits
   L365-L410, _flatten_one L412-L510, _trail_sl L514-L598, _get_sl_leg L602-L618, _broker_mis_qty L620-L632, _ltp
   L634-L645, _tick_for L647-L656, _candle_ts L658-L665, _now_iso L667-L672. Record: its construction, start and stop
   and the conditions around them (main.py L3805-L3837 and the stop in _shutdown: call sites only, A01), and whether it
   runs at the committed configuration; the configuration it reads; the 1-minute close callback and its thread; how it
   finds the trade and which trades it ignores; the S&R values it consumes (A08's zone cache outputs, as consumed;
   never recompute S&R); the break decision (E17); the exit: marking the trade, cancelling resting exits, the flatten
   order and the broker reads it makes (A04: the call, the arguments and the return or exception contract relied on);
   the structure trail of the stop-loss (C10: trigger, values, the modification, guards); every database read and
   write (A03: the call, its order and predicate); alerts; every exception path.
2. The exit side of A10's handlers (A10-owned code, studied for its exit legs only): FH-02 the fill dispatcher's split
   of non-ENTRY legs to _handle_exit_fill (OP L1767-L1786); FH-03 the exit-leg branches: a partially terminated
   SL/TGT/EOD leg logged and skipped (OP L1817-L1829) and a CANCELLED/REJECTED/FAILED/EXPIRED exit leg logged and
   skipped (OP L1948-L1959; docstring OP L1931-L1933); FH-04 OM._on_order_status_changed (OM L148-L171), studied for
   exit-leg order rows only (A10 studied it for the entry lifecycle). D-52 D1 places FH-03 and FH-04 in A11's study
   for their exit-leg branches; where ledger Revision 2 marks FH-04 "P4 (cited)", D-52 D1 governs.
3. The exit fill and the trade close: FH-30 OP._handle_exit_fill L2275-L2528; FH-31 OP._format_exit_alert L2243-L2273;
   FH-32 OP._cancel_oco_siblings L4468-L4566 with OP._resolve_adapter L4568-L4574 at its call L4501; FH-33
   OM.close_trade L508-L707 (its only non-test caller OP L2370). Record: the event and the thread that deliver an
   exit-leg fill; the product and intent derived from the cached protocol (FH-35); the values consumed for PnL and
   charges (A09's formulas and the cost calculator: call site, inputs, returned value, use; never re-audit); the
   close UPDATE with its predicates and the double-fire handling; the capital release (A09: the call and its
   consequence only); the PositionClosed publication and who receives it; the managers' unregistration (call side;
   the managers' own side is P3's); the OCO sibling cancel; the exit alert; every exception path.
4. Later exit-leg events (B7): a partial fill, a cancellation, a rejection, a failure or an expiry of an SL, TGT or EOD
   leg: what the handlers and OM do, and what is left unrecorded or unhandled in this code.
5. Partial versus full exit and the close (G27): how each is represented in trades and orders rows and in memory; what
   closes the trade; what is handed to A12 (session close, square-off, closure classification, reconciliation: a
   pointer at the point of handoff).
6. Sequencing inside P4's code (E18, its own side): how the structure exit and the exit-fill handler are guarded against
   the stop-loss, the target, breakeven and the other exit paths acting on the same trade (status checks, order-state
   checks, locks, in-flight markers); record guards present and absent from the code only; P7 consolidates the races.
7. Status writes in this code (input to A4): every trades and orders status write, with its predicate, in order.
8. Row FH-35 where this code uses it: _LEG_TO_EXIT_REASON OP L415-L419, _PROTOCOL_TO_PRODUCT OP L425-L428,
   _TERMINAL_ORDER_STATUSES OP L435-L437. Row FH-37 (OP.rehydrate_fill_map L773-L839) is P7's and cited only: where an
   answer of yours relies on it (for example an exit-leg fill after a restart), prove that one fact from its lines.
9. Questions for this code: E17, E18 (its own side), C10 (the structure trail), B7 (later exit-leg events), G27, A4
   (the status writes, as input); C11 and H29 to H34 for this code.

## Leads from the checked parts P1 and P2 (prove every fact again from the code)
- Pointers to P4 from P1: P1-S112, P1-S117, P1-S119, P1-S144 and P1-S161 (in
  P1/A11_P1_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_DRAFT.md; the checker's verdicts in P1/A11_P1_CHECK.md correct some of
  them, and the corrections apply).
- From P2: P2-S129 and P2-S133 name SEM's own _mark_exiting and _cancel_trade_resting_exits (P2-S129 as corrected in
  P2/A11_P2_CHECK.md); P2's side of L1-011 and L1-045 (P2-S144, P2-S145, P2-S148, P2-S149 as checked) and of R-09
  (P2-S150, P2-S152).

## Inherited items (ledger Revision 2; answer each item's "A11 receiving-side question")
- Primary (27): L1-007 A01 M-28; L1-008 A01 M-31; L1-011 A02 K-07 [P4, P2]; L1-014 A02 K-22; L1-028 A03 R-02 [P4, P7];
  L1-029 A03 R-03; L1-033 A04 OA-12; L1-043 A04 CS-01; L1-045 A04 CS-10 [P4, P2]; L1-049 A04 MO-16; L1-061 A05 HA-16;
  L1-071 A08 CZ-01; L1-072 A08 CZ-12; L1-073 A08 FC-05; L1-074 A08 FC-06; L1-075 A08 FC-11; L1-076 A08 VO-11; L1-077
  A08 RT-02; L1-078 A08 XW-01; L1-079 A08 XW-02; L1-080 A08 XW-18; L1-081 A08 XW-20; L1-086 A09 PD-20; L2-04 A04
  CG-02; L2-05 A04 CG-05; L2-06 A04 CG-07; L2-07 A09 FL-27.
- P4's added side only (another part answers first): L1-048 A04 MO-05 [P6, P4]; L1-052 A04 CG-06 [P5, P4]; L1-059 A05
  CA-05 [P3, P4]; L1-089 A09 FL-09 [P5, P4]; L1-092 A10 AS-09 [P1, P4].
- M1 records (ledger section 7), P4 first: R-10 A04 RD-05 (P5 adds); R-16 A10 AL-10 (P7 adds; an UNKNOWN record: it
  stays UNKNOWN unless your evidence, inside A11's scope, establishes something); R-23 A02 K-66; R-45 A08 FC-24; R-46
  A08 XW-12; R-47 A08 XW-15; R-48 A08 XW-22; R-51 A10 AS-28. P4's added side only: R-07 A03 R-14 (P3 first); R-09 A04
  OA-16 (P2 first); R-15 A09 PD-04 (P3 first); R-41 A04 CG-23 (P5 first); R-43 A05 CA-25 (P3 first).
- M2 pointers (plan annex 3): A05 HA-03 (P3, P4) and A08 FC-16 (P4): list each with a pointer to your statements if
  your code touches its subject; no extra fieldwork.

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
4. Threads: name the thread on which each path runs, from its caller chain (the order monitor's poll thread; the main
   thread during shutdown, where main.py's _shutdown calls the monitor's cancel_all_entry_orders, main.py L1768, before
   order_monitor.stop(), L1774; candle-close callbacks; executors).
5. Exceptions: follow every escaping exception to the handler that finally catches it (for example EventBus.publish's
   collect-and-raise, core/events.py L325-L345, and the order monitor's catch around its publish) and record what is
   lost on the way. Check which classes each handler catches: the rate limiter's acquire, outside the adapter's try,
   raises BrokerRateLimitError (a BrokerError) on capacity or timeout and, once the shutdown event is set,
   RateLimitAbortedError (a TradingSystemError, not a BrokerError) (broker/rate_limiter.py L177-L246;
   core/exceptions.py L243, L284).
6. Line references: cite the line of the test, call or statement itself, not the comment above it; a range starts at
   the decorator, if any, and ends at the last line of the body.
7. Paper mode: a paper-only behaviour is out of scope (Document 08, section 2): name it where met in one line and do
   not trace it.

## Output
/home/user/a11_fieldwork/P4/A11_P4_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_DRAFT.md, with numbered statements
P4-S001, P4-S002 ..., each labelled and with file:line evidence. Sections:
1 the structure-exit manager: construction, wiring, reachability at the committed configuration, inputs;
2 the break decision and the structure exit (marking, resting-exit cancel, flatten) (E17);
3 the structure trail of the stop-loss (C10);
4 the exit-fill dispatcher and the exit-leg branches (FH-02, FH-03, FH-04);
5 the exit-fill handler and the trade close (FH-30, FH-33, FH-31): product and intent, PnL and charges as consumed,
  close, release, publication, unregistration, alert;
6 the OCO sibling cancel (FH-32);
7 later exit-leg events: partial, cancelled, rejected, failed, expired (B7);
8 partial versus full exit, the close and the handoff to A12 (G27); the status writes in this code (A4 input);
9 sequencing and guards against the other exit paths (E18, its own side);
10 FH-35 as used, and the configuration keys read (H29: key, reader file:line, code default or fallback, committed
  value where quoted, production value UNKNOWN / NOT ESTABLISHED);
11 locks, threads, callbacks, restart and errors for this code (H30 to H32), and precision and invalid values (C11);
12 inherited items, M1 records and the M2 pointers (ID -> statements);
13 UNKNOWNs (H34) and points for the AUDIT (no ISSUE or MATCH classification);
14 boundary pointers met (A01 to A10, A12, A13; and P1 to P3, P5 to P7 inside A11) and scope questions.
Save, log and back up after every section and sub-section, and at least every 15 minutes.
