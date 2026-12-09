# A10 PART P1 — ENTRY HANDOFF AND ORDER CONSTRUCTION (WRITER DRAFT)

Prepared by: A10 P1 writer helper (Claude Opus 5.5), 09-Dec-2026 (IST). Working draft for Claude (lead); not a project record.
Baseline: trading-system-prod-snapshot @ 970aabf3c78d777d9d34549e021f7c8e756c7bdb (static read only; nothing run, imported or tested).
Records: algocore_system main @ ac941714a5b32bc8b991731e3c9097c69e6ce814 (read only).
Labels: FACT, INTERPRETATION, UNKNOWN / NOT ESTABLISHED, HISTORICAL, KNOWN DEFECT (provisional), OPEN QUESTION.
No ISSUE / MATCH classification in this STUDY draft. Line references are file:line at the baseline.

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
STATUS: IN PROGRESS, continues after section 4 reading

## 4. OrderPlacer.place() before submission (L871-1344)
STATUS: IN PROGRESS

## 5. Values handed to self._engine.execute (L1345)
STATUS: IN PROGRESS

## 6. Configuration keys read in this range
STATUS: IN PROGRESS

## 7. Inherited items (A10-side facts in P1 scope)
STATUS: IN PROGRESS

## 8. UNKNOWNs and points for the AUDIT
STATUS: IN PROGRESS

## 9. Boundary pointers met (A04, A09, A11, A12, A13 and others)
STATUS: IN PROGRESS
