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
STATUS: IN PROGRESS

## 3. OrderPlacer construction and wiring
STATUS: IN PROGRESS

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
