# A11 P3 DRAFT — SMART TARGET, BREAKEVEN AND STOP-LOSS BREACH (writer draft, Round 3, run 5 of 16)

Part: P3 (writer). Topic: A11 (Phase 1). Baseline: legacy snapshot commit 970aabf3c78d777d9d34549e021f7c8e756c7bdb;
project records main at 1c164c94082b37d2eb473807416bcba953c5b878. Brief: briefs/BRIEF_P3.md (SHA-256 bbcdf4f2...cc72f9,
MATCH); ledger: inputs/A11_INHERITED_HANDOFF_LEDGER_REV2_2026-12-11.txt (SHA-256 d24dceb6...9b0cba, MATCH).
This is fieldwork for Claude (the lead): no finding classification, no V2 proposal, no recommendation.
Abbreviations: OP orders/order_placer.py; OM orders/order_manager.py; CO orders/order_protocol_co.py; STM
orders/smart_tgt_manager.py; BEM orders/breakeven_manager.py; SBM orders/sl_breach_monitor.py.

## 1. Construction, wiring and reachability of the three components at the committed configuration
STATUS: DONE (1.1 to 1.3)

Conventions. All line numbers are at the baseline (legacy clone 970aabf; every file cited below was confirmed
hash-equal to its baseline blob for STM, BEM, SBM, CO, OP and main.py). "git grep, D-07 exclusions" means
`git grep` over the baseline tree with ':(exclude)config/accounts.csv' ':(exclude,glob)**/.env*'
':(exclude,glob)**/*.local.yaml' ':(exclude,glob)**/*token*.json'; "non-test" sets aside tests/ and
ops_dashboard/tests/, and documents (docs/, *.md) are read only as intent sources. Threads are named from the
caller chain (Round 1 and 2 rule 4).

### 1.1 SmartTgtManager (STM): constructed, wired, started, stopped

- P3-S001 FACT (construction): `main()` (def main.py L2085) constructs SmartTgtManager at function-body level, with no
  enclosing condition and no paper/live branch (main.py L2973-2988): `adapter=broker_adapter` (L2974),
  `state_store=store` (L2975), `candle_store=candle_store` (L2976), `logger=get_logger("smart_tgt_manager")` (L2977),
  `quote_fn=broker_adapter.get_quote` (L2978), `enabled=True` as a literal (L2979), `async_modify=True` (L2982),
  `rate_limiter=rate_limiter` (L2985), `volume_dependent_trails=app_config.system.smart_tgt.volume_dependent_trails`
  (L2986) and `max_modify_failures=app_config.system.smart_tgt.max_modify_failures` (L2987). `on_critical_failure`
  is not passed, so it keeps its default None (STM L94, stored at L106). main.py then calls
  `smart_tgt.set_instrument_cache(instrument_cache)` (main.py L2989; STM L153-155). The constructor itself has no
  mode branch (STM L86-151). (lead: A01 C36a, ledger L1-004)
- P3-S002 FACT (what the constructor does): it stores its arguments (STM L100-106, L110, L116, L139), floors
  `max_modify_failures` at 1 (`max(1, ...)`, L107), creates `_tracked` (a dict) and `_lock` (a `threading.RLock`)
  (L122-123), leaves `_instrument_cache` None until set (L129), creates `_pending_modify` (dict), `_pending_lock` (a
  `threading.Lock`) and `_inflight_futures` (list) (L141-143) and, because `async_modify` is true, a
  `ThreadPoolExecutor(max_workers=2, thread_name_prefix="smart-tgt-modify")` (L144-147). It resolves the
  effect-telemetry counter "smart_tgt" (L120), which marks the name as constructed (core/effect_telemetry.py
  L102-114). Because `enabled` is truthy it registers `self._on_candle_close` with the candle store at construction
  (STM L150-151); `register_on_candle_close` appends the bound method under the store's lock unless an equal callable
  is already in the list (data/candle_store.py L197-201).
- P3-S003 FACT (the reconnect chain): main.py sets the live feed's reconnect callback to
  `lambda ts: (candle_store.mark_reconnect(ts), smart_tgt.on_reconnect(ts))` (main.py L2992-2994). The live feed
  calls it from `_on_reconnect` (data/live_feed.py L378-424) once per disconnect: the flag `_reconnect_notified` is
  set before the call (L411-414) and cleared only in `_on_connect` (L338); the call is outside any `try` in
  `_on_reconnect`. `_on_reconnect` is the KiteTicker `on_reconnect` handler (L522) of a ticker connected with
  `threaded=True` (L151). INTERPRETATION: the tuple's elements are evaluated left to right, so an exception in
  `mark_reconnect` prevents `on_reconnect`, and an exception from either leaves `_on_reconnect` for the third-party
  ticker library, whose handling is outside the repository (UNKNOWN / NOT ESTABLISHED). The thread is the KiteTicker
  library's callback thread (INTERPRETATION from `connect(threaded=True)`; its name is not in the repository).
  (lead: A01 C37, ledger L1-005)
- P3-S004 FACT (the OrderPlacer wiring): main.py passes `smart_tgt_manager=smart_tgt` and
  `smart_tgt_config=app_config.system.smart_tgt` to the OrderPlacer (main.py L3071-3072), which stores them (OP
  L620-621). The registration gate and call that use them are P1's (OP L2204-2240; P1-S028, P1-S029 as checked).
- P3-S005 FACT (start): main.py L3976 calls `smart_tgt.start()` after `signal_processor.start()` (L3974) and
  `entry_gate.start()` (L3975) and before `tgt_retry_manager.start()` (L3977), at main()'s body level with no `try`.
  An exception there leaves `main()` for the entry point, which logs CRITICAL "system_error" or "unexpected_error"
  and exits 1 or 2 (main.py L4285-4293). What `start()` does is P3-S017 to P3-S020. (The unguarded late start-up
  steps as such are A01's C15, ledger L1-003, P7's item: pointer only.)
- P3-S006 FACT (stop): `_shutdown` (def main.py L1599; parameter `smart_tgt` L1603) calls `smart_tgt.stop()` in a
  `try` whose `except Exception` logs ERROR "smart_tgt.stop error: %s" (main.py L1752-1755). It runs after
  `entry_gate.stop()` (L1747-1750) and before `tgt_retry_manager.stop()` (L1756-1760), `order_reconciler.stop()`
  (L1761-1764), the ENTRY-order cancels and `order_monitor.stop()` (L1767-1776), `live_feed.disconnect()`
  (L1787-1790) and `candle_store.stop()` (L1791-1794). main() calls `_shutdown(... smart_tgt=smart_tgt ...)` at
  main.py L4252-4277 (argument L4255) after `_shutdown_event.wait()` (L4249), so `stop()` runs on the main thread.
  What `stop()` does is P3-S021.

### 1.2 BreakevenManager (BEM) and SlBreachMonitor (SBM): not constructed in non-test code

- P3-S007 FACT (BEM): git grep (D-07 exclusions) for "BreakevenManager" and "breakeven_manager" over the non-test
  tree finds the module itself; OP's constructor parameter and its uses (OP L577 default None, L622, the
  registration gate and call L2173-2199, the unregistration L2517-2525); a logger-name list
  (ops_dashboard/backend/services/system_logs.py L84); the effect-telemetry registry entry
  (config/expected_managers.yaml L335-338: `state: expected-absent`, reason "NEVER constructed — 0 refs in main.py
  (X6) ..."); and two comments in orders/structure_exit_manager.py (L73, L649). main.py has no reference to either name
  (grep), and its OrderPlacer construction passes no `breakeven_manager` (main.py L3061-3087), so OP's reference
  stays None (OP L577, L622). No non-test code calls `register_on_candle_close` with BEM's `on_candle_close`: the
  non-test calls are STM L151 and L171, main.py L3944 (`_persist_candle`) and orders/structure_exit_manager.py L150.
  (lead: A10 AX-07, A09 PD-28)
- P3-S008 FACT (SBM): the same grep for "SlBreachMonitor" and "sl_breach_monitor" finds, outside the module, only
  the registry entry (config/expected_managers.yaml L339-342: `class: orders.sl_breach_monitor`, `state:
  expected-absent`, reason "zero importers repo-wide (IA-P4-01b)") and documents. The live feed's tick callbacks
  registered in non-test code are main.py L2971 (`_tick_dispatcher`, which calls `candle_store.on_tick` and
  `shadow_tracker.on_tick`, main.py L2964-2969) and OP L3408 (`_on_ltp_tick_for_retry`, P2's); none reaches
  `SlBreachMonitor.on_tick` (SBM L82-100), and nothing calls `set_token_map` (SBM L69-70). (lead: A01 M-44, ledger
  L1-009)
- P3-S009 FACT (no dynamic route): outside tests, the only `importlib` / `__import__` uses are
  `__import__("datetime")` in signals/signal_processor.py L1745-1746 (recursive grep of *.py, D-07 exclusions);
  core/effect_telemetry.py loads the registry's names and states and compares them with the set of names that
  called `handle()` or `register_constructed()` (L102-121, L152-200); it imports no listed class. The registry's
  `class:` field is therefore text only.
- P3-S010 INTERPRETATION (reachability): on the committed wiring BEM and SBM are dormant code: neither is
  constructed, fed with candles or ticks, or given trades, so none of their logic (sections 3 and 4) runs; those
  sections record what the code would do, labelled as such. The KNOWN DEFECT test is not applied to their internals:
  every path in them fails condition (c) (reachable only through a construction that the committed wiring does not
  make and no documented option sets).

### 1.3 What feeds SmartTgtManager trades and candles

- P3-S011 FACT (trade sources): a trade enters STM's `_tracked` only through `register_trade` (STM L237-300) or
  `start()`'s recovery from `smart_tgt_state` (STM L173-196). The only non-test caller of `register_trade` is OP
  L2222, behind the gate `fill_entry.order_protocol == "CO_PLUS_TGT"` and a wired manager and config (OP
  L2204-2208; P1-S028). The only non-test writer that inserts `smart_tgt_state` rows is
  `StateStore.insert_smart_tgt_state` (core/state_store.py L2238-2272), called only at STM L283 (git grep of *.py,
  *.sql and *.sh for "insert_smart_tgt_state" and "INSERT INTO smart_tgt_state", D-07 exclusions, non-test).
  (lead: A10 AS-01, AL-06)
- P3-S012 INTERPRETATION (trades on the committed wiring): every entry's `order_protocol` is "LIMIT_TRIPLE" on the
  committed wiring (P1-S012 as checked; OP L961, L572), so `register_trade` is not reached and no code path writes a
  `smart_tgt_state` row; `start()` can then recover rows only if the production database already held some from an
  earlier configuration or version (UNKNOWN / NOT ESTABLISHED). The registry describes the manager as
  `expected-dormant`, reason "starved — protocol never assigned ... modify_order 0 ever" (config/expected_managers.yaml
  L184-190; intent source, not proof of runtime).
- P3-S013 FACT (candle source): the candle store's timer thread "candle-store-timer" (data/candle_store.py
  L110-118; `_timer_loop` L233-251) calls `_close_candles` (L253-368), which emits a real candle for each token that
  had ticks (`is_synthetic=False`, L327) and a synthetic flat candle (O=H=L=C=previous close, volume 0,
  `is_synthetic=True`, L331-347) for each mapped token that had no ticks but has history (L281-287); with no candle at
  all it returns (L349-351); otherwise it appends to the history and calls every registered callback outside the lock,
  each in its own `try` whose `except Exception` logs ERROR "CandleStore: callback raised" (L353-368). Ticks reach
  the store only from the live feed's `_tick_dispatcher` (main.py L2964-2971), for subscribed tokens. The live feed
  subscribes the tokens passed to `subscribe()` (data/live_feed.py L173-197) and re-subscribes that tracked set on
  connect (`_on_connect` L324-364, the call at L352); the only
  non-test caller of `subscribe()` outside the live feed is OP L3404, in `_add_to_exit_retry` (P2's; git grep of
  `.subscribe(` in *.py, D-07 exclusions, bus subscriptions set aside). In paper mode `connect()` returns before any
  WebSocket (data/live_feed.py L138-140): paper-only, not traced.
- P3-S014 INTERPRETATION (candles on the committed wiring): even a registered CO trade would receive
  `_on_candle_close` calls only for an instrument token that something had subscribed, and on the committed wiring
  that is only the exit-retry path of OP L3404; the subscription design is A05's (pointer, section 12). The OP comment
  at the registration call, "cache miss; smart_tgt tolerates 0 (LTP lookup fallback)" (OP L2220), names a fallback
  that STM does not contain: STM uses `instrument_token` only in the equality filter of `_on_candle_close` (STM
  L367-370), in `get_candles(token, ...)` on reconnect (L799, L804) and in the stored row (L268, L286, L184); a trade
  registered with token 0 matches only candles whose token is 0 (FACT for the uses; INTERPRETATION for the
  consequence).
- P3-S015 FACT (intent sources on the wiring of BEM and SBM; ledger L1-068): BEM's usage text says "candle_store
  fires: mgr.on_candle_close(candle)" (BEM L68) and BM5 "Driven by candle close" (L16); SBM's module docstring says
  "Wired into the tick dispatcher in main.py alongside candle_store / shadow_tracker" and "Receives tick dict"
  (SBM L13-14). BEM's own `_get_sl_broker_order_id` docstring says "LATENT: main.py never constructs a
  BreakevenManager, so order_placer's reference is always None and register_trade() is never called" (BEM L394-396),
  and the registry marks both `expected-absent` (P3-S007, P3-S008). The code agrees with BEM L394-396 and with the
  registry, not with BEM L68 or SBM L13-14 (P3-S007, P3-S008). Comments and docstrings are intent sources only.

## 2. SmartTgtManager: state, start-up recovery, registration, trailing, the CO stop modification, reconnect, alerts
STATUS: IN PROGRESS

## 3. BreakevenManager: triggers, values, submission, persistence
STATUS: IN PROGRESS

## 4. SlBreachMonitor: price source and timing, exposed trades, the emergency order, writes, de-duplication
STATUS: IN PROGRESS

## 5. Guards against pending, rejected, cancelled, partially filled or executing protection and against other exit paths (D15, D16, each manager's own side)
STATUS: IN PROGRESS

## 6. Tracking and restore (A3, P3 side)
STATUS: IN PROGRESS

## 7. Configuration keys read (H29)
STATUS: IN PROGRESS

## 8. Locks, threads, callbacks, restart and errors (H30 to H32); precision and invalid values (C11)
STATUS: IN PROGRESS

## 9. Cited-only row FH-38 (CO L123-L133; any fact relied on, proved)
STATUS: IN PROGRESS

## 10. Inherited items, M1 records and the M2 pointer (ID -> statements)
STATUS: IN PROGRESS

## 11. UNKNOWNs (H34) and points for the AUDIT (no ISSUE or MATCH classification)
STATUS: IN PROGRESS

## 12. Boundary pointers met (A01 to A10, A12, A13; P1, P2, P4 to P7 inside A11) and scope questions
STATUS: IN PROGRESS
