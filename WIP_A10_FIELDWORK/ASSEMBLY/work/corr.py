# Corrections applied at assembly, each from the check named in REF. Format: id -> dict(ref=..., table=bool,
# reps=[(old,new),...]) or full=<replacement block>. Each old must occur exactly once in the draft block.
CORR = {
# ---------------- P1 (A10_P1_CHECK.md section A, C, D) ----------------
"P1-S064": dict(ref="P1 CHECK A, P1-S064", reps=[(
 "(True for SOFT_KILL or HARD_KILL, capital/kill_switch.py:510-516)",
 "(True for SOFT_KILL or HARD_KILL: the code is capital/kill_switch.py:519-520, `intent in (\"entry\",\"any\")` -> state in\n  SOFT_KILL/HARD_KILL; kill_switch.py:510-516 is the docstring)")]),
"P1-S072": dict(ref="P1 CHECK A, P1-S072 (label)", reps=[(
 "If additional_margin <= 0 (LTP below the original\n  price for any side, since margin is computed on price*qty), entry_price is unchanged (comment OP:1272).",
 "If additional_margin <= 0, entry_price is unchanged\n  (OP:1272). INTERPRETATION: additional_margin <= 0 corresponds to an LTP below the original price for any side, since A09's margin\n  formula is computed on price*qty (required_margin = qty * price / leverage, capital/fund_manager.py:248-262 docstring; A09's). The\n  code comment at OP:1272 (\"e.g., SHORT position\") is an intent source that conflicts with that reading.")]),
"P1-S079": dict(ref="P1 CHECK A, P1-S079; D2", reps=[(
 "The schema's trades.status CHECK list\n  (core/schema.sql:151-160, A03) names PENDING, PENDING_FILL, OPEN, PARTIAL, EXITING, CLOSED, CLOSED_MANUAL, CANCELLED, FAILED,\n  UNKNOWN_IN_FLIGHT and a comment says REJECTED* is allowed via GLOB (the GLOB clause lies beyond the lines read).",
 "The schema's trades.status CHECK (core/schema.sql:158-161,\n  A03; comment L152-154) is `CHECK (status IN ('PENDING','PENDING_FILL','OPEN','PARTIAL','EXITING','CLOSED','CLOSED_MANUAL',\n  'CANCELLED','FAILED','UNKNOWN_IN_FLIGHT') OR status GLOB 'REJECTED*')`, so REJECTED and REJECTED_PRICE_DRIFT pass the committed\n  schema's CHECK; whether the production database carried this schema version is UNKNOWN / NOT ESTABLISHED (A03).")]),
"P1-S086": dict(ref="P1 CHECK A, P1-S086", reps=[(
 "via get_quote_raw (OP:1108, 1202, 4079)",
 "via get_quote_raw (call lines OP:4051 inside _fetch_ltp, reached from OP:1108 and OP:1202, and OP:4078 in\n  _check_liquidity)")]),
"P1-S091": dict(ref="P1 CHECK A, P1-S091", reps=[(
 "list field (config_loader:2027; default not\n  read)",
 "list field with a default_factory equal to the committed six labels [\"0-100\",\"100-200\",\"200-300\",\"300-500\",\n  \"500-1000\",\"1000+\"] (core/config_loader.py:2027-2029)")]),
"P1-S105": dict(ref="P1 CHECK A, P1-S105; C1-C3", table=True, reps=[
 ("  A06 EV-05 (two release calls for one reservation) -> P1-S014, S054, S059, S080.",
  "  A06 EV-05 (two release calls for one reservation) -> P1-S012, P1-M01, S079, S080, S014 (two release calls: placer, then caller);\n    P1-S054 and S059 stay only as the single-release contrast case."),
 ("  A09 PS-09 (sized margin vs reserved and placed) -> P1-S056, S071, S072, S074.",
  "  A09 PS-09 (sized margin vs reserved and placed) -> P1-S050 (FIX-025 gate-path raise of a BUY entry up to the buffer above the\n    sized and reserved price), S056, S071, S072, S074."),
 ("  A01 B-36 (market-calendar search) -> P1-S066 (is_past_eod_entry_cutoff treats a trading holiday as past cut-off; calendar internals\n    not A10's).",
  "  A01 B-36 (market-calendar search; the A01 AUDIT handoff asks the callers to confirm that their `now` arguments stay IST) -> the only\n    MarketWindows call in OrderPlacer (OP:1077) passes now_ist() (core.time_authority, imported OP:236); no other _market_windows use\n    in orders/order_placer.py (OP:665, 1076-1089); P1-S066 (holiday rule) as context only; MarketWindows.next_trading_day's 30-day cap\n    (B-36's ISSUE part) is not reached by A10's call."),
]),
"P1-S114": dict(ref="P1 CHECK A, P1-S114; D1", reps=[(
 "place() releases it inside _handle_placement_failure on seven paths but not on the R:R gate,\n  create_trade, required_margin or link-path-before-handler cases (P1-S014, S054, S059, S079).",
 "place() also releases it inside _handle_placement_failure (two release calls) on the seven pre-submit\n  handler paths and on the post-submit BrokerError paths, including the FIX-069 re-queue (P1-M01); the single-release cases (caller\n  only) are the R:R gate, required_margin raising and create_trade raising; a link_signal_trade failure always calls the handler\n  (OP:1029-1033) (P1-S014, S054, S059, S079; P1 CHECK D1).")]),
"P1-S117": dict(ref="P1 CHECK A, P1-S117 (wording)", reps=[(
 "Also: the drift check runs only when the\n  LTP is above the original price for margin purposes (additional_margin > 0), so a drift that lowers margin leaves entry unchanged.",
 "Also: the drift check (quote, drift_pct, log) runs\n  whenever the adapter is set (OP:1198-1221); only the top-up and the entry replacement need additional_margin > 0 (OP:1228), so a\n  drift that lowers margin leaves entry unchanged.")]),
# ---------------- P2 (A10_P2_CHECK.md section A, D) ----------------
"P2-S016": dict(ref="P2 CHECK A, P2-S016; D1", reps=[(
 "(order_placer.py:1350 call;", "(order_placer.py:1345 call, `result = self._engine.execute(`;")]),
"P2-S082": dict(ref="P2 CHECK A, P2-S082; D1", reps=[(
 "nine sizing-audit columns from sizing_breakdown\n(tier_multiplier_mode ... actual_position_value_rs; NULL when absent)",
 "ten sizing-audit columns from sizing_breakdown\n(tier_multiplier_mode, tier_weight_applied, perf_weight_applied, flat_value_rs_used, qty_by_risk, qty_by_capital,\nqty_by_concentration, qty_by_flat, binding_constraint, actual_position_value_rs; order_manager.py:224-227, values\n:256-259; NULL when absent)")]),
"P2-S093": dict(ref="P2 CHECK A, P2-S093; D5", reps=[(
 "(b) after a successful cancel on the\npersist / registration / soft routes the trades row is FAILED but, on the registration and soft routes, the orders row\ninserted at (5) keeps status 'PENDING' unless another component updates it (P2-S071);",
 "(b) after a successful cancel on the\npersist / registration / soft routes the trades row is FAILED; on the soft route no orders row exists (it raises at :1521\nbefore _persist_entry_orders at :1525) and on the persist route the INSERT is rolled back or never made, so only the\nregistration-failure route (:1676-1731) leaves the inserted 'PENDING' entry orders row beside a FAILED trade, unless\nanother component updates it (P2-S071);")]),
"P2-S108": dict(ref="P2 CHECK A, P2-S108; D1", reps=[(
 "(core/config_loader.py:1686)", "(core/config_loader.py:1687; :1686 is `model_config = ConfigDict(extra=\"forbid\")`)")]),
# ---------------- P3 (A10_P3_CHECK.md section A1, A2, D) ----------------
"P3-S002": dict(ref="P3 CHECK A1, P3-S002", reps=[(
 "(the other hits are allocation/models.py:25 and\n  allocation/portfolio_allocator.py:73-86, a different object)",
 "(non-test git grep for `strategy_obj` also hits OP:2177-2183 (the reads\n  themselves), signals/signal_processor.py (a local variable, e.g. :948-1002, :1184, :1459), scripts/replay_signals.py:97-159,\n  allocation/models.py:25 and allocation/portfolio_allocator.py:73-86 (a different object); none is an attribute assignment on a\n  _FillEntry)")]),
"P3-S012": dict(ref="P3 CHECK A1, P3-S012 (label); D10", full=
 "- P3-S012 FACT: OrderManager also subscribes to OrderStatusChanged (OM:142-144, P2-S081). subscribe appends to a per-type list (EV:298)\n"
 "  and publish iterates that list in order (EV:322-327); main.py constructs OrderManager (main.py:3046-3050; OM:143-144 subscribe) before\n"
 "  OrderPlacer (main.py:3061-3087; OP:700). For one OrderStatusChanged publish, OrderManager's orders-row write runs before\n"
 "  OrderPlacer's handler, in the publisher's thread; these are the only two subscribers (non-test git grep: OM:144 and OP:700; the\n"
 "  reconciler's own OrderManager, orders/order_reconciler.py:320, is built without a bus and does not subscribe)."),
"P3-S014": dict(ref="P3 CHECK A1, P3-S014", reps=[(
 "The reader is orders/order_reconciler.py:4179 (A12; pointer\n  only).",
 "The readers are orders/order_reconciler.py:4179 (get_timeout_recovery_trades) and\n  orders/order_reconciler.py:4261 (remove_from_timeout_recovery) (A12; pointers only).")]),
"P3-S023": dict(ref="P3 CHECK A1, P3-S023 (completion)", reps=[
 ("ignores because PARTIAL is not in its terminal set (OP:1938-1940). INTERPRETATION:",
  "ignores because PARTIAL is not in its terminal set (OP:1938-1940). For an ENTRY leg the first PARTIAL poll itself triggers the\n  immediate cancel (MON:904-930, FIX-130 Option A, route R3), in the same poll right after the PARTIAL transition; so the \"partly\n  filled and still working\" stage lasts only until that cancel succeeds (then _handle_terminal) or fails (then _fire_orphan,\n  P3-S066). INTERPRETATION:"),
 ("A10 acts only when the order reaches COMPLETE (section 4) or a terminal status with a\n  fill (this section).",
  "A10 acts only when the order reaches COMPLETE (section 4), a terminal status with a\n  fill (this section) or a terminal status with zero fill (section 3)."),
]),
"P3-S041": dict(ref="P3 CHECK A1, P3-S041 (three rows); P3-M01", table=True, reps=[
 ("  | SUBMITTED / OPEN / TRIGGER_PENDING | none (filtered, OP:1939) | unchanged (PENDING) | reservation held | entry kept | status updated |",
  "  | OPEN (the monitor maps broker OPEN, \"TRIGGER PENDING\" and SUBMITTED to one handler, MON:85, 770-771, which publishes only OSM state \"OPEN\", MON:879; no MON call site publishes SUBMITTED or TRIGGER_PENDING) | none (filtered, OP:1939) | unchanged (PENDING) | reservation held | entry kept | OPEN |"),
 ("  | PARTIAL (working) | none (filtered) |",
  "  | PARTIAL (working; transient for an ENTRY leg: the first PARTIAL poll triggers the R3 immediate cancel, P3-S023) | none (filtered) |"),
 ("| COMPLETE, filled_at |", "| COMPLETE, filled_at (the orders figures are the stale watch-entry values, P3-S103) |"),
 ("  | CANCELLED/FAILED/EXPIRED, filled > 0 |", "  | CANCELLED/FAILED, filled > 0 (EXPIRED is not produced by the live monitor; live terminal states are CANCELLED and FAILED only, P3-M01) |"),
 ("  | CANCELLED/FAILED/EXPIRED, filled 0 |", "  | CANCELLED/FAILED, filled 0 (EXPIRED not produced by the live monitor, P3-M01) |"),
]),
"P3-S062": dict(ref="P3 CHECK A1, P3-S062 (R4 qualifier)", table=True, reps=[
 ("legs other than SL/TGT/EOD (:944); an ENTRY leg returns earlier at :940, so in practice the \"\" leg",
  "legs other than SL/TGT/EOD (:944); an ENTRY leg returns earlier at :940 only when `first_partial` is true (:904, :911); an ENTRY leg seen PARTIAL on a later poll (for example when the R3 _handle_terminal raised before the transition/untrack; the :1037 publish has no try) falls through to this timeout path; INTERPRETATION: in practice the \"\" leg"),
 ("  The trigger settings (fill_timeout_sec",
  "  R3 and R4 publish OrderPartiallyTerminated only if entry.filled_qty > 0 (MON:1033); with a zero recorded fill the zero-fill path\n  follows.\n  The trigger settings (fill_timeout_sec"),
]),
"P3-S070": dict(ref="P3 CHECK A1, P3-S070; P3-M02", full=
 "- P3-S070 FACT (exceptions from A10 back to the monitor): the monitor's poll-cycle catch (MON:623-630, \"order_monitor.process_order_failed\")\n"
 "  applies only to exceptions escaping _process_order. For OrderStatusChanged, the publish is wrapped in _safe_transition's own try\n"
 "  (MON:1311-1349): an EventDispatchError from a failing A10 handler (for example the fallback path's protective call, P3-S040) is\n"
 "  logged as \"order_monitor.status_changed_publish_failed\" and swallowed there, and the caller then continues (for example untrack at\n"
 "  MON:565, 841, 1070, 1114, 1199). For OrderFilled (MON:999-1012) and OrderPartiallyTerminated (MON:1037-1051) there is no try: the\n"
 "  EventDispatchError propagates out of _handle_complete / _handle_terminal to the poll-cycle catch, skipping untrack (MON:1020) after\n"
 "  OrderFilled, and skipping the terminal transition and untrack (MON:1064-1070) after OrderPartiallyTerminated (so the order stays\n"
 "  watched; the re-publish is the A04 MO-26 subject). The OSM transition that triggered the publish is not reversed (MON:1309-1310) for\n"
 "  OrderFilled and OrderStatusChanged; for OrderPartiallyTerminated the terminal transition has not yet happened. For R1 (shutdown) and\n"
 "  R2 there is no OrderFilled / OrderPartiallyTerminated publish, so nothing propagates. INTERPRETATION: the event is not re-delivered\n"
 "  to A10. The monitor-side consequences (watch-list state) are A04's."),
"P3-S080": dict(ref="P3 CHECK A1, P3-S080 (minor)", reps=[(
 "INTERPRETATION: the zero-fill FAILED write raises if the trade is already terminal (caught and logged,\n  OP:2009-2014).",
 "INTERPRETATION: the zero-fill FAILED write raises only if the trade is already in a different terminal status (caught and\n  logged, OP:2009-2014); FAILED -> FAILED passes the trigger (core/schema.sql:286, 297, \"WHEN NEW.status <> OLD.status\").")]),
"P3-S132": dict(ref="P3 CHECK A1, P3-S132 (completion); P3-M04", reps=[(
 "orders/order_reconciler.py:4179 (timeout-queue read) and :4593 (update_order_status caller);",
 "orders/order_reconciler.py:4179 (timeout-queue read), :4261 (remove_from_timeout_recovery caller),\n  :3447-3464 (private read of OrderPlacer._fill_map, P3-M04) and :4593 (update_order_status caller);")]),
"P3A-S009": dict(ref="P3 CHECK A2, P3A-S009 (minor)", reps=[(
 "is used only at the lines listed in P3A-S006/S007",
 "is used only at the lines of P3A-S006, S007 and S010 and the exception-path\n  log at OP:3212 (in _place_co_tgt_exit's exception handler, A11)")]),
# ---------------- P5 (A10_P5_CHECK.md section A, D) ----------------
"P5-S009": dict(ref="P5 CHECK A, P5-S009 (minor)", table=True, reps=[("FEE:162-174", "FEE:165-177")]),
"P5-S016": dict(ref="P5 CHECK A, P5-S016 (minor)", reps=[(
 "only when broker_orders_fn is\n  unwired",
 "when broker_orders_fn is\n  unwired and also when the broker_orders_fn call raises (\"degrade to the fallback\", order_reconciler.py:3443-3446)")]),
"P5-S023": dict(ref="P5 CHECK A, P5-S023 (minor); D2", table=True, reps=[
 ("constructor param OP:585, used OP:1204, 1209",
  "constructor param OP:585, stored OP:668, read OP:1207 (`drift_threshold = self._price_drift_threshold`), compared OP:1209 (OP:1204 computes drift_pct and does not read the key)"),
 ("| entry_gate.max_spread_pct | no reader reaches OrderPlacer; constructor param, used OP:4097-4098 |",
  "| entry_gate.max_spread_pct | no reader reaches OrderPlacer; constructor param, stored OP:683, read OP:4073, used OP:4097-4098 |"),
 ("| entry_gate.min_depth_qty | no reader reaches OrderPlacer; constructor param, used in _check_liquidity |",
  "| entry_gate.min_depth_qty | no reader reaches OrderPlacer; constructor param, stored OP:684, read OP:4074, used in the depth test of _check_liquidity |"),
]),
"P5-S029": dict(ref="P5 CHECK A, P5-S029; D3", reps=[(
 "OM:40 and OM:356 state that\n  callers may wrap methods in their own transaction block.",
 "its docstrings forbid callers\n  from wrapping insert_orders_atomic in an outer transaction block: \"nested transactions are NOT supported -- callers must not wrap\n  this method in their own transaction block\" (OM:38-40, OM:355-356; StateStore.transaction docstring SS:517-519 \"Nested\n  transactions are NOT supported\").")]),
"P5-S032": dict(ref="P5 CHECK A, P5-S032 (minor)", reps=[(
 "(retest_monitor.py:189; route 3;",
 "(screening/retest_monitor.py: the on_confirm call into SignalProcessor.continue_from_retest is at L187, L189 is the error log;\n  route 3;")]),
"P5-S035": dict(ref="P5 CHECK A, P5-S035 (minor)", reps=[("(OM:169-173)", "(OM:164-171, except at OM:164)")]),
"P5-S038": dict(ref="P5 CHECK A, P5-S038; P5-M07", reps=[(
 "INTERPRETATION: none of the A10-entering threads of P5-S032 to P5-S037 has been started by main.py when the fill map is\n  rehydrated",
 "INTERPRETATION: at the committed configuration no thread that can call place() is started before rehydrate_fill_map; with\n  enforce mode or the V2 retest path on, the allocator worker and the RetestMonitor thread are started earlier (main.py:3651,\n  3797); runtime UNKNOWN / NOT ESTABLISHED")]),
"P5-S060": dict(ref="P5 CHECK A, P5-S060 (now answerable); D6", full=
 "- P5-S060 FACT (lead 3, A09: A10 owns the fill-time target formula, the post-fill clamp_exit_into_band use, the price-drift top-up\n"
 "  trigger and the commit/release calls on fill events; verify from the A10 code and keep A09's method ownership): the price-drift\n"
 "  top-up trigger is answered in P1-S072 to P1-S074 (P1 section 4.14; P1 CHECK D6 line-by-line order). The commit/release calls on\n"
 "  fill events are at P3-S026 and P3-S028 (partial-termination handler), P3-S038 / P3-S039 (status-change fallback), P3-S044 (full\n"
 "  fill) and P3-S035 (zero-fill release). The fill-time target formula (calc_tgt_price at OP:2872, OP:3166, OP:3565, OP:2715) and the\n"
 "  post-fill clamp_exit_into_band use (LIM:324, LIM:346, LIM:560) are at P3A-S004 to S012 and P3A-S013 to S019 (P3 carve-out\n"
 "  addendum, plan section 3a; caller-side facts only, A09's method ownership kept). The placement-failure release calls (not fill\n"
 "  events) are in P1-S014, P1 CHECK D1, P2-S069, P2-S072."),
"P5-S068": dict(ref="P5 CHECK A, P5-S068 (minor)", reps=[(
 "(largest by mention count of order_placer/OrderPlacer, git grep -c, docs/\n  only)",
 "(a selection, not the largest by mention count, of files mentioning order_placer/OrderPlacer,\n  git grep -c, docs/ only; also: docs/audit/effect_telemetry_phaseB_build_01aug2026.md (12),\n  docs/audit/locked_contract_staleness_sweep_22jul2026.md (10), docs/audit/item4_partA_inventory_survey_05aug2026.md (10),\n  docs/audit/full_system_audit_04july2026.md (10))")]),
"P5-S071": dict(ref="P5 CHECK A, P5-S071 (minor)", reps=[
 ("_PROTOCOL_TO_PRODUCT comment (L420-423)", "_PROTOCOL_TO_PRODUCT comment (L421-424)"),
 ("OP-AR1-2 (L163-175)", "OP-AR1-2 (L163-173)")]),
}
SUPERSEDED = {"P5-S090": "P5 CHECK A, P5-S090; D (plan section 3b, Rama 09-Dec-2026 13:52 IST)"}
