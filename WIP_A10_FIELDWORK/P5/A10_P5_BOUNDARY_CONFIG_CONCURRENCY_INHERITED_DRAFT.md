# A10 STUDY — PART P5 DRAFT: BOUNDARY MAP, CONFIGURATION, CONCURRENCY, RECOVERY AND INHERITED ITEMS

Writer helper draft (Round 3), started 09-Dec-2026 13:28 IST. Baseline: trading-system-prod-snapshot 970aabf3c78d777d9d34549e021f7c8e756c7bdb
(static reading only; nothing run, imported or tested). Project records: algocore_system main ac941714a5b32bc8b991731e3c9097c69e6ce814.
Governing: plan Revision 2 with section 3a; direction Revision 1 (questions 20, 23, 24; section 5). Statements P5-S001 onwards.
No ISSUE / MATCH classification in this STUDY part.

## 1. A11 handoff map (pointers and boundary facts only)
STATUS: DONE

Rule (plan Revision 2 section 3, Rama's Q1 (b); section 3a): A10 records only the handoff point, the function called, the
arguments/state passed and the entry-side state before or after. Everything below the handoff is A11's. Descriptions in the
"does" column come from the function's name and the first line of its docstring and are labelled INTERPRETATION (intent text,
not proof of behaviour). Line ranges run from the def line to the last code line before the next def (static text read).
A11 index scope terms used in the "A11 item" column are those of Master System Investigation Index entry A11
(doc/01_PRE_PHASE/04_MASTER_SYSTEM_INVESTIGATION_INDEX/MASTER_SYSTEM_INVESTIGATION_INDEX_2026-11-04.md L143-150): open-position
lifecycle; stop-loss and target management; breakeven; stop-loss breach handling; structure exits; retries; CNC GTT protection;
post-entry trade state. Abbreviations: OP = orders/order_placer.py, OM = orders/order_manager.py, FEE = orders/full_entry_engine.py,
CO = orders/order_protocol_co.py, LIM = orders/order_protocol_limit.py.

### 1.1 The handoff points in the entry flow (A10 side)
- P5-S001 FACT: Protective placement is invoked from exactly three A10 entry-side handlers, each with an if/elif on
  fill_entry.order_protocol: (a) _handle_entry_fill (OP:2089-2240) at OP:2157 (LIMIT_TRIPLE -> _place_limit_triple_exits) and OP:2165
  (CO_PLUS_TGT -> _place_co_tgt_exit), with qty_filled=int(event.filled_qty), avg_fill_price=float(event.avg_fill_price),
  reason="entry_fill" (OP:2156-2171); (b) _on_order_status_changed (OP:1914-2087) at OP:2072 / OP:2080, qty_filled=event.qty_filled,
  avg_fill_price=avg_price, reason=f"partial_terminated_{status.lower()}_fallback" (OP:2071-2086), followed by `return` (OP:2087);
  (c) _on_order_partially_terminated (OP:1788-1912) at OP:1882 / OP:1890, qty_filled=qty_filled, avg_fill_price=avg_price,
  reason=f"partial_terminated_{event.reason.lower()}" (OP:1881-1896). In all three the keyword arguments are trade_id, fill_entry
  (the whole _FillEntry row: trade_id, reservation_id, symbol, qty, leg, order_protocol, direction, side, sl_price, tgt_price, intent,
  tgt_risk_reward, OP:498-503), qty_filled, avg_fill_price and reason.
- P5-S002 FACT: Entry-side state recorded before the handoff in each handler: the OrderManager.record_entry_fill call (OP:2139-2144;
  OP:2057-2062; OP:1867-1872) runs before the protective call, and its exception is logged and swallowed (OP:2145-2150; OP:2063-2068;
  OP:1873-1878), so the protective call is reached whether or not the trade row was set OPEN. The capital calls that precede it are
  P3's subject (A09 owns the methods).
- P5-S003 FACT: There is no `else` branch after the elif in any of the three sites (OP:2156-2171, OP:2071-2086, OP:1881-1896): a
  fill_entry.order_protocol other than "LIMIT_TRIPLE" or "CO_PLUS_TGT" invokes no protective placement and writes no log at that point.
  _FillEntry validates leg (OP:520-524) but not order_protocol (P1-S036). Whether such a value can arise: P2-S061 / P2-S137 (the row
  takes place()'s local protocol value).
- P5-S004 FACT: Entry-side work after the handoff in _handle_entry_fill: BreakevenManager registration (OP:2172-2199) and
  SmartTgtManager registration (OP:2201-2240). Both are A11 subjects (index scope "breakeven", "stop-loss and target management");
  A10 records only that they follow the protective call on the same thread and that their exceptions are logged and not re-raised
  (OP:2194-2199, OP:2234-2240). The partial-fill handler sends a "PARTIAL FILL" alert after the call with the text "SL placed for
  <qty> shares" (OP:1898-1912), whatever the protective call's outcome (the call returns nothing that the handler reads).
- P5-S005 FACT: The protective methods' return values are not read by any of the three handlers (each call is a bare statement:
  OP:1882, 1890, 2072, 2080, 2157, 2165). Protection failure is therefore handled inside the A11 methods (pointers below), not by the
  entry flow.
- P5-S006 FACT: The fill dispatcher _on_order_filled (OP:1767-1786) sends ENTRY-leg fills to _handle_entry_fill (OP:1783-1784) and every
  other leg to _handle_exit_fill (OP:1785-1786). This dispatch is the A10/A11 split point for OrderFilled events; the dispatcher is
  P3's subject, _handle_exit_fill A11's.

### 1.2 Call chain below the handoff (pointers; static call lines)
- P5-S007 FACT (chain): handler -> OP._place_limit_triple_exits (OP:2825-3126) -> self._engine.place_deferred_exits (OP:2897) ->
  FEE.place_deferred_exits (FEE:121-211) -> LIM.place_exits (FEE:206). handler -> OP._place_co_tgt_exit (OP:3128-3328) ->
  self._engine.place_deferred_exits (OP:3191) -> FEE.place_deferred_exits -> CO.place_exits (FEE:200). FEE.place_deferred_exits
  first routes intent "DELIVERY" with a CNC GTT placer to self._cnc_gtt.place_for_fill (FEE:150-175; orders/cnc_gtt.py, A11) and
  raises ValueError for any protocol other than the two (FEE:177-185). The retry path OP._retry_limit_triple_exits calls the same
  engine method at OP:3575. The protocol files do not call back into order_placer.py (plan section 2): CO and LIM contain no import of
  or call into it; their mentions of OrderPlacer are docstrings and comments only (for example CO:184, LIM:188, LIM:287).
- P5-S008 FACT (target-retry chain): orders/tgt_retry_manager.py:313 (A11 file) and OP:3541 (inside _retry_limit_triple_exits) call
  OP.retry_tgt_for_trade (OP:2660-2823) -> self._engine.place_deferred_tgt_only (OP:2736) -> FEE.place_deferred_tgt_only (FEE:213-236)
  -> self._limit.place_tgt_only (FEE:232; LIM:527-622). Construction of TGTRetryManager with order_placer=order_placer: main.py:3143-3146
  (P1-M04).

### 1.3 Pointer table (A11; nothing below the handoff is studied in A10)
- P5-S009 FACT (table; columns: function | file:lines | non-test caller(s) | A11 index scope term | does, per name/docstring
  first line = INTERPRETATION):
  | OP._place_limit_triple_exits | OP:2825-3126 | OP:1882, 2072, 2157 | stop-loss and target management | "place SL + TGT for a
    LIMIT_TRIPLE trade AFTER" the entry fills ("Naked-short fix (2.1)") |
  | OP._place_co_tgt_exit | OP:3128-3328 | OP:1890, 2080, 2165 | stop-loss and target management | "Place TGT for CO_PLUS_TGT AFTER
    CO ENTRY fills" (FIX-016) |
  | FEE.place_deferred_exits | FEE:121-211 | OP:2897, 3191, 3575 | stop-loss and target management; CNC GTT protection | "Place exit
    legs AFTER ENTRY fill" |
  | FEE.place_deferred_tgt_only | FEE:213-236 | OP:2736 | retries | "place ONLY the TGT LIMIT leg (LIMIT_TRIPLE)" |
  | CO.CoPlusTgtProtocol.place_exits | CO:169-255 | FEE:200 | stop-loss and target management | "Place TGT LIMIT after CO entry fills" |
  | LIM.LimitTripleProtocol.place_exits | LIM:270-525 | FEE:206 | stop-loss and target management | "place SL + TGT on exit side at
    the ACTUAL filled qty" |
  | LIM.LimitTripleProtocol.place_tgt_only | LIM:527-622 | FEE:232 | retries | "place ONLY the TGT LIMIT leg for a trade" |
  | LIM.ExitLegsResult / TgtOnlyResult | LIM:74-109 / LIM:113-133 | returned by place_exits / place_tgt_only and FEE:162-174 | stop-loss
    and target management | result records of the exit placements |
  | LIM._circuit_limits | LIM:252-268 | LIM:319, LIM:557 (exit methods only) | stop-loss and target management | "best-effort (upper,
    lower) circuit limits from a quote" (FIX-190 Bug D) |
  | OP._persist_sl_only_protected | OP:2554-2658 | OP:2962 | stop-loss and target management | "persist + track an SL-only protected
    position" (FIX-190 Bug C) |
  | OP._verify_exits_placed | OP:4213-4385 | OP:3120, 3322, 3763 | stop-loss and target management | "verify the just-placed SL/TGT exits
    landed" (Slice 1 Part B) |
  | OP._exit_price_mismatch | OP:4182-4193 (staticmethod) | OP:4211, 4287, 4313 | stop-loss and target management | "True if a placed
    exit price differs materially from the intended one" |
  | OP._explained_by_clamp | OP:4195-4211 | OP:4288, 4314 | stop-loss and target management | "True iff a price mismatch ... is FULLY
    explained by a" clamp |
  | OP.retry_tgt_for_trade | OP:2660-2823 | tgt_retry_manager.py:313; OP:3541 | retries | "attempt to place the missing TGT" |
  | OP._handle_exit_fill | OP:2275-2528 | OP:1786 | open-position lifecycle; post-entry trade state | "Close the trade and release used
    capital on SL/TGT/EOD fill" (BL-7d + BL-10a) |
  | OP._format_exit_alert | OP:2243-2273 | OP:2408 | post-entry trade state | "Pure formatter for the real-time TGT/SL exit alert" |
  | OP._finalize_cnc_gtt | OP:2530-2552 | OP:2952, 3653 | CNC GTT protection | "finalize a DELIVERY (CNC) trade whose overnight protection
    is a" GTT |
  | OP._ExitRetryParams (dataclass) | OP:454-477 | constructed OP:3387; map OP:650 | retries | "Tracks exit orders awaiting first valid
    LTP for retry" (FIX-061) |
  | OP._add_to_exit_retry | OP:3361-3429 | OP:2912 | retries | "Add exit order to retry queue and subscribe to LiveFeed" |
  | OP._on_ltp_tick_for_retry | OP:3431-3489 | registered as a LiveFeed callback at OP:3408 | retries | "Callback for LiveFeed ticks to
    retry exit placement" |
  | OP._retry_limit_triple_exits | OP:3491-3778 | OP:3489 | retries | "Retry placing SL+TGT exits after receiving first valid LTP" |
  | OP._is_ltp_validation_error | OP:3330-3359 | OP:2911, 3590 | retries | "Detect LTP validation errors from broker" |
  | OP._fire_hard_kill_for_unprotected_position | OP:3780-3815 | OP:2579, 2611, 2944, 2988, 3042, 3101, 3219, 3229, 3268, 3305, 3626,
    3647, 3702 | stop-loss breach handling / protection failure (A13 owns the kill switch) | "Escalate: a position is live with broken
    exit protection" |
  | OP._mark_trade_exiting | OP:3817-3829 | OP:3894, 3960 | post-entry trade state | "mark a trade EXITING (best-effort)" (FIX-190 Bug A) |
  | OP._cancel_trade_resting_exits | OP:3831-3858 | OP:3879 | stop-loss and target management | "cancel a trade's resting SL/TGT at the
    broker before an" emergency exit (FIX-190 Bug E) |
  | OP._emergency_market_exit | OP:3860-4024 | OP:2940, 3622, 3643 | protection failure; open-position lifecycle | "Best-effort emergency
    MARKET exit when SL placement" fails (FIX-148) |
  | OP._cancel_oco_siblings | OP:4468-4566 | OP:2434 | stop-loss and target management | "cancel any open sibling exit legs after one side
    fills" (Audit #5) |
  | OM.record_exits_verification | OM:272-287 | OP:2547, 2970, 4348 | stop-loss and target management | "persist the SL/TGT placement
    after-check verdict" |
  | OM.close_trade | OM:508-707 | OP:2370 (only non-test caller) | open-position lifecycle; post-entry trade state | "Finalize a trade on
    exit fill" (BL-10a) |
- P5-S010 FACT: Same-named methods in other classes are not calls into OrderPlacer: KillSwitch._mark_trade_exiting
  (capital/kill_switch.py:1521) and KillSwitch._cancel_trade_resting_exits (kill_switch.py:1598), and
  StructureExitManager._cancel_trade_resting_exits (orders/structure_exit_manager.py:365) are defined in their own classes and called as
  self.<name> there (kill_switch.py:1805, 1814, 1858, 1874, 1898, 2064, 2127; structure_exit_manager.py:325). Pointers for A13/A11.
- P5-S011 FACT (shared helper): OP._cancel_broker_orders (OP:4576-4635; signature `(self, broker_order_ids: List[str], reason: str)`,
  no default for reason, OP:4576-4580) has one entry-side caller, _handle_placement_failure at OP:4442 (P2 studies it), and seven
  exit-side callers (OP:2608, 2753, 2776, 3038, 3267, 3698, 3856; A11 pointers). The exit-side call at OP:3267 inside
  _place_co_tgt_exit passes one argument, `self._cancel_broker_orders(broker_ids_to_cancel)` (P2-S079; checked P2 CHECK D7): pointer
  to A11 only, not investigated here.
- P5-S012 FACT (A11 pointers held by OrderPlacer state, P1-S034/S035/S127): _LEG_TO_EXIT_REASON (OP:415-419), _PROTOCOL_TO_PRODUCT
  (OP:425-428), _TERMINAL_ORDER_STATUSES (OP:435-437), _EXIT_RETRY_TTL_SEC 180.0 (OP:450), _pending_exit_retry map and lock (OP:650-651),
  _live_feed and _ltp_callback_registered (OP:652-653), smart_tgt_manager/config, breakeven_manager, emergency_exit_buffer_pct.

### 1.4 EXCLUDED from this round (plan section 3a; P3 carve-out addendum)
- P5-S013 FACT (list only): clamp_exit_into_band calls at LIM:324, LIM:346, LIM:560 — EXCLUDED (P3 carve-out addendum).
  calc_tgt_price calls at OP:2872, OP:3166, OP:3565, OP:2715 — EXCLUDED (P3 carve-out addendum).

## 2. A12 handoff map (pointers only)
STATUS: DONE

Rule: square-off and reconciliation work met in the A10 files is recorded as a factual pointer for A12 (Master System
Investigation Index entry A12, L152-159: end-of-day lifecycle, MIS auto-square-off, EOD square-off, closure classification, local
and broker reconciliation, residual positions, next-session handoff). Nothing below is studied for A12.

- P5-S014 FACT (timeout-recovery list: A10 writer, A12 reader): place() writes the trade into self._timeout_recovery_queue under
  self._timeout_recovery_lock on BrokerTimeoutError (OP:1457-1463; P2-S052), after setting the trade status "UNKNOWN_IN_FLIGHT"
  (OP:1449) and keeping the reservation (P2 CHECK D-route list). Public accessors: get_timeout_recovery_trades (OP:757-763, returns a
  list copy of the keys under the lock) and remove_from_timeout_recovery (OP:765-771, pop under the lock). The only non-test reader is
  orders/order_reconciler.py:4179 inside OrderReconciler._recover_in_flight_entries (order_reconciler.py:4169 onward), and the only
  remover is order_reconciler.py:4259-4261 (source "timeout"). The docstring of get_timeout_recovery_trades names the reader
  "order_reconciler during CHECK_UNKNOWN_IN_FLIGHT check" (OP:758-760); the reconciler comment says the unified prepass "Replaces the old
  post-G5b _check_unknown_in_flight" (order_reconciler.py:840-841). HISTORICAL/intent text only.
- P5-S015 FACT (wiring of that reader): _recover_in_flight_entries runs only `if self._order_placer is not None`
  (order_reconciler.py:844-845); OrderReconciler takes order_placer as an optional keyword defaulting to None (order_reconciler.py:301,
  321); the only construction in main.py (main.py:3124-3139) passes no order_placer. INTERPRETATION: on the committed wiring the
  timeout-recovery list is written by A10 but never read, and the crash (orphaned-PENDING) feed of the same prepass
  (order_reconciler.py:4185, StateStore.get_orphaned_pending_trades) is not reached either, because the whole prepass is gated on the
  placer. This is the A10 side of A04 CS-08 (inherited; not reclassified). Production wiring: UNKNOWN / NOT ESTABLISHED.
- P5-S016 FACT (second reconciler reach into OrderPlacer state): OrderReconciler._already_has_live_sl falls back to
  order_placer._fill_map, taking `getattr(op, "_fill_map_lock", None)` and reading the values under it, only when broker_orders_fn is
  unwired (order_reconciler.py:3425-3466). The attribute names match OrderPlacer's (OP:646-647). On the committed wiring
  broker_orders_fn is passed (main.py:3134) and order_placer is not (P5-S015), so this fallback is not reached. Pointer for A12.
- P5-S017 FACT (EOD leg in the A10 fill map): _VALID_LEGS includes "EOD" (OP:410-411); _LEG_TO_EXIT_REASON maps EOD to
  "EOD_SQUAREOFF" (OP:415-419); the module comment says EOD "is reserved for eod_squareoff-originated tracks; it is a valid value today
  even though eod_squareoff does not currently populate _fill_map" (OP:403-404). orders/eod_squareoff.py tracks its exit orders with
  OrderMonitor.track(..., leg="EOD") (eod_squareoff.py:1314-1323, 1570, 1681) and has no reference to OrderPlacer or its _fill_map
  (grep). rehydrate_fill_map does insert EOD-leg rows found in the orders table after a restart (OP:819), so a post-restart EOD fill
  would dispatch to _handle_exit_fill (OP:1785-1786; A11/A12 pointer). Whether EOD rows reach the orders table with leg "EOD" is A12's
  subject.
- P5-S018 FACT (MIS auto-square-off): orders/mis_autosquareoff.py:1022-1028 mentions "order_placer._fill_map" in a comment only; no code
  reference to OrderPlacer exists in that file (grep). Pointer for A12.
- P5-S019 FACT (closure): OM.close_trade (OM:508-707) writes trades.exit_reason (comment OM:89-92: "Shadow_tracker and the EOD reports consume this
  field; unknown values collapse to \"EOD\" in shadow_tracker's reason_map"); its only non-test caller is _handle_exit_fill (OP:2370). Closure classification (orders/closure_classifier.py)
  maps legs SL/TGT/EOD to sources (closure_classifier.py:33). A11/A12 pointers; not studied.
- P5-S020 FACT (OrderManager use by the reconciler): OM's constructor comment says standalone instances "inside reconciler" pass bus=None
  (OM:136-139); OrderManager.insert_order is called from orders/order_reconciler.py:3095, 3339, 4584 (P2-S141). A12 pointers.
- P5-S021 FACT (backstop comments in A10 code that name the reconciler): smart-tgt registration failure "reconciler + manual ops as
  backstop" (OP:2240); a failed entry-failure cancel leaves the reconciler as "backstop" (P2-S073; P2-S141); the timeout route relies on
  the in-flight recovery (P1-S128). Each is an intent statement; whether the reconciler covers the case is A12's subject and, at the
  committed wiring, depends on P5-S015.
- P5-S022 FACT (not A12): the FIX-073 EOD entry cut-off in place() (OP:1073-1097, P1-S066) is an entry-side decline (A10, P1). It
  rejects new entries after the cut-off; it does not square off anything.

## 3. Configuration consumed by the A10 files
STATUS: DONE

Consumer side only (A02 owns definitions). Committed value, code-effective value and production-effective value are kept apart;
every production-effective value is UNKNOWN / NOT ESTABLISHED (no VM evidence read). Sources: P1 section 6 (P1-S087 to P1-S099) with
P1 CHECK corrections (S091), P2 section 9 (P2-S107 to P2-S112) with P2 CHECK corrections (S108), plus this part's own read of
orders/order_manager.py, orders/entry_engine.py, orders/full_entry_engine.py, orders/order_protocol_co.py and
orders/order_protocol_limit.py. Abbreviations: yaml = config/system_config.yaml; CL = core/config_loader.py; BL = config/broker_limits.yaml.

- P5-S023 FACT (consolidated table; columns: key | A10 reader (file:line) | A10 code default / fallback | schema default (CL) |
  committed value | main.py passes it? | statements):
  | entry_gate.slippage_buffer | OP:630, used OP:910/913 | 2.0 (OP:579) | required, none (CL:1803) | 2.0 (yaml:649) | yes,
    main.py:3074 | P1-S087 |
  | entry_gate.max_entry_slippage_pct | OP:670, used OP:388, 1119, 1124-1128 | 1.0 (OP:586) | 1.0 (CL:1804) | 1.0 (yaml:655) | yes,
    main.py:3075 | P1-S088 |
  | entry_gate.min_effective_rr | OP:685, used OP:938-945 | 0.0 (OP:592) | 1.0 (CL:1808) | 1.0 (yaml:659) | yes, main.py:3083 |
    P1-S089 |
  | entry_gate.slippage_control.* (enabled, mode, max_slippage_fraction, absolute_cap_rs, tiers, default_max_slippage_rs,
    also_apply_pct_check, hard_max_slippage_rs, overrides.*) | OP:673-677, 983-991, 1112-1121, 264-265, 345-361, 387 | object None ->
    legacy flat % guard; getattr fallbacks enabled False, mode "sl_fraction"/"", max_slippage_fraction 0.22, tiers [], overrides None,
    also_apply_pct_check True; other sub-keys read without fallback | CL:1765-1784 (enabled False, mode "sl_fraction", 0.22, 5.0, [],
    2.0, True, 10.0) | yaml:668-706 (enabled true, sl_fraction, 0.22, 5.00, 10.0, true, 2.00, four tiers, override maps all {}) | yes,
    main.py:3076 | P1-S090 |
  | slippage_bands | OP:680, used OP:989 | [] (OP:680) | default_factory = the six committed labels (CL:2027-2029; P1 CHECK S091) |
    six labels (yaml:712-718) | yes, main.py:3077 | P1-S091 |
  | broker_limits rate_limit_backoff.max_placer_retries | OP:626-628, used OP:1316 | RateLimitBackoffConfig() if None | 3, validator
    >= 0 (CL:2205, 2226-2233) | 3 (BL:38) | yes, main.py:3073 | P1-S092, P2-S107 |
  | risk.sector_unknown_alert_pct | OP:640, used OP:740 | 0.20 (OP:595) | 0.20 (CL:816; validator CL:876-880) | 0.20 (yaml:323) | yes,
    main.py:3086 | P1-S093 |
  | system.smart_tgt.enabled | OP:1746-1750 (alert wording only, getattr fallback False); OP:2204-2208 tests only that the config
    object is not None, not .enabled | none for the object (None, OP:576) | required, none (CL:1687) | true (yaml:642) | yes, main.py:3072
    (whole smart_tgt object) | P2-S108 (as corrected), P1-S095 |
  | system.smart_tgt.trigger_pct / step_pct | OP:2230-2231 (SmartTgtManager.register_trade arguments, after the protective handoff;
    A11 subject) | none (attribute read without fallback) | required, validator 0 < v < 1 (CL:1688-1689, 1693-1700) | 0.005 / 0.003
    (yaml:643-644) | yes, inside the smart_tgt object | this part |
  | system.capital.sl_limit_offset_pct | LIM:157 (constructor; stored LIM:167; exit legs only, A11) | DEFAULT_SL_LIMIT_OFFSET_PCT 0.005
    (orders/price_math.py:159) | 0.005, validator 0 <= v < 0.10 (CL:346, 357-362) | 0.005 (yaml:204) | yes, main.py:3021 (also to
    CncGttPlacer as gtt_tgt_limit_offset_pct, main.py:3030) | P2-S109 |
  | system.capital.emergency_exit_buffer_pct | OP:624, used OP:3905 (_emergency_market_exit, A11) | EMERGENCY_EXIT_BUFFER_PCT 0.01
    (price_math.py:124) | 0.01, validator (CL:351, 374-379) | 0.01 (yaml:206) | yes, main.py:3084 | P1-S095 |
  | system.mis_filter.ttl_days | not read by A10 code; used to build the MisLearnedBlocklist passed as mis_blocklist (main.py:3055-3059,
    3085) | n/a (OP: mis_blocklist None = inert) | 1, validator >= 1 (CL:443-449) | 1 (yaml:181) | yes (indirectly) | P1-S095, P2-M05 |
  | system.capital.gtt_sl_limit_offset_pct; system.delivery_enabled | not read by A10 code; passed to CncGttPlacer, which is passed into
    FullEntryEngine (main.py:3027-3045) and used only by place_deferred_exits' DELIVERY branch (FEE:150-175, A11) | n/a | 0.03 (CL:350);
    False (CL:2037) | 0.03 (yaml:205); true (yaml:155) | yes | this part (pointer) |
  | entry_gate.liquidity_check_enabled | no reader reaches OrderPlacer; constructor param OP:589, used OP:4075 | False (OP:589) | True
    (CL:1807) | true (yaml:658) | NO | P1-S045, S046, S094 |
  | entry_gate.max_spread_pct | no reader reaches OrderPlacer; constructor param, used OP:4097-4098 | 0.5 (OP:590) | 0.5 (CL:1805) | 0.5
    (yaml:656) | NO | P1-S046, S094 |
  | entry_gate.min_depth_qty | no reader reaches OrderPlacer; constructor param, used in _check_liquidity | 500 (OP:591) | 500 (CL:1806) |
    500 (yaml:657) | NO | P1-S046, S094 |
  | risk.price_drift_threshold | no reader reaches OrderPlacer; constructor param OP:585, used OP:1204, 1209 | 0.005 (OP:585) | 0.005
    (CL:807) | 0.005 (yaml:325) | NO | P1-S045, S046, S094 |
  | (no key) rr_ratio | OP:571, used OP:4389 (_compute_tgt) and as the fill-time fallback (P3) | 2.0 | n/a | n/a | NO | P1-S096 |
  | (no key) OrderPlacer.default_order_protocol | OP:572, OP:617, used OP:961 | "LIMIT_TRIPLE" | n/a | n/a | NO | P1-S055, P2-S110 |
  | (no key) FullEntryEngine.default_protocol | FEE:61 | "LIMIT_TRIPLE" | n/a | n/a | NO (main.py:3040-3045) | P2-S110 |
  | (no key) breakeven_manager | OP:577 | None | n/a | n/a | NO | P1-S096 |
  | strategy order_protocol | no strategy-attribute reader in the A10 files (P1-S099, P2-S018) | n/a | required, CO_PLUS_TGT or
    LIMIT_TRIPLE (strategies/schema.py:60, 161-166) | 13 of 16 files CO_PLUS_TGT, 3 LIMIT_TRIPLE | not passed by any caller | P1-S099,
    P2-S016 to S021 |
  | strategy trailing_sl_enabled, trailing_sl_breakeven_trigger_pct, trailing_sl_partial_lock_trigger_pct,
    trailing_sl_partial_lock_sl_pct | OP:2176-2190 via getattr(fill_entry, "strategy_obj", None) | getattr fallbacks None / False |
    False, 60.0, 80.0, 40.0 (strategies/schema.py:105-108) | no committed strategy file sets any trailing_sl_* key (grep of
    config/strategies/) | n/a | this part, P5-S024 |
  | strategy intent, direction, tgt_risk_reward, tgt_method, tgt_pct, pullback_wait_enabled | read by the A06 caller, not by A10 code
    (P1-S098) | getattr default None for tgt_risk_reward (SP:1459, 2265, 2560) | strategies/schema.py | per file | n/a | P1-S098 |
- P5-S024 FACT (the trailing_sl_* guard): the BreakevenManager registration in _handle_entry_fill runs only when
  fill_entry.order_protocol == "LIMIT_TRIPLE", self._breakeven_manager is not None, getattr(fill_entry, "strategy_obj", None) is not
  None and the strategy's trailing_sl_enabled is true (OP:2174-2179). _FillEntry declares __slots__ without strategy_obj (OP:498-503) and
  no non-test code assigns or reads strategy_obj outside OP:2177-2183 (grep), so getattr returns None; in addition main.py does not pass
  breakeven_manager (P1-S045) and orders/breakeven_manager.py:395-397 states "main.py never constructs a BreakevenManager, so
  order_placer's reference is always None". INTERPRETATION: on the baseline code and wiring the guard cannot be satisfied by either
  condition. This is the A10 caller-side fact for the A02 lead (section 7); BreakevenManager behaviour is A11's.
- P5-S025 FACT: orders/order_manager.py, orders/entry_engine.py and orders/order_protocol_co.py read no configuration key, environment
  variable or configuration file (grep for config, cfg, environ, getenv, yaml: no hits other than comments). orders/full_entry_engine.py
  has only the code default default_protocol (FEE:61). orders/order_protocol_limit.py reads only its constructor argument
  sl_limit_offset_pct (LIM:157, 167).
- P5-S026 FACT (summary of the wiring gap): of the OrderPlacer constructor parameters, seven are not passed by main.py:3061-3087
  (rr_ratio, default_order_protocol, breakeven_manager, price_drift_threshold, liquidity_check_enabled, liquidity_max_spread_pct,
  liquidity_min_depth_qty; P1 CHECK D5). Four of these have configuration keys (P1-S046); three have none (P1-S096). Code-effective
  values on the committed files: liquidity check off (committed true); drift threshold, spread and depth equal to the committed values only
  because the defaults coincide; protocol LIMIT_TRIPLE for every entry.
- P5-S027 UNKNOWN / NOT ESTABLISHED: the production-effective value of every key in P5-S023, whether production ran the committed
  main.py wiring, and which strategy files were enabled in production.

## 4. Concurrency across the A10 files
STATUS: IN PROGRESS

## 5. Restart recovery (entry side)
STATUS: IN PROGRESS

## 6. Inherited-item map (140 items, direction Revision 1 section 5)
STATUS: IN PROGRESS

## 7. A10 leads of direction section 5
STATUS: IN PROGRESS

## 8. Intent sources for the AUDIT (question 24)
STATUS: IN PROGRESS

## 9. UNKNOWNs and points for the AUDIT
STATUS: IN PROGRESS
