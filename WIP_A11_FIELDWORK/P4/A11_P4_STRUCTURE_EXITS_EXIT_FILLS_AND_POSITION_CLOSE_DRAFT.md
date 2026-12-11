# A11 PART P4 — STRUCTURE EXITS, EXIT-LEG EVENTS, EXIT FILLS AND POSITION CLOSE (WRITER DRAFT)

Part: P4 (Round 3, run 6 of 16). Role: writer. Read-only fieldwork draft; no finding classification, no V2 proposal,
no recommendation. Baselines: legacy clone at 970aabf3c78d777d9d34549e021f7c8e756c7bdb (static reading only);
algocore_system main at 1c164c94082b37d2eb473807416bcba953c5b878. Ledger: Revision 2
(A11_INHERITED_HANDOFF_LEDGER_REV2_2026-12-11.txt). Abbreviations: OP orders/order_placer.py; OM
orders/order_manager.py; SEM orders/structure_exit_manager.py.

Conventions. Every line reference is at the legacy baseline 970aabf (paths relative to the clone). Further
abbreviations: SS core/state_store.py; ZA broker/zerodha_adapter.py; MON broker/order_monitor.py; CS
data/candle_store.py; PM orders/price_math.py (A09); CL core/config_loader.py (A02); SYS config/system_config.yaml
(committed values; production values UNKNOWN / NOT ESTABLISHED unless stated); EV core/events.py; ORC
orders/order_reconciler.py (A12). Labels follow BRIEF_P4 rules 1 to 7: what the code text shows is FACT; a consequence
resting only on Python, standard-library or SQLite semantics is INTERPRETATION. Searches: every git grep in the clone
carried the D-07 exclusions; "non-test code" means every tracked *.py file outside tests/ (ops_dashboard/, scripts/
and reports/ included). A10 records were used as leads only. The thread of each path is named from its caller chain.

## 1. The structure-exit manager: construction, wiring, reachability at the committed configuration, inputs
STATUS: DONE (11-Dec-2026). Statements P4-S001 to P4-S019. Code: SEM L1-140 (module, constants, __init__), L144-171
(start, stop); main.py call sites only (A01).

### 1.1 The switches, the boot guard and the zone infrastructure (main.py, call sites only)
- P4-S001 [FACT] main.py reads the switches once at start-up: `_sr_cfg = app_config.system.sr_detector` (main.py
  L3421), `_v1_on = _sr_cfg.enabled` (L3422), `_v2_on = getattr(_sr_cfg, "wait_for_retest_enabled", False)` (L3423),
  `_struct_exit_cfg = app_config.system.structure_exit` (L3426) and `_struct_exit_on = getattr(_struct_exit_cfg,
  "structure_exit_enabled", False)` (L3427).
- P4-S002 [FACT] Boot guard (Q4(c)): when `_struct_exit_on is True` (main.py L3436), main.py re-runs the config
  auditor's group A with the loaded strategies and keeps only the finding coded "A4_structure_exit_trailing_sl"
  (L3437-3439); if there is one it logs CRITICAL "q4c_structure_exit_trailing_sl_contradiction", closes the store and
  returns 3 (L3440-3443). The A4 rule blocks when structure_exit_enabled is True and at least one enabled strategy has
  `trailing_sl_enabled is True` (core/config_auditor.py L222-239). The guard tests `is True`; the construction block
  below tests truthiness (`if _struct_exit_on:`, L3807). The schema types the flag as bool (CL L1588).
- P4-S003 [FACT] When `_v2_on or _struct_exit_on` (main.py L3549), main.py builds, inside one try, ZoneCache(ttl_sec=
  _sr_cfg.zone_cache_ttl_sec, now_fn=time_authority.now_ist) (L3557-3558), an OhlcFetcher (L3559-3562) and a ZoneWarmer
  (L3564-3568); any exception logs ERROR "sr_detector V2 ZoneWarmer wiring failed (no retest)" and leaves both None
  (L3569-3572). The warmer is also passed to the signal processor (main.py L3609), whose arrival hook enqueues the
  signal's symbol (signals/signal_processor.py L365-373; A06's and A08's, cited).
- P4-S004 [FACT] The structure-exit block (main.py L3804-3837) runs only `if _struct_exit_on:` (L3807). If the cache or
  the warmer is None it logs ERROR "structure_exit enabled but ZoneCache/ZoneWarmer unavailable (market-data kite?) —
  structure-exit NOT started" and builds nothing (L3808-3810). Otherwise, inside one try (L3812-3837), it imports the
  class (L3813), calls `zone_warmer.start()` (L3816; comment L3814-3815: "idempotent ... covers the
  structure-exit-only (retest off) case"), constructs StructureExitManager(adapter=broker_adapter, state_store=store,
  zone_cache=_v2_zone_cache, config=_struct_exit_cfg, logger=get_logger("structure_exit_manager"),
  now_fn=time_authority.now_ist, instrument_cache=instrument_cache, order_monitor=order_monitor,
  candle_store=candle_store, notifier=notifier, mode=mode_label, sl_limit_offset_pct=getattr(app_config.system.capital,
  "sl_limit_offset_pct", 0.005)) (L3817-3831), calls `start()` (L3832) and logs INFO "sr_detector V2 STRUCTURE_EXIT:
  ENABLED + started" (L3833-3834). Any exception logs ERROR "sr_detector V2 StructureExitManager wiring failed" and sets
  the variable to None (L3835-3837). The constructor's `enabled` argument is not passed (L3817-3831).
- P4-S005 [FACT] Order at start-up: the SEM block (main.py L3807-3837) runs before `candle_store.start()` (L3922, the
  timer thread) and before `order_monitor.start()` (L3960); `candle_store.register_on_candle_close(_persist_candle)`
  follows at L3944. The retest block that also starts the warmer runs only when `_v2_on` and both objects exist
  (L3769, start L3796).
- P4-S006 [INTERPRETATION] (L1-080, P4 side) The manager can be built and started with the retest switch off: the
  zone infrastructure is built for `_v2_on or _struct_exit_on` (P4-S003) and the structure-exit block starts the warmer
  itself (P4-S004); with the retest switch off the RetestMonitor and the diverter are not built (main.py L3769). With
  `sr_detector.enabled` off and the structure-exit switch on, the market-data closure is still built because the test
  at main.py L3480 includes `_struct_exit_on` (`_sr_fetch_fn`, L3480-3487). Whether the warmed zones reach a held
  symbol without a new signal is A08 FC-11's subject (P4-S017).
- P4-S007 [FACT] Stop: `_shutdown(...)` (main.py L1599; parameter `structure_exit_manager=None`, L1617) calls
  `structure_exit_manager.stop()` inside a try whose except logs ERROR "structure_exit_manager.stop error" (L1737-1741),
  after `retest_monitor.stop()` (L1731-1735) and before `zone_warmer.stop()` (L1742-1746), `smart_tgt.stop()` (L1753),
  `tgt_retry_manager.stop()` (L1758), `order_reconciler.stop()` (L1762), `order_monitor.cancel_all_entry_orders()`
  (L1768), `order_monitor.stop()` (L1774) and `candle_store.stop()` (L1792). `_shutdown` has one call site, main.py
  L4252 (argument at L4269), after `_shutdown_event.wait()` (L4249): the stop runs on the main thread (grep of
  main.py for "_shutdown(": L1599 and L4252 only).
- P4-S008 [INTERPRETATION] A raise inside the try of P4-S004 after `start()` had registered the callback (the only
  later statement is the INFO log, main.py L3833-3834) would set `structure_exit_manager = None` (L3837) with the
  callback still registered, and `_shutdown` would then skip the stop (L1737). Static only; no such raise is evident in
  L3833-3834.

### 1.2 Reachability at the committed configuration
- P4-S009 [FACT] Committed values (SYS): `sr_detector.enabled: true` (SYS L509), `sr_detector.wait_for_retest_enabled:
  false` (SYS L529), `structure_exit.structure_exit_enabled: false` (SYS L634). The schema default is also False
  (CL L1588, class StructureExitConfig L1577-1607, `extra="forbid"` L1587).
- P4-S010 [INTERPRETATION] At the committed values `_v2_on` and `_struct_exit_on` are false, so neither the zone
  infrastructure (main.py L3549) nor the manager (L3807) is built, the boot guard does not run (L3436), and no SEM code
  runs in the process; every statement below about SEM's behaviour describes code that is reachable only with
  `structure_exit_enabled` set true. Production values: UNKNOWN / NOT ESTABLISHED.
- P4-S011 [FACT] config/expected_managers.yaml (the effect-telemetry registry; header L1-23) lists `structure_exit_manager`
  with state `expected-absent` and the reason "structure_exit_enabled=false (yaml:532; ctor guard main.py:3296; import
  main.py:3292)" (L343-346). At the baseline the flag is at SYS L634 and the construction guard and import at main.py
  L3807 and L3813 (HISTORICAL: the reason's line numbers are those of an earlier tree).

### 1.3 The constructor and the configuration it reads
- P4-S012 [FACT] `StructureExitManager.__init__` (SEM L97-140) takes keyword-only arguments: adapter, state_store,
  zone_cache, config, logger, now_fn, and optional instrument_cache, order_monitor, candle_store, notifier, mode
  (default "LIVE"), sl_limit_offset_pct (default DEFAULT_SL_LIMIT_OFFSET_PCT, PM L159: 0.005) and enabled (default None)
  (L97-113). It stores them (L114-125; `float(sl_limit_offset_pct)` at L125) and derives:
  `_enabled = bool(getattr(config, "structure_exit_enabled", False) if enabled is None else enabled)` (L127-129);
  `_conf = str(getattr(config, "min_zone_confidence", "HIGH")).upper()` (L130); `_sl_buffer_pct =
  float(getattr(config, "sl_buffer_pct", 0.2))` (L131); `_break_buffer_pct = float(getattr(config,
  "break_buffer_pct", 0.0))` (L132); `_require_strong = bool(getattr(config, "require_strong_close", True))` (L133);
  `_break_frac = float(getattr(config, "break_strong_close_frac", 0.6))` (L134). It creates `_lock =
  threading.RLock()` (L136), the debounce map `_last_sl_move_candle_ts: Dict[str, str] = {}` (L138) and the flags
  `_subscribed = False`, `_running = False` (L139-140). The constructor makes no store, broker or network call.
- P4-S013 [FACT] (L1-078, P4 side) Range checks: the manager checks none of the six values it reads (L127-134: only
  `bool`, `str().upper()` and `float` conversions). The schema validates `min_zone_confidence` by membership in
  {"HIGH","MEDIUM","LOW"} (CL L1595-1600) and `break_strong_close_frac` to [0, 1] (CL L1602-1607); `sl_buffer_pct`,
  `break_buffer_pct` and `require_strong_close` have no validator (CL L1588-1607). `sl_limit_offset_pct` comes from the
  capital block, validated >= 0 and < 0.10 (CL L346, L357-362). Search: git grep of non-test *.py and *.yaml files for
  the five structure_exit key names finds no other reader or validator (readers: SEM L130-134; definitions CL
  L1589-1593; values SYS L635-639; the like-named `sr_detector.sl_buffer_pct` is a different field, CL L1211, SYS L540).
- P4-S014 [INTERPRETATION] Because the schema forbids extra keys and has defaults for every field (CL L1587-1593), the
  `getattr` fallbacks at SEM L128-134 apply only to a config object without those attributes (for example a test
  double); with the loaded StructureExitConfig the values are the configured ones. Committed values: sl_buffer_pct
  0.2, break_buffer_pct 0.0, require_strong_close true, break_strong_close_frac 0.6, min_zone_confidence HIGH (SYS
  L635-639; equal to the code defaults, CL L1589-1593).

### 1.4 Start, stop and the callback context
- P4-S015 [FACT] `start()` (SEM L144-161) returns at once when `_enabled` is false (L146-147); otherwise it sets
  `_running = True` (L148), registers `self.on_1m_close` with the candle store if one is set and not yet subscribed
  (L149-151) and logs INFO "structure_exit_manager.started" with subscribed, min_zone_confidence,
  require_strong_close, sl_buffer_pct and mode (L152-161). `stop()` (L163-171) sets `_running = False` (L165), calls
  `unregister_on_candle_close(self.on_1m_close)` inside a try that logs WARNING "structure_exit_manager.unsubscribe_failed"
  (L166-170) and sets `_subscribed = False` (L171). Neither takes `_lock`. The candle store's register is idempotent
  and its unregister ignores an unknown callback, both under the store's lock (CS L197-209).
- P4-S016 [FACT] The callback context: CandleStore.start() runs `_timer_loop` on a daemon thread named
  "candle-store-timer" (CS L110-118), which wakes at each `candle_interval_sec` boundary (main.py builds it with 60,
  L2940-2943) and calls `_close_candles()` (CS L233-251); that method builds the closed real candles and the
  FIX-020 synthetic flat candles (open = high = low = close = previous close, volume 0, `is_synthetic=True`; CS
  L313-347), snapshots the callback list under the lock (CS L353-360) and calls every callback for every candle
  serially, each inside `try/except Exception` that logs ERROR "CandleStore: callback raised" (CS L362-368). So
  `on_1m_close` and everything below it run on the "candle-store-timer" thread, one candle at a time, interleaved with
  the other close callbacks in registration order.
- P4-S017 [FACT] (L1-075, L1-061 and R-45, P4 side) The manager's only zone input is `self._zone_cache.get(symbol)`
  (SEM L204). It holds no reference to the warmer or the fetcher (constructor arguments, L97-113) and calls no enqueue
  or fetch (SEM L1-672 contain no such call), so it never asks for a symbol it holds to be warmed. The zones it reads
  are whatever the warmer put into the shared cache (main.py L3557-3568, L3820), not values from the committed build
  configuration.
- P4-S018 [FACT] (L1-079, P4 side) The manager does not register with the effect telemetry: SEM imports nothing from
  core/effect_telemetry (imports SEM L53-70) and creates no handle, and main.py's structure-exit block calls no
  `register_constructed` (main.py L3807-3837); the full list of registration calls in non-test code (git grep for
  `register_constructed(`, `_effect_handle(` and `effect_telemetry.handle(`) contains no structure-exit name. The EOD
  census prints, for an `expected-absent` entry whose name was never registered, "effect_census | <name>:
  NEVER-CONSTRUCTED [expected]" and raises MISMATCH(iii) only when the name is in the registered set
  (core/effect_telemetry.py L248-256).
- P4-S019 [INTERPRETATION] (L1-079) The census line for `structure_exit_manager` is therefore "NEVER-CONSTRUCTED
  [expected]" whether or not the manager is built, and the registry's MISMATCH(iii) check cannot fire for it; at the
  committed configuration the line is also true (P4-S010). The census mechanism is A15's (boundary).

## 2. The break decision and the structure exit (marking, resting-exit cancel, flatten) (E17)
STATUS: IN PROGRESS

## 3. The structure trail of the stop-loss (C10)
STATUS: IN PROGRESS

## 4. The exit-fill dispatcher and the exit-leg branches (FH-02, FH-03, FH-04)
STATUS: IN PROGRESS

## 5. The exit-fill handler and the trade close (FH-30, FH-33, FH-31)
STATUS: IN PROGRESS

## 6. The OCO sibling cancel (FH-32)
STATUS: IN PROGRESS

## 7. Later exit-leg events: partial, cancelled, rejected, failed, expired (B7)
STATUS: IN PROGRESS

## 8. Partial versus full exit, the close and the handoff to A12 (G27); the status writes in this code (A4 input)
STATUS: IN PROGRESS

## 9. Sequencing and guards against the other exit paths (E18, its own side)
STATUS: IN PROGRESS

## 10. FH-35 as used, and the configuration keys read (H29)
STATUS: IN PROGRESS

## 11. Locks, threads, callbacks, restart and errors for this code (H30 to H32), and precision and invalid values (C11)
STATUS: IN PROGRESS

## 12. Inherited items, M1 records and the M2 pointers (ID -> statements)
STATUS: IN PROGRESS

## 13. UNKNOWNs (H34) and points for the AUDIT
STATUS: IN PROGRESS

## 14. Boundary pointers met and scope questions
STATUS: IN PROGRESS
