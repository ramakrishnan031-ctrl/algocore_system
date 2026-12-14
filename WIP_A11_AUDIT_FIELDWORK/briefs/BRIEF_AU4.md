# A11 AUDIT PART AU4 — STRUCTURE EXITS, EXIT FILLS AND POSITION CLOSE (writer brief; read briefs/BRIEF_AUDIT_COMMON.md first)

Part AU4 audits what STUDY part P4 studied: STUDY section 6 and evidence file
evidence/A11_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_2026-12-12.md (196 statements: P4-S001 to P4-S193 and
P4-M01 to P4-M03), in orders/structure_exit_manager.py and in A10-owned and A04-owned files for the exit-leg code
(those files stay their owners'). Abbreviations: SEM orders/structure_exit_manager.py; OP orders/order_placer.py; OM
orders/order_manager.py; MON broker/order_monitor.py (A04's order monitor). Line ranges below are leads at the baseline; confirm each before
relying on it. Record prefix: XF. Your allocation: inputs/allocation/AU4_ALLOCATION.txt.

## 1. Allocation (every line of your slice gets a disposition or an outcome)
- Points for the AUDIT: 44 (P4 AP-01 to AP-44).
- Inherited items, primary: 36: L1-007 A01 M-28; L1-008 A01 M-31; L1-011 A02 K-07; L1-014 A02 K-22; L1-028 A03 R-02;
  L1-029 A03 R-03; L1-033 A04 OA-12; L1-043 A04 CS-01; L1-045 A04 CS-10; L1-049 A04 MO-16; L1-061 A05 HA-16; L1-071
  A08 CZ-01; L1-072 A08 CZ-12; L1-073 A08 FC-05; L1-074 A08 FC-06; L1-075 A08 FC-11; L1-076 A08 VO-11; L1-077 A08 RT-02;
  L1-078 A08 XW-01; L1-079 A08 XW-02; L1-080 A08 XW-18; L1-081 A08 XW-20; L1-086 A09 PD-20; L2-04 A04 CG-02, L2-05 A04
  CG-05, L2-06 A04 CG-07, L2-07 A09 FL-27 (the four A10 pointers of D-49); M1 R-10 A04 RD-05, R-16 A10 AL-10, R-23 A02
  K-66, R-45 A08 FC-24, R-46 A08 XW-12, R-47 A08 XW-15, R-48 A08 XW-22, R-51 A10 AS-28; M2 A08 FC-16 (list with a pointer
  to your records if your code touches its subject; no extra fieldwork, the D-42 (2) form). Where the manifest names
  other parts beside AU4 ("also:"), AU4 is the primary part: give the disposition; the other parts record their own
  sides.
- Added side only (manifest "also: AU4"; primary elsewhere): L1-048 A04 MO-05 (AU6), L1-052 A04 CG-06 (AU5), L1-059
  A05 CA-05 (AU3), L1-089 A09 FL-09 (AU5), L1-092 A10 AS-09 (AU1), R-07 A03 R-14 (AU3), R-09 A04 OA-16 (AU2), R-15 A09
  PD-04 (AU3), R-41 A04 CG-23 (AU5), R-43 A05 CA-25 (AU3), M2 A05 HA-03 (AU3): record your A11-side facts and records,
  marked "disposition in AU<k>".
- UNKNOWN items: A11-U-16 (exit-leg events and fill reports): stays UNKNOWN / NOT ESTABLISHED unless new admissible
  evidence exists (plan REV1 section 5.1); where the static code itself shows a defect, record it as a separate ISSUE
  with the runtime part kept UNKNOWN. Your part-level H34 list is P4-S135 and P4-S185 (section 2.2 of your draft).
- Functions of the nine A11 paths: the 19 functions of SEM (E-044 to E-062 in your slice).
- FH rows: FH-02 (the fill dispatcher split, OP L1767-1786); FH-03 (the exit-leg branches of A10's handlers: OP
  L1817-1830 and L1948-1959, docstring OP L1931-1933); FH-04 (OM._on_order_status_changed, OM L148-171, as it applies
  to exit-leg orders rows; D-52 D1); FH-30 (OP._handle_exit_fill L2275-2528); FH-31 (OP._format_exit_alert
  L2243-2273); FH-32 (OP._cancel_oco_siblings L4468-4566 with OP._resolve_adapter L4568-4574); FH-33 (OM.close_trade
  L508-707, only non-test caller OP L2370); FH-35 where the exit-fill code uses it (_LEG_TO_EXIT_REASON OP L415-419,
  _PROTOCOL_TO_PRODUCT OP L425-428, _TERMINAL_ORDER_STATUSES OP L435-437 and the other settings). FH-37
  (rehydrate_fill_map) stays cited only (D-49, D-52 D1): call site and use only.
- STUDY coverage: subsections 6.1 to 6.14; every statement of the evidence file read.
- STUDY section 19: the line naming P7-S129, P7-S130 and P7-S132 (section 4 below), and the F-17 line: P4-S191 and
  P4-S193 stay allocation notes accepted at the STUDY review, carried unchanged (P5-S121 is AU5's). P7-S126 to P7-S128
  (P4's scope questions) stay allocation notes (STUDY 19.3), carried unchanged. Not reopened without new evidence or a
  clear contradiction, which you report in section 12, not act on.

## 2. Code to audit (leads from the STUDY's P4 scope; confirm at 970aabf)
1. SEM construction, wiring and reachability: main.py's reads of the S&R and structure-exit switches, the config
   auditor's group A, the zone infrastructure built only when V2 or the structure exit is on, SEM built and started
   only if _struct_exit_on (call sites only; A01 owns main.py); the committed value of structure_exit_enabled and what
   it leaves built; the effect-telemetry registry entry; a raise after start() leaving the callback registered.
2. SEM, all 19 functions (L97-L672): the constructor's six configuration values (no range check); start/stop and the
   1-minute close callback on the candle store's timer thread; on_1m_close and _process_close; trade selection
   (_find_open_limit_triple_trade: open LIMIT_TRIPLE intraday trade in OPEN or PARTIAL with a filled quantity); the
   zone set from A08's zone cache and _select_zone (configured confidence class, trade side); _is_confirmed_break
   (buffer, A08's private _strong_close; is_synthetic not read); _exit_on_break, _mark_exiting (no from-state filter,
   A03's terminal-status trigger), _cancel_trade_resting_exits (rows marked CANCELLED, broker cancels whose result is
   not read; binding correction BC-02 as applied in STUDY 6.8, P4-S145), _flatten_one (the broker's MIS quantity per
   symbol and product, marketable LIMIT or MARKET price, tracking and the "EOD" leg row, alert), the fill map not
   written; _trail_sl (debounce per candle, zone band plus structure buffer, tick rounding, the database SL row taken
   as the stop, only-tighten and wrong-side guards, A09's calc_sl_limit_price, the modify, nothing written);
   _get_sl_leg, _broker_mis_qty, _ltp, _tick_for, _candle_ts, _now_iso; every exception path.
3. The exit-fill dispatcher and the exit-leg branches (FH-02, FH-03, FH-04): events constructed only by the monitor
   and their subscribers; an exit leg reaches OP only through _fill_map; get_trade outside a try; the partial-terminated
   and status-changed branches; what the monitor publishes for an exit leg; OM's status handler with no status
   predicate; an exit leg that fills without a PARTIAL poll; a leg that stays PARTIAL; empty histories (A04's monitor
   and A10's handlers: call, contract and the exit-leg branch only).
4. The exit-fill handler and the close (FH-30, FH-31, FH-33): entry removal, leg to exit reason, product and intent from
   _PROTOCOL_TO_PRODUCT, exit price and quantity as the monitor reports them, charges (A04/A09 helpers: call, inputs,
   value, use), gross P&L by direction, a 0.0 entry price, a costing failure, close_trade's single transaction and
   compare-and-swap, the ValueError branch, an exit fill smaller than the trade's quantity, the alert only for TGT_HIT
   and SL_HIT, release_used, PositionClosed, the managers' unregistration (call side), the order of the writes.
5. The OCO sibling cancel (FH-32): after the close and the alert; orders rows read; the adapter reached through private
   attributes; non-terminal SL and TGT rows cancelled with each row's variety (EXPIRED not terminal here); the
   CancelResult read.
6. Later exit-leg events (STUDY 6.7, B7): partial, cancelled, rejected, failed, expired: what each does to the leg and
   the trade and what stays unrecorded. Partial versus full exit, the close and the handoff to A12 (STUDY 6.8, G27):
   the status writes in execution order; A12's stuck-EXITING check and EOD square-off as pointers only.
7. Sequencing and guards against the other exit paths (STUDY 6.9, E18, your side): SEM's guards and the absent
   kill-switch, session and EOD reads; the exit-fill handler's guards; the first fill closing the trade with its leg's
   reason; the trail's lack of a check on a leg being replaced. AU7 consolidates the races across parts.
8. Configuration (Q8 for your keys): the structure_exit.* keys, capital.sl_limit_offset_pct and the keys read on the
   way, with code fallbacks and committed values; FH-35's maps where used.
9. Threads, restart, errors and precision (STUDY 6.11, H30 to H32, C11), your part's share: the debounce map memory
   only; after a restart rehydrate_fill_map (FH-37, cited only) puts SL, TGT and EOD rows into the fill map; errors that
   leave a trade open after its exit leg filled; tick, rounding and invalid values.

## 3. Focused questions for AU4 (direction, FOCUSED AUDIT QUESTIONS; section 1.4 of your draft)
- Q4, all sub-questions: whether construction and activation gates are consistent with configuration and intended
  behaviour; whether structure-exit signals, locks, callbacks, order placement, fill processing and close transitions
  are sequenced safely; whether every exit-fill route updates the correct trade and position state exactly once; what
  happens when a callback, fill handler, database write or downstream close step raises; whether manual,
  broker-triggered, structure, target, stop-loss, kill-switch and other exit paths are classified and closed
  consistently, without claiming A12-owned behaviour as A11-owned.
- Q7, your part's share: the exit and close states and transitions, the sources of truth (fill map, orders rows, trades
  rows, broker positions) and where broker and local state can diverge; AU7 consolidates.
- Q8, for the keys your code reads.

## 4. OPEN FOR RAMA in AU4 (audit the A11-side facts; decide nothing)
- P7-S132, SQ1: exits that A12 places (EOD square-off, MIS auto-square-off, G5b-adjacent closes) close an A11 trade only
  through CHECK1 as CLOSED_MANUAL (P7-S046; OP L1775-1780 as the receiving side): audit the A11-side facts (closure
  classification, costs and capital release as A11's code does or does not do them). Whether they are followed in A11
  or A12 is not decided.
- P7-S132, SQ3: an exception escaping the exit-fill handler ends in A04's monitor loop, which does not deliver the fill
  again (P7-S091 row 1; MON L992-994, L1020 as call sites): audit the A11-side facts (what in _handle_exit_fill and its
  callees can raise, and what state is left). Whether the loss of redelivery is examined at A04, A10 or A11 is not
  decided.
Mark dependent records "Depends on: P7-S132 (OPEN FOR RAMA)". P7-S129 and P7-S130 are not audited in AU4 (if a record
of yours depends on one, mark it the same way and say why in section 12).

## 5. Output
/home/user/a11_audit_fieldwork/AU4/A11_AU4_STRUCTURE_EXITS_EXIT_FILLS_POSITION_CLOSE_AUDIT_DRAFT.md, structured
exactly as BRIEF_AUDIT_COMMON section 9 (sections 1 to 12), records XF-01 onward; with AU4/START_LOG.md and
AU4/PROGRESS_LOG.md.
