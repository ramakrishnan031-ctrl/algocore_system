# A10 PART P1 — ENTRY HANDOFF AND ORDER CONSTRUCTION (WRITER DRAFT)

Prepared by: A10 P1 writer helper (Claude Opus 5.5), 09-Dec-2026 (IST). Working draft for Claude (lead); not a project record.
Baseline: trading-system-prod-snapshot @ 970aabf3c78d777d9d34549e021f7c8e756c7bdb (static read only; nothing run, imported or tested).
Records: algocore_system main @ ac941714a5b32bc8b991731e3c9097c69e6ce814 (read only).
Labels: FACT, INTERPRETATION, UNKNOWN / NOT ESTABLISHED, HISTORICAL, KNOWN DEFECT (provisional), OPEN QUESTION.
No ISSUE / MATCH classification in this STUDY draft. Line references are file:line at the baseline.
STATUS: COMPLETE (writer draft, 09-Dec-2026); for the P1 checker.

## 1. The three entry routes into OrderPlacer.place()

Scope note: signals/signal_processor.py is A06's file (call sites only); the gate (A07), retest diverter/monitor (A08 or A07 as
recorded) and A09 sizing/reservation are recorded only as the path that reaches place(). Abbreviation: SP = signals/signal_processor.py;
OP = orders/order_placer.py.

### 1.0 Common facts
- P1-S001 FACT: OrderPlacer.place() is keyword-only (OP:873 `*`), annotated `-> None` (OP:890); its docstring says it
  "Raises BrokerError on hard broker failure (after cleanup)" and that signal_processor marks the signal PLACEMENT_FAILED (OP:892-895).
  Every return/raise line inside place() L871-1763 was listed: there is no `return <value>` statement; declines are expressed
  by raising (raise lines OP:955, 1034, 1058, 1097, 1192, 1258, 1276, 1305, 1343 before L1345; more after). INTERPRETATION: no caller
  can receive a False/None "declined" result distinct from success; the only decline signal is an exception.
- P1-S002 FACT: All three call sites call `self._placer.place(...)` and ignore the return value (SP:1446, SP:2251, SP:2553; no
  assignment). Success is inferred from "no exception raised".
- P1-S003 FACT: Exception classes relevant to the callers (core/exceptions.py): BrokerError(TradingSystemError) L158;
  OrderRejectedError(BrokerError) L166; BrokerTimeoutError(BrokerError) L215; BrokerRateLimitError(BrokerError) L243;
  BrokerRateLimit429Error(BrokerError) L261 (a sibling, not a subclass, of BrokerRateLimitError); RateLimitAbortedError
  (TradingSystemError, not BrokerError) L284. SP imports only BrokerError, BrokerRateLimitError, BrokerTimeoutError (SP:56).
- P1-S004 FACT: place() parameters and defaults (OP:871-890): symbol str, side str, qty int, entry_price float, sl_price float,
  intent str, signal_id str, reservation_id str (all required); strategy str = ""; tgt_price Optional[float] = None;
  release_ltp Optional[float] = None; signal_trigger_price Optional[float] = None; sizing_breakdown Optional[dict] = None;
  tgt_risk_reward Optional[float] = None; entry_order_type str = "LIMIT" (comment: "MARKET" for the WAIT_FOR_RETEST confirm entry).

### 1.1 Route 1 — SP:1446 inside SignalProcessor._admit_and_place (SP:1277-1561)
- P1-S005 FACT: _admit_and_place has two callers in non-test code: _process_one (SP:1182, the fused FCFS path, reached from the
  dispatcher thread pool via _process_one_safe, SP:390/397/405) and admit_prepared (SP:1654, the allocator ENFORCE worker entry;
  wired as enforce_admit_fn at main.py:3644). Its docstring calls it "The SINGLE admission callable used by BOTH the fused FCFS path
  (_process_one) and the enforce worker (admit_prepared)" (SP:1282-1288).
- P1-S006 FACT: The allocator is constructed only when system.portfolio_allocator.allocator_mode != "off" (main.py:3632-3633). The
  committed value is allocator_mode: "shadow" (config/system_config.yaml:565). In SP, enforce hand-off happens only when mode ==
  "enforce" and allocator.in_scope(strategy_obj) (SP:1150); shadow only observes and falls through to the fused admit (SP:1161-1168).
  main.py:3646-3648 wires v3_scope_fn to `getattr(s, "v3_playbook", False)` with the comment "none exist yet". INTERPRETATION: at the
  committed configuration, route 1 is reached via _process_one only; the admit_prepared caller is dormant. Production-effective mode:
  UNKNOWN / NOT ESTABLISHED.
- P1-S007 FACT (values passed at SP:1446-1460, FCFS caller): symbol (signal tuple/dict, SP:879-886); side ("BUY" if
  strategy_obj.direction in ("LONG","BUY") else "SELL", SP:1034-1035); qty=sizing.qty (A09 PositionSizer.calculate, SP:1112-1121);
  entry_price and sl_price from self._derive_prices(trigger_price, strategy_obj, now_time) (SP:1028-1030), re-derived from the live
  LTP when strategy_obj.pullback_wait_enabled is false, _quote_fn exists and the LTP is > 0 (FIX-067/M-S1, SP:1081-1101; stale
  trigger basis kept on quote failure, SP:1102-1106); intent=strategy_obj.intent; signal_id; reservation_id=ac.reservation_id (from
  self._fm.reserve(...).reservation_id, SP:1328-1340); strategy=strategy_name; tgt_price=self._derive_target(entry_price, sl_price,
  strategy_obj) (SP:1368); signal_trigger_price=trigger_price (the webhook trigger, kept un-re-anchored); sizing_breakdown=sizing.breakdown;
  tgt_risk_reward=getattr(strategy_obj, "tgt_risk_reward", None). Not passed: release_ltp (default None) and entry_order_type
  (default "LIMIT").
- P1-S008 FACT (admit_prepared caller): the same keyword set is filled from candidate / candidate.payload fields (SP:1654-1660:
  signal_id, symbol, strategy_name, side from candidate; scanner_name, strategy_obj, entry_price, sl_price, sizing, screen_result,
  trigger_price, triggered_at, retry_count, now from payload). tgt_price is derived inside _admit_and_place at SP:1368, so both callers
  derive it the same way at dispatch time.
- P1-S009 FACT (pre-call steps inside route 1, in order): in-flight count increment (SP:1302-1305); inside self._fm.portfolio_lock:
  per-strategy position cap, one-trade-per-symbol-direction, risk approve, fm.reserve, signal status RESERVED (SP:1307-1344);
  if self._placer is None: release reservation "no_order_placer", status PROCESSED_NO_PLACER, return (SP:1351-1363); target derivation
  (SP:1368); INTRADAY SIGNAL alert (SP:1371-1380); late kill-switch check ("entry"), release "kill_switch_after_pipeline", raise
  _PipelineReject("KILL_SWITCH_LATE") (SP:1389-1396); stop_event check, release, _PipelineReject("SHUTDOWN") (SP:1398-1405); entry
  throttle admit, release "entry_throttled", _PipelineReject("ENTRY_THROTTLED") (SP:1410-1418); dispatch counter and P1_ACCEPT evidence
  capture (SP:1423-1445); then place() (SP:1446). The reservation is released by the caller on each of these pre-call rejects.
- P1-S010 FACT (on normal return): ac.reservation_id = None ("placer owns it now"), ac.placed = True, metric entries_placed
  (SP:1461-1463); then signal status PROCESSED, stats processed/placed, SNR observer (SP:1543-1561).
- P1-S011 FACT (on BrokerTimeoutError): kill switch record_api_failure; signal status "TIMEOUT"; ac.reservation_id = None without
  releasing it (comment: order_placer set the trade UNKNOWN_IN_FLIGHT and kept the reservation; the reconciler recovery
  _recover_in_flight_entries owns it); return; no retry (SP:1464-1484).
- P1-S012 FACT (on BrokerRateLimitError): record_api_failure; if retry_count >= 3, re-raise to the outer handler (SP:1493-1499);
  otherwise retry_count += 1, ac.requeued = True, put a signal dict {signal_id, scanner_name, symbol, trigger_price, triggered_at,
  retry_count} on self._queue with timeout 1.0, release the reservation "requeued_transient_error", return; on queue.Full set
  ac.requeued = False and re-raise (SP:1501-1532). The comment states the rate-limit is raised pre-submission so re-queueing is
  idempotent (SP:1487-1489). BrokerRateLimit429Error is not a BrokerRateLimitError subclass (P1-S003) and takes the next branch.
- P1-S013 FACT (on other BrokerError, including OrderRejectedError and BrokerRateLimit429Error): record_api_failure; re-raise
  (SP:1533-1536). Any other Exception: re-raise (SP:1537-1538).
- P1-S014 FACT (outer handlers, FCFS caller): _PipelineReject -> status "REJECTED_<check>", P2_REJECT evidence, release of
  reservation_id if still held, stats (SP:1193-1231). Other Exception -> log with traceback, status "PLACEMENT_FAILED" with str(exc),
  release reservation_id if still held ("placement_failed"), stats (SP:1233-1246). reservation_id is copied back from ac in the inner
  finally (SP:1188-1191). INTERPRETATION: when place() raises anything other than BrokerTimeoutError / re-queued BrokerRateLimitError,
  ac.reservation_id is still set (SP:1461 not reached), so the caller releases the reservation a second time if place() itself has
  already released it. Whether place()'s own failure handling releases it is P2's (_handle_placement_failure); see section 8.
- P1-S015 FACT (outer handlers, admit_prepared caller): the same two branches without the log-and-traceback detail and without the
  EXPIRED alert (SP:1661-1691); finally decrements in-flight and releases the symbol in-flight claim unless requeued (SP:1692-1703);
  returns ac.placed (SP:1704).

### 1.2 Route 2 — SP:2251 inside SignalProcessor.continue_from_gate (SP:2010-2369)
- P1-S016 FACT: Caller chain: main.py _make_gate_release_cb -> _gate_release_worker -> signal_processor.continue_from_gate(entry,
  release_ltp=release_ltp) on a 2-worker "gate-release" thread pool (main.py:865-877), invoked when the gate release reason is
  "PRICE_HIT" (main.py:879-880). Any exception escaping continue_from_gate is logged at main.py:874-877.
- P1-S017 FACT (intent source): a comment at SP:2236-2240 states this path is "DORMANT today: nothing calls EntryGate.add(), so only
  gate_state rows rehydrated at boot can reach it". The gate's dormancy is A07's subject; this STUDY does not verify it.
- P1-S018 FACT (pre-call steps): status PROCESSING; kill-switch; market window; shadow-inning guard; strategy lookup
  (UNKNOWN_STRATEGY); strategy_will_trade; per-strategy entry window; strategy governor (SP:2034-2093). Prices are taken from the
  WatchEntry, not re-derived: entry_price, sl_price, tgt_price, direction, tier (SP:2095-2099); side from direction (SP:2104). Then
  sizing (SP:2107-2124), in-flight increment, portfolio_lock section identical in order to route 1 (SP:2133-2171), placer-None branch
  (SP:2174-2189), alert with score=None (SP:2192-2201), late kill switch (SP:2206-2213), stop_event (SP:2215-2222), entry throttle
  (SP:2225-2233), P1_ACCEPT evidence (SP:2241-2250).
- P1-S019 FACT (values passed, SP:2251-2266): as route 1 except tgt_price=entry.tgt_price (from the WatchEntry, not _derive_target),
  release_ltp=release_ltp (the LTP captured at gate PRICE_HIT, FIX-025), signal_trigger_price=entry.trigger_price. entry_order_type
  not passed (default "LIMIT"). No M-S1 live re-anchor on this route.
- P1-S020 FACT (on return / exceptions): normal return -> reservation_id = None, entries_placed, PROCESSED, stats, SNR observer
  (SP:2267-2307). BrokerTimeoutError -> record_api_failure, TIMEOUT, reservation_id = None (not released), return (SP:2269-2282).
  Any other BrokerError (BrokerRateLimitError included: there is no re-queue branch on this route) -> record_api_failure, re-raise to
  the outer handler (SP:2283-2286); other Exception -> re-raise (SP:2287-2288). Outer: _PipelineReject -> REJECTED_<check> + release
  (SP:2309-2338); Exception -> PLACEMENT_FAILED + release "placement_failed" if reservation_id still set (SP:2340-2355). finally
  decrements in-flight only; the symbol in-flight claim is not released here (docstring: EntryGate manages it, SP:2018-2019).

### 1.3 Route 3 — SP:2553 inside SignalProcessor.continue_from_retest (SP:2375-2640)
- P1-S021 FACT: Caller: RetestMonitor's poll thread on CONFIRMED, wired as on_confirm=signal_processor.continue_from_retest
  (main.py:3784-3788; screening/retest_monitor.py:51, 189). The divert into the retest park happens in _process_one before sizing
  (SP:1042-1056) only when the diverter exists and is enabled; committed wait_for_retest_enabled: false
  (config/system_config.yaml:529). INTERPRETATION: route 3 is dormant at the committed configuration; production value UNKNOWN /
  NOT ESTABLISHED.
- P1-S022 FACT (pre-call steps): status PROCESSING; kill switch; market window; shadow-inning guard; strategy lookup;
  strategy_will_trade; per-strategy window; governor (SP:2393-2430). Price construction is done in this method: structure_sl =
  zone_band_low*(1 - retest_sl_buffer_pct/100) for LONG or zone_band_high*(1 + pct/100) for SHORT (SP:2437-2442; default
  retest_sl_buffer_pct 0.2, SP:188); entry_est = _retest_entry_estimate(symbol, break_level): live LTP via _quote_fn, fallback the
  reclaim level (SP:2443, SP:2642-2657); RETEST_BAD_STRUCTURE reject if entry_est is not on the profitable side of structure_sl
  (SP:2447-2452); sizing on entry_est/structure_sl (SP:2454-2465); tgt_price = _derive_target(entry_est, structure_sl, strategy_obj)
  (SP:2467); in-flight increment and the same portfolio_lock section, reservation on entry_est (SP:2469-2501); placer-None branch;
  alert; late kill switch; stop_event; throttle; P1_ACCEPT (SP:2503-2552).
- P1-S023 FACT (values passed, SP:2553-2562): symbol, side, qty=sizing.qty, entry_price=entry_est, sl_price=structure_sl, intent,
  signal_id, reservation_id, strategy=strategy_name, tgt_price, signal_trigger_price=parked.trigger_price, sizing_breakdown,
  tgt_risk_reward, entry_order_type="MARKET". release_ltp not passed (None).
- P1-S024 FACT (on return / exceptions): normal -> reservation_id = None, entries_placed, PROCESSED, stats, SNR observer
  (SP:2563-2592). BrokerTimeoutError -> as route 2 (SP:2565-2577). Other BrokerError (rate-limit included) -> record_api_failure,
  re-raise (SP:2578-2581). There is no explicit `except Exception: raise` clause; non-Broker exceptions propagate to the outer handler
  directly. Outer handlers as route 2 (SP:2594-2628); finally decrements in-flight only (SP:2630-2640).

### 1.4 Route differences (FACT summary, no classification)
- P1-S025 FACT: Differences visible at the call sites: (a) tgt_price source — route 1 _derive_target at dispatch, route 2 the
  WatchEntry's stored tgt_price, route 3 _derive_target on the retest basis; (b) release_ltp passed only by route 2; (c)
  entry_order_type="MARKET" only on route 3 (routes 1 and 2 take the default "LIMIT"); (d) BrokerRateLimitError re-queue (max 3) only
  on route 1; routes 2 and 3 end as PLACEMENT_FAILED; (e) M-S1 live re-anchor only on route 1; (f) the symbol in-flight claim is
  released in route 1's finally (SP:1267-1271, unless requeued or handed off) but not by routes 2 and 3; (g) ac.placed is set only on
  route 1. All three use the same placer object and the same place() method; none passes a protocol choice.

## 2. orders/order_placer.py module level (L1-542)

### 2.1 Module docstring (intent source; HISTORICAL text, not proof of behaviour)
- P1-S026 HISTORICAL (intent source): the docstring records locked decisions OP1-OP11 (OP:11-35). Statements relevant to P1:
  OP1 gives place()'s signature as eight positional values -> None (OP:12-14); the actual signature has 14 keyword-only parameters
  (P1-S004). OP3 says tgt_price is "computed internally: entry +/- (entry-sl)*rr_ratio", default rr_ratio 2.0 (OP:17-20); place()
  receives tgt_price from the caller (OP:883 comment "SPW6: provided by signal_processor; overrides OP3"). OP4 says the trade_id is
  assigned via new_trade_id() inside place() and the DB row is created before any broker call (OP:21-23). OP9 says order_protocol is
  determined by intent, "INTRADAY" -> default_protocol (LIMIT_TRIPLE by default; overridable at construction), "Future: per-strategy
  config via scanner_configs" (OP:31-33). OP10 says sector is passed as None (OP:34); place() resolves a sector (section 4). The
  actual code for each is described in sections 3-5; the comparison is left to the AUDIT.
- P1-S027 HISTORICAL (intent source): OP-LM1 states a kill-switch last-mile check "Immediately before engine.execute()" that marks the
  trade FAILED, releases the reservation and raises OrderRejectedError("kill_switch_active_last_mile") (OP:38-41). OP-LM2 states every
  BrokerError and soft-failure path releases the reservation via _handle_placement_failure() (OP:42-44). OP-LM3 places empty
  broker_order_id validation in the protocol files (OP:45-52; P2's subject). OP-BL19a-d describe a 429-only retry loop around
  engine.execute with max rate_limit_backoff.max_placer_retries (default 3) (OP:88-113; P2's subject). OP-NS1-NS5 (two-phase
  LIMIT_TRIPLE, exits deferred to fill time; OP:115-160) and OP-AR1/AR2, OP-EF2a-d (OP:162-206) describe P2/P3/A11 subjects; pointers
  only. The docstring's "does NOT do" list (OP:208-213) includes "Does not send Telegram alerts"; send_alert_recorded is imported at
  OP:235 (its use in this range is recorded in section 4 where met).

### 2.2 Imports (OP:215-248)
- P1-S028 FACT: Imports used by the P1 range include: FundManager (capital.fund_manager, OP:226) and KillSwitch (OP:227) as types;
  RateLimitBackoffConfig, SmartTgtConfig (core.config_loader, OP:228); EventBus and event classes OrderFilled,
  OrderPartiallyTerminated, OrderStatusChanged, PositionClosed (OP:230); BrokerError, BrokerRateLimit429Error, BrokerTimeoutError,
  OrderRejectedError, SLUnplaceableError (OP:231); new_trade_id, truncate_tag_for_broker (core.ids, OP:232); now_ist (OP:236);
  EntryResult (orders.entry_engine, OP:237); FullEntryEngine (OP:238); OrderInsertSpec, OrderManager (OP:239); from
  orders.price_math: DEFAULT_TICK, EMERGENCY_EXIT_BUFFER_PCT, calc_tgt_price, marketable_limit_price, tier_slippage_tolerance_rs
  (OP:240-246); get_price_band (orders.slippage_recorder, OP:247); SmartTgtManager (OP:248); CostCalculator, OrderMonitor,
  determine_close_direction, ProductResolver (broker.*, OP:222-225); is_mis_block_rejection (OP:234); send_alert_recorded (OP:235).
  PRODUCT_TO_INTENT is imported mid-module from core.constants (OP:430).

### 2.3 resolve_slippage_fraction (OP:251-276)
- P1-S029 FACT: Inputs cfg, symbol, strategy, price_band; returns (fraction, source). Global = getattr(cfg, "max_slippage_fraction",
  0.22) (code fallback 0.22, OP:264). If cfg.overrides exists and overrides.enabled is truthy: by_symbol[symbol] wins
  ("symbol:<symbol>"), else by_strategy[strategy] ("strategy:<name>"), else by_price_band[price_band] ("band:<band>") (OP:265-275);
  otherwise (global, "global") (OP:276). No validation of the returned fraction's range or type in this function (none present);
  docstring says range rejection (0,1] happens at config load (OP:290, A02's subject). Empty symbol/strategy strings skip their level
  (OP:268, OP:271). Only caller: place() OP:990 (git grep; non-test).

### 2.4 validate_slippage_overrides (OP:279-322)
- P1-S030 FACT: Pure warning generator; returns a list of strings, never raises by design, never rejects (docstring OP:287-293). If
  overrides is None or not enabled -> []. Flags fractions < extreme_lo 0.05 or > extreme_hi 0.50 in by_price_band, by_strategy,
  by_symbol; by_symbol keys not in known_symbols; by_strategy keys not in known_strategies (OP:294-322). A non-numeric fraction would
  raise TypeError at the comparison (OP:303): no type guard. Callers: main.py:3220-3228 (startup, inside try/except that logs
  "slippage override validation skipped (non-fatal)") and core/config_auditor.py:568-569. Not called from place().

### 2.5 _compute_slippage_tolerance (OP:325-361)
- P1-S031 FACT: mode = getattr(cfg, "mode", "sl_fraction") (code fallback "sl_fraction", OP:345). sl_fraction: frac =
  fraction_override if not None else cfg.max_slippage_fraction (attribute access without fallback, OP:348-349); if sl_price is not
  None and > 0: sl_dist = |signal_price - sl_price|, tol = min(sl_dist*frac, cfg.absolute_cap_rs); else tol = cfg.absolute_cap_rs
  (OP:350-354). flat_tiers: tier_slippage_tolerance_rs(signal_price, tier_tuples, cfg.default_max_slippage_rs) (OP:355-356; helper
  in orders/price_math.py:60-76: first band with price < max_price after sorting, else default). pct: signal_price*max_pct/100
  (OP:357-358). Unknown mode: cfg.absolute_cap_rs (OP:359-360). Returns (min(tol, cfg.hard_max_slippage_rs), sl_dist) (OP:361).
- P1-S032 FACT (absent checks): no check that signal_price, frac, absolute_cap_rs or hard_max_slippage_rs are finite or positive; no
  check that sl_price lies on the protective side of signal_price (abs() is used, OP:351); an SL of 0 or None falls back to the
  absolute cap. The cfg attributes other than mode are read without getattr defaults, so a missing attribute raises AttributeError
  (whether config load guarantees them is A02's subject).

### 2.6 _slippage_decision (OP:364-390)
- P1-S033 FACT: Calls _compute_slippage_tolerance (OP:380-382). Abort reason if slip_rs > tol, formatted with SL distance and the
  slippage as a percentage of SL when sl_dist is truthy (OP:383-386). Else, if getattr(cfg, "also_apply_pct_check", True) (code
  fallback True) and mode != "pct" and slip_pct > max_pct: abort "slippage x% > flat limit y%" (OP:387-389). Else (None, tol,
  sl_dist) (OP:390). Comparison is strict ">" in both checks. Only caller: place() OP:1117.

### 2.7 Constants and taxonomy (OP:393-450)
- P1-S034 FACT: Leg constants ENTRY, SL, TGT, EOD and _VALID_LEGS (OP:407-411); _LEG_TO_EXIT_REASON SL->SL_HIT, TGT->TGT_HIT,
  EOD->EOD_SQUAREOFF (OP:415-419; used by the exit-fill handler OP:2299, A11 pointer); _PROTOCOL_TO_PRODUCT CO_PLUS_TGT->CO,
  LIMIT_TRIPLE->MIS (OP:425-428; used at OP:2328, exit side, A11 pointer); _TERMINAL_ORDER_STATUSES {COMPLETE, CANCELLED, FAILED,
  EXPIRED, REJECTED} (OP:435-437; used at OP:2699 target-retry and OP:4261, A11 pointers); _EXIT_RETRY_TTL_SEC 180.0 (OP:450, A11).
  None of these is read inside place() L871-1344 (git grep line list above).

### 2.8 _ExitRetryParams (OP:453-472) and _FillEntry (OP:479-536) — pointers only
- P1-S035 FACT (pointer, A11): _ExitRetryParams is a dataclass for exit orders awaiting a valid LTP (FIX-061), MAX_RETRIES 3,
  constructed at OP:3387. Not used by the entry path.
- P1-S036 FACT (pointer, P3): _FillEntry is the fill-map row keyed by internal_order_id, __slots__ trade_id, reservation_id, symbol,
  qty, leg, order_protocol, direction, side, sl_price, tgt_price, intent, tgt_risk_reward (OP:498-503); constructor raises ValueError
  for an invalid leg (OP:520-524); tgt_risk_reward default 0.0 with comment "0.0/falsy -> fill uses _rr_ratio fallback" (OP:518).
  P3 studies its population and use.

## 3. OrderPlacer construction and wiring

### 3.1 OrderPlacer.__init__ (OP:562-700)
- P1-S037 FACT: Required positional/keyword collaborators: entry_engine (FullEntryEngine), order_manager (OrderManager),
  fund_manager (FundManager), bus (EventBus), logger, order_monitor (OrderMonitor), cost_calculator (CostCalculator) (OP:564-570).
  No type or None check is made on any of them in __init__ (none present).
- P1-S038 FACT: Optional settings and code defaults (OP:571-595): rr_ratio 2.0; default_order_protocol "LIMIT_TRIPLE";
  kill_switch None; product_resolver None; smart_tgt_manager None; smart_tgt_config None; breakeven_manager None;
  rate_limit_backoff None (replaced by RateLimitBackoffConfig() defaults, OP:626-628); entry_gate_slippage_buffer 2.0;
  notifier None; mode "LIVE"; live_feed None; broker_adapter None; market_windows None; price_drift_threshold 0.005;
  max_entry_slippage_pct 1.0; slippage_control None; slippage_bands None (stored as list, OP:680); liquidity_check_enabled False;
  liquidity_max_spread_pct 0.5; liquidity_min_depth_qty 500; min_effective_rr 0.0; emergency_exit_buffer_pct
  EMERGENCY_EXIT_BUFFER_PCT (price_math); mis_blocklist None; sector_unknown_alert_pct 0.20.
- P1-S039 FACT: The only constructor validation: ValueError if smart_tgt_manager is given without smart_tgt_config (OP:597-603).
  No range check on rr_ratio, slippage settings, drift threshold, liquidity thresholds, min_effective_rr or sector_unknown_alert_pct;
  default_order_protocol is stored without checking it against the known protocols (OP:617).
- P1-S040 FACT: State created: effect-telemetry handles "order_placer" and "placer.emergency_exit" (OP:612-613);
  _instrument_cache = None until set_instrument_cache (OP:632, comment "None = no tick rounding"); sector data-quality counters
  (OP:640-643); _fill_map dict + threading.Lock (OP:646-647); _pending_exit_retry dict + lock, _ltp_callback_registered False
  (OP:650-653); _timeout_recovery_queue dict + lock (OP:658-659, comment: polled by order_reconciler, A12 pointer);
  _slippage_tier_tuples precomputed from slippage_control.tiers (OP:674-677). All in memory; none persisted.
- P1-S041 FACT: Event subscriptions made in the constructor: OrderFilled -> _on_order_filled (OP:693); OrderPartiallyTerminated ->
  _on_order_partially_terminated (OP:697); OrderStatusChanged -> _on_order_status_changed (OP:700). Handler behaviour is P3's.
- P1-S042 FACT: set_instrument_cache(cache) only assigns self._instrument_cache (OP:702-704); no validation.

### 3.2 main.py construction site (A01's file; call site only)
- P1-S043 FACT: The only non-test construction of OrderPlacer is main.py:3061-3087 (git grep; the other hit is the docstring example
  OP:548). Collaborators built immediately before it: CoPlusTgtProtocol(adapter, logger) main.py:3014-3017; LimitTripleProtocol(adapter,
  logger, sl_limit_offset_pct=system.capital.sl_limit_offset_pct) main.py:3018-3022; CncGttPlacer(...) main.py:3027-3036 and
  hydrate_from_store() main.py:3039; FullEntryEngine(co_protocol, limit_protocol, logger, cnc_gtt_placer) main.py:3040-3045;
  OrderManager(state_store=store, logger, bus) main.py:3046-3050; MisLearnedBlocklist(path data_store/mis_blocklist.json,
  ttl_days=system.mis_filter.ttl_days) main.py:3055-3059.
- P1-S044 FACT: Arguments passed at main.py:3061-3087: entry_engine=full_engine; order_manager; fund_manager; bus=event_bus;
  logger; order_monitor; cost_calculator; kill_switch; product_resolver; smart_tgt_manager=smart_tgt;
  smart_tgt_config=system.smart_tgt; rate_limit_backoff=broker_limits.rate_limit_backoff;
  entry_gate_slippage_buffer=system.entry_gate.slippage_buffer; max_entry_slippage_pct=system.entry_gate.max_entry_slippage_pct;
  slippage_control=system.entry_gate.slippage_control; slippage_bands=system.slippage_bands; notifier; mode=mode_label;
  live_feed; broker_adapter; market_windows; min_effective_rr=system.entry_gate.min_effective_rr;
  emergency_exit_buffer_pct=system.capital.emergency_exit_buffer_pct; mis_blocklist; sector_unknown_alert_pct=
  risk_cfg.sector_unknown_alert_pct. set_instrument_cache(instrument_cache) follows at main.py:3088.
- P1-S045 FACT: Not passed at main.py:3061-3087, so the code default applies: rr_ratio (2.0), default_order_protocol
  ("LIMIT_TRIPLE"), breakeven_manager (None), price_drift_threshold (0.005), liquidity_check_enabled (False),
  liquidity_max_spread_pct (0.5), liquidity_min_depth_qty (500).
- P1-S046 FACT: Configuration keys exist for four of these but have no reader that reaches OrderPlacer: entry_gate.
  liquidity_check_enabled (committed true, config/system_config.yaml:658; schema default True, core/config_loader.py:1807),
  entry_gate.max_spread_pct (committed 0.5, yaml:656; schema 0.5, config_loader:1805), entry_gate.min_depth_qty (committed 500,
  yaml:657; schema 500, config_loader:1806), risk.price_drift_threshold (committed 0.005, yaml:325; schema 0.005,
  config_loader:807). git grep for `.liquidity_check_enabled`, `.min_depth_qty`, `.price_drift_threshold` finds no non-test,
  non-dashboard reader; `.max_spread_pct` is read only as a strategy attribute in screening/secondary_screener.py:238/464 (A05/A06
  subject, different object). INTERPRETATION: code-effective liquidity check in place() is disabled (False) regardless of the
  committed true; code-effective drift threshold, spread and depth equal the committed values only because the code defaults
  coincide. Production-effective values: UNKNOWN / NOT ESTABLISHED.
- P1-S047 FACT: OrderPlacer is passed to SignalProcessor as the placer (the `self._placer` used at SP:1351, 2174, 2503); the
  placer-None branches (P1-S009) exist on the caller side. main.py:3955 calls order_placer.rehydrate_fill_map(store) (P3 pointer).
  The SignalProcessor construction argument was not traced in this part (A01/A06 call site).

### 3.3 What each None/default disables in place()
(Numbering note: written after section 4, so its statements are P1-S081 and P1-S082; numbers are unique, not in file order.)
- P1-S081 FACT: Effects inside place() OP:871-1344 of optional collaborators/settings: kill_switch None -> both last-mile checks
  skipped (OP:1050, OP:1335); market_windows None -> EOD cut-off skipped (OP:1076); broker_adapter None -> _fetch_ltp returns None
  (OP:4048-4049) so the slippage guard is skipped unless release_ltp is given (OP:1105-1109), the drift check is skipped (OP:1198) and
  the liquidity check is skipped (OP:1293); slippage_control None or not enabled -> no Phase 3a fraction (OP:984) and the legacy flat
  % guard is used (OP:1122-1129); slippage_bands empty -> band overrides never match (OP:678-680); instrument cache None -> sector
  "UNKNOWN" (OP:717-719); notifier None -> slippage and sector alerts not sent (OP:1170, OP:749); min_effective_rr 0.0 (constructor
  default) -> R:R gate skipped (OP:938); liquidity_check_enabled False -> liquidity body skipped (OP:4075); mode other than "LIVE"
  -> liquidity check skipped (OP:1293). product_resolver, smart_tgt_manager/config, breakeven_manager, live_feed, cost_calculator,
  mis_blocklist and emergency_exit_buffer_pct are not read in OP:871-1344 (P2/P3/A11 pointers).
- P1-S082 FACT (baseline wiring): main.py passes kill_switch, market_windows, broker_adapter, slippage_control, slippage_bands,
  notifier, min_effective_rr and instrument cache (P1-S044); it does not pass liquidity_check_enabled (P1-S045). INTERPRETATION:
  at the baseline wiring, of the checks above only the liquidity check is disabled by construction; the others' runtime
  enablement depends on configuration values whose production state is UNKNOWN / NOT ESTABLISHED.

## 4. OrderPlacer.place() before submission (OP:871-1344)

Sub-sections follow code order. "Caller releases" refers to the caller-side reservation release of P1-S014 / P1-S020 / P1-S024.

### 4.1 Signature, telemetry, input validation present and absent (OP:871-904)
- P1-S048 FACT: Signature per P1-S004. First statement: self._fx_place.inc() (OP:904), counted "at dispatch" (comment OP:901-903).
- P1-S049 FACT (absent checks): place() performs no validation of its inputs before acting: no check that qty > 0 or is an int; that
  entry_price, sl_price, tgt_price are finite and > 0; that side is "BUY" or "SELL" (any value other than "BUY" is treated as SELL at
  OP:908-913 and as SHORT at OP:964); that sl_price is on the protective side of entry_price; that tgt_price is on the profit side;
  that intent is a known intent; that reservation_id is non-empty or refers to a live reservation; that signal_id is non-empty or has not
  already produced a trade (no duplicate/already-processed check inside place()); that entry_order_type is "LIMIT" or "MARKET"; or
  that the signal is fresh (no age/staleness check in place()). Duplicate and staleness protection, where it exists, is on the
  caller side or elsewhere (A06/A07 subjects). The only value checks before create_trade are the R:R gate (4.3) and, implicitly,
  arithmetic that would raise on wrong types.

### 4.2 FIX-025 gate slippage protection (OP:905-926)
- P1-S050 FACT: requested_entry = entry_price (OP:906). Only if release_ltp is not None (route 2 only, P1-S025): BUY ->
  entry_price = min(entry_price + self._entry_gate_slippage_buffer, release_ltp); else -> max(entry_price - buffer, release_ltp)
  (OP:907-914); INFO log order_placer.slippage_protection with requested_entry, release_ltp, adjusted_limit, buffer (OP:915-926).
  Buffer source: system.entry_gate.slippage_buffer (main.py:3074); code default 2.0 (OP:579). The buffer is in rupees (added to a
  price). No check that release_ltp > 0. INTERPRETATION: a BUY whose release_ltp is below entry_price is lowered to release_ltp; a
  BUY whose release_ltp is above entry_price+buffer is capped at entry_price+buffer.
- P1-S051 FACT: Tick snapping is not done in place(): the comment at OP:928-931 states entry/SL/TGT snapping moved on 23-Jun to the
  adapter chokepoint zerodha_adapter._snap_order_to_tick and the old IC8 _round_to_tick was removed. No rounding call exists between
  OP:905 and OP:1345 (the only _tick_for call is OP:3902, exit side). The constructor comment "None = no tick rounding" (OP:631-632)
  and set_instrument_cache's docstring "IC8 tick-size rounding" (OP:703) and main.py:3088 comment "IC8: tick rounding" remain;
  in place() the instrument cache is used only for the sector lookup (4.8). The adapter snap is A04's.

### 4.3 Target fallback and FIX-136 R:R gate (OP:933-958)
- P1-S052 FACT: If tgt_price is None, tgt_price = self._compute_tgt(side, entry_price, sl_price) = calc_tgt_price(side, entry, sl,
  self._rr_ratio) (OP:934-935, OP:4387-4389; rr_ratio 2.0 code default, not wired: P1-S045). Routes 1 and 3 always pass a float from
  _derive_target, which either returns a float or raises _PipelineReject (SP:1901-1955); route 2 passes entry.tgt_price from the
  WatchEntry (A07). INTERPRETATION: the internal fallback is reachable only if a WatchEntry carries tgt_price None.
- P1-S053 FACT: R:R gate runs only if self._min_effective_rr > 0 and entry_price != sl_price (OP:938). sl_dist = |entry - sl|;
  reward_dist = tgt - entry (BUY) or entry - tgt (other); effective_rr = reward/sl_dist (0.0 if sl_dist <= 0) (OP:939-944). If
  effective_rr < min_effective_rr: WARNING order_placer.rr_gate_failed and raise OrderRejectedError("RR_GATE_FAILED: ...",
  trade_id="", ...) (OP:945-958). min_effective_rr source: system.entry_gate.min_effective_rr (main.py:3083; committed 1.0,
  yaml:659; schema default 1.0, config_loader:1808; constructor default 0.0, OP:592).
- P1-S054 FACT: The R:R gate raises before create_trade and without calling _handle_placement_failure: no trade row, no reservation
  release by place(); the caller's generic Exception handler releases the reservation and marks the signal PLACEMENT_FAILED
  (P1-S014). The gate uses entry_price after the FIX-025 adjustment and before the drift adjustment (4.14); it is not re-run after
  OP:1261. With entry_price == sl_price the gate is skipped (OP:938).

### 4.4 Protocol choice (OP:960-961) — pointer to P2 for the engine branch
- P1-S055 FACT: order_protocol = self._default_protocol (OP:961). No per-call, per-strategy or per-intent selection is made in
  place(); `intent` and `strategy` are not consulted for the protocol. With main.py not passing default_order_protocol
  (P1-S045), the code-effective value is "LIMIT_TRIPLE". The docstring OP9 (P1-S026) describes selection "determined by intent".
  How FullEntryEngine uses order_protocol and entry_order_type is P2's subject.

### 4.5 Trade fields and margin (OP:963-973) — A09 call site
- P1-S056 FACT: direction = "LONG" if side == "BUY" else "SHORT" (OP:964); risk_amount = |entry - sl| * qty (OP:965);
  margin_reserved = self._fm.required_margin(qty=qty, price=entry_price, intent=intent) (OP:971-973; FundManager.required_margin
  at capital/fund_manager.py:497, A09). The returned float is used only as trade-row metadata (margin_reserved column) and is not
  compared with the reservation's amount; no reconciliation of the reservation with qty/entry here. If required_margin raises,
  the exception propagates before create_trade (no try), and the caller releases the reservation.

### 4.6 Phase 3a slippage fraction resolution (OP:975-991)
- P1-S057 FACT: Only when slippage_control is not None, enabled is truthy (getattr fallback False) and mode == "sl_fraction":
  band price = signal_trigger_price if truthy and > 0 else entry_price; _band0 = get_price_band(band price, self._slippage_bands)
  (orders/slippage_recorder.py:76-92: "LO-HI" HI-exclusive or "N+" labels; None if no match or bands empty); (_tol_fraction,
  _tol_source) = resolve_slippage_fraction(cfg, symbol, strategy, _band0) (OP:983-991). Otherwise both stay None (OP:981-982).
  Values are recorded on the trade row (4.7) and reused by the slippage guard (4.13).

### 4.7 create_trade (OP:993-1015) — P2 studies OrderManager internals
- P1-S058 FACT: trade_id = self._om.create_trade(signal_id, symbol, direction, strategy, sector=self._resolve_trade_sector(symbol),
  qty, entry_target_price=entry_price, sl_initial=sl_price, tgt_initial=tgt_price, order_protocol, margin_reserved, risk_amount,
  reservation_id, mode=self._mode, tolerance_fraction_used=_tol_fraction, tolerance_source=_tol_source, sizing_breakdown,
  tgt_risk_reward_applied=tgt_risk_reward) (OP:996-1015). Call site facts from orders/order_manager.py:175-209: keyword-only;
  trade_id generated inside create_trade via new_trade_id() (OM:208), not in place() as OP4 says; INSERT with status 'PENDING_FILL',
  entry_mode 'FULL', qty_filled 0 inside self._store.transaction(); logs trade_created and returns the trade_id string (OM:263-270).
- P1-S059 FACT: create_trade is not inside a try in place(). If it raises, no _handle_placement_failure runs, no trade row exists,
  and the exception reaches the caller, which releases the reservation and marks the signal PLACEMENT_FAILED (P1-S014).
- P1-S060 FACT: Trade row values are frozen at this point: entry_target_price is the entry after FIX-025 adjustment but before the
  drift adjustment (4.14); margin_reserved is computed on that entry (4.5). No later statement in OP:1016-1344 updates the trade
  row's entry_target_price, sl_initial, tgt_initial or margin_reserved (only status updates via update_trade_status and
  _handle_placement_failure).

### 4.8 Sector resolution (OP:710-755)
- P1-S061 FACT: _resolve_trade_sector(symbol): "UNKNOWN" by default; if _instrument_cache set, ic.sector(symbol) is used when it is
  a non-empty str; any exception is logged WARNING order_placer.sector_lookup_failed and degrades to "UNKNOWN" (OP:717-726); calls
  _track_sector_dq(sector == "UNKNOWN") and returns (OP:727-728). It never raises (docstring OP:714-716).
- P1-S062 FACT: _track_sector_dq increments session counters; once total >= _SECTOR_DQ_MIN_SAMPLE (10, OP:708) and
  unknown/total > sector_unknown_alert_pct, it fires one WARNING log and a notifier.send(severity "WARNING", title "[<mode>]
  Sector data-quality: high UNKNOWN rate") once per process, swallowing notifier exceptions (OP:730-755). Counters are in memory
  and reset on restart (comment OP:636-639). Threshold source: risk_cfg.sector_unknown_alert_pct (main.py:3086). The counters are
  updated without a lock (none present) from whichever thread calls place().

### 4.9 link_signal_trade (OP:1017-1037)
- P1-S063 FACT: self._om.link_signal_trade(signal_id, trade_id) (OP:1028): UPDATE signals SET trade_id WHERE signal_id inside a
  transaction (OM:718-723). The UPDATE's affected-row count is not checked (no check present at OM:718-723 or OP:1028); a missing
  signals row would not raise. On any exception: _handle_placement_failure(trade_id, reservation_id, signal_id, exc,
  broker_order_ids=()) with default final_status "FAILED" (OP:1029-1033), then raise OrderRejectedError("link_signal_trade failed:
  ...") from exc (OP:1034-1037). Ordering: create_trade -> link_signal_trade -> log order_placer.place_start (OP:1039-1047).

### 4.10 OP-LM1 last-mile kill-switch check (OP:1049-1058) — A13 owns the kill switch
- P1-S064 FACT: If self._kill_switch is not None and is_active("entry") (True for SOFT_KILL or HARD_KILL, capital/kill_switch.py:510-516):
  OrderRejectedError("kill_switch_active_last_mile"); _handle_placement_failure(trade_id, reservation_id, signal_id, ks_exc,
  symbol=symbol) (final_status default "FAILED"); raise (OP:1050-1058). With kill_switch None the check is skipped (constructor
  comment "OP-LM1: may be None (disabled)", OP:618; main.py passes kill_switch, P1-S044).

### 4.11 PENDING transition (OP:1060-1071)
- P1-S065 FACT: self._om.update_trade_status(trade_id, "PENDING") (OP:1065; UPDATE trades SET status, updated_at, OM:709-716, no
  affected-row or prior-state check visible there). Any exception is logged WARNING order_placer.pending_status_update_failed and
  placement continues ("Non-fatal", OP:1066-1071). INTERPRETATION: if this write fails, the trade row stays PENDING_FILL while
  placement proceeds. The comment ties the PENDING state to OrderMonitor recognising an instant fill before track() (FIX-071 Part A,
  OP:1061-1063); that mechanism is A04's/P3's.

### 4.12 FIX-073 EOD entry cut-off (OP:1073-1097)
- P1-S066 FACT: Only if self._market_windows is not None: if market_windows.is_past_eod_entry_cutoff(now_ist()) ->
  OrderRejectedError("order rejected: past EOD entry cutoff HH:MM"), WARNING order_placer.rejected_past_eod_cutoff,
  _handle_placement_failure(..., final_status="REJECTED", symbol=symbol), raise (OP:1076-1097). is_past_eod_entry_cutoff returns
  True on a trading holiday, else now.time() >= eod_entry_cutoff_t (core/market_windows.py:177-190; docstring default 15:15,
  configurable via trading_hours.eod_entry_cutoff; MarketWindows is not an A10 file). main.py passes market_windows (P1-S044).

### 4.13 FIX-128 / Phase 3a slippage guard (OP:1099-1192)
- P1-S067 FACT: Runs only if signal_trigger_price is not None and > 0 (OP:1103). LTP = release_ltp if not None (route 2), else
  self._fetch_ltp(symbol) (OP:1104-1108). If the LTP is None the guard is skipped silently (no log in this branch; _fetch_ltp logs at
  DEBUG on exception, OP:4058-4063) (OP:1109). All three routes pass signal_trigger_price (P1-S007, S019, S023).
- P1-S068 FACT: _slip_rs = |LTP - signal_trigger_price|; _slip_pct = _slip_rs / trigger * 100 (OP:1110-1111). If slippage_control
  is not None and enabled: _slippage_decision(cfg, signal_trigger_price, sl_price, _slip_rs, _slip_pct, tier tuples,
  max_entry_slippage_pct, fraction_override=_tol_fraction) (OP:1112-1121); else the legacy flat % check: abort if _slip_pct >
  max_entry_slippage_pct (OP:1122-1129). The direction of the move is not considered (absolute value): a favourable move is treated
  the same as an adverse one. The tolerance basis is signal_trigger_price vs sl_price, where sl_price may already be re-anchored to a
  fresh LTP on route 1 (P1-S007) while signal_trigger_price is the original trigger.
- P1-S069 FACT: An INFO log order_placer.entry_slippage_observed is always written when an LTP was obtained (OP:1134-1149). On abort:
  OrderRejectedError("slippage_exceeded: ..."), WARNING order_placer.slippage_guard_exceeded, notifier.send WARNING
  "[<mode>] SLIPPAGE GUARD — <symbol>" (exceptions logged, OP:1170-1185), _handle_placement_failure(..., final_status="REJECTED",
  symbol=symbol, suppress_alert=True), raise (OP:1150-1192).
- P1-S070 FACT (_fetch_ltp, OP:4036-4064): returns None if no adapter; calls self._adapter.get_quote_raw([f"NSE:{symbol}"]) (A04
  adapter; exchange hard-coded "NSE"); returns float(last_price) if > 0, else None; any exception -> DEBUG log, None. No staleness
  check on the quote (no timestamp read).

### 4.14 FIX-075 price-drift check and top_up_reservation (OP:1194-1289) — A09 owns the method
- P1-S071 FACT: original_entry_price = entry_price (OP:1197). Only if self._adapter is not None (OP:1198): a second, separate
  _fetch_ltp call (OP:1202; the slippage guard's LTP is not reused). If LTP not None and original_entry_price truthy: drift_pct =
  |LTP - original| / original (OP:1203-1204); threshold self._price_drift_threshold (0.005 code default; not wired, P1-S045-S046)
  (OP:1207). If drift_pct > threshold: INFO order_placer.price_drift_detected; original_margin = _fm.required_margin(qty, original,
  intent); new_margin = _fm.required_margin(qty, LTP, intent); additional_margin = new - original (OP:1209-1226).
- P1-S072 FACT: If additional_margin > 0: top_up_result = self._fm.top_up_reservation(reservation_id=reservation_id,
  additional_margin=additional_margin, reason="price drift x% -> Rs y") (OP:1228-1234; method capital/fund_manager.py:781, returns
  ReservationResult, A09). If not top_up_result.success: OrderRejectedError("price drift ... insufficient capital available"),
  WARNING order_placer.rejected_price_drift (with reason_if_failed), _handle_placement_failure(..., final_status=
  "REJECTED_PRICE_DRIFT") without symbol (so symbol stays the default "") , raise (OP:1236-1258). If success: entry_price =
  current_ltp and INFO order_placer.price_drift_top_up_success (OP:1260-1271). If additional_margin <= 0 (LTP below the original
  price for any side, since margin is computed on price*qty), entry_price is unchanged (comment OP:1272).
- P1-S073 FACT (exceptions): OrderRejectedError inside the try is re-raised (OP:1274-1276); any other exception (quote failure,
  required_margin or top_up_reservation raising) is logged WARNING order_placer.price_drift_check_failed "proceeding with original
  price" and placement continues (OP:1277-1289). INTERPRETATION: if top_up_reservation raises after partially changing state, place()
  continues with the original price; the reservation's state in that case is A09's subject.
- P1-S074 FACT (what is not recomputed after the drift adjustment): when entry_price is moved to current_ltp (OP:1261), sl_price,
  tgt_price, qty, risk_amount, the R:R gate (4.3) and the trade row (P1-S060) are not recomputed or updated in OP:1262-1344. The new
  entry_price is the LTP itself (not a re-derived limit with offset). For route 3 (entry_order_type "MARKET") the same replacement
  applies to the value passed as entry_price.

### 4.15 FIX-134 liquidity check (OP:1291-1305; body OP:4066-4151)
- P1-S075 FACT: Called only if self._mode == "LIVE" and self._adapter is not None (OP:1293); mode is mode_label =
  str(args.mode or "live").upper() (main.py:2241/2645). _check_liquidity returns (True, "") immediately when
  self._liquidity_check_enabled is False (OP:4075-4076); with main.py not passing it (P1-S045) the code-effective value is False,
  so the body below is not reached at the baseline wiring.
- P1-S076 FACT (body as written): get_quote_raw([NSE:<symbol>]); missing quote/key, LTP <= 0, or best bid/ask <= 0 -> (True, "");
  spread_pct = (best_ask - best_bid)/LTP*100 > max_spread_pct -> WARNING log, notifier "LOW LIQUIDITY", (False, reason); top-of-book
  depth on the opposite side (sell for BUY, buy for SELL) < min_depth_qty -> WARNING, notifier, (False, reason); any exception ->
  DEBUG log, (True, "") (OP:4066-4151). Depth check compares with min_depth_qty, not with the order qty.
- P1-S077 FACT: On (False, reason): OrderRejectedError("insufficient_liquidity: ..."); _handle_placement_failure(...,
  final_status="CANCELLED", symbol=symbol); raise (OP:1295-1305).

### 4.16 A-3 pre-submit kill-switch re-check (OP:1307-1344)
- P1-S078 FACT: max_429_retries = self._rl_backoff.max_placer_retries (OP:1316; config broker_limits.rate_limit_backoff via
  main.py:3073; RateLimitBackoffConfig() defaults if None). Loop `for attempt in range(max_429_retries + 1)` (OP:1319). At the top
  of every iteration, before the try: if kill_switch not None and is_active("entry") -> OrderRejectedError(
  "kill_switch_active_last_mile_presubmit"); _handle_placement_failure(..., symbol=symbol) (final "FAILED"); raise (OP:1335-1343).
  The comment explains it is placed after the network I/O (_fetch_ltp, drift re-quote, liquidity) and inside the loop so a kill
  arriving during a 429 backoff is caught (OP:1320-1334). The loop body from OP:1344 (try / engine.execute / retries) is P2's.

### 4.17 _handle_placement_failure calls in OP:871-1344 (reason codes; method body is P2's)
- P1-S079 FACT: Seven calls in this range: (1) OP:1030 link_signal_trade failure, final "FAILED", broker_order_ids=(), symbol not
  passed; (2) OP:1055 OP-LM1 kill switch, "FAILED", symbol; (3) OP:1092 EOD cut-off, "REJECTED", symbol; (4) OP:1186 slippage,
  "REJECTED", symbol, suppress_alert=True; (5) OP:1254 price drift, "REJECTED_PRICE_DRIFT", symbol not passed; (6) OP:1300
  liquidity, "CANCELLED", symbol; (7) OP:1340 pre-submit kill switch, "FAILED", symbol. Signature: (trade_id, reservation_id,
  signal_id, exc, broker_order_ids=(), final_status="FAILED", symbol="", suppress_alert=False) (OP:4391-4400); docstring: cancel
  live broker orders, mark trade final_status, release capital reservation (OP:4402-4404). The schema's trades.status CHECK list
  (core/schema.sql:151-160, A03) names PENDING, PENDING_FILL, OPEN, PARTIAL, EXITING, CLOSED, CLOSED_MANUAL, CANCELLED, FAILED,
  UNKNOWN_IN_FLIGHT and a comment says REJECTED* is allowed via GLOB (the GLOB clause lies beyond the lines read).
- P1-S080 FACT: Every one of the seven calls is followed by a raise of an OrderRejectedError (a BrokerError subclass). At the callers
  this reaches the BrokerError branch (record_api_failure on the kill switch, then re-raise) and the outer handler, which marks the
  signal PLACEMENT_FAILED and releases the reservation if the caller still holds the id (P1-S013, P1-S014, P1-S020, P1-S024). The
  callers do not distinguish placer-side declines (kill switch, EOD, slippage, drift, liquidity, R:R) from broker failures: all are
  recorded as kill-switch API failures and PLACEMENT_FAILED signals. INTERPRETATION: whether the release inside
  _handle_placement_failure plus the caller's release produce a double release, and what FundManager.release does with an already
  released id, are for P2 (method body) and A09 (release semantics).

## 5. Values handed to self._engine.execute (OP:1345-1356)

- P1-S083 FACT: The call is self._engine.execute(symbol=symbol, side=side, qty=qty, entry_price=entry_price, sl_price=sl_price,
  tgt_price=tgt_price, intent=intent, trade_id=trade_id, order_protocol=order_protocol, entry_order_type=entry_order_type)
  (OP:1345-1356), keyword arguments, ten fields. self._engine is the FullEntryEngine passed as entry_engine (main.py:3062, 3040-3045).
- P1-S084 FACT (field sources and transformations on the A10 side):
  (1) symbol — caller value, unchanged.
  (2) side — caller value, unchanged (string; not validated, P1-S049).
  (3) qty — caller's sizing.qty (A09), unchanged; not re-sized after the drift adjustment.
  (4) entry_price — caller's entry_price, then (a) route 2 only: FIX-025 min/max with release_ltp +/- buffer (P1-S050), then (b) if
      drift > threshold and the top-up succeeded: replaced by the current LTP (P1-S072). No rounding or tick snap in place()
      (P1-S051); snapping is at the adapter (A04).
  (5) sl_price — caller's value, unchanged in place().
  (6) tgt_price — caller's value, or _compute_tgt(side, entry_price, sl_price) with rr_ratio 2.0 if None (P1-S052); computed on the
      entry before any drift adjustment.
  (7) intent — caller's strategy_obj.intent, unchanged.
  (8) trade_id — returned by OrderManager.create_trade (P1-S058).
  (9) order_protocol — self._default_protocol, code-effective "LIMIT_TRIPLE" (P1-S055).
  (10) entry_order_type — caller value: "MARKET" on route 3, default "LIMIT" on routes 1 and 2 (P1-S025).
- P1-S085 FACT (not passed to the engine): signal_id, reservation_id, strategy, signal_trigger_price, release_ltp, sizing_breakdown,
  tgt_risk_reward, requested_entry, margin_reserved, the slippage tolerance values and the sector. FullEntryEngine.execute also
  accepts tag: str = "" (orders/full_entry_engine.py:83), which place() does not pass; the CO protocol builds the order tag as
  truncate_tag_for_broker(tag or trade_id) (orders/order_protocol_co.py:115, 196), and the reconciler expects
  truncate_tag_for_broker(trade_id) (orders/order_reconciler.py:223, 238). The LIMIT protocol's tag construction and the engine's
  handling are P2's subject. INTERPRETATION: the broker tag derives from trade_id, not from signal_id.
- P1-S086 FACT: State existing at the moment of the first execute call: trade row inserted (status PENDING_FILL, then PENDING if the
  OP:1065 write succeeded); signals.trade_id linked; reservation held (and possibly topped up); no orders rows; nothing in _fill_map
  for this trade; no broker call made by place() other than quote reads via get_quote_raw (OP:1108, 1202, 4079). Persistence of
  entry orders (_persist_entry_orders), _fill_map population and track() follow execute and are P2/P3 subjects.

## 6. Configuration keys read in this range

Columns: key | reader (file:line) | code default/fallback in the A10 code | schema default (A02) | committed value. Production
values are UNKNOWN / NOT ESTABLISHED for every key. A02 owns the definitions; this is the consumer side only.

### 6.1 system_config.yaml keys reaching OrderPlacer (via main.py:3061-3087)
- P1-S087 FACT: entry_gate.slippage_buffer | main.py:3074 -> OP:630, used OP:910/913 | constructor 2.0 (OP:579) | required, no
  default (core/config_loader.py:1803) | 2.0 (yaml:649).
- P1-S088 FACT: entry_gate.max_entry_slippage_pct | main.py:3075 -> OP:670, used OP:1119, 1124-1128 | 1.0 (OP:586) | 1.0
  (config_loader:1804) | 1.0 (yaml:655).
- P1-S089 FACT: entry_gate.min_effective_rr | main.py:3083 -> OP:685, used OP:938-945 | 0.0 (OP:592) | 1.0 (config_loader:1808)
  | 1.0 (yaml:659).
- P1-S090 FACT: entry_gate.slippage_control.* | main.py:3076 -> OP:673-677, used OP:984-991, 1112-1121 | absent object -> legacy
  flat % guard; getattr fallbacks enabled False (OP:984, 1113), mode "sl_fraction" (OP:345) or "" (OP:985), max_slippage_fraction
  0.22 (OP:264, resolve only), also_apply_pct_check True (OP:387); other sub-keys read without fallback (OP:349, 352, 354, 356,
  360, 361) | schema (config_loader:1765-1775): enabled False, mode "sl_fraction" (validated to sl_fraction|flat_tiers|pct,
  config_loader:1778-1784), max_slippage_fraction 0.22, absolute_cap_rs 5.0, tiers [], default_max_slippage_rs 2.0,
  also_apply_pct_check True, hard_max_slippage_rs 10.0 | committed (yaml:668-706): enabled true, mode sl_fraction,
  max_slippage_fraction 0.22, absolute_cap_rs 5.00, hard_max_slippage_rs 10.0, also_apply_pct_check true,
  default_max_slippage_rs 2.00, four tiers (100/1.00, 200/1.25, 500/2.00, 999999/3.00), overrides.enabled true with by_price_band,
  by_strategy and by_symbol all {} (empty).
- P1-S091 FACT: slippage_bands | main.py:3077 -> OP:680, used OP:989 | [] (OP:680) | list field (config_loader:2027; default not
  read) | ["0-100","100-200","200-300","300-500","500-1000","1000+"] (yaml:712-718). INTERPRETATION: with the committed empty override
  maps, resolve_slippage_fraction returns (0.22, "global") for every entry at the committed configuration.
- P1-S092 FACT: broker_limits rate_limit_backoff.max_placer_retries | main.py:3073 -> OP:626-628, used OP:1316 |
  RateLimitBackoffConfig() default if None | 3 (config_loader:2205) | 3 (config/broker_limits.yaml:38).
- P1-S093 FACT: risk.sector_unknown_alert_pct | main.py:3086 -> OP:640, used OP:740 | 0.20 (OP:595) | 0.20 (config_loader:816) |
  0.20 (yaml:323).
- P1-S094 FACT: Keys defined in configuration but with no reader reaching OrderPlacer (P1-S046): entry_gate.liquidity_check_enabled
  (committed true; code-effective False), entry_gate.max_spread_pct (0.5; code 0.5), entry_gate.min_depth_qty (500; code 500),
  risk.price_drift_threshold (0.005; code 0.005).
- P1-S095 FACT: Other keys passed to OrderPlacer but not read in OP:871-1344 (pointers): system.smart_tgt (main.py:3072; P3/A11),
  system.capital.emergency_exit_buffer_pct (main.py:3084; committed 0.01 yaml:206; A11), system.mis_filter.ttl_days (blocklist,
  main.py:3057; P2), system.capital.sl_limit_offset_pct (LimitTripleProtocol, main.py:3021; P2/A11).
- P1-S096 FACT: Constructor parameters with no configuration source at all: rr_ratio (2.0), default_order_protocol ("LIMIT_TRIPLE"),
  breakeven_manager (None) (P1-S045).
- P1-S097 FACT: system.portfolio_allocator.allocator_mode (main.py:3632-3633; committed "shadow", yaml:565) and
  wait_for_retest_enabled (committed false, yaml:529) decide whether routes via admit_prepared and continue_from_retest are live
  (P1-S006, P1-S021); readers are in main.py/A06 files.

### 6.2 Strategy YAML fields feeding place() (read by the caller, A06 file)
- P1-S098 FACT: Fields read at the call sites and passed into place(): intent (SP:1453, 2257, 2556), direction -> side (SP:1034-1035,
  2104 from WatchEntry.direction, 2435 from parked.direction), tgt_risk_reward via getattr default None (SP:1459, 2265, 2560), and
  through _derive_target: tgt_method, tgt_pct, tgt_risk_reward, direction (SP:1910-1946). pullback_wait_enabled decides the M-S1
  re-anchor (SP:1082). place() itself reads no strategy object.
- P1-S099 FACT: strategy field order_protocol: required str in strategies/schema.py:60, validated to CO_PLUS_TGT or LIMIT_TRIPLE
  (schema.py:161-166). Committed values: 13 of the 16 files in config/strategies/ say "CO_PLUS_TGT" (for example
  first_pullback_long.yaml:11, gap_fade_long.yaml:12, gap_go_long.yaml:12); 3 say "LIMIT_TRIPLE" (positional_momentum_long.yaml:12,
  positional_sector_rotation.yaml:12, positional_swing_long.yaml:12). No call site passes it into place() (P1-S025), and place() uses
  self._default_protocol (P1-S055). git grep for `.order_protocol` / "order_protocol" in non-test, non-dashboard Python finds only
  trade-row, fill-map and result uses, no strategy-attribute reader. Which strategies are enabled in production: UNKNOWN / NOT
  ESTABLISHED (A02/A06 subject).

## 7. Inherited items (A10-side facts in P1 scope)

Rules: each item keeps its original owner, ID, classification, status and treatment (direction Revision 1, section 5). Nothing below
reclassifies or reopens an item; it lists only the A10-side facts this part established, by statement number. Item subjects were taken
from the one-line findings of doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/AUDIT_FINDINGS_REGISTER_2026-11-06.md and, for items not entered
there (MATCH items and records observations), from the item rows of the owning AUDIT at algocore_system ac94171. P5 makes the complete map.

### 7.1 Additional statements made for the inherited items
- P1-S100 FACT: place() can call adapter.get_quote_raw up to three times before submission: OP:1108 (via _fetch_ltp, only when
  release_ltp is None and signal_trigger_price > 0), OP:1202 (via _fetch_ltp, when the adapter is set) and OP:4078 (_check_liquidity,
  only when liquidity_check_enabled; code-effective False, P1-S075). Each site builds the key f"NSE:{symbol}" itself (OP:4051, 4054,
  4078, 4081); there is no shared key helper in this range. The rate-limit bucket that get_quote_raw consumes is A04's subject.
- P1-S101 FACT: _fetch_ltp returns `ltp if ltp > 0 else None` (OP:4058) after float(last_price or 0). INTERPRETATION (Python
  semantics): a NaN LTP fails `> 0` and becomes None (guard skipped); +infinity passes and would be used by the slippage guard and the
  drift check; a non-numeric value raises inside the try and becomes None.
- P1-S102 FACT (units of the settings consumed in this range): max_entry_slippage_pct is used as a percentage (divided by 100 at
  OP:1124; compared with a percentage at OP:1111/1128); liquidity_max_spread_pct is compared with a percentage (OP:4097-4098);
  price_drift_threshold is a fraction (OP:1204, 1209); sector_unknown_alert_pct is a fraction (OP:740; shown *100 at OP:744);
  slippage_control.max_slippage_fraction is a fraction of the SL distance (OP:352).
- P1-S103 FACT: The FIX-069 comment says "Max 3 retries (45s total, 15s each)" (SP:1489) and the dict comment says the reconciler will
  retry (SP:1521); the code re-queues immediately with self._queue.put(signal_dict, timeout=1.0) (SP:1520); no delay or reconciler call
  exists in this branch.
- P1-S104 FACT: On all three routes, the PROCESSED status, the processed/placed stats and the SNR observer (_sr_observe) are reached
  only after a normal return from place(); the BrokerTimeoutError branch returns before them (route 1 SP:1464-1484 vs SP:1543-1561;
  route 2 SP:2269-2282 vs SP:2290-2307; route 3 SP:2565-2577 vs SP:2583-2592).

### 7.2 Items with A10-side facts in P1 scope (ID -> statements; A10 side only)
- P1-S105 FACT (mapping list; each line is an index, the facts are in the cited statements):
  A02 K-08 (A10 part: risk.price_drift_threshold not passed) -> P1-S045, S046, S071, S094.
  A02 K-21 (_pct units) -> P1-S102.
  A02 K-29 (liquidity check configured on, never runs) -> P1-S045, S046, S075, S082, S094.
  A02 T-14 (strategy fields configured and unread; order_protocol) -> P1-S055, S099.
  A02 V-07 (override-symbol checks) -> P1-S030 (main.py passes known_symbols; config_auditor caller not traced here).
  A02 V-31 (MATCH; the auditor reuses A10's validator) -> P1-S030.
  A02 L-44 (MATCH; models from code defaults, incl. OP:626-628) -> P1-S038, S092.
  A02 L-14 (mapping fields accept any keys; consumer side) -> P1-S029, S030, S090.
  A04 OA-01 (plain BrokerError instead of BrokerTimeoutError) -> caller side: P1-S011, S013, S020, S024 (a plain BrokerError takes the
    PLACEMENT_FAILED-and-release branch, not the TIMEOUT branch).
  A04 CS-03 (callers answer adapter exception classes differently) -> P1-S011, S012, S013, S020, S024, S025(d).
  A04 CS-05 (entry handles only BrokerError subclasses) -> caller side: P1-S003, S013, S014 (non-Broker exceptions such as
    RateLimitAbortedError reach the generic handler); the placer-side loop is P2's.
  A04 CS-08 (reconciler built without the placer; in-flight recovery never runs) -> caller-side reliance on that recovery:
    P1-S011, S020, S024 (the TIMEOUT branch hands the reservation to the recovery without releasing it).
  A04 CS-11 (two routes to the adapter) -> P1-S044 (broker_adapter passed directly), S070, S100.
  A04 RD-01 (get_quote_raw and the rate-limit bucket) -> P1-S070, S100.
  A04 RD-34 (MATCH; get_quote_raw raw contract) -> P1-S070, S076.
  A04 RL-02 (limiter outcomes at the breakers) -> caller-side record_api_failure calls: P1-S011, S012, S013, S020, S024, S080.
  A04 OA-37 (MATCH; adapter snap rules) -> P1-S051, S084 (A10 passes unsnapped prices).
  A04 CG-26 (MATCH; entry_gate settings in main.py) -> P1-S044, S087-S091.
  A05 XC-04 (NSE:<symbol> keys built at several sites) -> P1-S070, S100.
  A05 IN-09 (cache-miss handling differs by consumer) -> P1-S061 (sector "UNKNOWN").
  A06 EV-05 (two release calls for one reservation) -> P1-S014, S054, S059, S080.
  A06 EV-12 (MATCH; client-side limit re-queued, broker 429 terminal) -> P1-S012, S013.
  A06 EV-18 (MATCH; FCFS status sequence) -> P1-S009, S010, S011, S014.
  A06 EV-02 (status writes that misdescribe the signal) -> P1-S010, S014, S080.
  A06 PQ-04 (FIX-069 re-queues at once) -> P1-S012, S103.
  A06 ET-01 (entry counted at the throttle admit before place()) -> P1-S009, S018, S022.
  A06 ET-07 (UNKNOWN, incl. a place() that declines without raising) -> P1-S001, S002 (no non-raising decline exists in the code; the
    runtime part stays UNKNOWN / NOT ESTABLISHED).
  A06 ET-12 (MATCH; every placement passes the throttle immediately before) -> P1-S009, S018, S022.
  A05 DC-17 (MATCH; PROCESSED after placement returns) -> P1-S002, S010, S104.
  A07 EG-24 (MATCH at the interface; continue_from_gate) -> P1-S016 to S020.
  A07 RP-01 (FIX-069 retry re-enters processing) -> P1-S012, S103.
  A07 RP-09 (circuit rule on the trigger; re-anchored entry) -> P1-S007 (entry re-anchored; signal_trigger_price stays the trigger),
    S068.
  A07 XS-19 (MATCH, A07 side; order_protocol) -> P1-S055, S099.
  A07 XS-21 (MATCH, A07 side; entry_gate section, max_spread_pct) -> P1-S046, S094.
  A08 VO-04 (placed trades leaving no observer row; timeout) -> P1-S104.
  A08 RT-19 (non-finite prices reaching the placer) -> P1-S049, S101.
  A08 RT-32 (MATCH, A08 side; retest values and MARKET entry) -> P1-S022, S023.
  A09 PD-09 (loss-side target can pass _derive_target) -> P1-S053 (the R:R gate rejects a non-positive reward only when
    min_effective_rr > 0 and entry != sl).
  A09 PD-10 (two target formulas) -> P1-S007, S019, S023 (signal-time target and tgt_risk_reward passed), S052; fill-time part is P3's.
  A09 PD-11 (pullback strategies skip the re-anchor) -> P1-S007, S019.
  A09 PD-12 (retest pricing, buffer not validated) -> P1-S022.
  A09 PD-13 (unrounded sized prices vs adapter snap) -> P1-S051, S084.
  A09 PD-14 (non-finite inputs) -> P1-S049, S101.
  A09 PD-18 (MATCH; tier_slippage_tolerance_rs, A10's caller) -> P1-S031.
  A09 PD-25 (MATCH; gate path stored prices) -> P1-S018, S019.
  A09 PD-27 (MATCH; retest alert values) -> P1-S022.
  A09 PD-31 (MATCH; no decision on a rounded R:R) -> P1-S053 (the gate compares the unrounded ratio; the log rounds to 3 places).
  A09 PS-09 (sized margin vs reserved and placed) -> P1-S056, S071, S072, S074.
  A09 RE-30 (MATCH; sector lookup and pooled UNKNOWN) -> P1-S061.
  A09 FL-01 (topped-up reservation chain) -> call site P1-S072.
  A09 FL-19 (numeric inputs not validated; "the only caller refuses a NaN price first") -> P1-S072, S101.
  A09 FL-25 (MATCH; top_up_reservation, A09 side) -> P1-S072, S073.
  A09 LR-22 (records observation; the placer's route creates RESERVE-only chains) -> P1-S011 (reservation kept on timeout).
  A09 XC-01 (strategy schema defaults vs committed values) -> P1-S098 (tgt_risk_reward via getattr default None).
  A01 C36a / A02 K-28 (smart_tgt.enabled) -> P1-S044, S095 (passed to OrderPlacer; not read in OP:871-1344).
  A01 B-36 (market-calendar search) -> P1-S066 (is_past_eod_entry_cutoff treats a trading holiday as past cut-off; calendar internals
    not A10's).

### 7.3 Items whose subject lies outside P1 scope (for P3/P5; nothing recorded here)
- P1-S106 FACT (list): A01 M-07, M-08, M-28, M-31, M-44; A03 H-02, H-10, P-06, P-09, Q-06, Q-24, R-01, R-04, R-06, R-14; A04 CL-17,
  OA-04, OA-07, OA-08, OA-16, OA-17, OA-22, RD-28, CS-07, CS-10, RL-01, RL-04, RL-16, MO-02, MO-03, MO-04, MO-11, MO-12, MO-13, MO-14,
  MO-26, PR-08, PR-09, PR-10, PR-11, CG-02, CG-05, CG-06, CG-07, CG-12; A05 LF-13, LF-17, IN-02, IN-06, IN-07, IR-01, DC-08, DC-09,
  XC-06; A06 WA-06, WA-07, PQ-02, EV-07; A07 RP-16, XS-17; A08 VO-12; A09 PD-02, PD-05, PD-06, PD-07, PS-01, PS-06, RE-03, RE-07,
  RE-10, RE-12, RE-28, FL-02, FL-06, FL-07, FL-09, FL-10, FL-11, FL-16, FL-27, LR-05, LR-07, GA-02. INTERPRETATION: several of these
  touch the entry flow after OP:1345 (for example OA-04/RD-28/CS-07 the 16388 retry; OA-08 and P-09 entry persistence; RE-03 the
  ENTRY order row timing; WA-06/WA-07 intake values that reach place() unvalidated, see P1-S049) and are for P2/P3/P5 to place.
- P1-S107 FACT (count check): 7.2 lists 57 IDs (C36a and K-28 on one line) and 7.3 lists 83 IDs; 57 + 83 = 140.

## 8. UNKNOWNs and points for the AUDIT (no ISSUE / MATCH classification)

### 8.1 UNKNOWN / NOT ESTABLISHED
- P1-S108 UNKNOWN / NOT ESTABLISHED: production-effective values of every key in section 6 (allocator_mode, wait_for_retest_enabled,
  slippage_control, min_effective_rr, slippage_buffer, max_entry_slippage_pct, max_placer_retries, sector_unknown_alert_pct) and
  which strategies (and so which order_protocol values) were enabled in production.
- P1-S109 UNKNOWN / NOT ESTABLISHED: whether routes 2 (gate) and 3 (retest) and the admit_prepared caller of route 1 ever ran in
  production; the code comments call routes 2 and 3 dormant (SP:2236-2240, SP:2539-2542) and the committed configuration supports that
  for route 3 and admit_prepared (P1-S006, P1-S021), but no runtime evidence was read.
- P1-S110 UNKNOWN / NOT ESTABLISHED: how often the slippage guard, the drift check and the liquidity check were skipped because the
  LTP read returned None (no surviving logs read; the skip in the slippage guard writes no log, P1-S067).
- P1-S111 UNKNOWN / NOT ESTABLISHED: whether any trade was placed at a drift-adjusted entry (P1-S072), whether any R:R-gate,
  EOD, slippage, drift, liquidity or kill-switch decline occurred, and how each was recorded at runtime.
- P1-S112 UNKNOWN / NOT ESTABLISHED: whether the double release (P1-S014, P1-S080) occurs at runtime and with what effect; depends on
  _handle_placement_failure (P2) and FundManager.release (A09).

### 8.2 Points for the AUDIT (facts to compare with intent; not findings)
- P1-S113 OPEN QUESTION (for the AUDIT): place() declines only by raising; the docstring's OP1 signature and "Raises BrokerError on
  hard broker failure" describe a narrower contract than the eight placer-side declines that raise OrderRejectedError (P1-S001,
  S079, S080). Callers record every placer-side decline as a kill-switch API failure and PLACEMENT_FAILED.
- P1-S114 OPEN QUESTION: reservation ownership on a raised place(): the caller still holds reservation_id when place() raises (other
  than timeout / re-queue) and releases it; place() releases it inside _handle_placement_failure on seven paths but not on the R:R gate,
  create_trade, required_margin or link-path-before-handler cases (P1-S014, S054, S059, S079). Compare with OP-LM2 ("Every BrokerError
  and soft-failure path calls fund_manager.release") and A-2's "SINGULAR ownership".
- P1-S115 OPEN QUESTION: protocol selection: place() always uses default_order_protocol ("LIMIT_TRIPLE", not wired); 13 of 16
  strategy files say CO_PLUS_TGT; OP9 says intent-driven; no caller passes a protocol (P1-S055, S099, S026).
- P1-S116 OPEN QUESTION: the committed entry_gate.liquidity_check_enabled true is not honoured (code-effective False) (P1-S046,
  S075); price_drift_threshold, max_spread_pct, min_depth_qty are honoured only by coincidence of defaults.
- P1-S117 OPEN QUESTION: the drift top-up replaces entry_price with the raw LTP after the trade row, the R:R gate, the target and the
  sizing were fixed on the earlier entry; the trade row is not updated (P1-S060, S072, S074). Also: the drift check runs only when the
  LTP is above the original price for margin purposes (additional_margin > 0), so a drift that lowers margin leaves entry unchanged.
- P1-S118 OPEN QUESTION: absent input validation in place() (P1-S049): side, qty, price finiteness/sign/side, intent, entry_order_type,
  reservation, signal freshness and duplicate trade per signal_id.
- P1-S119 OPEN QUESTION: the slippage guard measures |LTP - trigger| regardless of direction and uses the original trigger with a
  possibly re-anchored SL (P1-S068); the guard is silently skipped when no LTP is available (P1-S067).
- P1-S120 OPEN QUESTION: route asymmetries (P1-S025): rate-limit re-queue only on route 1; release_ltp only on route 2; MARKET only
  on route 3; symbol in-flight claim released only on route 1; tgt source differs per route.
- P1-S121 OPEN QUESTION: the PENDING status write failure is non-fatal (P1-S065); link_signal_trade and update_trade_status do not
  check affected rows (P1-S063, S065).
- P1-S122 OPEN QUESTION: stale intent sources met in this range: OP1 signature, OP3 internal target, OP4 trade_id "inside place()",
  OP9 intent-driven protocol, OP10 "sector passed as None", the "IC8 tick rounding" comments (OP:631-632, 703; main.py:3088), the
  "does not send Telegram alerts" line while place() sends slippage and sector alerts (P1-S026, S027, S051, S058, S061, S069).
- P1-S123 OPEN QUESTION: the _track_sector_dq counters are updated without a lock from concurrent placement threads (P1-S062).
- P1-S124 OPEN QUESTION: the R:R gate is skipped when entry_price == sl_price and when min_effective_rr <= 0 (P1-S053); its reject
  happens before the trade row exists, so no trade row records it (P1-S054).

## 9. Boundary pointers met (A04, A09, A11, A12, A13 and others)

- P1-S125 FACT (A04): adapter calls in this range: get_quote_raw([NSE:<symbol>]) at OP:4051 and OP:4078 (return: dict keyed
  "NSE:<symbol>" with last_price and depth, any exception caught by A10). The tick snap at zerodha_adapter._snap_order_to_tick (per the
  OP:928-931 comment) and the place_order calls inside the protocols (P2) are A04's. broker/order_monitor.py is not touched in this range.
- P1-S126 FACT (A09): call sites only: FundManager.required_margin (OP:971-973, OP:1224-1225), FundManager.top_up_reservation
  (OP:1230-1234), PositionSizer.calculate / risk approve / fm.reserve / fm.release (caller side, SP), _derive_prices / _derive_target
  (SP), tier_slippage_tolerance_rs (OP:356), calc_tgt_price via _compute_tgt (OP:4389). A09 owns their semantics.
- P1-S127 FACT (A11, pointers only): _ExitRetryParams (OP:453-472), _LEG_TO_EXIT_REASON, _PROTOCOL_TO_PRODUCT,
  _TERMINAL_ORDER_STATUSES, _EXIT_RETRY_TTL_SEC (OP:407-450); emergency_exit_buffer_pct, smart_tgt_manager / smart_tgt_config,
  breakeven_manager, live_feed held by OrderPlacer (OP:620-624, 652); the protective placement chain is not reached in OP:871-1344.
- P1-S128 FACT (A12, pointers only): _timeout_recovery_queue and get_timeout_recovery_trades / remove_from_timeout_recovery
  (OP:658-659, 757-771), read by the reconciler; the caller's TIMEOUT branch relies on the reconciler's in-flight recovery (SP:1464-1484).
- P1-S129 FACT (A13): kill_switch.is_active("entry") at OP:1050 and OP:1335 (and on the caller side SP:1389, 2206, 2519, plus the
  earlier route checks); record_api_failure on the caller side for timeout, rate-limit and other BrokerError (SP:1479, 1491, 1535,
  2277, 2285, 2572, 2580). Consequences recorded in P1-S064, S078, S080.
- P1-S130 FACT (P2 / P3 within A10): self._engine.execute and the BL-19 / 16388 loop from OP:1344; _handle_placement_failure body
  (OP:4391 on); OrderManager internals; _persist_entry_orders, _fill_map population and track(); _FillEntry use; event handlers
  subscribed at OP:693-700; rehydrate_fill_map (OP:773-839, main.py:3955).
- P1-S131 FACT (other owners met): MarketWindows.is_past_eod_entry_cutoff (core/market_windows.py:177-190); InstrumentCache.sector
  (OP:721); get_price_band (orders/slippage_recorder.py:76-92); the entry throttle, evidence capture and SNR observer on the caller side
  (A06 file); config_auditor's use of validate_slippage_overrides (core/config_auditor.py:568-569).
