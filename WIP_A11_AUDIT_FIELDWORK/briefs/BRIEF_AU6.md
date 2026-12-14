# A11 AUDIT PART AU6 — SLIPPAGE AND SHADOW RECORDS (writer brief; read briefs/BRIEF_AUDIT_COMMON.md first)

Part AU6 audits what STUDY part P6 studied: STUDY section 8 and evidence file
evidence/A11_SLIPPAGE_AND_SHADOW_RECORDS_2026-12-12.md (146 statements: P6-S001 to P6-S143 and P6-M01 to P6-M03), in
orders/slippage_recorder.py and orders/shadow_tracker.py, with their call sites and event publishers in A01-, A03-,
A04-, A05- and A10-owned files (those files stay their owners'). Abbreviations: SR orders/slippage_recorder.py; ST
orders/shadow_tracker.py; EV core/events.py; SS core/state_store.py (A03); ZA broker/zerodha_adapter.py (A04); MON
broker/order_monitor.py (A04); LF data/live_feed.py (A05); SYS config/system_config.yaml (committed values). Line
ranges below are leads at the baseline; confirm each before relying on it. Record prefix: SH. Your allocation:
inputs/allocation/AU6_ALLOCATION.txt.

## 1. Allocation (every line of your slice gets a disposition or an outcome)
- Points for the AUDIT: 30 (P6 AP-01 to AP-30).
- Inherited items, primary: 18: L1-017 A03 H-10; L1-018 A03 H-17; L1-019 A03 P-01; L1-021 A03 Q-04; L1-027 A03 Q-25;
  L1-038 A04 RD-01; L1-048 A04 MO-05; L1-056 A04 CG-26; L1-057 A05 LF-12; L1-069 A06 PQ-12; L1-070 A06 PQ-13; L1-082
  A09 PD-01; M1 R-02 A03 H-03, R-04 A03 Q-22, R-22 A02 K-60, R-25 A02 K-69, R-34 A03 Q-44, R-38 A04 RD-34. Where the
  manifest names other parts beside AU6 ("also:"), AU6 is the primary part: give the disposition; the other parts
  record their own sides.
- Added side only (manifest "also: AU6"; primary elsewhere): L1-010 A02 T-14 (AU3), L1-025 A03 Q-09 (AU5): record your
  A11-side facts and records, marked "disposition in AU<k>".
- UNKNOWN items: A11-U-15 (the shadow tracker and slippage recorder at run time: whether any tick reached the tracker in
  production and which tokens the feed subscribed); it stays UNKNOWN / NOT ESTABLISHED unless new admissible evidence
  exists (plan REV1 section 5.1). The inherited UNKNOWN L1-027 (open shadow innings at a restart) is treated the same
  way. Where the static code itself shows a defect, record it as a separate ISSUE with the runtime part kept UNKNOWN.
  Your part-level H34 list is P6-S137 (a) to (m) (section 2.2 of your draft).
- Functions of the nine A11 paths: 31 (E-078 to E-108): SR 14 (E-078 to E-091), ST 17 (E-092 to E-108).
- FH rows: none in your slice.
- STUDY coverage: subsections 8.1 to 8.13; every statement of the evidence file read.
- STUDY section 19: no line in your slice. P6-S142 stays answered by the approved index (STUDY 8.13, as P7-S131);
  carried unchanged.

## 2. Code to audit (leads from the STUDY's P6 scope; confirm at 970aabf)
1. Construction, wiring and reachability (STUDY 8.1): main.py's construction of the tracker on the main thread with no
   try, the instrument cache handed to it and the tick dispatcher that calls it with no try (main.py about
   L2964-2969; LF L602-618); the tracker's stored `bus` and `live_feed`; the recorder built inside a try whose failure
   is logged as non-fatal (main.py about L3093-3101) and subscribed asynchronously; both subscribed before any Live
   publisher; the committed `shadow_tracker.enabled` and what is built, subscribed and read whatever it says (the EOD
   log read at start, against the docstring "enabled=False: all public met..."); call sites only, A01 owns main.py.
2. The slippage recorder, all 14 functions (SR L40-L299): the module helpers (_is_long, the three slip functions,
   calc_rr_damage_pct, get_price_band); _on_order_filled (enrichment from the orders row, the 20-key execution-log row,
   0.0 stored as NULL and zero figures read as absent); _record_context (one quote through A04's get_quote_raw, the 429
   category, the market-context row and which columns hold what: `ltp`, `captured_at`, `recent_range_pct`,
   `exchange_timestamp`); _on_position_closed and build_trade_slippage_row with _pct (the roll-up from the trades row,
   the references sl_initial and tgt_initial, the price band from entry_target_price); _enrich_order (the docstring
   "all None on any miss — never raises" against a partial miss); _fetch_trade; the four silent failure routes; the
   monitor's substituted fill figures as the recorder receives them (MON about L989-990, L1006-1007; EV L93-107).
3. The shadow tracker, all 17 functions (ST L119-L896): the constructor and its start-up read of
   eod_squareoff_log (an IN_PROGRESS row and a COMPLETE row; innings left open by an earlier process); is_tracking and
   its caller at the signal processor; on_tick (bid or ask when positive, else the LTP; the close price used; the
   lock and the comment at ST L261); _on_position_closed (inning 1 from the trades row and the event, the cascade to
   inning 2, a repeated event, the innings cap against the schema comment and the loader's range); _on_eod_complete and
   `_eod_fired` (never reset); _start_simulated_inning; _close_inning (no from-state predicate, no row-count check, the
   lock across the UPDATE, a failed close kept in memory "for reconciler recovery", an inning with no tick closing at
   its entry price); _compute_sl_tgt and _derive_sl_tgt_from_strategy (reachable or not on the committed wiring;
   rounding and tick snapping); _send_alert, _check_hit, _calc_pnl, _parse_ts, _make_naive, _now, _today_ist; the
   effect-telemetry registry entry (config/expected_managers.yaml about L205-211).
4. Events (STUDY 8.4, G26): the publishers of OrderFilled, PositionClosed and EodSquareoffComplete (Live and
   paper-only), the threads they publish on, synchronous and asynchronous dispatch; `publish` submitting to the
   recorder's executors with no try; EventDispatchError reaching publishers from the tracker's handler; queued events
   at a stop and EventBus.shutdown (EV about L347-351). Publishers are their owners' code: call and contract only.
5. Decisions influenced (STUDY 8.5): is_tracking at the signal processor; get_price_band at the order placer; the
   other readers (reporting and dashboard modules) and whether any record feeds a trading decision.
6. Writes, status setters and sources of written figures (STUDY 8.6, G28, A4 input): the six writes through A03's
   store, their predicates and best-effort failures; the innings close setter; the sources of each figure and the
   pairs that can disagree; duplicates; the three slippage tables' keys (core/schema.sql TABLES 31 to 33);
   market_execution_context written and read by no code; the store's innings readers with no non-test caller
   (SS about L2872-2887, L2906-2942).
7. Tracking and restart (STUDY 8.7, A3, H31): in-memory and durable state; what start-up restores; open innings of an
   earlier process; how the tracker learns the EOD completed (update_eod_squareoff_log_complete, L1-019); events lost
   across a stop.
8. Configuration (Q8 for your keys; STUDY 8.8): the shadow_tracker.* keys and slippage_bands as they reach SR and ST
   through main.py, definition, schema, loader, default, validation, read sites, overrides, hardcoded fallbacks and
   literals with no key, effective or not; the entry_gate and slippage_control keys they do not read (L1-056); the
   schema comment on the innings cap (core/schema.sql about L738) against the loader; production values UNKNOWN / NOT
   ESTABLISHED.
9. Threads, locks, errors and precision (STUDY 8.9, H30, H32, C11), your part's share: the threads per path and the
   tracker's synchronous delay of its publishers; SR with no lock, ST's RLock; exceptions and their final handlers
   (an exception in the tick path ending the dispatcher's batch for the candle store too); precision, rounding,
   invalid and missing values (0.0, NaN, missing quote fields). AU7 consolidates the races across parts.
10. The A15 boundary (STUDY 8.10): the excursion script, the other readers of the four tables and the effect-telemetry
    handle; mapped from A11's side only.

## 3. Focused questions for AU6 (direction, FOCUSED AUDIT QUESTIONS; section 1.4 of your draft)
- Q6, all sub-questions: whether recorder and tracker construction, enable flags, event subscriptions and no-op
  guarantees are consistent with documented intent; whether executor queues, shutdown, exceptions or non-fatal
  construction failures can cause records to be lost; whether records are attributable to the correct trade and order
  and whether their sources of truth are clear; any production execution claim stays UNKNOWN unless supported by
  approved evidence.
- Q7, your part's share: the records' sources of truth (events, the orders and trades rows, quotes, the innings
  table) and where they can diverge; AU7 consolidates.
- Q8, for the keys your code reads.

## 4. OPEN FOR RAMA in AU6
None is allocated to AU6. If a record's disposition depends on P7-S129, P7-S130 or P7-S132, mark it "Depends on:
P7-S1xx (OPEN FOR RAMA)" and say why in section 12; decide nothing.

## 5. Output
/home/user/a11_audit_fieldwork/AU6/A11_AU6_SLIPPAGE_AND_SHADOW_RECORDS_AUDIT_DRAFT.md, structured exactly as
BRIEF_AUDIT_COMMON section 9 (sections 1 to 12), records SH-01 onward; with AU6/START_LOG.md and AU6/PROGRESS_LOG.md.
