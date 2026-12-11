# A11 PART P6 — SLIPPAGE AND SHADOW RECORDS — WRITER DRAFT

Topic: A11 (Phase 1), part P6 (Round 5). Writer draft; read-only fieldwork; no finding classification, no V2 design,
no recommendation. Baseline: legacy snapshot 970aabf3c78d777d9d34549e021f7c8e756c7bdb; project records
1c164c94082b37d2eb473807416bcba953c5b878. Ledger: A11_INHERITED_HANDOFF_LEDGER_REV3_2026-12-11.txt.
Abbreviations as in BRIEF_P6.md: SR orders/slippage_recorder.py; ST orders/shadow_tracker.py; OP
orders/order_placer.py; MON orders/order_monitor.py; SP signals/signal_processor.py; ORC orders/order_reconciler.py;
EV core/events.py; SS core/state_store.py; SYS config/system_config.yaml; CL core/config_loader.py.

## 1. Construction, wiring and reachability at the committed configuration
STATUS: DONE

### 1.1 The two files
- P6-S001 [FACT] SR has 299 lines and 14 functions and methods, at the ranges the brief gives (each confirmed at the
  baseline): `_is_long` L40-41, `adverse_entry_slip` L44-47, `adverse_sl_slip` L50-54, `favorable_tgt_slip` L57-61,
  `calc_rr_damage_pct` L64-73, `get_price_band` L76-92, class `SlippageRecorder` L99-299 with `__init__` L103-114,
  `_on_order_filled` L117-152, `_record_context` L154-182, `_on_position_closed` L185-192, `build_trade_slippage_row`
  L194-244 (decorator `@staticmethod` L194, `def` L195), its nested `_pct` L220-221, `_enrich_order` L247-286 and
  `_fetch_trade` L288-299. Imports: `OrderFilled`, `PositionClosed` (L24) and `now_ist` (L25).
- P6-S002 [FACT] ST has 896 lines and 17 functions and methods: the frozen dataclass `Inning` L64-87 (decorator L64,
  class L65; 15 fields L73-87), class `ShadowTracker` L94-761 with `__init__` L119-195, `set_instrument_cache` L199-201,
  `is_tracking` L203-219, `on_tick` L221-265, `_on_position_closed` L269-413, `_on_eod_complete` L415-461,
  `_start_simulated_inning` L465-532, `_close_inning` L534-644, `_compute_sl_tgt` L648-685, `_send_alert` L689-747,
  `_now` L751-755, `_today_ist` L757-761, and the module functions `_check_hit` L768-800, `_calc_pnl` L803-810,
  `_derive_sl_tgt_from_strategy` L813-861, `_parse_ts` L864-881, `_make_naive` L884-896. Imports include
  `_effect_handle` (L52), `EodSquareoffComplete`, `EventBus`, `PositionClosed` (L53), `log_exception` (L54),
  `ist_timezone`, `now_ist`, `today_ist` (L55), `PRODUCT_TO_INTENT as _PRODUCT_TO_INTENT` (L56) and `calc_sl_price`,
  `calc_tgt_price` (L57). `_PRODUCT_TO_INTENT` occurs nowhere else in ST (grep of the file: L56 only), so the L56 import
  is unused (lead: P4-S159 as checked; the A01 M-31 item is L1-008, answered by P4).

### 1.2 The shadow tracker's construction and wiring (main.py, A01's call sites)
- P6-S003 [FACT] main.py builds the tracker in `_main_locked` (main.py L2193), on the main thread at start-up, with no
  try around it: `sh_cfg = app_config.system.shadow_tracker` (L2945) and `ShadowTracker(state_store=store,
  bus=event_bus, live_feed=live_feed, market_windows=market_windows, time_authority=time_authority, notifier=notifier,
  logger=get_logger("shadow_tracker"), max_innings=sh_cfg.max_innings, alert_per_inning=sh_cfg.alert_per_inning,
  enabled=sh_cfg.enabled, mode=mode_label)` (L2946-2958). The objects are: `store`, the `StateStore` (L2233-2237);
  `event_bus`, the one `EventBus()` (L2238); `live_feed`, the `LiveFeedManager` (L2927-2938); `market_windows` (L2320);
  `time_authority`, the module `core.time_authority` imported at main.py L40; `notifier`, the `TelegramNotifier` built
  at L2628; `mode_label`, `str(args.mode or "live").upper()` (L2645). The one constructor parameter left at its default
  is `strategies` (ST L128, default `None`), so `self._strategies` is `None` (ST L144).
- P6-S004 [FACT] The constructor, in order: takes the effect-telemetry handle `_effect_handle("shadow_tracker")`
  (ST L138; core/effect_telemetry.py L102-114 creates or returns the counter and marks the name constructed; A15's);
  stores the injected objects and settings (L139-148); creates `_active_innings = {}` (L152), `_lock =
  threading.RLock()` (L153), `_last_price = {}` (L156), `_eod_fired = False` and `_eod_fired_date = None` (L164-165);
  computes `today_iso = self._today_ist()` (L172), which calls `time_authority.today_ist()` because the module has that
  attribute (L759-760; core/time_authority.py L107-109); reads `self._store.get_eod_squareoff_log_for_date(today_iso)`
  inside a try (L173-174), logging `log_exception` and an ERROR "eod_squareoff_log query failed on startup; running in
  degraded mode (_eod_fired=False)" and continuing with `log_row = None` on any exception (L175-182); sets `_eod_fired =
  True` and `_eod_fired_date = today_iso` and logs INFO when a row exists (L184-191); and subscribes `_on_position_closed`
  to `PositionClosed` and `_on_eod_complete` to `EodSquareoffComplete` without `async_dispatch`, that is synchronously
  (L194-195; core/events.py L268-298). None of these steps tests `enabled`: with `enabled` false the tracker still reads
  the EOD log row and still subscribes both handlers.
- P6-S005 [FACT] `shadow_tracker.set_instrument_cache(instrument_cache)` (main.py L2961) passes the `InstrumentCache`
  loaded at main.py L2441; the method only stores it as `self._instrument_cache` (ST L199-201), with no `enabled` test.
  `__init__` does not create that attribute; `on_tick` reads it with `getattr(self, "_instrument_cache", None)`
  (ST L232).
- P6-S006 [FACT] The tick dispatcher `_tick_dispatcher(ticks)` (main.py L2964-2969) loops over the batch and, for each
  tick, calls `candle_store.on_tick(t["instrument_token"], t["last_price"], ts, volume=vol)` (L2968) and then
  `shadow_tracker.on_tick(t)` with the whole tick dict (L2969); it has no try. It is registered by
  `live_feed.register_callback(_tick_dispatcher)` (L2971); the feed stores a plain function as `weakref.ref(fn)`
  (data/live_feed.py L211-232) and calls each live callback with the validated batch inside a try that logs and swallows
  any exception (data/live_feed.py L603-617), on the feed's consumer thread "live-feed-consumer" (data/live_feed.py
  L142-145; "live-feed-consumer-restarted" after a restart, L648-651). The feed itself is A05's.
- P6-S007 [INTERPRETATION] Because the dispatcher has no try, an exception raised by `candle_store.on_tick` for one tick
  skips `shadow_tracker.on_tick` for that tick and every later tick of the same batch, and an exception raised by
  `on_tick` skips the later ticks of the batch; the feed's handler catches it (P6-S006). The weak reference to the nested
  function stays alive while the `_main_locked` frame that binds the name `_tick_dispatcher` lives (Python semantics;
  A01's and A05's side).

### 1.3 The slippage recorder's construction (main.py, A01's call site)
- P6-S008 [FACT] main.py builds the recorder at L3093-3101, on the main thread at start-up, inside `try:` (L3093):
  `from orders.slippage_recorder import SlippageRecorder` (L3094) and `SlippageRecorder(store, event_bus,
  get_logger("slippage_recorder"), price_bands=app_config.system.slippage_bands, adapter=broker_adapter)` (L3095-3099),
  where `broker_adapter` is the `ZerodhaAdapter` of main.py L2383-2411. The instance is assigned to no name (L3095).
  `except Exception as _sr_exc:` logs WARNING "slippage_recorder init failed (non-fatal): %s" and start-up continues
  (L3100-3101). No mode test and no configuration switch surrounds the block (L3089-3101).
- P6-S009 [FACT] The constructor stores `store`, `bus`, `logger`, `list(price_bands or [])` and `adapter` (SR L106-110)
  and subscribes `_on_order_filled` to `OrderFilled` and then `_on_position_closed` to `PositionClosed`, both with
  `async_dispatch=True` (SR L113-114). `EventBus.subscribe` with `async_dispatch=True` creates one
  `ThreadPoolExecutor(max_workers=1, thread_name_prefix=f"ev_{event_type.__name__}")` per subscription and appends
  `(handler, executor)` to `_async_subscribers` (core/events.py L290-296); a synchronous subscription is appended to
  `_subscribers` (L297-298). The recorder therefore has two executors, one per event type.
- P6-S010 [INTERPRETATION] After construction the only references to the recorder are the bound methods held in the
  bus's `_async_subscribers` lists (core/events.py L296), which keep the instance alive for the process. What a failure of
  the try leaves: an import failure leaves no subscription; a failure after SR L113 and before L114 would leave the
  `OrderFilled` subscription without the `PositionClosed` one. On the committed wiring no raise is visible in the
  constructor: `price_bands` is a validated `list[str]` (core/config_loader.py L2027-2029) and both event types subclass
  `Event`, so `subscribe`'s TypeError (core/events.py L286-289) cannot fire.

### 1.4 Order of wiring and reachability at the committed configuration
- P6-S011 [FACT] Both components are subscribed before any Live publisher of their events can publish in the new
  process: the tracker at main.py L2946-2958 and the recorder at L3093-3101 precede `eod.post_wire_init()` (L3866, the
  EOD restart-recovery path that can publish `EodSquareoffComplete`, orders/eod_squareoff.py L180-187), the synchronous
  `order_reconciler.reconcile_once()` (L3880), `order_monitor.start()` (L3960), `order_reconciler.start()` (L3961, which
  runs the CNC GTT monitor's start-up reconcile, orders/order_reconciler.py L435-439) and the EOD scheduler thread
  (main.py L4094-4100).
- P6-S012 [FACT] Committed values (config/system_config.yaml, SYS): `shadow_tracker.enabled: false` (SYS L504),
  `max_innings: 3` (SYS L505), `alert_per_inning: true` (SYS L506), with the comment that the component was "DISABLED
  25-Jul-2026 — CONFIG ONLY" because "nothing has ever subscribed to the WebSocket" (SYS L493-503); `slippage_bands` the
  six labels "0-100", "100-200", "200-300", "300-500", "500-1000", "1000+" (SYS L712-718). The comment's counts (141
  simulated innings, exit_reason EOD=130, exit_price == entry_price on 130/130) are HISTORICAL intent-source text, not
  evidence this study can check. Production values: UNKNOWN / NOT ESTABLISHED.
- P6-S013 [FACT] Reachability on the committed wiring. Tracker: constructed on every start (P6-S003), but with
  `enabled` false every handler and public method except `set_instrument_cache` returns at its first statement:
  `is_tracking` returns False (ST L213-214), `on_tick` returns (L228-229), `_on_position_closed` returns (L273-274),
  `_on_eod_complete` returns (L426-427); `_start_simulated_inning`, `_close_inning`, `_compute_sl_tgt` and `_send_alert`
  are reached only from those handlers (call sites L398, L407, L449, L488, L601, L632, L265). So with the committed value
  no innings row is inserted or updated, no inning alert is sent, `_active_innings` stays empty and the only store read is
  the constructor's EOD-log read (P6-S004). Recorder: no key switches it; it is subscribed on every start where the try
  succeeds (P6-S008), and it writes on every `OrderFilled` and `PositionClosed` that reaches it (sections 2 and 4).
- P6-S014 [INTERPRETATION] At the committed configuration the slippage recorder is the only one of the two components
  that writes records; the tracker writes nothing and influences no decision (section 5). Whether the production
  configuration matched the committed one is UNKNOWN / NOT ESTABLISHED.

## 2. The slippage recorder
STATUS: IN PROGRESS

## 3. The shadow tracker
STATUS: IN PROGRESS

## 4. Events: publishers reaching these handlers, thread and dispatch mode (G26)
STATUS: IN PROGRESS

## 5. Decisions influenced (G26)
STATUS: IN PROGRESS

## 6. Writes and status setters, predicates and sources of written figures (G28 input; A4 input)
STATUS: IN PROGRESS

## 7. Tracking and restart (A3, H31, P6 side)
STATUS: IN PROGRESS

## 8. Configuration keys read (H29)
STATUS: IN PROGRESS

## 9. Locks, threads, callbacks and errors (H30, H32); precision and invalid values (C11)
STATUS: IN PROGRESS

## 10. The A15 boundary
STATUS: IN PROGRESS

## 11. Inherited items and M1 records (ID -> statements)
STATUS: IN PROGRESS

## 12. UNKNOWNs (H34) and points for the AUDIT
STATUS: IN PROGRESS

## 13. Boundary pointers met and scope questions
STATUS: IN PROGRESS
