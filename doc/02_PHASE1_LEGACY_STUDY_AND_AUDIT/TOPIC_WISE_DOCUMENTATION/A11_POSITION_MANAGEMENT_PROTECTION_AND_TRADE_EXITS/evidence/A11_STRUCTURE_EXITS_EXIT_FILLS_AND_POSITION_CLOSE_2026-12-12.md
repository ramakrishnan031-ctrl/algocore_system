# A11 evidence: structure exits, exit-leg events, exit fills and position close (part P4)

**Status:** APPROVED — evidence for the A11 STUDY, approved by Rama on 2026-12-21 with the A11 topic package (Decision Register, D-60)
**Date:** 2026-12-12
**Revision history:** First version, 2026-12-12: assembled from part P4 of the A11 fieldwork under D-52 D4. The part was written by one read-only helper (Round 3, run 6, 11-Dec-2026) and checked statement by statement against the baseline by a second read-only helper (Round 4, run 8, 11-Dec-2026); Claude's Round 4 E4 resolution record resolved the check, and the binding corrections record (Revision 1) governs P4-S145. 193 draft statements are carried with their original IDs and labels, in part order, each followed by the check's verdict and note: 181 as written; 12 in corrected form, with the draft wording kept below as "Draft wording:" (for lists, only the changed lines): the 6 statements with a CORRECTED verdict carry the marker "(corrected at check: P4 CHECK A, P4-Snnn)"; P4-S026, P4-S066 and P4-S174 carry "(corrected at E4: Round 4 record, section 5, H-4)" (paths), P4-S077 "(corrected at E4: Round 4 record, section 3, P4-M03; section 5, H-3)" (a pointer to the FH-38 sites) and P4-S090 "(corrected at E4: Round 4 record, section 3, writer's open point 9)" (two grep sites); P4-S145 carries "(binding correction BC-02, binding record Rev 1)" and reads exactly as the binding record's section 2 text. P4-S087 (CONFIRMED) carries a Resolution line from the Round 4 record (section 3), its text unchanged. 3 items that the check found missing, adopted by the Round 4 record, are carried under their own IDs in the section they belong to, marked "(added at check: P4 CHECK section B)" (P4-M01, P4-M02, P4-M03). No MISSED item of P4 is left unadopted and no sentence is removed. Total: 196 statements. Nothing dropped, merged or renumbered. Second version, 2026-12-13, at Claude's independent final check after the assembly check (Round 10, run 16); each change is marked with its point in Claude's Round 10 final check record (F-nn): P4-M01 and P4-M02 take the Round 4 record's lines in their text (F-01); the scope questions P4-S191, P4-S192 and P4-S193 become allocation notes, label FACT, as P7-S126 to P7-S128 (F-14 for P4-S192, whose premise rested on ledger Revision 2; F-17 for the other two), each with a Resolution line and its draft wording. Now 178 as written and 15 in corrected form; 196 statements. Approved by Rama on 2026-12-21 with the A11 topic package (Decision Register, D-60): status marked APPROVED; content unchanged.
**Purpose and scope:** Part P4 of the A11 STUDY fieldwork (part plan, section D, P4; D-52 D1): orders/structure_exit_manager.py (19 functions); FH-02 OP L1767-1786 (the fill dispatcher's exit side); FH-03 the exit-leg branches of A10's handlers; FH-04 OM's exit-leg status handling (studied for its exit legs, D-52 D1; ledger Revision 3 marking); FH-30 OP `_handle_exit_fill`; FH-31 OP `_format_exit_alert`; FH-32 OP `_cancel_oco_siblings` with `_resolve_adapter`; FH-33 OM `close_trade`; FH-35 where used. Questions E17, E18 (its own side), C10 (the structure trail), B7 (later exit-leg events: partial, cancelled, rejected), G27, A4 inputs (the status writes in this code); C11 and H29 to H34. Ledger items, primary (27): A01 M-28, M-31; A02 K-07, K-22; A03 R-02, R-03; A04 OA-12, CS-01, CS-10, MO-16, CG-02, CG-05, CG-07; A05 HA-16; A08 CZ-01, CZ-12, FC-05, FC-06, FC-11, VO-11, RT-02, XW-01, XW-02, XW-18, XW-20; A09 PD-20, FL-27.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf`), read on 11-Dec-2026 from the local read-only clone by static reading only; every repository-wide search excluded `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json` (D-07), none of which was opened. Nothing in the clone was written, run, imported, tested or installed, and no broker, scanner, webhook or other endpoint was contacted. Project records: algocore_system `main` at `1c164c94082b37d2eb473807416bcba953c5b878` (written `1c164c9`), read only.
**Related documents:** the A11 STUDY (`A11_STUDY_2026-12-12.md`); the other A11 evidence files (listed in the STUDY, section 20), in particular `A11_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_2026-12-12.md` (P1), `A11_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_2026-12-12.md` (P2), `A11_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_2026-12-12.md` (P7), `A11_SOURCE_FILE_INVENTORY_2026-12-12.md` and `A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md`; the Decision Register, D-07, D-17, D-21, D-25, D-42, D-48 B1/B2, D-49, D-52 (D1 to D5); the Master System Investigation Index, entries A04, A05, A08, A10 to A13; Documents 06, 07 and 08; the approved A01 to A10 records (cited by ID).

## 0. Conventions

- **Legacy baseline:** `trading-system-prod-snapshot` at commit 970aabf3c78d777d9d34549e021f7c8e756c7bdb (local read-only
  clone). DEAD / REFERENCE ONLY: static reading only; nothing run, imported, tested or installed. Every line reference is
  at the baseline (paths relative to the clone).
- **Abbreviations:** OP orders/order_placer.py; OM orders/order_manager.py; SEM orders/structure_exit_manager.py; SS
  core/state_store.py; ZA broker/zerodha_adapter.py; MON broker/order_monitor.py; CS data/candle_store.py; PM
  orders/price_math.py (A09); CL core/config_loader.py (A02); SYS config/system_config.yaml (committed values;
  production values UNKNOWN / NOT ESTABLISHED unless stated); EV core/events.py; ORC orders/order_reconciler.py (A12).
- **Labels:** FACT, INTERPRETATION, UNKNOWN / NOT ESTABLISHED, HISTORICAL, KNOWN DEFECT (provisional), OPEN QUESTION,
  written in brackets after the statement ID. What the code text shows is FACT; a consequence resting only on Python,
  standard-library or SQLite semantics is INTERPRETATION. No statement in this file carries KNOWN DEFECT (provisional)
  (Round 4 record, section 6; P4-S087 goes to the AUDIT stage as a candidate point). An inherited item's own
  classification is quoted unchanged, whatever it says.
- **Searches:** every git grep in the clone carried the D-07 exclusions; "non-test code" means every tracked *.py file
  outside tests/ (ops_dashboard/, scripts/ and reports/ included). A10 records were used as leads only. The thread of
  each path is named from its caller chain. No finding classification, no V2 proposal, no recommendation.
- **How the check is shown (statement format):** every draft statement is followed by "Check (P4 CHECK A): <VERDICT> —
  <the check's note, verbatim>". A corrected statement shows its final text, the marker line "(corrected at check: P4
  CHECK A, P4-Snnn)", "(corrected at E4: Round 4 record, <point>)" or "(binding correction BC-02, binding record Rev 1)",
  then the Check line, then, where the record adds to, narrows or departs from the check, "Resolution (<record>,
  <section or point>): <what it decided>", then "Draft wording:" with the writer's text quoted (for lists, "Draft
  wording (changed lines):"). A CONFIRMED statement shows the draft text and its Check line. An item that the check
  found missing carries its check ID and "(added at check: P4 CHECK section B)", then a "Resolution" line from the
  Round 4 record.
- **Security:** no credential value, account identifier, personal name other than Rama's, IP address, e-mail address, key
  fingerprint or absolute legacy machine path is written; credential variables by name only (D-07).
- **Working sources (not kept, D-17):** `A11_P4_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_DRAFT.md` (SHA-256
  `2a49a0f72a751f26ffdea344e7c681d53518adcbf939e3af6afc1d3a1c41ab27`), its check `A11_P4_CHECK.md` (SHA-256
  `1cbc02e65a77f603c6cde0fe2f095cdc87669b03d67a541c598005536fa43a1c`), Claude's
  `A11_ROUND4_CLAUDE_RESOLUTION_RECORD_2026-12-11.txt` (SHA-256
  `d85b706ff08a482eb0a9c2b73e83a48a215f5b9a5cd0911aa324f303f38962d7`) and `A11_ASSEMBLY_BINDING_CORRECTIONS_RECORD_REV1.md`
  (SHA-256 `2856aca58a83752c3e344a0720fa5e2cf2ee408505110269d4af797ba75165d9`); the inherited-handoff ledger, Revision 2
  as the writer used it (Revision 3 changes row FH-04's part marking to "P4 (studied: exit legs, D-52 D1)" and nothing
  else of P4's).

## 1. The structure-exit manager: construction, wiring, reachability at the committed configuration, inputs
Statements P4-S001 to P4-S019. Code: SEM L1-140 (module, constants, __init__), L144-171
(start, stop); main.py call sites only (A01).

### 1.1 The switches, the boot guard and the zone infrastructure (main.py, call sites only)
- P4-S001 [FACT] main.py reads the switches once at start-up: `_sr_cfg = app_config.system.sr_detector` (main.py
  L3421), `_v1_on = _sr_cfg.enabled` (L3422), `_v2_on = getattr(_sr_cfg, "wait_for_retest_enabled", False)` (L3423),
  `_struct_exit_cfg = app_config.system.structure_exit` (L3426) and `_struct_exit_on = getattr(_struct_exit_cfg,
  "structure_exit_enabled", False)` (L3427).
  Check (P4 CHECK A): CONFIRMED — main.py L3421-3423, L3426-3427 as quoted.
- P4-S002 [FACT] Boot guard (Q4(c)): when `_struct_exit_on is True` (main.py L3436), main.py re-runs the config
  auditor's group A with the loaded strategies and keeps only the finding coded "A4_structure_exit_trailing_sl"
  (L3437-3439); if there is one it logs CRITICAL "q4c_structure_exit_trailing_sl_contradiction", closes the store and
  returns 3 (L3440-3443). The A4 rule blocks when structure_exit_enabled is True and at least one enabled strategy has
  `trailing_sl_enabled is True` (core/config_auditor.py L222-239). The guard tests `is True`; the construction block
  below tests truthiness (`if _struct_exit_on:`, L3807). The schema types the flag as bool (CL L1588).
  Check (P4 CHECK A): CONFIRMED — main.py L3436-3443; core/config_auditor.py L222-239 (the auditor itself also tests `structure_exit_enabled ... is True`, L224, and counts only strategies with `enabled` truthy, default True, L228); CL L1588.
- P4-S003 [FACT] When `_v2_on or _struct_exit_on` (main.py L3549), main.py builds, inside one try, ZoneCache(ttl_sec=
  _sr_cfg.zone_cache_ttl_sec, now_fn=time_authority.now_ist) (L3557-3558), an OhlcFetcher (L3559-3562) and a ZoneWarmer
  (L3564-3568); any exception logs ERROR "sr_detector V2 ZoneWarmer wiring failed (no retest)" and leaves both None
  (L3569-3572). The warmer is also passed to the signal processor (main.py L3609), whose arrival hook enqueues the
  signal's symbol (signals/signal_processor.py L365-373; A06's and A08's, cited).
  Check (P4 CHECK A): CONFIRMED — main.py L3549, L3557-3558, L3559-3562, L3564-3568, L3569-3572; signals/signal_processor.py L365-373. Not exhaustive (the same try also imports, builds the zone knobs and scoring, L3550-3556, and calls `effect_telemetry.register_constructed("ohlc_fetchers")`, L3563); nothing stated is wrong.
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
  Check (P4 CHECK A): CONFIRMED — main.py L3807-3837 exactly as quoted; no `enabled=` keyword in L3817-3831.
- P4-S005 [FACT] Order at start-up: the SEM block (main.py L3807-3837) runs before `candle_store.start()` (L3922, the
  timer thread) and before `order_monitor.start()` (L3960); `candle_store.register_on_candle_close(_persist_candle)`
  follows at L3944. The retest block that also starts the warmer runs only when `_v2_on` and both objects exist
  (L3769, start L3796).
  Check (P4 CHECK A): CONFIRMED — candle_store.start() L3922, register_on_candle_close(_persist_candle) L3944, order_monitor.start() L3960; retest block L3769, warmer start L3796.
- P4-S006 [INTERPRETATION] (L1-080, P4 side) The manager can be built and started with the retest switch off: the
  zone infrastructure is built for `_v2_on or _struct_exit_on` (P4-S003) and the structure-exit block starts the warmer
  itself (P4-S004); with the retest switch off the RetestMonitor and the diverter are not built (main.py L3769). With
  `sr_detector.enabled` off and the structure-exit switch on, the market-data closure is still built because the test
  at main.py L3480 includes `_struct_exit_on` (`_sr_fetch_fn`, L3480-3487). Whether the warmed zones reach a held
  symbol without a new signal is A08 FC-11's subject (P4-S017).
  Check (P4 CHECK A): CONFIRMED — Label right (INTERPRETATION). main.py L3480-3487 includes `_struct_exit_on`; L3769 requires `_v2_on`.
- P4-S007 [FACT] Stop: `_shutdown(...)` (main.py L1599; parameter `structure_exit_manager=None`, L1617) calls
  `structure_exit_manager.stop()` inside a try whose except logs ERROR "structure_exit_manager.stop error" (L1737-1741),
  after `retest_monitor.stop()` (L1731-1735) and before `zone_warmer.stop()` (L1742-1746), `smart_tgt.stop()` (L1753),
  `tgt_retry_manager.stop()` (L1758), `order_reconciler.stop()` (L1762), `order_monitor.cancel_all_entry_orders()`
  (L1768), `order_monitor.stop()` (L1774) and `candle_store.stop()` (L1792). `_shutdown` has one call site, main.py
  L4252 (argument at L4269), after `_shutdown_event.wait()` (L4249): the stop runs on the main thread (grep of
  main.py for "_shutdown(": L1599 and L4252 only).
  Check (P4 CHECK A): CONFIRMED — main.py L1599, L1617, L1731-1746, L1753, L1758, L1762, L1768, L1774, L1792; call L4252 (argument L4269) after `_shutdown_event.wait()` L4249; grep of main.py gives "_shutdown(" at L1599 and L4252 only.
- P4-S008 [INTERPRETATION] A raise inside the try of P4-S004 after `start()` had registered the callback (the only
  later statement is the INFO log, main.py L3833-3834) would set `structure_exit_manager = None` (L3837) with the
  callback still registered, and `_shutdown` would then skip the stop (L1737). Static only; no such raise is evident in
  L3833-3834.
  Check (P4 CHECK A): CONFIRMED — Label right (INTERPRETATION); main.py L3832-3837, L1737.

### 1.2 Reachability at the committed configuration
- P4-S009 [FACT] Committed values (SYS): `sr_detector.enabled: true` (SYS L509), `sr_detector.wait_for_retest_enabled:
  false` (SYS L529), `structure_exit.structure_exit_enabled: false` (SYS L634). The schema default is also False
  (CL L1588, class StructureExitConfig L1577-1607, `extra="forbid"` L1587).
  Check (P4 CHECK A): CONFIRMED — SYS L509, L529, L634; CL L1577-1607 (`extra="forbid"` L1587, default False L1588).
- P4-S010 [INTERPRETATION] At the committed values `_v2_on` and `_struct_exit_on` are false, so neither the zone
  infrastructure (main.py L3549) nor the manager (L3807) is built, the boot guard does not run (L3436), and no SEM code
  runs in the process; every statement below about SEM's behaviour describes code that is reachable only with
  `structure_exit_enabled` set true. Production values: UNKNOWN / NOT ESTABLISHED.
  Check (P4 CHECK A): CONFIRMED — Label right. Non-test importers of SEM: main.py L3813 only (git grep, non-test *.py), so no SEM code runs when L3807 is false.
- P4-S011 [FACT] config/expected_managers.yaml (the effect-telemetry registry; header L1-23) lists `structure_exit_manager`
  with state `expected-absent` and the reason "structure_exit_enabled=false (yaml:532; ctor guard main.py:3296; import
  main.py:3292)" (L343-346). At the baseline the flag is at SYS L634 and the construction guard and import at main.py
  L3807 and L3813 (HISTORICAL: the reason's line numbers are those of an earlier tree).
  Check (P4 CHECK A): CONFIRMED — config/expected_managers.yaml L343-346 (header L1-24); the HISTORICAL tag on the reason's line numbers is right (flag now SYS L634, guard main.py L3807, import L3813).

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
  Check (P4 CHECK A): CONFIRMED — SEM L97-140 as quoted; PM L159 = 0.005. No store, broker or network call in L114-140.
- P4-S013 [FACT] (L1-078, P4 side) Range checks: the manager checks none of the six values it reads (L127-134: only
  `bool`, `str().upper()` and `float` conversions). The schema validates `min_zone_confidence` by membership in
  {"HIGH","MEDIUM","LOW"} (CL L1595-1600) and `break_strong_close_frac` to [0, 1] (CL L1602-1607); `sl_buffer_pct`,
  `break_buffer_pct` and `require_strong_close` have no validator (CL L1588-1607). `sl_limit_offset_pct` comes from the
  capital block, validated >= 0 and < 0.10 (CL L346, L357-362). Search: git grep of non-test *.py and *.yaml files for
  the five structure_exit key names finds no other reader or validator (readers: SEM L130-134; definitions CL
  L1589-1593; values SYS L635-639; the like-named `sr_detector.sl_buffer_pct` is a different field, CL L1211, SYS L540).
  Check (P4 CHECK A): CONFIRMED — SEM L127-134; CL L1588-1607, L346, L357-362. My own git grep of non-test *.py/*.yaml for the five key names finds only SEM L130-134, CL L1589-1607 and SYS L635-639, plus the distinct sr_detector field (CL L1211, SYS L540, read by main.py L3610 and screening/retest_monitor.py L297 from the sr_detector config).
- P4-S014 [INTERPRETATION] Because the schema forbids extra keys and has defaults for every field (CL L1587-1593), the
  `getattr` fallbacks at SEM L128-134 apply only to a config object without those attributes (for example a test
  double); with the loaded StructureExitConfig the values are the configured ones. Committed values: sl_buffer_pct
  0.2, break_buffer_pct 0.0, require_strong_close true, break_strong_close_frac 0.6, min_zone_confidence HIGH (SYS
  L635-639; equal to the code defaults, CL L1589-1593).
  Check (P4 CHECK A): CONFIRMED — Label right (INTERPRETATION); SYS L635-639 equal CL L1589-1593 defaults and the SEM getattr fallbacks.

### 1.4 Start, stop and the callback context
- P4-S015 [FACT] `start()` (SEM L144-161) returns at once when `_enabled` is false (L146-147); otherwise it sets
  `_running = True` (L148), registers `self.on_1m_close` with the candle store if one is set and not yet subscribed
  (L149-151) and logs INFO "structure_exit_manager.started" with subscribed, min_zone_confidence,
  require_strong_close, sl_buffer_pct and mode (L152-161). `stop()` (L163-171) sets `_running = False` (L165), calls
  `unregister_on_candle_close(self.on_1m_close)` inside a try that logs WARNING "structure_exit_manager.unsubscribe_failed"
  (L166-170) and sets `_subscribed = False` (L171). Neither takes `_lock`. The candle store's register is idempotent
  and its unregister ignores an unknown callback, both under the store's lock (CS L197-209).
  Check (P4 CHECK A): CONFIRMED — SEM L144-171; CS L197-209 (register under `self._lock`, idempotent `if fn not in`; unregister swallows ValueError).
- P4-S016 [FACT] The callback context: CandleStore.start() runs `_timer_loop` on a daemon thread named
  "candle-store-timer" (CS L110-118), which wakes at each `candle_interval_sec` boundary (main.py builds it with 60,
  L2940-2943) and calls `_close_candles()` (CS L233-251); that method builds the closed real candles and the
  FIX-020 synthetic flat candles (open = high = low = close = previous close, volume 0, `is_synthetic=True`; CS
  L313-347), snapshots the callback list under the lock (CS L353-360) and calls every callback for every candle
  serially, each inside `try/except Exception` that logs ERROR "CandleStore: callback raised" (CS L362-368). So
  `on_1m_close` and everything below it run on the "candle-store-timer" thread, one candle at a time, interleaved with
  the other close callbacks in registration order.
  Check (P4 CHECK A): CONFIRMED — CS L110-118 (thread "candle-store-timer", daemon), L233-251 (_timer_loop calls `_close_candles()` at L251), L313-347, L353-360, L362-368; main.py L2940-2943 (interval 60). Loop order is candle-major (for each candle, every callback, L363-366).
- P4-S017 [FACT] (L1-075, L1-061 and R-45, P4 side) The manager's only zone input is `self._zone_cache.get(symbol)`
  (SEM L204). It holds no reference to the warmer or the fetcher (constructor arguments, L97-113) and calls no enqueue
  or fetch (SEM L1-672 contain no such call), so it never asks for a symbol it holds to be warmed. The zones it reads
  are whatever the warmer put into the shared cache (main.py L3557-3568, L3820), not values from the committed build
  configuration.
  Check (P4 CHECK A): CONFIRMED — SEM L204 is the only zone read; no enqueue/fetch call in SEM L1-672; main.py L3557-3568, L3820.
- P4-S018 [FACT] (L1-079, P4 side) The manager does not register with the effect telemetry: SEM imports nothing from
  core/effect_telemetry (imports SEM L53-70) and creates no handle, and main.py's structure-exit block calls no
  `register_constructed` (main.py L3807-3837); the full list of registration calls in non-test code (git grep for
  `register_constructed(`, `_effect_handle(` and `effect_telemetry.handle(`) contains no structure-exit name. The EOD
  census prints, for an `expected-absent` entry whose name was never registered, "effect_census | <name>:
  NEVER-CONSTRUCTED [expected]" and raises MISMATCH(iii) only when the name is in the registered set
  (core/effect_telemetry.py L248-256).
  Check (P4 CHECK A): CONFIRMED — SEM imports L53-70; main.py L3807-3837 has no register call; my grep of non-test *.py for `register_constructed(`, `_effect_handle(`, `effect_telemetry.handle(` shows no structure-exit name; core/effect_telemetry.py L248-256 (handle() and register_constructed() are the only writers of `_constructed`, L102-120).
- P4-S019 [INTERPRETATION] (L1-079) The census line for `structure_exit_manager` is therefore "NEVER-CONSTRUCTED
  [expected]" whether or not the manager is built, and the registry's MISMATCH(iii) check cannot fire for it; at the
  committed configuration the line is also true (P4-S010). The census mechanism is A15's (boundary).
  Check (P4 CHECK A): CONFIRMED — Label right. core/effect_telemetry.py is on the A15 path list (Master Index, A15 "Paths"), so the boundary attribution holds.

## 2. The break decision and the structure exit (marking, resting-exit cancel, flatten) (E17)
Statements P4-S020 to P4-S053. Code: SEM L175-347 (callback, trade lookup, zone selection,
break test, exit), L349-510 (marking, cancel, flatten), L620-656 (broker reads, tick). Reachable only with
structure_exit_enabled true (P4-S010). Thread: "candle-store-timer" (P4-S016).

### 2.1 The 1-minute close and the trade it acts on
- P4-S020 [FACT] `on_1m_close(candle)` (SEM L175-185) returns unless `_enabled and _running` (L177-178), then calls
  `_process_close(candle)` inside `try/except Exception` that logs ERROR "structure_exit_manager.on_close_error" with
  the candle's symbol and the error text and does not re-raise (L179-185; docstring "NEVER raises", L176). Every
  exception that leaves the code below and is not caught earlier ends here.
  Check (P4 CHECK A): CONFIRMED — SEM L175-185.
- P4-S021 [FACT] `_process_close` (L187-225): returns if the candle has no symbol (L188-190); looks up the trade
  (L192) and returns if None (L193-194); maps `str(trade["direction"] or "").upper()` to LONG for "LONG"/"BUY" and
  SHORT for "SHORT"/"SELL" and returns for any other value (L195-201; tuples L78-79); reads the zone set and returns if
  None (L204-206); sets the reference price to `float(candle.high)` for LONG and `float(candle.low)` for SHORT
  (L214; rationale L208-213); selects a zone and returns if None (L215-217); if `_is_confirmed_break` is true it calls
  `_exit_on_break` and returns (L220-222), otherwise `_trail_sl` (L225). Each early return is silent (no log).
  Check (P4 CHECK A): CONFIRMED — SEM L187-225; tuples L78-79.
- P4-S022 [FACT] `_find_open_limit_triple_trade(symbol)` (L229-254) calls `self._store.get_open_intraday_positions()`
  inside a try; an exception logs ERROR "structure_exit.trade_lookup_failed" and returns None (L237-241). It keeps rows
  whose `symbol` equals the candle's and whose upper-cased `order_protocol` is "LIMIT_TRIPLE" (L242-246); none gives
  None (L247-248); more than one logs WARNING "structure_exit: %d open LIMIT_TRIPLE trades for %s; using first" and
  returns the first (L249-254). The store method (A03's; SS L1207-1250) selects trades with `status IN ('OPEN',
  'PARTIAL') AND qty_filled > 0` joined to their ENTRY order with `product IN ('MIS','CO')`, `GROUP BY t.trade_id ORDER
  BY t.symbol`, returning trade_id, signal_id, symbol, direction, qty_filled, order_protocol, entry_broker_order_id and
  entry_variety. The read runs on the timer thread's own SQLite connection (SS L215-225, L576-586).
  Check (P4 CHECK A): CONFIRMED — SEM L229-254; SS L1207-1250 (query text as stated); SS L215-225 (per-thread connection via threading.local), fetch_all L576-586.
- P4-S023 [INTERPRETATION] The trades the manager ignores: any status other than OPEN or PARTIAL (PENDING_FILL,
  EXITING, CLOSED and the rest), qty_filled 0, an ENTRY product other than MIS or CO (a CNC or NRML trade), protocol
  CO_PLUS_TGT, a trade with no ENTRY orders row (inner join), a direction outside the four accepted strings, and every
  LIMIT_TRIPLE trade on the same symbol after the first (the ORDER BY sorts by symbol only, so which same-symbol trade
  is "first" is not fixed by the SQL text). One store read of all open intraday trades is made for every candle of
  every symbol the candle store emits.
  Check (P4 CHECK A): CONFIRMED — Label right (INTERPRETATION); SS L1240-1248 (inner JOIN on ENTRY, ORDER BY t.symbol only).

### 2.2 The S&R values consumed and the zone selection (A08 outputs as consumed)
- P4-S024 [FACT] (L1-073, L1-074, L1-081, R-45, R-48, P4 side) The zone set comes from `ZoneCache.get(symbol)` (A08;
  sr_detector/zone_cache.py L41-49), which returns the stored ZoneSet, or None on a miss or when its age exceeds the TTL;
  the age is `now - warmed_at`, the time of the `put` (L36-39, L75-76). The manager applies no age, completeness or
  interval-count check of its own and reads only `zs.support`, `zs.resistance` and each zone's `confidence`,
  `band_low` and `band_high` (SEM L264-277, L289-292, L311, L341, L526-528); it never reads `warmed_at`, `score`,
  `touches`, `timeframes`, `evidence`, `kind` or `last_touch_ts` (search of SEM text). The TTL is
  `sr_detector.zone_cache_ttl_sec` (main.py L3557-3558; committed 1800, SYS L537). A08's UNKNOWN on the age's
  meaning (FC-05) stays with A08.
  Check (P4 CHECK A): CONFIRMED — sr_detector/zone_cache.py L36-39, L41-49, L75-76; SEM reads only support/resistance, confidence, band_low, band_high (L264-277, L289-292, L311, L341, L526-528); SYS L537 = 1800.
- P4-S025 [FACT] `_select_zone(zone_set, is_long, ref)` (L256-277): LONG takes the support zones whose
  `str(z.confidence).upper()` equals the configured class and whose `band_low < ref` (ref = candle high), returns None
  if there are none, else the one with the highest `band_high` (L263-270); SHORT takes the resistance zones with the
  class and `band_high > ref` (ref = candle low) and returns the one with the lowest `band_low` (L271-277). Both sides
  of the cache are consumed: support for LONG, resistance for SHORT (A08 FC-16, M2 pointer).
  Check (P4 CHECK A): CONFIRMED — SEM L256-277.
- P4-S026 [FACT] (L1-071, L1-072) The class test is equality with `_conf` (committed HIGH, SYS L639) on
  `ScoredZone.confidence`, a string documented as "HIGH" | "MEDIUM" | "LOW" (sr_detector/models.py L87-101, L96). A
  zone of any other class is never a candidate, so with MEDIUM or LOW configured (both valid, CL L1595-1600) only zones
  of exactly that class qualify. ScoredZone carries no confidence-class field; `confidence_class` (default
  "ANCHOR_ONLY") is a field of the analysis object (sr_detector/models.py L169-175, L207), which the manager never
  reads.
  (corrected at E4: Round 4 record, section 5, H-4)
  Check (P4 CHECK A): CONFIRMED — SEM L266, L273; sr_detector/models.py L87-101 (confidence L96); `confidence_class` is a field of SRAnalysis (models.py L189-207, L207; constant L175), not of ScoredZone; CL L1595-1600.
  Resolution (Round 4 record, section 5, H-4): format fix at assembly: "models.py" without its directory becomes
  sr_detector/models.py. Cosmetic.
  Draft wording:
  > - P4-S026 [FACT] (L1-071, L1-072) The class test is equality with `_conf` (committed HIGH, SYS L639) on
  > `ScoredZone.confidence`, a string documented as "HIGH" | "MEDIUM" | "LOW" (sr_detector/models.py L87-101, L96). A
  > zone of any other class is never a candidate, so with MEDIUM or LOW configured (both valid, CL L1595-1600) only zones
  > of exactly that class qualify. ScoredZone carries no confidence-class field; `confidence_class` (default
  > "ANCHOR_ONLY") is a field of the analysis object (models.py L169-175, L207), which the manager never reads.
- P4-S027 [INTERPRETATION] The manager's trail and break therefore act on whichever zones A08's scorer labelled with
  the configured class (A08 CZ-01's account of how HIGH is reached is not re-studied here), with no further test of
  the number of intervals, methods or touches behind the zone (L1-074).
  Check (P4 CHECK A): CONFIRMED — Label right (INTERPRETATION).

### 2.3 The break decision (E17)
- P4-S028 [FACT] `_is_confirmed_break(candle, zone, is_long)` (L281-298): `close = float(candle.close)` and `buf =
  self._break_buffer_pct / 100.0` (L286-287); LONG: `broke = close < zone.band_low * (1.0 - buf)` and `strong =
  _strong_close(candle, self._break_frac, is_long=False)` (L288-290); SHORT: `broke = close > zone.band_high * (1.0 +
  buf)` and `strong = _strong_close(candle, self._break_frac, is_long=True)` (L291-293); False if not broke (L294-295);
  False if `_require_strong` and not strong (L296-297); else True (L298).
  Check (P4 CHECK A): CONFIRMED — SEM L281-298.
- P4-S029 [FACT] (L1-077, R-46, P4 side) `_strong_close` is a private A08 name imported directly (SEM L67-70: "reuse
  Phase A's pure strong-close predicate"); its contract (sr_detector/retest_confirm.py L130-137): `rng = c.high -
  c.low`; for `rng <= 0` it returns `c.close >= c.high` (is_long) or `c.close <= c.low`; otherwise `pos = (c.close -
  c.low) / rng` (is_long) or `(c.high - c.close) / rng`, and returns `pos >= frac`. The manager passes
  `break_strong_close_frac` (committed 0.6) with the polarity inverted (LONG break -> is_long False; docstring L282-285).
  Check (P4 CHECK A): CONFIRMED — Import SEM L70 (comment L67-69); sr_detector/retest_confirm.py L130-137 as stated.
- P4-S030 [INTERPRETATION] At the committed 0.6 a LONG break needs the close at least 60% of the way down from the
  candle's high (the lowest 40% of the range), and a SHORT break the close at least 60% of the way up from its low; the
  "frac" is used as a position within the range, which is the reading A08 RT-02 and OIR A08-22 discuss (A08's).
  Check (P4 CHECK A): CONFIRMED — Label right. For LONG (is_long=False) `pos = (high - close)/rng >= 0.6`, i.e. the close in the lowest 40% of the range; the ledger names RT-02 (L1-077) and OIR A08-22 on this reading.
- P4-S031 [INTERPRETATION] (L1-059, P4 side) The manager never reads `CandleData.is_synthetic` (no occurrence in SEM
  text). For a synthetic flat candle (open = high = low = close = previous close, CS L331-347) the zone is selected
  with ref = that close and `band_low < close` (LONG), so `close < band_low * (1 - buf)` cannot hold for buf >= 0 (the
  committed 0.0): a synthetic candle cannot confirm a break at committed values (symmetrically for SHORT). With a
  negative break_buffer_pct (unchecked, P4-S013) it could, and `_strong_close` would then return True through its
  degenerate-bar branch. A synthetic candle can still drive the trail (section 3): it selects a zone and carries a
  new candle timestamp past the debounce.
  Check (P4 CHECK A): CONFIRMED — Label right (INTERPRETATION). CS L331-347 (flat synthetic candle, ts = close_ts); SEM L266, L289 (for band_low >= 0 and buf >= 0, `close < band_low*(1-buf)` cannot hold when `band_low < close`); degenerate branch retest_confirm.py L134-135.
- P4-S032 [INTERPRETATION] (E17) The decision consumes: the candle's close (break), high and low (selection and strong
  close), the selected zone's band and class, and three configured values (break_buffer_pct, require_strong_close,
  break_strong_close_frac). It does not consume the LTP, volume, the trade's SL, target or entry price, the time of
  day or the position's P&L (SEM L281-298), and it is evaluated before the trail on every candle (L219-225).
  Check (P4 CHECK A): CONFIRMED — SEM L281-298, L219-225.

### 2.4 The exit: EXITING, the resting-exit cancel, the flatten and the alert
- P4-S033 [FACT] `_exit_on_break(trade, candle, zone, is_long)` (L300-347) logs WARNING "structure_exit.confirmed_break"
  with trade, symbol, direction, close and band (L305-313); step 1: if `_mark_exiting(trade_id)` is False it logs ERROR
  "structure_exit.exit_aborted_no_exiting_mark" and returns (L317-322); step 2: `_cancel_trade_resting_exits(trade_id)`
  (L325); step 3: `_flatten_one(trade, symbol, is_long)` (L328); then, with a notifier, `notifier.send(severity=
  "WARNING", title=f"[{mode}] STRUCTURE BREAK EXIT — {symbol}", body=<trade, direction, close, band, "EXITING → cancel
  SL/TGT → marketable flatten">, source_module="structure_exit_manager")` inside `try/except Exception: pass`
  (L330-347). Steps 2 and 3 return None; nothing after step 1 is checked.
  Check (P4 CHECK A): CONFIRMED — SEM L300-347.
- P4-S034 [INTERPRETATION] The alert is sent after every exit that passed step 1, including when the flatten was
  skipped (broker flat, no quantity) or its order failed; the body does not distinguish these, and a failed send leaves
  no log line (L346-347).
  Check (P4 CHECK A): CONFIRMED — Label right; SEM L330-347 (`except Exception: pass`, no log).
- P4-S035 [FACT] (L1-028, P4 side) `_mark_exiting` (L349-363): in one store transaction, `UPDATE trades SET status = ?,
  updated_at = ? WHERE trade_id = ?` with ("EXITING", `_now_iso()`, trade_id) (L351-356); returns True; any exception
  logs ERROR "structure_exit.mark_exiting_failed" and returns False (L358-363). No from-state predicate; the row count
  is not read. The transaction is `BEGIN IMMEDIATE` ... `COMMIT`, with ROLLBACK and re-raise on an exception (SS
  L506-543).
  Check (P4 CHECK A): CONFIRMED — SEM L349-363; SS L505-543 (BEGIN IMMEDIATE L531, COMMIT L533, ROLLBACK L536, re-raise L541).
- P4-S036 [INTERPRETATION] (L1-028) The trigger `trg_trades_terminal_status_guard` aborts a status UPDATE whose old
  status is CLOSED, CLOSED_MANUAL, FAILED, CANCELLED or REJECTED* and whose new status differs (core/schema.sql
  L291-300). So, between the lookup (OPEN or PARTIAL) and this UPDATE: a trade closed meanwhile makes the UPDATE raise,
  and the manager aborts this candle (L317-322) and finds no open trade on the next; a trade marked EXITING by another
  path (kill switch, emergency exit) is updated EXITING -> EXITING without error and the manager goes on to cancel and
  flatten; a trade_id with no row updates nothing and returns True.
  Check (P4 CHECK A): CONFIRMED — Label right. core/schema.sql L291-300 (RAISE(ABORT) only when NEW.status <> OLD.status from a terminal OLD); EXITING is in the trades CHECK (core/schema.sql L159).
- P4-S037 [FACT] `_cancel_trade_resting_exits` (L365-410): `fetch_all("SELECT order_id, leg FROM orders WHERE trade_id
  = ? AND leg IN ('SL','TGT') AND status NOT IN ('CANCELLED','FAILED','EXPIRED','COMPLETE')")` (L369-374); a read
  exception logs WARNING "could not query resting exits" and returns (L375-379). Per row: the order_id is read with
  KeyError/IndexError/TypeError skipped (L382-385) and an empty id skipped (L386-387); `self._adapter.cancel_order(oid)`
  is called with one argument, so variety "regular" (ZA L1021-1025) (L388-389); an exception logs WARNING "cancel
  resting %s order %s failed" and continues with no DB write (L390-395); otherwise a new transaction runs `UPDATE
  orders SET status = 'CANCELLED', updated_at = ? WHERE order_id = ?` (L396-402), any exception there is swallowed with
  `pass` (comment "broker cancel is what matters; reconciler finalizes DB", L403-404), and the row is counted (L405); an
  INFO line gives the count when it is above zero (L406-410). The module constants `_SL_LIVE_EXCLUDE` and
  `_RESTING_EXIT_EXCLUDE` (L75-76) are not referenced anywhere (git grep of non-test code); the SQL repeats literals.
  Check (P4 CHECK A): CONFIRMED — SEM L365-410; ZA L1021-1025 default variety "regular". My git grep (all tracked files) finds `_SL_LIVE_EXCLUDE`/`_RESTING_EXIT_EXCLUDE` only at SEM L75-76 plus comments/docs (orders/breakeven_manager.py L399 comment, a docs/audit file, a test).
- P4-S038 [FACT] (L1-043, L1-029) The cancel's return value is neither assigned nor read (L389).
  ZA.cancel_order returns CancelResult(success=False, reason=str(exc)) instead of raising when the Kite call fails
  (ZA L1026-1030, L1060-1074); only its rate-limit acquire, outside that try, can raise (ZA L1058; BrokerRateLimitError
  or RateLimitAbortedError, broker/rate_limiter.py L177-246). So a refused or failed cancel is followed by the CANCELLED
  write and counted as cancelled; only a raised exception skips the write. The UPDATE has no status predicate
  (L398-401) and `orders.status` has no trigger (core/schema.sql: the only trigger on status is the trades one,
  L291-300). The status exclusion list has four values; REJECTED cannot be stored in `orders.status` (CHECK list,
  core/schema.sql L343-346; the monitor maps a Kite REJECTED to FAILED, MON L782-783).
  Check (P4 CHECK A): CONFIRMED — ZA L1026-1030 (docstring), L1058 (acquire outside the try), L1060-1074 (CancelResult success=False); core/schema.sql L291-300 (only trigger on a status), L343-346 (orders CHECK has no REJECTED); MON L782-783.
- P4-S039 [INTERPRETATION] After a refused cancel the row says CANCELLED while the leg may still be live at the
  broker, and a leg that filled (COMPLETE) or part-filled (PARTIAL) between the SELECT and the UPDATE is overwritten to
  CANCELLED; the flatten follows (step 3), so a leg left live could fill after the flatten and open a reverse position,
  the outcome the comment at L324 names. A live order with no orders row is not selected at all. Whether any of this
  happened at runtime: UNKNOWN / NOT ESTABLISHED.
  Check (P4 CHECK A): CONFIRMED — Label right (INTERPRETATION).
- P4-S040 [FACT] `_flatten_one(trade, symbol, is_long)` (L412-510): `held_qty = _broker_mis_qty(symbol)` (L420); if
  held_qty is 0 it logs INFO "%s already flat at broker — skipping flatten (no double-exit)" and returns (L421-426);
  `local_qty = abs(int(trade["qty_filled"] or 0))` (L428); `use_qty` is held_qty when not None and > 0, else local_qty
  (L429); use_qty <= 0 logs WARNING "no qty to flatten" and returns (L430-432); the side is "SELL" for LONG and "BUY"
  for SHORT (L434); `tick = _tick_for(symbol)` (L435); `ltp = _ltp(symbol, fallback=0.0)` (L436); with a positive LTP,
  `price = marketable_limit_price(exit_side, ltp, EMERGENCY_EXIT_BUFFER_PCT, tick)` and LIMIT, otherwise 0.0 and MARKET
  (L437-442).
  Check (P4 CHECK A): CONFIRMED — SEM L412-442.
- P4-S041 [FACT] (A04 contract) `_broker_mis_qty` (L620-632) calls `adapter.get_positions()` inside a try; an exception
  logs WARNING "get_positions failed (flatten gate)" and returns None (L624-628); it returns `abs(int(p.qty or 0))` for
  the first position whose symbol matches and whose product is "MIS" (L629-631), else 0 (L632). ZA.get_positions in
  Live acquires a limiter token outside its try (ZA L1266), raises translated Kite errors (L1268-1271), and returns one
  Position per kite "net" row with non-zero quantity (signed qty, product as the broker string), or [] when the response
  is not a dict (L1276-1288).
  Check (P4 CHECK A): CONFIRMED — SEM L620-632; ZA L1266 (acquire outside try), L1268-1271, L1276-1288. Not stated: the int()/float() conversions of each row (ZA L1278-1288) are outside the try too, so a malformed row raises out of get_positions; SEM's L626 catches it and returns None (the local-quantity flatten).
- P4-S042 [INTERPRETATION] (R-10 A04 RD-05, A11 side) A None or unexpected positions response becomes [] (ZA L1277),
  which the manager reads as "flat at broker" (L632), so the flatten is skipped (L421-426) after the trade was already
  marked EXITING and its resting SL/TGT cancels sent (L317-325): the position would be left with no exit order from this
  path and, where the cancels took effect, no resting legs. A broker position under a product string other than "MIS"
  is likewise read as flat. Only an exception from get_positions leads to the local-quantity flatten. Whether such a
  response occurred: UNKNOWN / NOT ESTABLISHED. The EXITING trade's later resolution is A12's (section 8).
  Check (P4 CHECK A): CONFIRMED — Label right (INTERPRETATION); ZA L1277; SEM L629-632, L421-426, L317-325.
- P4-S043 [INTERPRETATION] The broker quantity is per symbol and product, not per trade: with two open LIMIT_TRIPLE
  trades on one symbol (P4-S022 picks the first) the flatten would use the symbol's whole net MIS quantity while only
  the first trade is marked EXITING; and the broker quantity is preferred to the trade's qty_filled even when larger
  (L429).
  Check (P4 CHECK A): CONFIRMED — Label right; SEM L429, L629-631; SS L1247-1248.
- P4-S044 [FACT] (L1-045, L1-011, L1-086, P4 side; C11) The flatten price: the tick is `_tick_for` (L647-656):
  DEFAULT_TICK 0.05 (PM L27) with no instrument cache, when `tick_size` raises, or when the tick is falsy or not > 0;
  main.py passes the shared `instrument_cache` (main.py L3824). The buffer is the module constant
  EMERGENCY_EXIT_BUFFER_PCT (PM L124: 0.01), imported at SEM L62 and used at L438; the manager never reads
  `capital.emergency_exit_buffer_pct` (SYS L206: 0.01; CL L351, validator L374-379): the constructor has no buffer
  argument (L97-113) and SEM text has no other buffer read. The rounding is A09's `marketable_limit_price` (PM
  L127-153): `round_to_tick(ltp * (1 - buffer), tick, mode="down")` for SELL and `mode="up"` with `(1 + buffer)` for
  BUY, away from the LTP. The adapter then snaps a LIMIT price to the nearest tick of its own tick source (ZA L567-569,
  L1436-1452), with DEFAULT_TICK for a missing or non-positive tick (ZA L1383-1407).
  Check (P4 CHECK A): CONFIRMED — SEM L647-656, L62, L438; PM L27, L124, L127-153; SYS L206; CL L351, L374-379; ZA L567-569, L1383-1407, L1436-1452; main.py L3824.
- P4-S045 [INTERPRETATION] At the committed values the constant equals the configured buffer (both 0.01), so the
  difference has no effect; a configured value other than 0.01 would not reach this path. The manager and the adapter
  read the same InstrumentCache object (main.py L3824; P2-S149 as corrected by the P2 check), and on a common tick the
  adapter's nearest snap of an exact tick multiple leaves it unchanged (Decimal rounding, broker/slippage_engine.py
  L175-186); they differ only where the manager falls back to 0.05 and the adapter does not, a NaN tick (SEM's `t and t
  > 0` is False for NaN, the adapter's `tick <= 0` is also False for NaN, ZA L1397).
  Check (P4 CHECK A): CONFIRMED — Label right. Same InstrumentCache object proved from code: main.py L2441 (load), L2522 (`broker_adapter.set_instrument_cache(instrument_cache)`), L3824; broker/slippage_engine.py L175-186; NaN case SEM L654, ZA L1397.
- P4-S046 [FACT] The order: `adapter.place_order(symbol=symbol, side=exit_side, qty=use_qty, price=price,
  order_type=order_type, intent="INTRADAY", tag=truncate_tag_for_broker("STRUCT_EXIT"))` (L444-453), so variety
  "regular", trigger 0.0 and market_protection None (ZA L494-506). The tag is the fixed 11-character "STRUCT_EXIT"
  (cut at 16 characters, core/ids.py L104-124), carrying no trade identity. Any exception logs CRITICAL "structure_exit:
  flatten place_order failed for %s: %s" and returns (L454-458): no retry, no MARKET fallback after a failed LIMIT, no
  orders row, no track, and no alert from `_flatten_one` (the caller's alert still follows, P4-S033). The exceptions
  that can arrive include ValueError from validation (ZA L560-562), ProductNotSupportedError (ZA L587), the limiter's
  BrokerRateLimitError and RateLimitAbortedError (ZA L622) and the translated Kite errors (ZA L655-661).
  Check (P4 CHECK A): CONFIRMED — SEM L444-458; ZA L494-506 (defaults), L560-562, L587, L622, L655-661; core/ids.py L104-124 (`tag[:16]`).
- P4-S047 [FACT] (R-09 A04 OA-16, added side) The MARKET branch (price 0.0) passes no `market_protection`, so the
  adapter omits the field (ZA L505, L531-534, L653; "omits" rests on the adapter's comment on kiteconnect, as the P2
  check notes); A04's opt-in band is not used by this caller. Whether the broker applied a default protection:
  UNKNOWN / NOT ESTABLISHED.
  Check (P4 CHECK A): CONFIRMED — ZA L505, L531-534, L647-653 (price None for MARKET, market_protection passed as None); the "omits" rests on the adapter comment, as stated; broker behaviour UNKNOWN as stated.
- P4-S048 [FACT] After acceptance, with an order monitor set, `order_monitor.track(internal_order_id=
  placed.internal_order_id, broker_order_id=placed.broker_order_id, symbol=symbol, side=exit_side, qty=use_qty,
  expected_price=placed.price, placed_at=placed.ts, leg="EOD")` runs inside a try that logs WARNING "order_monitor.track
  failed" (L460-477). MON.track (A04) replaces an expected price <= 0 (the MARKET branch) with an LTP fetched at that
  moment (MON L284-285) and raises ValueError for an internal id already watched (MON L289-293).
  Check (P4 CHECK A): CONFIRMED — SEM L460-477; MON L284-285, L289-293.
- P4-S049 [FACT] Then, in one transaction, `INSERT OR IGNORE INTO orders (order_id, trade_id, leg, leg_index,
  transaction_type, order_type, product, variety, qty_requested, price, trigger_price, status, qty_filled,
  avg_fill_price, placed_at, updated_at) VALUES (<broker id>, trade_id, 'EOD', 0, exit_side, order_type, 'MIS',
  'regular', use_qty, db_price, NULL, 'OPEN', 0, NULL, ts_iso, ts_iso)` with db_price = the manager's price for LIMIT
  and NULL for MARKET, and ts_iso from `placed.ts` (L479-499); an exception logs WARNING "EOD leg insert failed"
  (L500-501). A WARNING "structure_exit.flattened" with trade, symbol, side, qty, type, price and broker id closes the
  method (L503-510).
  Check (P4 CHECK A): CONFIRMED — SEM L479-510.
- P4-S050 [FACT] The manager never writes to OrderPlacer's `_fill_map`: it holds no reference to the placer
  (constructor L97-113); the map is filled by the placer's own placements and its restart rehydration (OP L645-647;
  OP.rehydrate_fill_map L773-839, FH-37, cited); and `OP._on_order_filled` returns without action for an internal id not
  in the map (OP L1774-1780). OP's own comment says the same of the EOD square-off: "EOD is reserved for
  eod_squareoff-originated tracks ... even though eod_squareoff does not currently populate _fill_map" (OP L403-404).
  Check (P4 CHECK A): CONFIRMED — Writes to `_fill_map` in non-test code are all inside OP (OP L824 rehydration; placements L1590, L1630, L1655, L2634, L2786, L3050, L3071, L3278, L3708, L3729, L3977; pops L1695, L1811, L1944, L2100, L2296); no other module writes it (git grep). SEM holds no placer reference (L97-125). OP L1774-1780; comment OP L403-404.
- P4-S051 [INTERPRETATION] So the comment at SEM L460-461 ("so the fill flows through to close the trade") is not
  borne out within the same process: the flatten's OrderFilled (MON L999-1012) reaches no handler that closes the
  trade, release_used is not called and PositionClosed is not published; the order monitor's status event updates the
  EOD row (section 4) and the trade stays EXITING until A12's stuck-EXITING check acts (section 8). After a restart the
  row may be rehydrated into the placer's map (section 11).
  Check (P4 CHECK A): CONFIRMED — Label right (INTERPRETATION). OrderFilled published at MON L999-1012 with the adapter's internal id; sync subscriber OP L693 returns (OP L1778-1780); the only other subscriber, the slippage recorder (orders/slippage_recorder.py L113, async), only writes execution-log rows. Stuck-EXITING resolution is ORC's (orders/order_reconciler.py L948-951, L1502-1518; A12). KNOWN DEFECT rule (A01_AUDIT section 1.6): (a) holds (a hand-off mechanism, `track(..., leg="EOD")`, SEM L460-477, whose comment says the fill closes the trade); (b) holds (the OrderFilled internal id is never in `_fill_map`, so OP returns at L1778-1780 every time); (c) fails (reachable only with structure_exit_enabled true, not selected by the committed configuration, SYS L634; precedent A01 C7c); (d) holds (SEM L460-461 comment). So INTERPRETATION is the supported label. Writer's open point 1: see section D.
- P4-S052 [INTERPRETATION] `track` precedes the INSERT (L462-477, then L479-501): a status event for the order
  published by the poll thread before the INSERT commits updates no row (OM's `UPDATE orders ... WHERE order_id = ?`,
  OM L741-752), and the INSERT then writes status 'OPEN' and qty 0 for an order that may already be filled; the
  store's rehydration query would later select such a row as open (SS L1074-1075). Runtime timing: UNKNOWN / NOT
  ESTABLISHED.
  Check (P4 CHECK A): CONFIRMED — Label right (INTERPRETATION). SEM L462-477 then L479-501; OM L148-171, L737-752 (`WHERE order_id = ?`, no row matched raises nothing); SS L1074-1075.
- P4-S053 [FACT] `_ltp(symbol, fallback)` (L634-645) calls `adapter.get_quote([symbol])`; any exception returns the
  fallback (L637-640); it reads `quotes.get(symbol)` (ZA returns keys with the "NSE:" prefix stripped, ZA L1774) and
  returns the fallback when it is missing (L641-643) or when `float(last_price or 0.0)` is not > 0 (L644-645). For the
  flatten the fallback is 0.0, which selects MARKET (L436-442).
  Check (P4 CHECK A): CONFIRMED — SEM L634-645; ZA L1774.
- P4-M02 [FACT] (intent source for P4-S039, P4-S145, AP-04 and the KNOWN DEFECT test (d) there) The kill switch's
  `_cancel_trade_resting_exits`, which SEM's comment says it mirrors (SEM L367), writes CANCELLED only `WHERE order_id
  = ? AND status NOT IN (<terminal set>)` and logs INFO when the write is a no-op, with a comment ("M-C8") that names
  the overwrite of a filled exit as the outcome to avoid (capital/kill_switch.py L1600-1603, L1642-1659). SEM's UPDATE
  has no such predicate (SEM L396-402). Like SEM, the kill switch does not read the cancel's result (KS L1634-1640);
  only the status guard differs. The draft cites KS L1651 only in a grep list (draft L466) and does not record this
  contrast.
  (added at check: P4 CHECK section B)
  (corrected at E4: Round 4 record, section 3, MISSED; applied in the text at final check, F-01)
  Resolution (Round 4 record, section 3, MISSED): UPHELD: the kill switch's resting-exit cancel, which SEM says it
  mirrors (SEM L367), writes CANCELLED only where the status is not terminal, with the "M-C8" comment naming the
  overwrite of a filled exit as the harm (capital/kill_switch.py L1600-1603, L1642-1659); SEM's UPDATE (L396-402) has no
  such guard. An intent source for P4-S039, P4-S145, AP-04 and condition (d); condition (c) still fails
  (structure_exit_enabled false as committed). Consistent with BC-02's "without a status predicate".

## 3. The structure trail of the stop-loss (C10)
Statements P4-S054 to P4-S074. Code: SEM
L514-598 (_trail_sl), L602-618 (_get_sl_leg), L634-665 (_ltp, _tick_for, _candle_ts); PM L30-57, L162-217 (A09, call
site only); ZA L1084-1155 (A04 contract). Reachable only with structure_exit_enabled true (P4-S010). Thread:
"candle-store-timer" (P4-S016).

### 3.1 When the trail runs, the new stop, the stop it is compared with, and the guards
- P4-S054 [FACT] `_trail_sl(trade, candle, zone, is_long)` (SEM L514-598) has one caller, `_process_close` (L225; git
  grep of "_trail_sl" in non-test code finds only L225 and the def, L514). It runs for a candle for which the trade, the
  zone set and a zone were found and `_is_confirmed_break` returned False (L215-225), so it receives the zone selected
  with ref = the candle's high (LONG) or low (SHORT) (L214-215; P4-S025). A candle that closed through the band without
  a strong close is not a confirmed break (L294-298) and reaches the trail too.
  Check (P4 CHECK A): CONFIRMED — git grep "_trail_sl" in non-test code: SEM L225 and L514 only. SEM L214-225, L294-298.
- P4-S055 [FACT] Debounce (SE6; docstring L25, L39): under `self._lock` (an RLock, L136) the method returns when
  `self._last_sl_move_candle_ts.get(trade_id) == candle_ts` (L519-522); `candle_ts` is `candle.ts.isoformat()`,
  `str(candle.ts)` when isoformat raises, or "" when the candle has no ts (L517, L658-665). The map is written only
  after a successful modify (L579-581) and is never pruned or cleared: its only uses in SEM are L138, L521 and L581
  (git grep), and it lives in memory only (SE7, docstring L40-42).
  Check (P4 CHECK A): CONFIRMED — SEM L136, L517-522, L579-581, L658-665; uses of `_last_sl_move_candle_ts` in non-test code: L138, L521, L581 only (git grep).
- P4-S056 [INTERPRETATION] The debounce skips a trail only for a candle whose timestamp string equals that of the last
  successful move for the trade; a modify that failed or raised leaves it unset (comment L591), so the next candle
  retries. As the trail runs once per candle callback on one thread (P4-S016), it acts only when the same candle is
  delivered again; candles without a ts share the key "", so after one successful move on such a candle every later
  one for that trade would be skipped. Entries for closed trades stay until the process ends.
  Check (P4 CHECK A): CONFIRMED — Label right (INTERPRETATION). Note: every CandleData from the store carries `ts=close_ts` (CS L325, L343), so the "" key arises only for a candle object without ts (a test double).
- P4-S057 [FACT] (L1-014, L1-076) The new stop: `tick = self._tick_for(symbol)` (L524; tick source P4-S044); LONG
  `new_sl_raw = zone.band_low * (1.0 - self._sl_buffer_pct / 100.0)` (L526), SHORT `zone.band_high * (1.0 +
  self._sl_buffer_pct / 100.0)` (L528); `new_sl = round_to_tick(new_sl_raw, tick, mode="nearest")` (L529). A09's helper
  quantizes `Decimal(str(price)) / Decimal(str(tick))` with ROUND_HALF_UP and multiplies back (PM L48-57); its `round(
  price, 2)` branch for tick <= 0 (PM L46-47) is never taken here, since `_tick_for` returns a positive tick or
  DEFAULT_TICK (SEM L650-656). The buffer is `structure_exit.sl_buffer_pct`, used as a percentage (divided by 100):
  constructor `float(getattr(config, "sl_buffer_pct", 0.2))` (L131), loader field default 0.2 with no validator (CL
  L1589; the class's two validators are L1595-1607), committed 0.2 (SYS L635).
  Check (P4 CHECK A): CONFIRMED — SEM L524-529, L131, L650-656; PM L46-57; CL L1589, L1595-1607; SYS L635.
- P4-S058 [FACT] (L1-014, L1-076) Nothing ties `structure_exit.sl_buffer_pct` to `sr_detector.sl_buffer_pct`
  (committed 0.2, SYS L540; loader field CL L1211). A git grep for "sl_buffer_pct" in all non-test *.py and YAML files
  finds: the structure-exit key read only at SEM L131 (logged at L158); the sr_detector key passed by main.py as
  `retest_sl_buffer_pct=_sr_cfg.sl_buffer_pct` to the signal processor (main.py L3610; signal_processor L188, L232,
  L2438-2441) and read by the retest monitor's own `getattr(config, "sl_buffer_pct", 0.2)` with `config=_sr_cfg`
  (screening/retest_monitor.py L297, L356-358; main.py L3791); and A08's V1 proposal field `retest_sl_buffer_pct`
  (CL L1182, default 0.3; sr_detector/flags.py L42, L180-185; sr_detector/zone_builder.py L74). No validator, auditor
  rule or assignment relates the structure-exit key to the others; "match Phase A" is a comment (SYS L635; CL L1589).
  The formula shape at SEM L526-528 is the same as at retest_monitor L356-358 and signal_processor L2438-2441.
  Check (P4 CHECK A): CONFIRMED — My grep matches. Precision: the reader at screening/retest_monitor.py L297 is `RetestDiverter.__init__` (class at L264), built at main.py L3789-3792 with `config=_sr_cfg` (L3791), not the RetestMonitor class; the reference given is right.
- P4-S059 [FACT] The stop it is compared with comes from the database: `sl_row = self._get_sl_leg(trade_id)` (L531).
  `_get_sl_leg` (L602-618) runs, through `fetch_one` on the timer thread's own connection and outside any transaction
  (SS L564-574, L215-225), `SELECT order_id, trigger_price, price FROM orders WHERE trade_id = ? AND leg = 'SL' AND
  status NOT IN ('CANCELLED','COMPLETE','REJECTED','FAILED') ORDER BY placed_at LIMIT 1` (L606-611); an exception logs
  ERROR "structure_exit.sl_lookup_failed" and returns None (L613-618). None returns silently (L532-533); the modify
  target is the row's `order_id`, the broker id (L534; docstring L603-604); `current_sl = float(sl_row["trigger_price"]
  or sl_row["price"] or 0.0)` (L535), and a value <= 0 returns silently (L536-537).
  Check (P4 CHECK A): CONFIRMED — SEM L531-537, L602-618; SS L564-574 (fetch_one, no transaction), L215-225.
- P4-S060 [INTERPRETATION] (R-07 A03 R-14, added side) The SL row is chosen with an ORDER BY: the oldest `placed_at`
  among the trade's SL rows outside the four excluded statuses. Rows in EXPIRED, PENDING, SUBMITTED, OPEN, PARTIAL,
  UNKNOWN_IN_FLIGHT, TRIGGER_PENDING or 'TRIGGER PENDING' all qualify (orders status CHECK, core/schema.sql L343-346),
  and `superseded_by` (core/schema.sql L364) is not read. With more than one qualifying SL row for a trade (for example
  an older row left EXPIRED or UNKNOWN_IN_FLIGHT beside a re-placed SL), the oldest is read and becomes the modify
  target; rows with equal `placed_at` are not ordered further by the SQL text. Whether a trade can have more than one
  such row is A10's multiplicity question (R-14 owner text); at runtime UNKNOWN / NOT ESTABLISHED.
  Check (P4 CHECK A): CONFIRMED — Label right (INTERPRETATION); core/schema.sql L343-346, L364; SEM L606-611.
- P4-S061 [FACT] Only-tighten (SE6): LONG returns unless `new_sl > current_sl` (L540-541), SHORT unless `new_sl <
  current_sl` (L542-543); an equal value returns; both returns are silent.
  Check (P4 CHECK A): CONFIRMED — SEM L540-543.
- P4-S062 [FACT] Wrong-side guard: `ltp = self._ltp(symbol, fallback=float(candle.close))` (L548; `_ltp` P4-S053);
  LONG with `ltp <= new_sl`, or SHORT with `ltp >= new_sl`, logs WARNING "structure_exit.skip_wrong_side" with trade,
  symbol, side, ltp and new_sl and returns (L549-562). The comment names smart_tgt_manager.py:861-878 as its model
  (L545-547).
  Check (P4 CHECK A): CONFIRMED — SEM L545-562.
- P4-S063 [INTERPRETATION] A candle that closed through the band without a strong close (P4-S054) leads the trail to
  propose a stop just beyond that same band; for LONG the proposal lies below band_low by sl_buffer_pct, which may be
  above the close. It is the wrong-side guard, with the quote or, when the quote fails, is missing or is not positive,
  the candle's close, that stops such a modify; on a candle that did not cross the band at committed values (break_buffer_pct
  0.0, smaller than sl_buffer_pct 0.2) the close is already beyond the proposed stop apart from the half tick of the
  nearest rounding.
  Check (P4 CHECK A): CONFIRMED — Label right (INTERPRETATION). The last clause reads awkwardly: for a candle whose close stayed at or above band_low (LONG), the close lies above the proposed stop band_low x 0.998 except within the half tick of nearest rounding, so the close fallback alone passes the wrong-side guard; that is what the code gives (SEM L526-529, L548-555).

### 3.2 The modification, its rounding, its result, and what is recorded
- P4-S064 [FACT] The limit: the order side is "SELL" for LONG and "BUY" for SHORT (L564); `new_limit =
  calc_sl_limit_price(exit_side, new_sl, self._sl_limit_offset_pct, tick_size=tick)` (L565-567) is computed before, and
  outside, the try that guards the modify. A09's helper (PM L162-217) raises ValueError for `trigger_price <= 0`
  (L201-204), `offset_pct < 0` (L205-206) and a side other than BUY or SELL (L214-217); SELL returns `round_to_tick(
  trigger * (1.0 - offset), tick, mode="down")` (L208-210) and BUY `round_to_tick(trigger * (1.0 + offset), tick,
  mode="up")` (L211-213). The offset is a fraction: main.py passes `getattr(app_config.system.capital,
  "sl_limit_offset_pct", 0.005)` (main.py L3829-3830), stored with `float()` (SEM L125); loader default 0.005 with the
  validator `v < 0 or v >= 0.10` raising (CL L346, L357-363); committed 0.005 (SYS L204).
  Check (P4 CHECK A): CONFIRMED — SEM L564-567, L125; PM L162-217; main.py L3829-3830; CL L346, L357-363; SYS L204.
- P4-S065 [INTERPRETATION] (R-15 A09 PD-04, added side) On this path the helper's ValueError branches are not reached
  with ordinary values: the side is always SELL or BUY (L564); the configured offset is validated >= 0; a LONG new_sl
  exceeds a positive current stop (L536-541); and a SHORT new_sl <= 0 is stopped first by the wrong-side guard whenever
  the LTP or the fallback close is >= new_sl (L556-562). Were one raised, it would leave `_trail_sl` and
  `_process_close` and end in on_1m_close's handler (ERROR "structure_exit_manager.on_close_error", L179-185). PD-04's
  case does reach this caller: a LONG stop trailed to a trigger below about 0.0503 at the default offset and tick (one
  0.05 tick: 0.05 x 0.995 = 0.04975, floored to 0.0) gives `new_limit` 0.0, possible only when the stored stop is
  positive and lower still (L536-541); the manager does not check the returned limit, and the adapter snaps only a
  price > 0 (ZA L1111-1112), so the modify would carry price 0.0. The broker's answer to that: UNKNOWN / NOT
  ESTABLISHED.
  Check (P4 CHECK A): CONFIRMED — Label right (INTERPRETATION). PM L201-217; SEM L536-543, L556-562, L564-567; ZA L1109-1114 (snap only for `price > 0`), L1131-1137 (price passed as given). Arithmetic checked: SELL limit for trigger 0.05 at offset 0.005, tick 0.05 = floor(0.04975/0.05) x 0.05 = 0.0. Writer's open point 5: see section D.
- P4-S066 [FACT] (A04 contract) The modify: `self._adapter.modify_order(order_id, price=new_limit,
  trigger_price=new_sl, symbol=symbol)` (L569-571) inside `try/except Exception` that logs WARNING
  "structure_exit.modify_raised" with the error text and returns (L568-577). ZA.modify_order (L1084-1155): with a
  symbol, it snaps a positive price and a positive trigger to the nearest tick of `_resolve_tick(symbol)` (L1109-1114)
  before the paper branch (L1116-1126: success without a broker call; paper only, not traced); Live acquires a limiter
  token outside its try (L1128) and calls `kite.modify_order(variety="regular", order_id=..., price=..., quantity=None,
  trigger_price=...)` (L1130-1137); a Kite exception is logged and returned as `ModifyResult(success=False,
  reason=str(exc))` (L1141-1147). So the limiter's BrokerRateLimitError and RateLimitAbortedError
  (broker/rate_limiter.py L191, L215, L239; core/exceptions.py L243, L284) are what reaches the manager's handler at L572,
  after up to the limiter's wait on the timer thread (rate_limiter L202-246), and a broker refusal arrives as success
  False.
  (corrected at E4: Round 4 record, section 5, H-4)
  Check (P4 CHECK A): CONFIRMED — SEM L568-577; ZA L1084-1155 (snap L1109-1114 before the paper branch L1116-1126; acquire outside the try L1128; Kite call L1131-1137; success=False on a Kite exception L1141-1147); broker/rate_limiter.py L191, L215, L239; core/exceptions.py L243, L284.
  Resolution (Round 4 record, section 5, H-4): format fix at assembly: the path broken at draft line 441 ("broker/" +
  "rate_limiter.py") is joined as broker/rate_limiter.py. Cosmetic.
  Draft wording:
  > - P4-S066 [FACT] (A04 contract) The modify: `self._adapter.modify_order(order_id, price=new_limit,
  > trigger_price=new_sl, symbol=symbol)` (L569-571) inside `try/except Exception` that logs WARNING
  > "structure_exit.modify_raised" with the error text and returns (L568-577). ZA.modify_order (L1084-1155): with a
  > symbol, it snaps a positive price and a positive trigger to the nearest tick of `_resolve_tick(symbol)` (L1109-1114)
  > before the paper branch (L1116-1126: success without a broker call; paper only, not traced); Live acquires a limiter
  > token outside its try (L1128) and calls `kite.modify_order(variety="regular", order_id=..., price=..., quantity=None,
  > trigger_price=...)` (L1130-1137); a Kite exception is logged and returned as `ModifyResult(success=False,
  > reason=str(exc))` (L1141-1147). So the limiter's BrokerRateLimitError and RateLimitAbortedError (broker/
  > rate_limiter.py L191, L215, L239; core/exceptions.py L243, L284) are what reaches the manager's handler at L572,
  > after up to the limiter's wait on the timer thread (rate_limiter L202-246), and a broker refusal arrives as success
  > False.
- P4-S067 [FACT] The result: when `getattr(result, "success", False)` is true the debounce for (trade, candle) is set
  under the lock (L579-581) and INFO "structure_exit.sl_trailed" is logged with trade, symbol, direction and the old and
  new stop rounded to two decimals (L582-589); otherwise WARNING "structure_exit.modify_failed" with new_sl and
  `getattr(result, "reason", "")` (L590-598), leaving the prior stop (comment L591). No alert is sent on any trail
  outcome (no notifier call in L514-598).
  Check (P4 CHECK A): CONFIRMED — SEM L579-598; no notifier call in L514-598.
- P4-S068 [FACT] (L1-033) Rounding before and inside the modify: the manager sends a trigger rounded to the nearest tick
  (L529) and a limit rounded down (SELL) or up (BUY) from trigger x (1 -/+ offset) (L565-567), both on the tick from
  `_tick_for`; the adapter's modify rounds both again to the nearest tick of its own tick source (ZA L1109-1114),
  commented "Nearest-tick — modify carries no order_type/side, and place_order also rounds the SL trigger to nearest"
  (ZA L1105-1108), while place_order rounds an SL limit directionally and the trigger to the nearest tick (ZA
  L1438-1447).
  Check (P4 CHECK A): CONFIRMED — SEM L529, L565-567; ZA L1105-1114, L1438-1447.
- P4-S069 [INTERPRETATION] (L1-033) The manager's tick and the adapter's come from the same InstrumentCache object
  (main.py L3824 and L2522, both `instrument_cache` from L2441) and fall back to the same DEFAULT_TICK (SEM L650-656;
  ZA L1397-1406); a price already on a multiple of that tick is unchanged by the adapter's nearest rounding (Decimal
  ROUND_HALF_UP of a whole quotient, broker/slippage_engine.py L175-186). So the adapter's nearest re-rounding leaves
  the manager's directional limit as it is, and A04's asymmetry (OA-12) does not change what this caller sends; the
  two ticks differ only for a NaN tick (SEM L654; ZA L1397; P4-S045), where the adapter's result is not traced
  (A04, A09).
  Check (P4 CHECK A): CONFIRMED — Label right. main.py L2441, L2522, L3824; SEM L650-656; ZA L1397-1406; broker/slippage_engine.py L175-186.
- P4-S070 [FACT] No database write and no event on the trail: `_trail_sl` makes one read (`_get_sl_leg`) and calls
  only `_ltp`, `calc_sl_limit_price`, `modify_order` and the logger (L514-598). The orders row keeps the trigger_price
  and price written at placement: every "UPDATE orders" in non-test code sets status, fill fields or
  reconciliation_status only (git grep: SS L1125, L3186; OM L740; SEM L399; capital/kill_switch.py L1651;
  orders/eod_squareoff.py L902, L997; ORC L507, L1775; scripts/check_vm_state.py L163; scripts/eod_cleanup.py L149,
  L161). The trades table has no current-stop column (sl_initial, core/schema.sql L132; sl_trail_count, L183), and the
  only non-test writer of sl_trail_count is OP L2499-2502, on the CO_PLUS_TGT close path (section 5).
  Check (P4 CHECK A): CONFIRMED — My git grep of non-test *.py for "UPDATE ... orders" (case-insensitive, any spacing) gives exactly the twelve sites listed (SS L1125, L3186; OM L740; SEM L399; capital/kill_switch.py L1651; orders/eod_squareoff.py L902, L997; ORC L507, L1775; scripts/check_vm_state.py L163; scripts/eod_cleanup.py L149, L161); none sets trigger_price or price; no "INSERT OR REPLACE"/"ON CONFLICT" on orders. core/schema.sql L132, L183; sl_trail_count's only non-test writer is OP L2499-2502.
- P4-S071 [INTERPRETATION] Because the stop compared with is the database row (P4-S059) and the trail never writes it,
  each later candle compares its proposal with the placement-time stop, not with the stop last sent to the broker. A
  LONG trail that moved the broker stop up to one zone can, on a later candle whose high lies below that zone's
  band_low (so a lower zone is selected, L263-270), propose a lower stop that is still above the stored one; it passes
  the only-tighten test (L540-541) and the modify would lower the broker's stop (SHORT symmetric). The "never widens
  risk" intent (docstring L39) thus holds against the stored stop, not against the broker's current stop after a
  trail, and the INFO line's "old_sl" is the stored value. Whether this occurred: UNKNOWN / NOT ESTABLISHED (the manager
  is not constructed at the committed configuration, P4-S010).
  Check (P4 CHECK A): CONFIRMED — Label right (INTERPRETATION). Proved from SEM L263-270 (a support whose band_low is above the candle high is excluded), L531-543 (compare with the stored row), L569-571 (modify), and the absence of any orders trigger/price write (P4-S070). Writer's open point 3: see section D.
- P4-S072 [INTERPRETATION] (C11) `current_sl` falls back to the row's limit `price` when trigger_price is NULL or 0
  (L535): for a SELL stop the limit lies below the trigger by the offset, so the only-tighten test would then compare
  with a value lower than the real trigger. Both NULL or 0 gives 0.0 and a silent return (L536-537).
  Check (P4 CHECK A): CONFIRMED — Label right; SEM L535-537; PM L208-210.
- P4-S073 [INTERPRETATION] (L1-059, P4 side) Synthetic candles drive the trail like real ones (P4-S031): each carries its
  own minute timestamp, so it passes the debounce, and with high = low = close = the previous close it selects a zone
  and proposes a stop; the wrong-side guard then uses the quote, or the synthetic close as fallback.
  Check (P4 CHECK A): CONFIRMED — Label right; CS L331-347; SEM L517-522, L548.
- P4-S074 [FACT] (SE4, single SL owner; E18 own side, section 9) The other non-test callers of `modify_order` are
  BreakevenManager (orders/breakeven_manager.py L289) and SmartTgtManager (orders/smart_tgt_manager.py L596) (git grep
  of ".modify_order(" in non-test code; ZA L1131 is the adapter's own Kite call). No non-test code constructs
  BreakevenManager (git grep "BreakevenManager(" finds only its docstring, L65; main.py contains no "breakeven"), and
  OP's reference defaults to None (OP L577, L622); OP registers trades with SmartTgtManager only for protocol
  CO_PLUS_TGT (OP L2204-2208), while the structure exit acts only on LIMIT_TRIPLE (SEM L242-246). The boot guard blocks
  the start when an enabled strategy has `trailing_sl_enabled` true (P4-S002; core/config_auditor.py L222-239), the
  flag OP's breakeven registration needs (OP L2174-2179). The manager checks none of this at run time: it reads no other
  manager's state, and its lock guards only the debounce map (L520, L580).
  Check (P4 CHECK A): CONFIRMED — git grep ".modify_order(" in non-test code: breakeven_manager.py L289, smart_tgt_manager.py L596, SEM L569, ZA L1131; "BreakevenManager(" only at breakeven_manager.py L65 (docstring); main.py has no "breakeven" (grep -i); OP L577, L622, L2174-2179, L2204-2208; config_auditor L222-239.

## 4. The exit-fill dispatcher and the exit-leg branches (FH-02, FH-03, FH-04)
Statements P4-S075 to P4-S091. Code: OP L1767-1786 (FH-02), OP L1788-1829 and
L1914-1959 (FH-03, exit-leg branches only), OM L143-171 with OM L726-752 (FH-04, exit-leg rows; D-52 D1 places it in
this study); MON (A04: the publications and their content only). Thread: the order monitor's poll thread.

### 4.1 The events that carry an exit leg, their subscribers and their thread
- P4-S075 [FACT] In non-test code the order events are constructed only by the order monitor: OrderFilled (MON
  L999-1012, in `_handle_complete`), OrderPartiallyTerminated (MON L1037-1051, in `_handle_terminal`) and
  OrderStatusChanged (MON L1334-1342, in `_safe_transition`), plus the paper fill synthesiser's OrderFilled (ZA L2394;
  paper only, not traced) (git grep of the three class names followed by "(" in non-test code).
  Check (P4 CHECK A): CONFIRMED — git grep of the three names followed by "(" in non-test code: MON L1000, L1038, L1334, ZA L2394, plus the class definitions and a docstring example (core/events.py L82, L111, L196, L251).
- P4-S076 [FACT] Subscribers (git grep of `subscribe(` with these classes in non-test code): OrderStatusChanged — OM
  (OM L143-144) and OP (OP L700); OrderFilled — OP (OP L693) and the slippage recorder with `async_dispatch=True`
  (orders/slippage_recorder.py L113); OrderPartiallyTerminated — OP only (OP L697). main.py builds OM (main.py
  L3046-3050) before OP (L3061), so OM's handler is registered, and called, first; sync handlers run in registration
  order on the publishing thread and an async one on its own single-thread executor (EV L290-298, L317-327). The sync
  handlers studied here therefore run on the order monitor's poll thread (MON L596-631; OP docstring L1771-1772). The
  one main-thread publication, at shutdown, concerns ENTRY legs only (P1-M01 as checked; MON L564).
  Check (P4 CHECK A): CONFIRMED — OM L143-144; OP L693, L697, L700 (in `__init__`); slippage_recorder L113 (async); main.py L3046-3050 then L3061; EV L290-298, L317-327; MON L594-631; MON L551, L564 (shutdown cancel publishes for ENTRY/"" legs only).
- P4-S077 [FACT] An exit leg reaches OP's handlers only if OP's `_fill_map` holds its internal id. The map is written
  for SL and TGT legs by OP's own exit placements (OP L2634, L3050, L3071, L3278: P1's functions; L2786, L3708, L3729:
  P2's), for the emergency exit's EOD leg (OP L3977, P2's), and after a restart by `rehydrate_fill_map` keyed by the
  broker id (OP L815-824; FH-37, cited); never by the structure exit (P4-S050) or the EOD square-off (OP L403-404).
  OP.place's SL and TGT blocks also write it (OP L1624-1631, L1653-1656; ledger row FH-38, cited only; P4-M03).
  `_FillEntry` raises ValueError for a leg outside `_VALID_LEGS` = {ENTRY, SL, TGT, EOD} (OP L411, L520-524), and its
  exit-leg `order_protocol` and `direction` fields are described as "populated for symmetry but not consulted" (OP
  L491-492), though `_handle_exit_fill` reads both (OP L2324, L2328, L2437, L2490).
  (corrected at E4: Round 4 record, section 3, P4-M03; section 5, H-3)
  Check (P4 CHECK A): CONFIRMED — OP fill-map writes: L2634, L3050, L3071, L3278, L2786, L3708, L3729, L3977 (functions as stated), L824 (rehydration). Not listed: OP.place L1630 (SL) and L1655 (TGT) — FH-38 blocks, cited only (ledger FH-38: run only when the protocol returns their ids). OP L403-404, L411, L491-492, L520-524; reads at L2324, L2328, L2437, L2490.
  Resolution (Round 4 record, section 3, P4-M03; section 5, H-3): a pointer to the FH-38 sites (OP L1624-1631,
  L1653-1656; cited only) is added at assembly; completeness only, no answer relies on them.
  Draft wording:
  > - P4-S077 [FACT] An exit leg reaches OP's handlers only if OP's `_fill_map` holds its internal id. The map is written
  > for SL and TGT legs by OP's own exit placements (OP L2634, L3050, L3071, L3278: P1's functions; L2786, L3708, L3729:
  > P2's), for the emergency exit's EOD leg (OP L3977, P2's), and after a restart by `rehydrate_fill_map` keyed by the
  > broker id (OP L815-824; FH-37, cited); never by the structure exit (P4-S050) or the EOD square-off (OP L403-404).
  > `_FillEntry` raises ValueError for a leg outside `_VALID_LEGS` = {ENTRY, SL, TGT, EOD} (OP L411, L520-524), and its
  > exit-leg `order_protocol` and `direction` fields are described as "populated for symmetry but not consulted" (OP
  > L491-492), though `_handle_exit_fill` reads both (OP L2324, L2328, L2437, L2490).
- P4-M03 [FACT] (adds to P4-S077) The list of `_fill_map` writers omits OP.place's SL and TGT blocks, OP L1630 (leg
  SL, not for CO_PLUS_TGT, L1624-1628) and OP L1655 (leg TGT, L1653), inside `place` (OP L871). Ledger Revision 2
  cites them under FH-38 (OP:1623-1650, OP:1652-1675, "run only when the protocol returns their ids, and both
  protocols return them empty at the baseline"); that last point is the ledger's lead and was not proved in this
  check. No answer in the draft relies on them (P4-S190), so the omission is a completeness point only.
  (added at check: P4 CHECK section B)
  Resolution (Round 4 record, section 3, MISSED; section 5, H-3): UPHELD: P4-S077's list of _fill_map writers omits
  OP.place's SL and TGT blocks (OP L1624-1631, L1653-1656; ledger FH-38, cited only). Completeness only; no answer
  relies on them. This revises Claude's held point H-3: a pointer to the FH-38 sites is added to P4-S077 at assembly
  (done there).

### 4.2 FH-02: the fill dispatcher
- P4-S078 [FACT] `_on_order_filled(event)` (OP L1767-1786) takes `event.internal_order_id` (L1774), and under
  `_fill_map_lock` (a `threading.Lock`, OP L645-647) gets the entry without removing it (L1775-1776); with no entry it
  returns silently (L1778-1780); an ENTRY leg goes to `_handle_entry_fill` (L1783-1784, A10's) and every other leg to
  `_handle_exit_fill(event, fill_entry)` (L1785-1786), which removes the entry under a second acquisition of the lock
  (L2294-2296). An OrderFilled whose internal id is not in the map, such as the structure exit's flatten (P4-S050),
  produces no action and no log line in OP.
  Check (P4 CHECK A): CONFIRMED — OP L1767-1786, L645-647, L2294-2296.
- P4-S079 [INTERPRETATION] Between the get (L1776) and the pop (L2296) the entry stays in the map. All three OP
  handlers run on the single poll thread (P4-S076), and the monitor publishes OrderFilled once per transition to
  COMPLETE and untracks afterwards (MON L992-994, L1020), so a second OrderFilled for one internal id is not produced by
  the monitor's normal path; a re-delivered one would find no entry and return.
  Check (P4 CHECK A): CONFIRMED — Label right (INTERPRETATION); MON L992-994, L1020.
- P4-S080 [INTERPRETATION] In `_handle_exit_fill` the store read `self._om.get_trade(trade_id)` (L2314; OM L756-761) is
  the one call outside a try that can raise from the database (the KeyError of L2299 needs a leg outside
  `_LEG_TO_EXIT_REASON`, which `_VALID_LEGS` excludes for non-ENTRY legs). Such an exception leaves `_on_order_filled`;
  EventBus.publish logs it, calls the remaining sync subscribers and raises EventDispatchError (EV L325-345); the
  publish in `_handle_complete` is not inside a try (MON L999-1012), so the monitor's INFO line and `untrack` (L1014-1020)
  are skipped and the poll cycle's handler logs "order_monitor.process_order_failed" (MON L623-630). The fill-map entry
  was already removed (L2294-2296), the trade is not closed, and on the next poll the transition COMPLETE -> COMPLETE
  returns False (both states terminal, MON L1252-1262), so `_handle_complete` returns before publishing again (L992-994): the close is not
  retried by this path (A12's reconciliation is the remaining route, section 8).
  Check (P4 CHECK A): CONFIRMED — Label acceptable (the path is read from code). OP L2314 is the only store call outside a try in OP L2294-2393 (OM L756-761); EV L325-345; MON L999-1012 (no try), L1014-1020 skipped, L623-630; OSM: COMPLETE has no allowed transition (broker/order_state_machine.py L106, L201-209), and MON L1252-1262 returns False, so L993-994 returns. Not stated: because `untrack` (L1020) never runs, the order stays in `_watched` and is polled (one get_order_history call) every cycle for the rest of the process. Writer's open point 2: see section D.
- P4-M01 [INTERPRETATION] (adds to P4-S080 and AP-19) When the OrderFilled dispatch for an exit leg raises (the
  get_trade case of P4-S080), the monitor's `untrack` at MON L1020 is skipped, and no other in-process path untracks a
  COMPLETE exit leg: the force-close and shutdown cancels skip exit legs (MON L827-828, L550-551), and on every later
  poll `_handle_complete` returns at MON L992-994 after `_safe_transition` refuses COMPLETE -> COMPLETE with a DEBUG
  line only (MON L1250-1262). So the leg stays in `_watched` and costs one `get_order_history` broker call per poll
  cycle until a restart, with no WARNING after the first cycle's "order_monitor.process_order_failed" (MON L623-630).
  The draft says the close is not retried but not that the leg stays watched.
  (added at check: P4 CHECK section B)
  (corrected at E4: Round 4 record, section 3, MISSED; applied in the text at final check, F-01)
  Resolution (Round 4 record, section 3, MISSED): UPHELD: after the P4-S080 dispatch error, MON L1020 (untrack) is
  skipped; every later poll refuses COMPLETE -> COMPLETE with a DEBUG line (MON L1250-1262) and returns (L992-994), and
  the force-close and shutdown cancels skip exit legs (L827-828, L550-551): the leg stays watched and polled each cycle
  until a restart.

### 4.3 FH-03: the exit-leg branches of A10's handlers
- P4-S081 [FACT] `_on_order_partially_terminated(event)` (OP L1788-1829) removes the entry under the lock (L1809-1811),
  returns silently if there is none (L1813-1815), and for any leg other than ENTRY logs WARNING
  "order_placer.partial_terminated_exit_leg_skipped" with internal id, trade_id, leg, `event.reason` and
  `event.filled_qty`, and returns (L1818-1829; comment L1817). FH-03's range OP:1817-1830 in ledger Revision 2 starts at
  the comment and ends at a blank line; the branch's statements are L1818-1829.
  Check (P4 CHECK A): CONFIRMED — OP L1788-1829; ledger Revision 2 FH-03 gives OP:1817-1830 (L1817 comment, L1830 blank).
- P4-S082 [FACT] `_on_order_status_changed(event)` (OP L1914-1959) upper-cases `event.status` (L1938) and returns unless
  it is CANCELLED, REJECTED, FAILED or EXPIRED (L1939-1940); otherwise it removes the entry under the lock (L1942-1944),
  returns if there is none (L1945-1946), and for a non-ENTRY leg logs WARNING "order_placer.terminal_status_exit_leg_skipped"
  with internal id, trade_id, leg, status and `event.qty_filled`, and returns (L1948-1959). The docstring gives the
  reason: exit legs "have different capital accounting (release_used, not commit/release reservation) and are outside
  scope of FIX-017 / FIX-028" (L1931-1933).
  Check (P4 CHECK A): CONFIRMED — OP L1914-1959 (statements L1938-1959; docstring L1931-1933).
- P4-S083 [FACT] Of the four statuses tested at L1939, the monitor publishes only CANCELLED and FAILED for an exit leg:
  a Kite CANCELLED goes to `_handle_terminal(entry, "CANCELLED")` and a Kite REJECTED to `_handle_terminal(entry,
  "FAILED")` (MON L779-783); EXPIRED is in none of the monitor's Kite status sets (MON L85-89), so a Kite EXPIRED is
  logged as "order_monitor.unknown_status" with no transition and no event (MON L785-790). OP's REJECTED and EXPIRED
  branches are reached by no live publication.
  Check (P4 CHECK A): CONFIRMED — MON L85-89, L779-790; all monitor transition targets (MON L564, L780, L783, L840, L879, L908, L930, L968, L992, L1064, L1113, L1123, L1198) are OPEN, PARTIAL, COMPLETE, CANCELLED or FAILED.
- P4-S084 [INTERPRETATION] For an exit leg both branches end the placer's handling of that leg: the entry leaves the
  map, nothing is written by OP, the trade row is not touched, no capital is released, no protection is placed again
  for any quantity still open, and no alert is sent (L1818-1829, L1948-1959 contain only the log call). A partially
  filled exit leg that then terminates therefore leaves the filled part recorded only in the leg's orders row (through
  FH-04, P4-S086) and the trade OPEN or PARTIAL with its entry quantity (section 7).
  Check (P4 CHECK A): CONFIRMED — Label right (INTERPRETATION); OP L1818-1829, L1948-1959.

### 4.4 FH-04: OM._on_order_status_changed for exit-leg orders rows
- P4-S085 [FACT] OM's handler (OM L148-171) computes `filled_at = now_ist().isoformat()` only for status "COMPLETE"
  (L155) and calls `update_order_status(broker_order_id=event.broker_order_id, status=event.status,
  qty_filled=event.qty_filled, avg_fill_price=event.avg_fill_price, rejection_reason=getattr(event, "rejection_reason",
  None), filled_at=filled_at)` (L156-163); any exception logs ERROR "order_manager.on_order_status_changed_failed" with
  internal id, broker id, status and error, and is not re-raised (L164-171; docstring L151-152). `update_order_status`
  (OM L726-752) runs, in one store transaction, `UPDATE orders SET status = ?, qty_filled = ?, avg_fill_price = ?,
  rejection_reason = COALESCE(?, rejection_reason), filled_at = COALESCE(?, filled_at), updated_at = ? WHERE order_id =
  ?` (L738-752): no status predicate, and the row count is not read.
  Check (P4 CHECK A): CONFIRMED — OM L148-171, L726-752.
- P4-S086 [FACT] (A04 content, consumed) The event's values come from the monitor's watch entry: `qty_filled =
  entry.filled_qty` and `avg_fill_price = entry.avg_fill_price if > 0.0 else None` (MON L1322-1326); the entry's fill
  fields default to 0 and 0.0 (MON L67-68) and are updated only in `_handle_partial` (MON L895-897). `_handle_complete`
  computes `final_qty`/`final_price` for OrderFilled (MON L989-990) but does not store them on the entry before its
  transition publishes OrderStatusChanged (L992), and the transition's event precedes OrderFilled (L992, then
  L999-1012).
  Check (P4 CHECK A): CONFIRMED — MON L67-68, L895-897 (only writes of the entry's fill fields in MON, grep), L989-990, L992, L999-1012, L1322-1326.
- P4-S087 [INTERPRETATION] So the orders row of an exit leg that filled without a PARTIAL poll being seen is written
  COMPLETE with qty_filled 0 and avg_fill_price NULL (filled_at set), and one seen PARTIAL first keeps the last partial
  figures. Nothing in the exit-fill path writes the leg's fill to its orders row afterwards: `_handle_exit_fill` writes
  only the trades row (through close_trade, OM L640-673) and makes no orders write (OP L2275-2526). Rows reach the
  states OPEN (MON L879), PARTIAL (L908), COMPLETE (L992), CANCELLED or FAILED (L1064) from these events; the monitor
  never writes EXPIRED, and REJECTED is not a storable value (core/schema.sql L343-346).
  Check (P4 CHECK A): CONFIRMED — Label right (INTERPRETATION). OP L2275-2526 has no orders write (its writes: close_trade, and the trades UPDATE at L2499-2502); `_cancel_oco_siblings` (L4468-4566) makes none either. KNOWN DEFECT rule considered (the write happens at the committed configuration): (a) holds (a snapshot write of the fill figures, OM L148-163; MON L988 "Update fill data with final values"); (b) holds (`entry.filled_qty` is assigned only at MON L896, so a direct COMPLETE always publishes 0 and avg None, MON L1322-1326); (c) holds (any exit leg that fills between two polls, committed wiring); (d) not shown: MON's own BL-12 docstring says the figures are "pulled from `entry`" (MON L1221-1225), which is what happens, so not every intent source is contradicted. The mechanism is A04's (MON); INTERPRETATION stands, and the case is worth an AUDIT point.
  Resolution (Round 4 record, section 3, P4-S087): CONFIRMED; facts verified (MON L988-993, L896, L1322-1326): an exit
  leg that completes without a PARTIAL poll is written COMPLETE with qty_filled 0 and avg NULL. The checker found KNOWN
  DEFECT conditions (a) to (c) hold and (d) not shown. The mechanism is in A04's file (broker/order_monitor.py). Claude
  takes no position now: A04's records are checked for an existing finding, and the case goes to the AUDIT stage as a
  candidate point. The label stays INTERPRETATION.
- P4-S088 [INTERPRETATION] With no status predicate, an event overwrites whatever the row holds: a CANCELLED written by
  the structure exit's cancel helper (P4-S037) is replaced by COMPLETE if the leg in fact filled, and a later CANCELLED
  or FAILED event replaces COMPLETE only if the monitor transitions again, which its terminal-to-terminal rule prevents
  (MON L1252-1262). An event for an order with no row (for example the flatten's EOD row before its INSERT commits,
  P4-S052) changes nothing and is not reported.
  Check (P4 CHECK A): CONFIRMED — Label right; OM L738-752; MON L1252-1262.
- P4-S089 [INTERPRETATION] For exit legs neither OrderStatusChanged handler raises: OM swallows (L164-171) and OP only
  logs (L1948-1959) or returns (L1939-1940, L1945-1946). The path that ends in "order_monitor.status_changed_publish_failed"
  (MON L1343-1349; P1-M02 as checked) is therefore not reached through these handlers for an exit leg; it remains for a
  failure inside the publish itself.
  Check (P4 CHECK A): CONFIRMED — Label right; OM L164-171; OP L1938-1959; MON L1343-1349.
- P4-S090 [FACT] (L1-049 A04 MO-16, A11 side) An exit leg that stays PARTIAL is never cancelled by the monitor: the
  immediate partial cancel is for ENTRY (MON L911), the stuck-PARTIAL timeout excludes SL, TGT and EOD (MON L943-944),
  the fill timeout returns for them (MON L1085-1086), the price-movement cancel is for ENTRY (MON L1149-1150) and the
  force close skips them (MON L828-829). In P4's code an OrderStatusChanged(PARTIAL) reaches OM, which writes the row
  PARTIAL with the cumulative quantity (P4-S085), and OP, which returns at L1939-1940; no OrderFilled is published for
  PARTIAL (MON L979). P4's code (SEM; OP L1767-1959 exit branches, L2275-2574, L4468-4574; OM L148-171, L508-752) has
  no timeout, re-placement or alert for such a leg (git grep of "PARTIAL" in OP, OM, SEM and the smart-target manager
  finds only trade-status tests and an entry alert title: OM L661, OP L1907, L2680, L3524, SEM L230; the comment sites
  OP L2672 and L3959 also match).
  (corrected at E4: Round 4 record, section 3, writer's open point 9)
  Check (P4 CHECK A): CONFIRMED — MON L828-829, L911, L943-944, L979, L1085-1086, L1149-1150 (the fill-timeout and price-movement checks are called only from `_handle_open`, L880-881). PARTIAL -> PARTIAL is an allowed OSM transition (broker/order_state_machine.py L104), so OM rewrites the row on every poll that sees PARTIAL. The grep listing is incomplete but not wrong in substance: "PARTIAL" also occurs at OP L2672 (docstring) and L3959 (comment). The range "OP L2275-2574" runs past `_handle_exit_fill` (ends L2526) into FH-34 and FH-13 code; nothing there handles a PARTIAL exit leg either. Writer's open point 9: see section D.
  Resolution (Round 4 record, section 3): the writer's open point 9 is confirmed; the grep list in S090 also misses the
  OP L2672 and L3959 comment sites (minor; added at assembly).
  Draft wording:
  > - P4-S090 [FACT] (L1-049 A04 MO-16, A11 side) An exit leg that stays PARTIAL is never cancelled by the monitor: the
  > immediate partial cancel is for ENTRY (MON L911), the stuck-PARTIAL timeout excludes SL, TGT and EOD (MON L943-944),
  > the fill timeout returns for them (MON L1085-1086), the price-movement cancel is for ENTRY (MON L1149-1150) and the
  > force close skips them (MON L828-829). In P4's code an OrderStatusChanged(PARTIAL) reaches OM, which writes the row
  > PARTIAL with the cumulative quantity (P4-S085), and OP, which returns at L1939-1940; no OrderFilled is published for
  > PARTIAL (MON L979). P4's code (SEM; OP L1767-1959 exit branches, L2275-2574, L4468-4574; OM L148-171, L508-752) has
  > no timeout, re-placement or alert for such a leg (git grep of "PARTIAL" in OP, OM, SEM and the smart-target manager
  > finds only trade-status tests and an entry alert title: OM L661, OP L1907, L2680, L3524, SEM L230).
- P4-S091 [FACT] An exit leg whose order history the monitor finds empty three times running (MON L705-709) is passed
  to `_fire_orphan` when the second source is unavailable or does not list it (MON L716-733, L746-757), which calls the
  orphan callback and untracks it (MON L871-875); main.py's callback logs CRITICAL,
  calls `kill_switch.soft_kill(reason="orphan_order:...")` and sends a CRITICAL alert (main.py L820-843, wired at
  L3005). No order event is published on this path, so OP's map entry for the leg stays and OM's row is not updated.
  Check (P4 CHECK A): CONFIRMED — MON L705-709, L716-733, L746-757, L871-875; main.py L820-843, L3005.

## 5. The exit-fill handler and the trade close (FH-30, FH-33, FH-31)
Statements P4-S092 to P4-S117. Code: OP L2275-2526 (FH-30), OP L2242-2273 (FH-31), OM
L508-707 (FH-33; its only non-test caller OP L2370); the cost calculator and release_used as called (A04, A09: call
site, inputs, returned value and use only). Thread: the order monitor's poll thread (P4-S076).

### 5.1 The handler's start, the trade read, and the product and intent (FH-35 as used)
- P4-S092 [FACT] `_handle_exit_fill(event, fill_entry)` (OP L2275-2526) removes the fill-map entry under the lock
  (L2294-2296); `exit_reason = _LEG_TO_EXIT_REASON[fill_entry.leg]` (L2299), i.e. SL -> "SL_HIT", TGT -> "TGT_HIT",
  EOD -> "EOD_SQUAREOFF" (OP L415-419); logs INFO "order_placer.exit_fill_received" with trade, internal and broker
  ids, leg, reason, avg fill price and filled qty (L2301-2312); reads `trade_row = self._om.get_trade(trade_id)`
  (L2314; `SELECT * FROM trades WHERE trade_id = ?`, OM L756-761); with no row it logs CRITICAL
  "order_placer.exit_fill_trade_missing" and returns (L2315-2320), with the map entry already gone.
  Check (P4 CHECK A): CONFIRMED — OP L2294-2320, L415-419; OM L756-761.
- P4-S093 [FACT] From the trade row: `signal_id = trade_row.get("signal_id") or ""` (L2322); `entry_price =
  float(trade_row.get("entry_actual_price") or 0.0)` (L2323); `direction = trade_row.get("direction") or
  fill_entry.direction` (L2324). The handler does not read or test the trade's status; any row goes on to the costing
  and close_trade (L2314-2378).
  Check (P4 CHECK A): CONFIRMED — OP L2322-2324; no status read or test in OP L2314-2378.
- P4-S094 [FACT] (L1-007, L1-052, R-51; FH-35) `product = _PROTOCOL_TO_PRODUCT.get(fill_entry.order_protocol, "")`
  (L2328), with CO_PLUS_TGT -> "CO" and LIMIT_TRIPLE -> "MIS" (L425-428); an empty result logs WARNING
  "order_placer.exit_fill_unknown_protocol" with trade and protocol and sets "MIS" ("safe default: intraday")
  (L2329-2337); `intent = _PRODUCT_TO_INTENT.get(product, "INTRADAY")` (L2338) on the shared map MIS -> INTRADAY, CO ->
  COVER_ORDER, CNC -> DELIVERY, NRML -> DELIVERY (core/constants.py L5-10; imported OP L430). The trades table has
  `order_protocol TEXT NOT NULL` (core/schema.sql L166) and no product column, as the comment at OP L2326-2327 says.
  Check (P4 CHECK A): CONFIRMED — OP L2326-2338, L425-428, L430; core/constants.py L5-10; core/schema.sql L166.
- P4-S095 [INTERPRETATION] (L1-007, L1-052) The product here is only "CO" or "MIS", never "CNC" or "NRML", so the intent
  is COVER_ORDER or INTRADAY and the "INTRADAY" default at L2338 is never used. Any protocol other than the two keys
  (for instance one added later, or an empty string from a rehydrated row, OP L830) is costed and released as
  MIS/INTRADAY with one WARNING per fill. Whether a delivery trade's exit can reach this handler is P5's subject
  (FH-08, FH-34).
  Check (P4 CHECK A): CONFIRMED — Label right (INTERPRETATION); OP L830 (rehydrated protocol may be "").

### 5.2 The values consumed for P&L and charges
- P4-S096 [FACT] (L1-048, P4 side) `exit_price = float(event.avg_fill_price)` and `exit_qty = int(event.filled_qty)`
  (L2340-2341) are the monitor's OrderFilled figures: `final_qty = filled_qty if filled_qty > 0 else entry.qty` and
  `final_price = avg_price if avg_price > 0 else entry.expected_price` (MON L989-990, L1006-1007), with a missing broker
  avg price read as 0.0 (MON L765).
  Check (P4 CHECK A): CONFIRMED — OP L2340-2341; MON L765, L989-990, L1006-1007.
- P4-S097 [INTERPRETATION] (L1-048 A04 MO-05, P4 side) The handler cannot tell a substituted figure: OrderFilled has no
  field that marks it (EV L93-107), and the handler reads neither `expected_price` nor `slippage_pct`. A zero broker
  quantity becomes the leg's requested quantity and a zero price the price expected at track time (for a leg tracked
  with no price, the LTP fetched then, MON L284-285), and these flow into the costs, the gross P&L, the closed row,
  release_used and PositionClosed.
  Check (P4 CHECK A): CONFIRMED — Label right; EV L93-107 (no substitution marker); MON L284-285.
- P4-S098 [FACT] (L2-05, L2-06, R-41 added side) `cost_breakdown = self._cost_calculator.round_trip_breakdown(qty=
  exit_qty, entry_price=entry_price, exit_price=exit_price, product=product)` and `charges = cost_breakdown.total`
  (L2346-2353). The method has no direction parameter (broker/cost_calculator.py L272-281) and computes "BUY entry +
  SELL exit" (L282-290); the call passes no direction. Any exception: `log_exception`, ERROR
  "order_placer.cost_calc_failed" with trade and product, `charges = 0.0`, and `cost_breakdown` stays None (L2345,
  L2354-2360). This path does not call the E4 wrapper `round_trip_costs_or_zero` (cost_calculator L303-345), whose
  docstring says it "Mirrors order_placer.py's existing policy on the normal exit path deliberately" (L326-327).
  Check (P4 CHECK A): CONFIRMED — OP L2345-2360; broker/cost_calculator.py L272-290 (docstring "Combined CostBreakdown for BUY entry + SELL exit", L282), L303-345, L326-327.
- P4-S099 [INTERPRETATION] (L2-05) A SHORT trade (entry SELL, exit BUY) is therefore costed as a buy at the entry price
  and a sell at the exit price; the charges that depend on the side (A04 CG-05: sell-side STT, buy-side stamp duty)
  fall on the opposite prices. The amount of the difference is A04's.
  Check (P4 CHECK A): CONFIRMED — Label right (INTERPRETATION); amounts left to A04.
- P4-S100 [FACT] Gross P&L: `(exit_price - entry_price) * exit_qty` when `direction == "LONG"`, else `(entry_price -
  exit_price) * exit_qty` (L2363-2366): any direction other than exactly "LONG" is computed as SHORT.
  Check (P4 CHECK A): CONFIRMED — OP L2363-2366.
- P4-S101 [INTERPRETATION] (L2-04, L1-089 P4 side) With `entry_actual_price` NULL or 0, entry_price is 0.0: a LONG's
  gross P&L becomes exit_price x qty and a SHORT's -(exit_price x qty); the buy side is costed at 0.0 (A04 CG-02); and
  close_trade's 10x ceiling does not apply, since it runs only when `entry_actual_price is not None and qty_filled > 0`
  (OM L588-590) and then only when `entry_value > 0` (L593): NULL skips it at L590 and 0.0 at L593. The whole exit
  value is written as gross P&L, net = gross - charges (OM L613), and the same 0.0 is passed to release_used as
  `entry_price` (OP L2454; the release arithmetic is A09's, FL-09). Whether an open trade can lack entry_actual_price:
  UNKNOWN / NOT ESTABLISHED here (A10's entry side).
  Check (P4 CHECK A): CONFIRMED — Label right. OM L588-593 (NULL skips at L590, 0.0 at L593), L613; OP L2323, L2454.
- P4-S102 [FACT] (L2-06) A costing failure is stored as `charges` 0.0, `net_pnl = gross_pnl - 0.0` (OM L613) and the
  six cost columns NULL (`cb.x if cb else None`, OM L665-670). Its marks are the ERROR line with log_exception's
  record (OP L2355-2359) and those NULL columns; the trades table has no failure flag (gross_pnl, charges, net_pnl at
  core/schema.sql L147-149; cost columns L174-179). The same 0.0 goes to release_used as `costs` (OP L2456) and the
  gross figure, as net, to PositionClosed (L2479).
  Check (P4 CHECK A): CONFIRMED — OM L613, L665-670; OP L2355-2360, L2456, L2479; core/schema.sql L147-149, L174-179.

### 5.3 The close (FH-33) and the double fire
- P4-S103 [FACT] The call `self._om.close_trade(trade_id=..., exit_price=..., exit_qty=..., exit_reason=...,
  gross_pnl=..., charges=..., cost_breakdown=...)` (OP L2369-2378) passes no closure_source or exit_mechanism (both
  default None, OM L518-519). close_trade (OM L508-707): ValueError for an exit_reason outside {TGT_HIT, SL_HIT,
  MANUAL_CLOSE, EOD_SQUAREOFF} (L544-548; L95-97); `existing = self.get_trade(trade_id)` and ValueError when None
  (L550-552); `prior_status` kept for the log (L571); `exit_qty != qty_filled` logs WARNING "close_trade: partial exit
  (exit_qty=%d, entry_qty=%d)" and changes nothing else (L573-577); the ceiling (L588-611); `net_pnl = gross_pnl -
  charges` (L613); `resolved_source = closure_source or _EXIT_REASON_TO_CLOSURE_SOURCE.get(exit_reason)` with SL_HIT ->
  OWN_SL, TGT_HIT -> OWN_TGT, EOD_SQUAREOFF -> OWN_EOD (L628; L105-109; core/closure_source.py L43-45), validated
  against CLOSURE_SOURCES (L629-633); exit_mechanism None is not validated (L634).
  Check (P4 CHECK A): CONFIRMED — OP L2369-2378; OM L508-520, L544-552, L571-577, L588-613, L628-638, L95-97, L105-109; core/closure_source.py L43-51.
- P4-S104 [FACT] (L1-028, P4 side; A4 input) In one store transaction: `UPDATE trades SET status = 'CLOSED', exit_time,
  exit_price, exit_reason, gross_pnl, charges, net_pnl, cost_brokerage, cost_stt, cost_exchange_txn, cost_sebi,
  cost_gst, cost_stamp_duty, closure_source, exit_mechanism, updated_at WHERE trade_id = ? AND status IN ('OPEN',
  'PARTIAL', 'EXITING')` (L640-673); `won = cur.rowcount == 1` (L674); not won: WARNING "close_trade.cas_no_op" with
  prior_status and reason, then ValueError "... not in a closeable state ... refusing to double-close" (L675-694); won:
  INFO "trade_closed" (L695-706) and `return self.get_trade(trade_id)` (L707). exit_mechanism is written NULL on this
  path. No exit quantity is stored: the UPDATE has no quantity column and the docstring says the schema "stores
  qty_filled from entry, not from exit" (L530-531).
  Check (P4 CHECK A): CONFIRMED — OM L640-707, L530-531; SS L505-543. closure_source/exit_mechanism are trades columns (core/schema.sql L249-250).
- P4-S105 [INTERPRETATION] (L1-028) The from-state predicate sits in the UPDATE itself (a compare-and-swap; comment
  L553-570): OPEN, PARTIAL and EXITING trades are closed; CLOSED, CLOSED_MANUAL, FAILED, CANCELLED, REJECTED*,
  PENDING, PENDING_FILL and UNKNOWN_IN_FLIGHT rows are not updated, so the terminal-state trigger, `BEFORE UPDATE OF
  status` (core/schema.sql L291-300), is never tripped from here. An EXITING trade (structure exit, kill switch,
  emergency exit) is closed by whichever exit leg's fill reaches the handler, with that leg's reason.
  Check (P4 CHECK A): CONFIRMED — Label right; OM L553-570, L661; trades CHECK core/schema.sql L158-161; trigger L291-300.
- P4-S106 [FACT] The handler's reactions (OP L2379-2392): ValueError -> WARNING "order_placer.exit_fill_already_closed"
  with the error text and return; any other exception -> `log_exception` and CRITICAL "order_placer.close_trade_failed"
  with trade and reason, and return. Both returns come before the alert, the OCO cancel, release_used, PositionClosed
  and the unregistrations (L2394-2526).
  Check (P4 CHECK A): CONFIRMED — OP L2379-2392, then L2394-2526.
- P4-S107 [INTERPRETATION] The ValueError branch takes three causes under one WARNING: a lost compare-and-swap (the
  double fire the docstring names, "e.g. OCO SL+TGT race", L2288-2289, or a trade already closed by another path), a
  trade not found by close_trade's own read, and the ceiling (OM L593-611, logged CRITICAL by close_trade first). In
  the ceiling case the trade stays OPEN, PARTIAL or EXITING although its exit leg filled; nothing is released, no
  sibling is cancelled, and the placer's log line says "already_closed". The comment at OM L562 points to
  "order_placer.py:2249" for this mapping; at the baseline the except clause is OP L2379 (a stale line reference).
  Check (P4 CHECK A): CONFIRMED — Label right (INTERPRETATION). OM L550-552, L593-611 (CRITICAL L594-605), L675-694. close_trade's other ValueErrors (exit_reason, L544-548; closure_source, L629-633) cannot arise here: the reason comes from OP L415-419 and maps to OWN_SL/OWN_TGT/OWN_EOD, all in CLOSURE_SOURCES (core/closure_source.py L49-51). OM L562 says "order_placer.py:2249"; OP L2249 is a parameter line of `_format_exit_alert`; the except clause is OP L2379. Writer's open point 8: see section D.
- P4-S108 [INTERPRETATION] (G27) An exit fill smaller than the trade's qty_filled (a leg placed for fewer shares than
  the trade holds) closes the whole trade: status CLOSED with P&L for exit_qty only; any remainder held at the broker
  then has no open trade row in this code, and the OCO cancel (section 6) removes its other resting leg; the WARNING at
  OM L574-577 is the only trace in this path. Whether legs are sized below the trade's quantity is P1's and P2's
  (placement).
  Check (P4 CHECK A): CONFIRMED — Label right; OM L573-577, L640-673 (no exit quantity column written).

### 5.4 After the close: alert, release, publication and unregistration (the OCO cancel is section 6)
- P4-S109 [FACT] `net_pnl = (closed_row or {}).get("net_pnl", gross_pnl - charges)` (L2394): the read-back row's value.
  Check (P4 CHECK A): CONFIRMED — OP L2394; OM L707.
- P4-S110 [FACT] (FH-31) The alert is sent only with a notifier and `exit_reason in ("TGT_HIT", "SL_HIT")` (L2406;
  "EOD exits are intentionally excluded — covered by EOD DAILY SUMMARY", L2404-2405). `_format_exit_alert` is a
  staticmethod (decorator OP L2242, body L2243-2273; FH-31's range starts after the decorator): label "TARGET HIT" for
  TGT_HIT and "STOP LOSS HIT" for anything else (L2263-2266), sign from `float(net_pnl) >= 0` (L2267), title
  "[{mode}] {emoji} {title_word} — {symbol}" (L2268), body with the exit price, the direction and the absolute net
  P&L to two decimals (L2269-2272). `notifier.send(severity="INFO", title, body, source_module="order_placer")`
  (L2416-2421); an exception logs ERROR "order_placer: exit_fill notifier.send failed: %s" (L2422-2425).
  Check (P4 CHECK A): CONFIRMED — OP L2242-2273, L2404-2425.
- P4-S111 [INTERPRETATION] So EOD-leg closes (the emergency exit's EOD leg, P2-S180, and a rehydrated EOD row, which
  after a restart may include the structure exit's flatten, section 11) send no alert from this path; a stop that the
  structure trail moved closes as SL_HIT/OWN_SL like any other, with no record of the trail (P4-S070).
  Check (P4 CHECK A): CONFIRMED — Label right; OP L2406.
- P4-S112 [FACT] (L2-07, L1-089 P4 side) `self._fm.release_used(symbol=fill_entry.symbol, exit_price=exit_price,
  exit_qty=exit_qty, intent=intent, entry_price=entry_price, direction=direction, costs=charges, trade_id=trade_id)`
  (L2448-2458; signature capital/fund_manager.py L1204-1214); the returned ReleaseResult is not read; an exception logs
  `log_exception` and ERROR "order_placer.release_used_failed" with trade, symbol, intent and direction, and the
  handler continues ("reconciler's CAPITAL_DRIFT check is the backstop", L2459-2468). The release semantics are A09's.
  Check (P4 CHECK A): CONFIRMED — OP L2448-2468; capital/fund_manager.py L1204-1214 (returns ReleaseResult, not read).
- P4-S113 [INTERPRETATION] release_used runs only after a won close (the returns at L2385 and L2392 precede it), so on
  this path the close's compare-and-swap makes the release happen once per trade (OM comment L553-563); release_used
  has no exactly-once guard of its own (A09 FL-09, cited). Its inputs are the event's figures (possibly substituted,
  P4-S097), the possibly 0.0 entry price (P4-S101) and the possibly 0.0 costs (P4-S102).
  Check (P4 CHECK A): CONFIRMED — Label right; OP L2379-2392 precede L2449; OM L553-563.
- P4-S114 [FACT] `self._bus.publish(PositionClosed(source_module="order_placer", symbol=fill_entry.symbol,
  trade_id=trade_id, signal_id=signal_id, exit_price=exit_price, realized_pnl=float(net_pnl)))` (L2472-2480); an
  exception logs ERROR "order_placer.publish_position_closed_failed" (L2481-2486). Receivers in non-test code:
  ShadowTracker, sync (orders/shadow_tracker.py L194, handler L269; built main.py L2946-2958), SlippageRecorder, async
  (orders/slippage_recorder.py L114; built main.py L3095-3099), and the adapter's paper-only handler (ZA L476-477; not
  traced). Their handling is P6's. A sync receiver's exception arrives here as EventDispatchError after all sync
  receivers ran (EV L325-345); the async one only submits to its executor (EV L317-319).
  Check (P4 CHECK A): CONFIRMED — OP L2470-2486; orders/shadow_tracker.py L194, L269; main.py L2946-2958 (bus=event_bus, L2948); orders/slippage_recorder.py L114; main.py L3093-3101; ZA L476-477 (paper only); EV L317-345.
- P4-S115 [FACT] Unregistration, call side (the managers' side is P3's): for CO_PLUS_TGT with a SmartTgtManager
  (L2489-2492), `self._om._store.fetch_one("SELECT trail_count FROM smart_tgt_state WHERE trade_id = ?")` and, if a row
  exists, `self._om._store.execute("UPDATE trades SET sl_trail_count = ? WHERE trade_id = ?")` (L2493-2502), any
  exception logged at DEBUG only (L2503-2506); then `self._smart_tgt_manager.unregister_trade(trade_id)`, an exception
  logging ERROR "order_placer.smart_tgt_unregister_failed" (L2508-2515). `self._breakeven_manager.unregister_trade` runs
  only when that manager is not None (L2517-2526), which the committed wiring never provides (P4-S074). Nothing is
  unregistered from the structure exit, which keeps no registry and finds trades by query (P4-S022).
  Check (P4 CHECK A): CONFIRMED — OP L2488-2526; P4-S074 for the None breakeven reference.
- P4-S116 [INTERPRETATION] The trail-count copy reaches into OM's private `_store`, runs outside `transaction()` (SS
  `execute`, L549-562, on a connection opened with `isolation_level=None`, L232-237, so the single UPDATE commits on its
  own), has no status predicate, and runs after the close; the terminal-state trigger fires only on `UPDATE OF status`
  (core/schema.sql L292), so this write to a CLOSED row is not blocked. A failure leaves sl_trail_count at its default
  with a DEBUG line only.
  Check (P4 CHECK A): CONFIRMED — Label right; SS L232-237 (`isolation_level=None`), L549-562; core/schema.sql L292.
- P4-S117 [INTERPRETATION] (E18 own side, A4 input) The handler's writes in order: the fill-map removal (memory, L2296);
  the trades close (OM L640-673, predicate status IN OPEN/PARTIAL/EXITING); for CO_PLUS_TGT the sl_trail_count UPDATE
  (L2499-2502, no predicate); A09's release (L2449) and the managers' own writes (P3's) are outside this list. It takes
  no lock other than the fill-map lock and holds no lock across the close (L2294-2296).
  Check (P4 CHECK A): CONFIRMED — Label right. Precision: "no lock other than the fill-map lock" holds for Python locks taken in OP L2275-2526; close_trade's `transaction()` takes SQLite's RESERVED lock (BEGIN IMMEDIATE, SS L531) for the UPDATE, and release_used's own locking is A09's.

## 6. The OCO sibling cancel (FH-32)
Statements P4-S118 to P4-S126. Code: OP L2427-2444 (the call), OP L4468-4566
(_cancel_oco_siblings), OP L4568-4574 (_resolve_adapter, at L4501); ZA L1021-1082 (A04 contract). Thread: the order
monitor's poll thread, inside the OrderFilled dispatch (P4-S076).

- P4-S118 [FACT] The call runs after the close and the alert and before release_used:
  `self._cancel_oco_siblings(trade_id=trade_id, except_broker_order_id=event.broker_order_id,
  order_protocol=fill_entry.order_protocol)` inside a try whose except logs `log_exception` and ERROR
  "order_placer.oco_sibling_cancel_failed" (OP L2433-2444); the comment gives the order's purpose: after close_trade
  "(which guards against double-exit)" and before release_used, "so a sibling fill racing this cancel still finds the
  trade CLOSED" (L2427-2432). It is skipped whenever the close was not won (P4-S106).
  Check (P4 CHECK A): CONFIRMED — OP L2427-2444 (after the alert L2404-2425, before release_used L2446-2468); P4-S106 returns precede it.
- P4-S119 [FACT] `_cancel_oco_siblings` (L4468-4566) reads `rows = self._om.get_orders_for_trade(trade_id)` (L4492;
  `SELECT * FROM orders WHERE trade_id = ? ORDER BY placed_at`, OM L763-769); an exception logs ERROR
  "order_placer.oco_get_orders_failed" and returns (L4491-4499). `adapter = self._resolve_adapter()` (L4501); None logs
  CRITICAL "order_placer.oco_no_adapter CANCEL_FAILED_MANUAL_INTERVENTION_REQUIRED" and returns (L4502-4508).
  Check (P4 CHECK A): CONFIRMED — OP L4491-4508; OM L763-769.
- P4-S120 [FACT] (L1-092 A10 AS-09, P4 side) `_resolve_adapter` (L4568-4574) reaches the adapter through private
  attributes: `getattr(self._engine, "_co", None)` and its `_adapter`, else `getattr(getattr(self._engine, "_limit",
  None), "_adapter", None)`. The placer also holds `self._adapter = broker_adapter` (OP L662; main.py L3081), which this
  method does not use. In the committed wiring both routes reach one object: the engine's `_co` and `_limit` (FEE L64-65;
  main.py L3040-3042) are the two protocols built with `adapter=broker_adapter` (main.py L3014-3015, L3018-3019), which
  they store as `self._adapter` (orders/order_protocol_co.py L83; orders/order_protocol_limit.py L159).
  Check (P4 CHECK A): CONFIRMED — OP L4568-4574, L662; main.py L3014-3022, L3040-3045 (FEE built from them; OP gets `entry_engine=full_engine`, L3062), L3081; FEE L64-65; CO L83; LIM L159.
- P4-S121 [FACT] Selection: `terminal = {"COMPLETE", "CANCELLED", "REJECTED", "FAILED"}` (L4510; EXPIRED is not in
  it); a row with no order_id, or the order that filled, is skipped (L4512-4514); leg and status are upper-cased and
  `variety = row.get("variety") or "regular"` (L4515-4517); an ENTRY row is taken only when `order_protocol ==
  "CO_PLUS_TGT"` and `variety == "co"`, whatever its status (L4521-4523; the CO bracket's built-in SL, docstring
  L4483-4486); any other row is taken only if its leg is SL or TGT and its status is not in `terminal` (L4524-4528). EOD
  legs (the structure exit's flatten, the emergency exit's leg) and CO or CANCEL legs are never cancelled here.
  Check (P4 CHECK A): CONFIRMED — OP L4510-4528.
- P4-S122 [FACT] (A04 contract) `result = adapter.cancel_order(bid, variety=variety)` (L4531). ZA.cancel_order
  (L1021-1082) takes the limiter token outside its try (L1058), calls `kite.cancel_order(variety=variety,
  order_id=...)` (L1061-1064) and turns a Kite exception into `CancelResult(success=False, reason=str(exc))`
  (L1068-1074); paper mode returns success without a broker call (L1043-1056; not traced). A raised exception (the
  limiter's BrokerRateLimitError or RateLimitAbortedError) is logged with `log_exception` and WARNING
  "order_placer.oco_sibling_cancel_raised" (trade, broker id, leg, variety, error) and the loop continues
  (L4532-4544); success False logs WARNING "order_placer.oco_sibling_cancel_rejected" with the reason (L4546-4556);
  success logs INFO "order_placer.oco_sibling_cancel_ok" (L4557-4566). There is no database write, no state-machine or
  monitor call, and no return value; the caller reads nothing (L2434-2438).
  Check (P4 CHECK A): CONFIRMED — OP L4530-4566; ZA L1021-1082 (acquire L1058; Kite call L1061-1064; CancelResult L1068-1074).
- P4-S123 [INTERPRETATION] (L1-029, L1-043: contrast with the structure exit's helper, P4-S037 to P4-S039) This helper
  reads the CancelResult and writes no CANCELLED: a sibling's orders row changes only when the monitor reports the
  cancel (OrderStatusChanged(CANCELLED) to OM, P4-S085), and OP's status handler then removes and logs the sibling
  (P4-S082). A refused or raised cancel leaves the sibling live at the broker with a WARNING only: no retry, no alert,
  no kill. If that sibling then fills and is in the fill map (P4-S077), its OrderFilled reaches `_handle_exit_fill`, the compare-and-swap is lost and the
  handler returns at L2379-2385 ("already_closed"), so the position the second fill opens is not handled by this code
  (A12's reconciliation, section 8).
  Check (P4 CHECK A): CONFIRMED — Label right (INTERPRETATION); OP L4530-4566 (no write), L2379-2385.
- P4-S124 [INTERPRETATION] An EXPIRED SL or TGT row is not terminal here (L4510) and is sent a cancel; a row whose
  stored status lags the broker (for example still OPEN after the broker cancelled it) is sent a cancel that the broker
  may refuse, logged WARNING. All qualifying rows are cancelled, in placed_at order (OM L766), so an older SL row left
  beside a re-placed one is cancelled too (contrast the structure trail's oldest-row read, P4-S060).
  Check (P4 CHECK A): CONFIRMED — Label right; OP L4510, L4527-4528; OM L766.
- P4-S125 [FACT] (L1-092, P4 side) The variety comes from each orders row (L4517), defaulting to "regular"; only this
  helper passes a variety among P4's cancel calls (the structure exit's call passes none, P4-S037). The other
  exit-side cancel the item names, the one-argument `self._cancel_broker_orders(broker_ids_to_cancel)` at OP L3267,
  lies in `_place_co_tgt_exit` (OP L3128-3328, FH-07) and is P1's.
  Check (P4 CHECK A): CONFIRMED — OP L4517, L4531; SEM L389; OP L3267 inside `_place_co_tgt_exit` (OP L3128-3328).
- P4-S126 [INTERPRETATION] The cancels run on the poll thread inside the OrderFilled dispatch; each may wait for a
  limiter token (ZA L1058; broker/rate_limiter.py L202-246), delaying release_used and PositionClosed for this trade
  and the monitor's handling of the other orders in that poll cycle. No lock in this code orders the sibling's own fill
  against its cancel.
  Check (P4 CHECK A): CONFIRMED — Label right; ZA L1058; broker/rate_limiter.py L202-246.

## 7. Later exit-leg events: partial, cancelled, rejected, failed, expired (B7)
Statements P4-S127 to P4-S135. Code: as sections 4 to 6; MON (A04) for what is published.
"Exit leg" means an SL, TGT or EOD order after its placement (placement-time rejection is P1's and P2's). Thread: the
order monitor's poll thread.

- P4-S127 [INTERPRETATION] A partial fill of a working exit leg: the monitor stores the cumulative quantity and price on
  its watch entry and publishes OrderStatusChanged(PARTIAL) on every poll that reads PARTIAL, since PARTIAL -> PARTIAL
  is an allowed transition (broker/order_state_machine.py L104; MON L895-908, L1334-1342); OM writes (and rewrites)
  the orders row PARTIAL with that quantity each time (P4-S085); OP returns (L1939-1940); no OrderFilled is published (MON L979) and no
  timeout, cancel or alert follows (P4-S090). The trades row keeps its status and entry qty_filled, no P&L is booked and
  no capital is released for the exited part; the other resting leg (the OCO sibling) stays for its full quantity. If
  the leg later completes, the normal close follows with the full fill (section 5).
  (corrected at check: P4 CHECK A, P4-S127)
  Check (P4 CHECK A): CORRECTED — The monitor does not publish OrderStatusChanged(PARTIAL) only "when the state changes": PARTIAL -> PARTIAL is an allowed OSM transition (broker/order_state_machine.py L104), so `_safe_transition(..., "PARTIAL")` (MON L908) succeeds and publishes (MON L1334-1342) on every poll that reads PARTIAL, and OM rewrites the row each time. Label INTERPRETATION stays; the rest (MON L895-908, L979; OP L1939-1940; P4-S090) is right.
  Draft wording:
  > - P4-S127 [INTERPRETATION] A partial fill of a working exit leg: the monitor stores the cumulative quantity and price on
  > its watch entry and publishes OrderStatusChanged(PARTIAL) when the state changes (MON L895-908); OM writes the orders
  > row PARTIAL with that quantity (P4-S085); OP returns (L1939-1940); no OrderFilled is published (MON L979) and no
  > timeout, cancel or alert follows (P4-S090). The trades row keeps its status and entry qty_filled, no P&L is booked and
  > no capital is released for the exited part; the other resting leg (the OCO sibling) stays for its full quantity. If
  > the leg later completes, the normal close follows with the full fill (section 5).
- P4-S128 [INTERPRETATION] A partial fill followed by a terminal state (Kite CANCELLED, or REJECTED mapped to FAILED):
  the monitor publishes OrderPartiallyTerminated first (MON L1033-1051), which OP takes for an exit leg by removing the
  entry and logging WARNING "order_placer.partial_terminated_exit_leg_skipped" (P4-S081); then OrderStatusChanged with
  the terminal status and the partial quantity (MON L1064), which OM writes to the row (P4-S085) and OP's status
  handler ignores because the entry is gone (OP L1945-1946). Nothing records the exited part on the trade (no close,
  no P&L, no release), nothing protects the quantity that remains, and no alert is sent.
  Check (P4 CHECK A): CONFIRMED — Label right; MON L1033-1051, L1064; OP L1809-1829, L1945-1946.
- P4-S129 [INTERPRETATION] A zero-fill CANCELLED or FAILED exit leg: OM writes the row (P4-S085) and OP removes the
  entry and logs WARNING "order_placer.terminal_status_exit_leg_skipped" (P4-S082). This one branch serves the
  expected cancels (the structure exit's resting-exit cancel, P4-S037; the OCO sibling cancel, P4-S122; other paths'
  cancels) and an unexpected loss of protection alike: the code does not distinguish them, places no new leg and sends
  no alert. Whether another part re-protects a trade whose resting leg was cancelled or rejected by the broker is
  outside P4's code (P2 protection failure; P7 consolidation).
  Check (P4 CHECK A): CONFIRMED — Label right; OP L1938-1959.
- P4-S130 [FACT] A REJECTED or EXPIRED exit leg as such never reaches OP: the monitor maps a Kite REJECTED to FAILED
  (MON L782-783) and has no mapping for EXPIRED, which it logs as "order_monitor.unknown_status" on every poll with no
  transition (MON L785-790), keeping the order watched; the exit-leg exemptions keep any timeout from ending that
  watch (P4-S090). OP's map entry and OM's row stay as they were.
  Check (P4 CHECK A): CONFIRMED — MON L85-89, L782-790; no transition, so the order stays watched (untrack only in L1067, L1070, L1114, L1124, L1020, L875).
- P4-S131 [INTERPRETATION] An exit leg that fills after its trade was already closed (the OCO sibling that was not
  cancelled in time, P4-S123; or a fill after another path closed the trade) reaches `_handle_exit_fill` only if still
  in the map, loses the compare-and-swap and is logged as "order_placer.exit_fill_already_closed" (OP L2379-2385); the
  second fill's quantity, price and costs are recorded nowhere on the trade, and no capital or reverse-position
  handling follows in this code.
  Check (P4 CHECK A): CONFIRMED — Label right; OP L1778-1780, L2379-2385.
- P4-S132 [INTERPRETATION] The structure exit's EOD leg is not in OP's map (P4-S050): its partial, terminal and fill
  events update only its orders row through OM (when the row exists, P4-S052); a failed, cancelled or partly filled
  flatten leaves the trade EXITING with no further action from this code (section 8). The emergency exit's EOD leg
  (P2's, OP L3977) is in the map and follows P4-S127 to P4-S131 like an SL or TGT leg.
  Check (P4 CHECK A): CONFIRMED — Label right; OP L1778-1780, L1813-1815, L1945-1946 return for an id not in the map; OP L3977.
- P4-S133 [INTERPRETATION] An exit leg whose history comes back empty is handled as an orphan with a soft kill and a
  CRITICAL alert and is untracked (P4-S091); no event reaches OP or OM, so its map entry stays and its row keeps its
  last status.
  Check (P4 CHECK A): CONFIRMED — Label right; MON L871-875.
- P4-S134 [INTERPRETATION] What stays unrecorded in this code after these events: the quantity of a partially filled
  exit leg on the trade (trades has no exit-quantity column, P4-S104; the orders row carries it, P4-S085, but a COMPLETE
  row may carry 0, P4-S087); the P&L and capital of any exit that does not end in a won close; the loss of a resting
  leg; and an EXPIRED status.
  Check (P4 CHECK A): CONFIRMED — Label right.
- P4-S135 [UNKNOWN / NOT ESTABLISHED] (R-16 A10 AL-10, A11 side) How often any of P4-S127 to P4-S133 occurred in
  production, and how the broker reported partial fills of exit legs (the monitor reads a status "PARTIAL", MON L86,
  L773-774, and takes the fill figures from the last history entry, MON L762-765): static reading cannot establish it.
  Check (P4 CHECK A): CONFIRMED — Label right (UNKNOWN / NOT ESTABLISHED); MON L86, L762-765, L773-774.

## 8. Partial versus full exit, the close and the handoff to A12 (G27); the status writes in this code (A4 input)
Statements P4-S136 to P4-S146. Code: as sections 2 to 7; A12 code cited at the point of
handoff only (ORC L1500-1551; SS L1468-1508; orders/eod_squareoff.py header and L1063).

### 8.1 How a full and a partial exit are represented, and what closes the trade
- P4-S136 [FACT] The only non-test caller of `close_trade` is OP L2370 (git grep of ".close_trade(" in non-test code),
  so within A11 a trade reaches CLOSED through an exit leg's OrderFilled handled by `_handle_exit_fill` (section 5).
  The structure exit never closes a trade: it marks EXITING (P4-S035) and its flatten fill reaches no closing handler
  in the same process (P4-S050, P4-S051).
  Check (P4 CHECK A): CONFIRMED — git grep "close_trade(" in non-test code: OM L508 (def), OM L89 (comment), OP L2370 only.
- P4-S137 [INTERPRETATION] (G27) A full exit through a mapped leg leaves: the trades row CLOSED with exit time, price,
  reason, gross and net P&L, charges, cost columns and closure_source (P4-S104); the filled leg's orders row COMPLETE,
  with qty_filled 0 and avg NULL unless a PARTIAL poll was seen (P4-S087); the sibling legs cancelled at the broker and
  their rows changed only when the monitor reports it (P4-S123); in memory, the fill-map entry gone and, for
  CO_PLUS_TGT, the smart-target registration ended (P4-S115).
  Check (P4 CHECK A): CONFIRMED — Label right.
- P4-S138 [INTERPRETATION] (G27) A partial exit has no representation on the trade: the trades status values are
  entry-side and terminal states (CHECK list, core/schema.sql L158-161, with PARTIAL describing the entry) and no
  column holds an exited quantity (P4-S104). A working partial leg changes only its orders row (P4-S127); a partial
  leg that then terminates leaves the trade as it was (P4-S128); an exit fill smaller than the trade's quantity closes
  the whole trade with P&L for the exit quantity (P4-S108).
  Check (P4 CHECK A): CONFIRMED — Label right; core/schema.sql L152-161.

### 8.2 The handoff to A12 (pointers at the point of handoff)
- P4-S139 [FACT] (A12 pointer) An EXITING trade is resolved by the reconciler's stuck-EXITING check: `_check_stuck_exiting`
  (ORC L1500-1551) reads `stuck_exiting_timeout_minutes` (L1524; committed 30, SYS L474; loader default 30 and
  validator >= 1, CL L1035, L1061-1066) and `get_stuck_exiting_trades(cutoff)` (L1527; SS L1468-1508: `WHERE t.status =
  'EXITING' AND t.updated_at <= ?`, L1503-1504); per trade, a broker quantity of 0 leads to `_check1_manual_close`
  (L1540-1542; docstring "CLOSED_MANUAL + release capital + cancel orphan SL/TGT", L1510-1511) and a held position to
  `_resume_exiting_to_open` (L1543-1545, L1553). Its docstring names HARD_KILL and the emergency flatten as the EXITING
  writers (L1504-1505); the structure exit also writes EXITING (P4-S035). How A12 classifies, costs and releases these
  closes is A12's.
  Check (P4 CHECK A): CONFIRMED — ORC L1500-1551 (L1524, L1527, L1540-1545, docstring L1504-1511); SS L1468-1508 (L1503-1504); SYS L468, L474; CL L1035, L1061-1066.
- P4-S140 [INTERPRETATION] For a structure exit this check is the route that finishes the trade: after a filled
  flatten the trade stays EXITING, with `updated_at` from `_mark_exiting`, until it is at least the timeout old (30
  minutes at the committed value) and the reconciler finds the broker flat; the close is then A12's manual-close
  classification, not an exit reason of the structure exit, and the capital stays committed until then. With the
  position still held (a flatten skipped, P4-S042, failed, P4-S046, or resting unfilled), the trade returns to OPEN; the
  structure exit then sees it again on the next candle (its lookup takes OPEN and PARTIAL, P4-S022) and may mark,
  cancel and flatten again, while its earlier EOD flatten order, if still resting, is not cancelled by it (its cancel
  reads only SL and TGT legs, SEM L369-374).
  Check (P4 CHECK A): CONFIRMED — Label right; SEM L351-356 sets updated_at; no later trades write in SEM; SS L1504; ORC L1540-1545; SEM L369-374.
- P4-S141 [FACT] (A12 pointer) The EOD square-off's header says it exits filled positions and "Publishes PositionClosed
  via order_monitor fill flow (not directly)" (orders/eod_squareoff.py L11-13) and "Does NOT call fund_manager on exit
  fills (order_monitor's flow)" (L37), while OP's own comment says eod_squareoff "does not currently populate
  _fill_map" (OP L403-404); its open-position read at L1063 is `get_open_intraday_positions()`, whose SQL selects
  OPEN and PARTIAL trades only (SS L1207-1250). Whether an EXITING trade, or an EOD fill, is closed by A12's own path is
  A12's.
  Check (P4 CHECK A): CONFIRMED — orders/eod_squareoff.py L11-13, L37, L1063; OP L403-404; SS L1244.
- P4-S142 [INTERPRETATION] What this code hands to A12 at the boundary: every EXITING trade left by the structure exit
  (P4-S051), every trade whose exit fill did not win the close or was never delivered (P4-S080, P4-S107), any second
  fill after a close (P4-S131), orders rows whose stored status lags the broker (P4-S039, P4-S087, P4-S130), and the
  capital of every exit that is not released here (P4-S113).
  Check (P4 CHECK A): CONFIRMED — Label right (pointer list).

### 8.3 Status writes in this code, in execution order (input to A4)
- P4-S143 [FACT] (L1-028, L1-029; A4) The structure exit, in `_exit_on_break` order: (1) `UPDATE trades SET status =
  'EXITING', updated_at WHERE trade_id = ?` (SEM L351-356; no from-state predicate; the trades trigger aborts it from a
  terminal origin, core/schema.sql L291-300); (2) per resting SL/TGT row, after the broker cancel call, `UPDATE orders SET
  status = 'CANCELLED', updated_at WHERE order_id = ?` (SEM L396-402; no predicate; no trigger on orders.status); (3)
  `INSERT OR IGNORE INTO orders (...) VALUES (..., 'EOD', ..., 'OPEN', 0, NULL, ...)` for the flatten (SEM L479-499; an
  existing row with that order_id is left unchanged). The trail writes nothing (P4-S070).
  Check (P4 CHECK A): CONFIRMED — SEM L351-356, L396-402, L479-499; core/schema.sql L291-300.
- P4-S144 [FACT] (A4) The exit-fill path: (4) `UPDATE trades SET status = 'CLOSED', ... WHERE trade_id = ? AND status IN
  ('OPEN', 'PARTIAL', 'EXITING')` (OM L640-673, compare-and-swap on the row count, L674-694); (5) for CO_PLUS_TGT,
  `UPDATE trades SET sl_trail_count = ? WHERE trade_id = ?` (OP L2499-2502; not a status write; no predicate). The
  event path: (6) `UPDATE orders SET status = ?, qty_filled = ?, avg_fill_price = ?, ... WHERE order_id = ?` from each
  OrderStatusChanged (OM L738-752; no status predicate). The OCO cancel writes nothing (P4-S122).
  Check (P4 CHECK A): CONFIRMED — OM L640-694, L738-752; OP L2499-2502.
- P4-S145 [INTERPRETATION] (L1-029) Of the direct SQL writes in the structure-exit helper, the write in (2) sets
  orders.status = 'CANCELLED' without a status predicate and without reading the cancel call's returned result (a
  raised exception skips the write). Nothing guards it against overwriting a row that has meanwhile become
  COMPLETE or PARTIAL (P4-S039). Separately, the event-driven write in (6) writes the status reported by
  OrderStatusChanged, including CANCELLED. The OCO path leaves the row to the monitor's report (P4-S123). Of the
  trades status writes, (1) relies on the trigger alone for its from-state, and (4) carries its predicate in the WHERE
  clause.
  (binding correction BC-02, binding record Rev 1)
  Check (P4 CHECK A): CONFIRMED — Label right. KNOWN DEFECT rule applied to the refused-cancel CANCELLED write (SEM L388-405): (a) holds (a cancel helper whose except clause skips the write when the cancel fails, L390-395); (b) holds (ZA returns success=False instead of raising, ZA L1068-1074, and the result is never read, so a refused cancel is always written CANCELLED); (c) fails (reachable only with structure_exit_enabled true, which the committed configuration does not select, SYS L634; precedent A01 C7c); (d) holds (the docstring's intent "cancel the trade's resting SL + TGT", L366). FACT/INTERPRETATION is the right label.
  Resolution (Round 4 record, section 4; binding record Rev 1, sections 2 and 3 (N-1)): the check did not change the
  statement, so no checker correction conflicts with the binding record; BC-02 is applied in the record's Revision 1
  wording: the writer's first sentence is replaced by ChatGPT's two sentences, the first as amended by N-1, with the
  writer's two remaining clauses kept as sentences of their own; the second sentence is unchanged; the label stays
  INTERPRETATION.
  Draft wording:
  > - P4-S145 [INTERPRETATION] (L1-029) Of the orders CANCELLED writes, only the structure exit's (2) is made by this code,
  > and nothing guards it against overwriting a row that has meanwhile become COMPLETE or PARTIAL (P4-S039); the OCO
  > path leaves the row to the monitor's report (P4-S123). Of the trades status writes, (1) relies on the trigger alone
  > for its from-state, and (4) carries its predicate in the WHERE clause.
- P4-S146 [FACT] The schema's comment on EXITING names only the kill switch: "FIX-179 (v29): EXITING — transitional state
  set by kill_switch hard_kill while a MARKET exit is in flight" (core/schema.sql L155-156); the structure exit's write
  (SEM L351-356) and close_trade's acceptance of EXITING (OM L661; comment L565-567, "an emergency/HARD_KILL flatten")
  are not mentioned there.
  Check (P4 CHECK A): CONFIRMED — core/schema.sql L155-157; OM L565-567, L661.

## 9. Sequencing and guards against the other exit paths (E18, its own side)
Statements P4-S147 to P4-S154. Guards present and absent, from this code only; the races
between paths are consolidated by P7.

### 9.1 The structure exit
- P4-S147 [FACT] Guards in the structure exit: (a) the lookup predicate, status OPEN or PARTIAL with qty_filled > 0,
  protocol LIMIT_TRIPLE and an MIS or CO entry (P4-S022), evaluated once per candle; (b) the EXITING mark before the
  cancels and the flatten, the exit being abandoned for that candle when the write raises (SE5, docstring L36-38; SEM
  L317-322; comment L315-316); (c) the broker position read before the flatten, which skips it when the broker reports the symbol flat
  ("no double-exit", L420-426); (d) for the trail, the debounce, only-tighten and wrong-side guards (P4-S055, P4-S061,
  P4-S062); (e) at start-up, the single-SL-owner guard (P4-S002, P4-S074).
  Check (P4 CHECK A): CONFIRMED — SEM L36-38, L315-322, L420-426; SS L1244-1246.
- P4-S148 [FACT] Absent from SEM's text (search of SEM for kill, halt, session, EOD, square-off and time reads): no read
  of the kill switch's state; no market-session or square-off time check (`_now_fn` serves only timestamps, L667-672);
  no re-read of the trade's status between the lookup (L192) and the mark (L317); no from-state predicate on the mark
  (L351-356); no look at other exit orders in flight (the cancel query takes SL and TGT legs only, L369-374, so an EOD
  leg of the emergency exit, or of its own earlier flatten, is not seen); and no lock shared with any other component
  (its RLock guards only the debounce map, L520, L580).
  Check (P4 CHECK A): CONFIRMED — SEM L1-672 read in full: no kill-switch, session or square-off read; `_now_fn` only at L669; L192, L317, L351-356, L369-374, L520, L580.
- P4-S149 [INTERPRETATION] On its own side this means: (i) an EXITING mark made by another path (the kill switch, KS
  L1521; the emergency exit, OP L3817-3829, P2's) between the lookup and the mark does not stop the structure exit: it
  marks EXITING again, cancels, and flattens unless the broker already reports the symbol flat (P4-S036, P4-S040), so
  two flatten orders can be live for one position; (ii) when an SL or TGT leg fills while the break is handled, the
  trade is closed by the exit-fill handler (its compare-and-swap accepts EXITING, P4-S105) while the flatten, sized
  from the broker quantity read at L420, still goes out if that read came before the fill changed the position: a
  reverse position that no handler in this code sees (P4-S051); (iii) a flatten can be sent at any time a candle closes,
  including after the session's square-off time; the broker's answer then is outside static reading.
  Check (P4 CHECK A): CONFIRMED — Label right. capital/kill_switch.py L1521-1545 (its mark is conditional on the live set, L1539-1543); OP L3817-3829 (unconditional); SEM L420.
- P4-S150 [FACT] SEM's "mirror" comments cite other code by line: the mark "mirror kill_switch.py:956-963" (L350), the
  cancel "kill_switch.py:971-1017" (L367), the status sets "breakeven_manager.py:382-398" and "kill_switch.py:976-981"
  (L73-74), the wrong-side check "smart_tgt_manager.py:861-878" (L545) and the tick helper "breakeven_manager.py:104-112"
  (L648-649). At the baseline the last two match (smart_tgt_manager.py L869-879; breakeven_manager.py L104-112), but
  kill_switch.py L956-981 lie in the kill-state persistence (`_persist_state`'s kill-state write, KS L959-1002), and of
  breakeven_manager.py L382-398, L379-385 is a notifier error path while L387-398 open `_get_sl_broker_order_id`
  (docstring to L404), whose SL query with the same four-status exclusion is at L406-412, so the L73 reference is about
  10-25 lines off, not unrelated; the kill switch's EXITING mark and resting-exit cancel are at KS L1521 and L1598
  (P2-S133 as checked). These are stale line references. The kill switch's cancel helper conditions its CANCELLED write
  on a non-terminal status (KS L1642-1651, "M-C8"), which SEM's "mirror" (L367, L398-402) does not (P4-M02).
  (corrected at check: P4 CHECK A, P4-S150)
  Check (P4 CHECK A): CORRECTED — The kill_switch references are right: KS L956-981 lie in `_persist_state`'s kill-state write (L959-1002); the mark and cancel are at KS L1521 and L1598. The breakeven one is not "in a notifier error path" as a whole: breakeven_manager.py L379-385 is that error path, but L387-398 open `_get_sl_broker_order_id` (docstring to L404), whose SL query with the same four-status exclusion is at L406-412; so SEM's L73 reference is about 10-25 lines off, not unrelated. smart_tgt_manager.py's wrong-side test is L869-879 (cited L861-878 overlaps it); breakeven_manager.py L104-112 matches. Not stated: the kill switch's cancel helper conditions its CANCELLED write on a non-terminal status (KS L1642-1651, "M-C8"), which SEM's "mirror" (L367, L398-402) does not.
  Draft wording:
  > - P4-S150 [FACT] SEM's "mirror" comments cite other code by line: the mark "mirror kill_switch.py:956-963" (L350), the
  > cancel "kill_switch.py:971-1017" (L367), the status sets "breakeven_manager.py:382-398" and "kill_switch.py:976-981"
  > (L73-74), the wrong-side check "smart_tgt_manager.py:861-878" (L545) and the tick helper "breakeven_manager.py:104-112"
  > (L648-649). At the baseline the last two match (smart_tgt_manager.py L869-879; breakeven_manager.py L104-112), but
  > kill_switch.py L956-981 lie in the kill-state persistence and breakeven_manager.py L382-398 in a notifier error path;
  > the kill switch's EXITING mark and resting-exit cancel are at KS L1521 and L1598 (P2-S133 as checked). These are stale
  > line references.

### 9.2 The exit-fill handler
- P4-S151 [FACT] Guards on the exit-fill path: the fill-map removal per internal id (memory, P4-S078, P4-S092), the close
  compare-and-swap (database, P4-S104) and, after a won close, the OCO cancel of resting SL and TGT legs (P4-S118 to
  P4-S122). Absent: any read of the trade's status before the costing and the close (P4-S093); any check of the kill
  switch or of an emergency, structure or EOD exit in flight; any cancel of EOD legs (P4-S121); any lock other than the
  fill-map lock (P4-S117).
  Check (P4 CHECK A): CONFIRMED — OP L2294-2296, L2369-2392, L4521-4528.
- P4-S152 [INTERPRETATION] So the first exit fill to reach the handler for an OPEN, PARTIAL or EXITING trade closes it
  with its own leg's reason, whichever path started the exit (an SL fill closes a trade the structure exit or the kill
  switch had marked EXITING, as SL_HIT/OWN_SL); a later fill is "already_closed" (P4-S131) or, for an EOD leg outside
  the map, unhandled (P4-S132); and an EOD leg in flight is not cancelled when an SL or TGT fill wins, so it may fill
  afterwards and open a reverse position.
  Check (P4 CHECK A): CONFIRMED — Label right; OM L661; OP L4525-4526.
- P4-S153 [INTERPRETATION] Threads: the structure exit runs on "candle-store-timer" (P4-S016); the exit-fill handler and
  OM on the order monitor's poll thread (P4-S076); the kill switch and the emergency exit on their callers' threads
  (A13; P2). SQLite serialises their writes (BEGIN IMMEDIATE, SS L527-531; busy timeout 30 s, SS L236), but no
  application lock orders the structure exit's mark, cancels and flatten against an exit fill handled at the same
  moment on the poll thread.
  Check (P4 CHECK A): CONFIRMED — Label right; SS L231-236, L527-531.
- P4-S154 [INTERPRETATION] The trail does not check whether the SL leg is being cancelled or replaced by another path
  (P2's protection retry, the kill switch, the EOD square-off): a modify of an order already cancelled at the broker
  would come back with success False and be logged "structure_exit.modify_failed" (P4-S066, P4-S067), and the next
  candle reads whichever SL row is then oldest and not excluded (P4-S060).
  Check (P4 CHECK A): CONFIRMED — Label right; ZA L1141-1147; SEM L590-598, L606-611.

## 10. FH-35 as used, and the configuration keys read (H29)
Statements P4-S155 to P4-S168. For every key the production value is UNKNOWN / NOT
ESTABLISHED (no production configuration was read; committed values quoted from SYS at the baseline).

### 10.1 FH-35: the placer's maps and settings where this code uses them
- P4-S155 [FACT] `_LEG_TO_EXIT_REASON` (OP L415-419; comment "Must match orders.order_manager._VALID_EXIT_REASONS",
  L414) is used at OP L2299; its three values are members of OM's `_VALID_EXIT_REASONS` (OM L95-97) and keys of
  `_EXIT_REASON_TO_CLOSURE_SOURCE` (OM L105-109), so close_trade's two validations cannot fail for a mapped leg
  (P4-S103). MANUAL_CLOSE is in OM's set but produced by no leg (comment OM L102-104).
  Check (P4 CHECK A): CONFIRMED — OP L414-419, L2299; OM L95-97, L102-109.
- P4-S156 [FACT] (L1-007, L1-008) `_PROTOCOL_TO_PRODUCT` (OP L425-428) is used at OP L2328 (P4-S094). Its comment says
  "Keep in lockstep with order_reconciler._PRODUCT_TO_INTENT" (L424); at the baseline that name in the reconciler is
  the shared constant, imported as `PRODUCT_TO_INTENT as _PRODUCT_TO_INTENT` from core.constants (ORC L101-104), the
  same object OP imports at L430 (comment "FIX-166 F17: canonical copy now in core.constants", L429). The two maps are of
  different kinds (protocol -> product; product -> intent); for the exit path the relation that matters is that both
  products OP's map can yield, "CO" and "MIS", are keys of the shared constant (core/constants.py L6-7).
  Check (P4 CHECK A): CONFIRMED — OP L424-430; ORC L99-104; core/constants.py L5-10.
- P4-S157 [FACT] `_TERMINAL_ORDER_STATUSES` (OP L435-437: COMPLETE, CANCELLED, FAILED, EXPIRED, REJECTED) is not used in
  P4's code: its uses are OP L2699 (`retry_tgt_for_trade`, P2's) and L4261 (`_verify_exits_placed`, P1's) (git grep).
  The OCO helper defines its own set without EXPIRED (L4510; P4-S121), and the structure exit's SQL lists its own
  statuses (P4-S037, P4-S059).
  Check (P4 CHECK A): CONFIRMED — git grep in OP: L435 (def), L2699, L4261 only; OP L4510.
- P4-S158 [FACT] FH-35's other settings in this code: `self._smart_tgt_manager` (OP L620; main.py L3071) gates the
  trail-count copy and the unregistration (L2489-2515); `self._breakeven_manager` (OP L622) is None in the committed
  wiring (P4-S074); `smart_tgt_config` (OP L621) is not read on the exit path; `emergency_exit_buffer_pct` (OP L624;
  main.py L3084) is not read by P4's code (it is P2's emergency exit's).
  Check (P4 CHECK A): CONFIRMED — OP L620-624; main.py L3071-3072, L3084; `_smart_tgt_config` read only at OP L1748-1749, L2207, L2230-2231 (none on the exit path); `_emergency_exit_buffer_pct` read only at OP L3905.
- P4-S159 [FACT] (L1-008, unused import) No import in SEM is unused: each name imported at SEM L55-70 is used
  (threading L136; Any, Dict, Optional in signatures; truncate_tag_for_broker L452; DEFAULT_SL_LIMIT_OFFSET_PCT L111;
  DEFAULT_TICK L651-656; EMERGENCY_EXIT_BUFFER_PCT L438; calc_sl_limit_price L565; marketable_limit_price L438;
  round_to_tick L529; _strong_close L290, L293). The unused import that A01 M-31 names is in orders/shadow_tracker.py
  L56 (`PRODUCT_TO_INTENT as _PRODUCT_TO_INTENT`, still the file's only occurrence of the name, git grep), a P6 file.
  (corrected at check: P4 CHECK A, P4-S159)
  Check (P4 CHECK A): CORRECTED — One line wrong: `truncate_tag_for_broker` is used at SEM L452 (`tag=...`), not L453 (the closing parenthesis). The rest holds: every name imported at SEM L55-70 is used (threading L136; Dict L138; Optional L112, L229; Any throughout; DEFAULT_SL_LIMIT_OFFSET_PCT L111; DEFAULT_TICK L651, L654, L656; EMERGENCY_EXIT_BUFFER_PCT and marketable_limit_price L438; calc_sl_limit_price L565; round_to_tick L529; _strong_close L290, L293). A01 M-31's unused import is orders/shadow_tracker.py L56 (A01_AUDIT_2026-11-05.md L1723: "imports PRODUCT_TO_INTENT and never uses it"); grep of shadow_tracker.py finds the name only at L56. Writer's open point 6: see section D.
  Draft wording:
  > - P4-S159 [FACT] (L1-008, unused import) No import in SEM is unused: each name imported at SEM L55-70 is used
  > (threading L136; Any, Dict, Optional in signatures; truncate_tag_for_broker L453; DEFAULT_SL_LIMIT_OFFSET_PCT L111;
  > DEFAULT_TICK L651-656; EMERGENCY_EXIT_BUFFER_PCT L438; calc_sl_limit_price L565; marketable_limit_price L438;
  > round_to_tick L529; _strong_close L290, L293). The unused import that A01 M-31 names is in orders/shadow_tracker.py
  > L56 (`PRODUCT_TO_INTENT as _PRODUCT_TO_INTENT`, still the file's only occurrence of the name, git grep), a P6 file.

### 10.2 H29: the configuration keys this code reads
- P4-S160 [FACT] `structure_exit.structure_exit_enabled`: read by main.py L3427 (`getattr(..., False)`) and by the
  constructor `getattr(config, "structure_exit_enabled", False)` unless `enabled` is passed (SEM L127-129; main.py
  passes none, P4-S004); loader default False (CL L1588); committed false (SYS L634); production UNKNOWN / NOT
  ESTABLISHED.
  Check (P4 CHECK A): CONFIRMED — main.py L3427; SEM L127-129; main.py L3817-3831 (no `enabled=`); CL L1588; SYS L634.
- P4-S161 [FACT] `structure_exit.sl_buffer_pct`: SEM L131, fallback 0.2, percent units (L526-528); loader default 0.2,
  no validator (CL L1589); committed 0.2 (SYS L635); production UNKNOWN / NOT ESTABLISHED.
  Check (P4 CHECK A): CONFIRMED — SEM L131, L526-528; CL L1589; SYS L635.
- P4-S162 [FACT] `structure_exit.break_buffer_pct`: SEM L132, fallback 0.0, percent units (L287); loader default 0.0, no
  validator (CL L1590); committed 0.0 (SYS L636); production UNKNOWN / NOT ESTABLISHED.
  Check (P4 CHECK A): CONFIRMED — SEM L132, L287; CL L1590; SYS L636.
- P4-S163 [FACT] `structure_exit.require_strong_close`: SEM L133, `bool(...)`, fallback True; loader default True (CL
  L1591); committed true (SYS L637); production UNKNOWN / NOT ESTABLISHED.
  Check (P4 CHECK A): CONFIRMED — SEM L133; CL L1591; SYS L637.
- P4-S164 [FACT] `structure_exit.break_strong_close_frac`: SEM L134, fallback 0.6, a fraction of the candle range
  (P4-S029); loader default 0.6 with validator `0.0 <= v <= 1.0` (CL L1592, L1602-1607); committed 0.6 (SYS L638);
  production UNKNOWN / NOT ESTABLISHED.
  Check (P4 CHECK A): CONFIRMED — SEM L134; CL L1592, L1602-1607; SYS L638.
- P4-S165 [FACT] `structure_exit.min_zone_confidence`: SEM L130, `str(...).upper()`, fallback "HIGH"; loader default
  "HIGH" with validator {HIGH, MEDIUM, LOW} (CL L1593, L1595-1600); committed HIGH (SYS L639); production UNKNOWN / NOT
  ESTABLISHED.
  Check (P4 CHECK A): CONFIRMED — SEM L130; CL L1593, L1595-1600; SYS L639.
- P4-S166 [FACT] (L1-011, L1-086) `capital.sl_limit_offset_pct`: read at main.py L3829-3830 with `getattr(...,
  0.005)` and passed to the constructor (default DEFAULT_SL_LIMIT_OFFSET_PCT 0.005, PM L159; SEM L111, L125), used as
  a fraction at L565-567; loader default 0.005 with validator `0 <= v < 0.10` (CL L346, L357-363); committed 0.005 (SYS
  L204); production UNKNOWN / NOT ESTABLISHED. `capital.emergency_exit_buffer_pct` (loader default 0.01, CL L351,
  validator L374-379; committed 0.01, SYS L206) is not read by the structure exit: its flatten uses the constant
  EMERGENCY_EXIT_BUFFER_PCT = 0.01 (PM L124; SEM L62, L438) (P4-S044, P4-S045).
  Check (P4 CHECK A): CONFIRMED — main.py L3829-3830; PM L159; SEM L111, L125, L565-567; CL L346, L351, L357-363, L374-379; SYS L204, L206; PM L124; SEM L62, L438.
- P4-S167 [FACT] Keys read on the way to this code and named for the boundary: `sr_detector.enabled`,
  `sr_detector.wait_for_retest_enabled` (main.py L3422-3423; section 1) and `sr_detector.zone_cache_ttl_sec` (main.py
  L3557-3558; loader default 1800.0, CL L1208; committed 1800, SYS L537), A08's cache TTL that bounds the zone sets the
  structure exit reads (P4-S024); `order_reconciler.stuck_exiting_timeout_minutes` (ORC L1524 with fallback 30; loader
  default 30, validator >= 1, CL L1035, L1061-1066; committed 30, SYS L474; section header SYS L468), A12's timer that
  ends a structure exit's EXITING state (P4-S139). Production values UNKNOWN / NOT ESTABLISHED.
  Check (P4 CHECK A): CONFIRMED — main.py L3422-3423, L3557-3558; CL L1208 (1800.0); SYS L537; ORC L1524; CL L1035, L1061-1066; SYS L468, L474.
- P4-S168 [FACT] (L1-078 A08 XW-01, P4 side) The structure exit range-checks none of its keys itself (SEM L127-134 apply
  only `bool`, `float`, `str().upper()`); the loader checks two of the six `structure_exit` fields
  (`min_zone_confidence` by set, `break_strong_close_frac` in [0, 1]; CL L1595-1607) and none of `sl_buffer_pct` or
  `break_buffer_pct`, so a negative value of either is accepted (effects in P4-S031, P4-S181). Literals in this code that
  stand in for settings: EMERGENCY_EXIT_BUFFER_PCT 0.01 (PM L124), DEFAULT_TICK 0.05 (PM L27), the tag "STRUCT_EXIT"
  (SEM L452) and close_trade's 10x ceiling (OM L592).
  (corrected at check: P4 CHECK A, P4-S168)
  Check (P4 CHECK A): CORRECTED — One line wrong: the tag "STRUCT_EXIT" is at SEM L452, not L453. The rest holds (SEM L127-134; CL L1595-1607; PM L27, L124; OM L592).
  Draft wording:
  > - P4-S168 [FACT] (L1-078 A08 XW-01, P4 side) The structure exit range-checks none of its keys itself (SEM L127-134 apply
  > only `bool`, `float`, `str().upper()`); the loader checks two of the six `structure_exit` fields
  > (`min_zone_confidence` by set, `break_strong_close_frac` in [0, 1]; CL L1595-1607) and none of `sl_buffer_pct` or
  > `break_buffer_pct`, so a negative value of either is accepted (effects in P4-S031, P4-S181). Literals in this code that
  > stand in for settings: EMERGENCY_EXIT_BUFFER_PCT 0.01 (PM L124), DEFAULT_TICK 0.05 (PM L27), the tag "STRUCT_EXIT"
  > (SEM L453) and close_trade's 10x ceiling (OM L592).

## 11. Locks, threads, callbacks, restart and errors for this code (H30 to H32), and precision and invalid values (C11)
Statements P4-S169 to P4-S182. FH-37 is cited only (one fact proved, P4-S173).

### 11.1 Threads, callbacks and locks (H30)
- P4-S169 [FACT] Threads: the structure exit's `on_1m_close` runs on the CandleStore timer thread "candle-store-timer"
  (P4-S016), which calls the callbacks outside the store's lock and catches their exceptions (CS L353-368); its
  `start` runs on the main thread during start-up (main.py L3832) and `stop` on the main thread in `_shutdown`
  (P4-S007). OP's order-event handlers, OM's handler, the OCO cancels, release_used and the PositionClosed publication
  run on the order monitor's poll thread (P4-S076); the shadow tracker's PositionClosed handler runs on that thread
  too (sync), and the slippage recorder's on its own executor thread, named from "ev_PositionClosed" (EV L290-296).
  Check (P4 CHECK A): CONFIRMED — CS L353-368; main.py L3832, L1737-1741; EV L290-296 (`thread_name_prefix=f"ev_{event_type.__name__}"`).
- P4-S170 [FACT] Locks on these paths: SEM's RLock, for the debounce map only (L136, L520, L580); the zone cache's RLock
  inside `get` (sr_detector/zone_cache.py L33, L43-44); OP's `_fill_map_lock`, a `threading.Lock` held only for the
  get or pop (OP L647, L1775-1776, L2295-2296, L1810-1811, L1943-1944); and SQLite's own locking, with writes in
  `BEGIN IMMEDIATE` transactions (SS L527-531) and a 30-second busy timeout per connection (SS L236). No lock is held
  across a broker call or across the close.
  Check (P4 CHECK A): CONFIRMED — SEM L136, L520, L580; zone_cache.py L33, L43-44; OP L647, L1775-1776, L1810-1811, L1943-1944, L2295-2296; SS L236, L527-531.
- P4-S171 [INTERPRETATION] Blocking: on the timer thread each broker call of the structure exit (get_quote,
  get_positions, cancel_order, place_order, modify_order) can wait for a limiter token up to the limiter's maximum
  (broker/rate_limiter.py L202-246), and each SQLite write up to the busy timeout; while it waits, the other candle-close
  consumers and the synthetic-candle emission on that thread wait too (CS L233-251, L353-368). On the poll thread the
  OCO cancels and the store writes of the exit-fill path delay the monitor's handling of the other watched orders in
  the same cycle (MON L618-630).
  Check (P4 CHECK A): CONFIRMED — Label right; broker/rate_limiter.py L202-246; CS L363-368; MON L618-630.

### 11.2 Restart and recovery (H31)
- P4-S172 [FACT] The structure exit keeps nothing across a restart but the database: its debounce map is memory
  (SE7, docstring L40-42; P4-S055); the zone cache is memory ("In-memory", sr_detector/zone_cache.py L5; `self._store:
  Dict`, L34) and starts empty; the EXITING mark is durable in trades (P4-S035).
  Check (P4 CHECK A): CONFIRMED — SEM L40-42, L138; zone_cache.py L5, L34.
- P4-S173 [FACT] (FH-37, cited; the one fact relied on) After a restart `rehydrate_fill_map` (OP L773-839) puts into the
  fill map every SL, TGT or EOD row returned by `get_open_orders_for_rehydration` (OP L803, L818-820): orders with
  status PENDING, SUBMITTED, OPEN, PARTIAL or TRIGGER_PENDING joined to their trade, with no trade-status filter (SS
  L1057-1077), keyed by the broker id (OP L815, L824), with the trade's upper-cased protocol (L830). Its docstring
  says the monitor's own rehydration also uses the broker id as the internal id (OP L784-788).
  Check (P4 CHECK A): CONFIRMED — OP L773-839 (L803, L813-833, L784-788); SS L1057-1077 (no trades-status filter). Called at main.py L3955, after the monitor's own `rehydrate_from_store` (L3952) and before `order_monitor.start()` (L3960).
- P4-S174 [INTERPRETATION] (L1-075) After a restart an open LIMIT_TRIPLE trade whose symbol has no zone set is passed
  over on every candle without a log line (SEM L204-206): no trail and no break exit until A08's warmer stores a set
  for that symbol, which A08 FC-11 describes as fed by signal arrivals and the re-warm of symbols already cached
  (sr_detector/zone_cache.py L51-56); the same holds whenever a set has outlived the TTL (P4-S024). The resting SL and TGT legs
  keep protecting the trade meanwhile.
  (corrected at E4: Round 4 record, section 5, H-4)
  Check (P4 CHECK A): CONFIRMED — Label right; SEM L204-206; zone_cache.py L51-56.
  Resolution (Round 4 record, section 5, H-4): format fix at assembly: "zone_cache.py" without its directory becomes
  sr_detector/zone_cache.py. Cosmetic.
  Draft wording:
  > - P4-S174 [INTERPRETATION] (L1-075) After a restart an open LIMIT_TRIPLE trade whose symbol has no zone set is passed
  > over on every candle without a log line (SEM L204-206): no trail and no break exit until A08's warmer stores a set
  > for that symbol, which A08 FC-11 describes as fed by signal arrivals and the re-warm of symbols already cached
  > (zone_cache.py L51-56); the same holds whenever a set has outlived the TTL (P4-S024). The resting SL and TGT legs
  > keep protecting the trade meanwhile.
- P4-S175 [INTERPRETATION] A structure-exit flatten row still 'OPEN' at a restart (unfilled, or written 'OPEN' after
  its fill, P4-S052) is rehydrated as an EOD leg with protocol LIMIT_TRIPLE (P4-S173); if a fill is then reported under
  that broker id, `_handle_exit_fill` closes the EXITING trade as EOD_SQUAREOFF/OWN_EOD with MIS costing (P4-S094,
  P4-S104), unlike the same fill before a restart (P4-S051). Whether the monitor re-tracks the row is FH-37's (P7).
  Check (P4 CHECK A): CONFIRMED — Label right (INTERPRETATION). The one FH-37 fact is proved from OP L815-832 and SS L1074-1075; the close follows from OP L1776-1786, L2299 (EOD -> EOD_SQUAREOFF), L2328 (LIMIT_TRIPLE -> MIS), OM L661 (EXITING accepted), OM L105-109 (OWN_EOD). The re-tracking is the monitor's (MON L386-482, keyed on the broker id, L423, L463-475), cited only, as the writer says. Writer's open point 7: see section D.
- P4-S176 [INTERPRETATION] A resting SL or TGT row that the structure exit marked CANCELLED while the order stayed live
  at the broker (P4-S039) is not rehydrated (CANCELLED is outside the five statuses), so a later fill of that order
  finds no fill-map entry after a restart (P4-S078). What happens to fills that occurred while the process was down is
  for the monitor's rehydration (P7) and A12's reconciliation; not established here.
  Check (P4 CHECK A): CONFIRMED — Label right; SS L1074-1075; OP L1778-1780.

### 11.3 Errors (H32): every exception path in this code, with its end
- P4-S177 [FACT] Structure exit: anything escaping `_process_close` (for example a TypeError from a None band or candle
  field in the arithmetic of L214, L286-293, L526-528, or a ValueError from `calc_sl_limit_price`, P4-S065) ends in
  ERROR "structure_exit_manager.on_close_error" (L179-185), so the CandleStore's handler (CS L365-368) is not reached.
  Handled inside: trade lookup ERROR -> no action (L237-241); EXITING write ERROR -> exit abandoned for the candle
  (L358-363, L317-322); resting-exit query WARNING -> no cancels (L375-379); per-row cancel raise WARNING -> no write
  (L390-395); CANCELLED write failure silently passed (L403-404); get_positions WARNING -> local quantity (L624-628);
  quote failure -> fallback, silent (L637-645); tick failure -> DEFAULT_TICK, silent (L652-656); flatten place_order
  CRITICAL -> no order (L454-458); track WARNING (L460-477); EOD row insert WARNING (L500-501); break alert failure
  silently passed (L346-347); SL lookup ERROR -> no trail (L613-618); modify raise WARNING and modify refusal WARNING
  (L572-577, L590-598); unsubscribe failure WARNING (L169-170).
  Check (P4 CHECK A): CONFIRMED — SEM L179-185 and each handled path at the lines given; CS L365-368.
- P4-S178 [FACT] Exit-fill path: `get_trade` raising escapes to the bus and the monitor (P4-S080); trade missing
  CRITICAL (L2315-2320); unknown protocol WARNING (L2329-2336); costing ERROR -> charges 0.0 (L2354-2360); close
  ValueError WARNING and other exceptions CRITICAL, both ending the handler (L2379-2392); alert ERROR (L2422-2425); OCO
  helper ERROR (L2439-2444), with the helper's own ERROR, CRITICAL and WARNING paths (P4-S119, P4-S122); release ERROR
  (L2459-2468); publish ERROR (L2481-2486); trail-count copy DEBUG (L2503-2506); unregistration ERROR (L2510-2515,
  L2521-2526). OP's exit-leg branches and OM's handler raise nothing (P4-S089).
  Check (P4 CHECK A): CONFIRMED — OP L2314-2526 at the lines given; P4-S089.
- P4-S179 [INTERPRETATION] Of these, the ones that leave a trade open after its exit leg filled are: the get_trade
  exception (P4-S080), the missing trade, the ceiling ValueError (P4-S107), any other close exception, and every
  structure-exit flatten fill (P4-S051); the ones that alert the operator are none of them (the structure exit's break
  alert is sent before the flatten's outcome is known, P4-S034; the orphan path's alert is main.py's, P4-S091). The
  others are logs only.
  Check (P4 CHECK A): CONFIRMED — Label right. No logging handler in non-test code turns a CRITICAL log into an alert (core/logger.py L33 "Does not send alerts"; no `logging.Handler` subclass found by git grep).

### 11.4 Precision, tick size and invalid values (C11)
- P4-S180 [FACT] Tick and rounding at this code's call sites: the structure exit's tick is the instrument tick or
  DEFAULT_TICK 0.05 (SEM L647-656; PM L27); prices are rounded by A09's Decimal helpers: the trailed trigger to the
  nearest tick (L529), its limit down or up (L565-567), the flatten price down or up from the LTP (L437-438, PM
  L127-153); the adapter snaps again (ZA L1109-1114 for modify, L1436-1452 for place) (P4-S044, P4-S068). The
  exit-fill path takes `float(event.avg_fill_price)` and `int(event.filled_qty)` (OP L2340-2341), computes the gross
  P&L in float without rounding (L2363-2366) and passes the calculator's totals, which the calculator rounds to two
  decimals per component (broker/cost_calculator.py L291-300); close_trade stores these floats as given (OM L640-673).
  Two-decimal rounding in SEM is for log fields only (L587).
  Check (P4 CHECK A): CONFIRMED — SEM L529, L565-567, L437-438, L587, L647-656; PM L27, L127-153; ZA L1109-1114, L1436-1452; OP L2340-2341, L2363-2366; broker/cost_calculator.py L291-300; OM L640-673.
- P4-S181 [INTERPRETATION] Invalid values in the structure exit: a NaN band is never selected (L266, L273), so no
  break and no trail; a NaN candle close prevents a break (L288-295) but does not stop the trail: the zone is selected
  on the candle's high (LONG) or low (SHORT) (L214-215), the proposal and the only-tighten test use the band and the
  stored stop (L526-543), and only a failed or non-positive quote makes the LTP fall back to the close (L548,
  L634-645), a NaN for which both wrong-side tests are False (Python float semantics: INTERPRETATION), so the modify is
  sent (L549-571); a NaN or non-positive LTP falls back to the candle close or 0.0
  (L644-645); a None band or candle field raises TypeError into the catch-all (P4-S177); a direction outside the four
  accepted strings is skipped silently (L195-201); `abs()` hides the sign of a negative broker or local quantity
  (L428, L631); a negative `sl_buffer_pct` places the trailed stop inside the band and a negative `break_buffer_pct`
  makes a smaller move count as a break (no validator, P4-S168).
  (corrected at check: P4 CHECK A, P4-S181)
  Check (P4 CHECK A): CORRECTED — A NaN candle close does not stop the trail. The zone is selected on the candle's high (LONG) or low (SHORT) (SEM L214-215) and the proposal and the only-tighten test use the band and the stored stop (L526-543); the wrong-side test uses the LTP, and when the quote fails or is not positive its fallback is `float(candle.close)` (L548), a NaN for which both `ltp <= new_sl` and `ltp >= new_sl` are False (Python float semantics: INTERPRETATION), so the guard passes and the modify is sent (L549-571). A NaN close does prevent a break (L289, L292). A NaN band is never selected (L266, L273), so no break and no trail. The other clauses (L644-645, L195-201, L428, L631, negative buffers) are right.
  Draft wording:
  > - P4-S181 [INTERPRETATION] Invalid values in the structure exit: a NaN candle close or band makes every comparison
  > False, so no break and no trail (L288-295, L540-543); a NaN or non-positive LTP falls back to the candle close or 0.0
  > (L644-645); a None band or candle field raises TypeError into the catch-all (P4-S177); a direction outside the four
  > accepted strings is skipped silently (L195-201); `abs()` hides the sign of a negative broker or local quantity
  > (L428, L631); a negative `sl_buffer_pct` places the trailed stop inside the band and a negative `break_buffer_pct`
  > makes a smaller move count as a break (no validator, P4-S168).
- P4-S182 [INTERPRETATION] Invalid values on the exit-fill path: a 0.0 or NULL entry price (P4-S101), a substituted
  quantity or price (P4-S097), a direction other than "LONG" read as SHORT (P4-S100) and an unknown protocol costed as
  MIS (P4-S095) all reach the stored trade without a check; only close_trade's ceiling tests a value, and only when the
  entry price is present and positive (P4-S101).
  Check (P4 CHECK A): CONFIRMED — Label right.

## 12. Inherited items, M1 records and the M2 pointers (ID -> statements)
Statements P4-S183 and P4-S184 (facts recorded for R-43, A05 HA-03 and L1-007); the rest maps each item to
statements. ID, owner, classification, status and treatment are copied unchanged from ledger Revision 2 (where the
ledger itself shortens a field with "…", the shortened text is copied); nothing is reclassified.

### 12.0 Facts recorded for this section
- P4-S183 [FACT] (R-43 A05 CA-25, added side; M2 A05 HA-03) The structure exit uses only the CandleStore's push
  interface, `register_on_candle_close(self.on_1m_close)` and `unregister_on_candle_close(self.on_1m_close)` (SEM L150,
  L168; these are the only `_candle_store.` calls in SEM, grep), and calls no candle read method. From each pushed
  candle it reads `symbol` (L188), `high` and `low` (L214), `close` (L286, L310, L339, L548) and `ts` (L659), and
  through `_strong_close` `high`, `low` and `close` (sr_detector/retest_confirm.py L133-136); never `open`, `volume`,
  `instrument_token` or `is_synthetic`. Historical candles reach it only as A08's zone sets (P4-S024); it does not
  mix them with the pushed candles in any computation of its own.
  Check (P4 CHECK A): CONFIRMED — SEM's only `_candle_store.` calls are L150 and L168; candle reads are `symbol` (L188; also L184 in the error log of `on_1m_close`), `high`/`low` (L214), `close` (L286, L310, L339, L548), `ts` (L659); `_strong_close` reads high, low, close (retest_confirm.py L133-136); no open, volume, instrument_token or is_synthetic read.
- P4-S184 [FACT] (L1-007, pointers to other parts' sites; text only, not studied here) The SL-breach monitor derives
  `intent = PRODUCT_TO_INTENT.get(product or "", "INTRADAY")` (orders/sl_breach_monitor.py L176; P3); the CNC GTT
  monitor keeps a row only when `PRODUCT_TO_INTENT.get(product, "")` is "DELIVERY", so an unknown product is skipped
  (orders/cnc_gtt_monitor.py L296-300), and passes `intent=PRODUCT_TO_INTENT.get("CNC", "DELIVERY")` to release_used
  (L584) (P5); OP's `retry_tgt_for_trade` uses `_PRODUCT_TO_INTENT.get(product, "INTRADAY")` (OP L2709; P2).
  Check (P4 CHECK A): CONFIRMED — orders/sl_breach_monitor.py L176, orders/cnc_gtt_monitor.py L296-300 and L584, OP L2709 read as stated.

### 12.1 Primary items (27)
- L1-007  A01 M-28 — Unknown product types fall back to "INTRADAY", "" or nothing, depending on the place.
  Owner (unchanged): A01 (the constant, which defines no fallback); the sites' owners A09, A10, A11, A12, A13 (pointers: each site's posture is the owner's to examine, section 8).
  Classification (unchanged): ISSUE; FACT, INTERPRETATION
  Status (unchanged): AGREED  |  Treatment (unchanged): Group I (AGREED, 06-Nov-2026, with its exceptions); A01's part only; the site postures are their owners'
  Answer -> P4-S094, P4-S095, P4-S156, P4-S184. The exit-fill path maps the cached protocol to "CO" or "MIS" and, for any other protocol, logs WARNING "order_placer.exit_fill_unknown_protocol" and uses "MIS" (OP L2328-2337), so its intent is COVER_ORDER or INTRADAY and the "INTRADAY" default at OP L2338 is never used. The other sites named are other parts' code; their text is recorded in P4-S184 as pointers (P3, P5, P2).
- L1-008  A01 M-31 — Stale descriptions of a module's users; an unused import.
  Owner (unchanged): A01; A10, A11.
  Classification (unchanged): ISSUE; FACT
  Status (unchanged): AGREED  |  Treatment (unchanged): Group I (AGREED, 06-Nov-2026, with its exceptions)
  Answer -> P4-S156, P4-S159. The comment's referent is now the shared constant that OP itself imports, and the two maps are of different kinds; for the exit path both products OP's map can yield are keys of that constant. No import in SEM is unused; the unused import M-31 names is orders/shadow_tracker.py L56 (a P6 file), still unused at the baseline.
- L1-011  A02 K-07 — `emergency_exit_buffer_pct` and `sl_limit_offset_pct` bypassed by constants
  Owner (unchanged): A02 (the keys); A12 (EOD, reconciler); A11 (structure exit); A19 (t2 script); A13 and A10 (configured consumers).
  Classification (unchanged): ISSUE; FACT
  Status (unchanged): AGREED in part; OPEN QUESTION in part (the SL offset's design details, A02-11; the emergency exit buffer part AGREED, group G2)  |  Treatment (unchanged): Two parts: the SL offset decided with Open Issues Register A02-11 (AGREED in part, 08-Nov-2026: the Phase 2 input as re…
  Answer -> P4-S044, P4-S045, P4-S064, P4-S166. The structure-exit flatten uses the constant EMERGENCY_EXIT_BUFFER_PCT (0.01) and never reads capital.emergency_exit_buffer_pct; the structure trail's SL-limit offset is the configured capital.sl_limit_offset_pct, passed by main.py with a getattr fallback of 0.005. At the committed values the constant and the key are equal (0.01). The emergency exit is P2's side.
- L1-014  A02 K-22 — The SL-buffer keys: a misnamed path and an untied duplicate
  Owner (unchanged): A02; A08 (detector, flags, retest); A06 (signal processor); A11 (structure exit).
  Classification (unchanged): ISSUE; FACT
  Status (unchanged): AGREED  |  Treatment (unchanged): Batch T5 group G3 (AGREED, 09-Nov-2026)
  Answer -> P4-S057, P4-S058, P4-S161. The structure exit uses structure_exit.sl_buffer_pct (SEM L131; percent units, L526-528). Nothing ties it to sr_detector.sl_buffer_pct: "match Phase A" is a comment, and no validator, auditor rule or assignment relates the two.
- L1-028  A03 R-02 — Raw `trades` status writes without a from-state predicate: the trigger stops only terminal origins, by design, so edges outside the documented transition map remain poss…
  Owner (unchanged): A10, A11, A12 (the writers); A03 (the trigger's storage scope; part H owns its DDL).
  Classification (unchanged): ISSUE; FACT; INTERPRETATION; HISTORICAL
  Status (unchanged): AGREED  |  Treatment (unchanged): A03 treatment group TG5 (AGREED, 11-Nov-2026)
  Answer -> P4-S035, P4-S036, P4-S104, P4-S105, P4-S143 to P4-S146. P4's raw trades-status writes are the structure exit's EXITING write (SEM L351-356; no from-state predicate; the trigger aborts it from a terminal origin; EXITING -> EXITING passes) and close_trade's CLOSED write (OM L640-673; predicate status IN ('OPEN','PARTIAL','EXITING') in the WHERE clause, so the trigger is never reached). The emergency exit, GTT close and TGT retry writers are other parts' (P2, P5, P2/P3); P7 consolidates.
- L1-029  A03 R-03 — `orders` CANCELLED writes without a terminal guard, beside guarded writes for the same purpose; `orders.status` has no trigger
  Owner (unchanged): A12 (EOD); A11 (structure exit); A03 (no trigger or guard on `orders.status`).
  Classification (unchanged): ISSUE; FACT; INTERPRETATION; HISTORICAL
  Status (unchanged): AGREED  |  Treatment (unchanged): A03 treatment group TG5 (AGREED, 11-Nov-2026)
  Answer -> P4-S037 to P4-S039, P4-S088, P4-S123, P4-S143, P4-S145. The structure exit's cancel helper writes orders.status = 'CANCELLED' by order_id, with no status predicate, after any cancel call that did not raise, without reading the result (SEM L388-402); nothing guards against overwriting a row that has become COMPLETE or PARTIAL. The OCO sibling cancel writes no status (OP L4530-4566); OM's event write has no status predicate either (OM L738-752).
- L1-033  A04 OA-12 — The same "SL" limit is rounded past the trigger by `place_order` but to the nearest tick by `modify_order`
  Owner (unchanged): A04.
  Classification (unchanged): ISSUE; FACT; INTERPRETATION
  Status (unchanged): AGREED  |  Treatment (unchanged): A04 treatment group TG13 (AGREED, 13-Nov-2026)
  Answer -> P4-S057, P4-S064, P4-S068, P4-S069. The manager rounds the trailed trigger to the nearest tick and the limit down (SELL) or up (BUY) on its own tick before the call; modify_order's nearest re-rounding on the same tick leaves both unchanged, the ticks differing only for a NaN tick.
- L1-043  A04 CS-01 — Two cancel helpers mark resting exits CANCELLED without reading the `CancelResult`
  Owner (unchanged): A13 (the kill switch's helper) and A11 (the structure exit manager's helper); boundary issue; A04 for the result contract (OA-20, OA-21).
  Classification (unchanged): ISSUE; FACT; INTERPRETATION
  Status (unchanged): AGREED  |  Treatment (unchanged): A04 treatment group TG17 (AGREED, 13-Nov-2026)
  Answer -> P4-S037, P4-S038, P4-S039. It does not read the CancelResult (SEM L389): a refused cancel is followed by the CANCELLED write and counted; only a raised exception (the limiter's) skips the write; the flatten follows in every case.
- L1-045  A04 CS-10 — The marketable-exit price is built in two ways for one gesture: the kill switch leaves the rounding to the adapter's nearest-tick snap, the other callers round away from…
  Owner (unchanged): A13 (the kill switch's builder) and A10, A11, A12 for their builders' tick sources (boundary); A02 for the buffer key (K-07); A04 for the snap rule (OA-12, OA-36).
  Classification (unchanged): ISSUE; FACT; INTERPRETATION
  Status (unchanged): AGREED  |  Treatment (unchanged): A04 treatment group TG18 (AGREED, 13-Nov-2026)
  Answer -> P4-S040, P4-S044, P4-S045. Structure exit: tick from the shared InstrumentCache through _tick_for (DEFAULT_TICK 0.05 fallback); buffer the constant EMERGENCY_EXIT_BUFFER_PCT; rounding away from the LTP (down for SELL, up for BUY) by A09's marketable_limit_price, then the adapter's nearest snap, which leaves a tick multiple unchanged on a common tick; MARKET when no positive LTP is available. The emergency exit is P2's side.
- L1-049  A04 MO-16 — The stuck-PARTIAL timeout has three descriptions that disagree with each other and with the code; the six paths test the leg in four different ways
  Owner (unchanged): A04 (A02 for the configuration comment and schema docstring).
  Classification (unchanged): ISSUE; FACT; INTERPRETATION; OPEN QUESTION
  Status (unchanged): AGREED  |  Treatment (unchanged): A04 treatment group TG21 (AGREED, 13-Nov-2026)
  Answer -> P4-S090, P4-S127. Nothing in P4's code: OM writes the row PARTIAL, OP returns, and there is no A11 timeout, re-placement or alert for an exit leg that stays PARTIAL.
- L1-061  A05 HA-16 — The six-flag build of the closure
  Owner (unchanged): A05; A01 (wiring); A08, A11, A18 (the consumers)
  Classification (unchanged): MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)
  Status (unchanged): n/a (MATCH)  |  Treatment (unchanged): n/a (MATCH)
  Answer -> P4-S003, P4-S017, P4-S024. The structure exit reads zones only from the ZoneCache instance main.py passes (main.py L3820), which A08's warmer fills (main.py L3549-3572); it holds no warmer or fetcher reference of its own and reads no committed build values.
- L1-071  A08 CZ-01 — HIGH confidence: the "≥2 distinct method-types" condition is always met by two votes that both come from the swing pivots, so a zone is HIGH on swing agreement across ti…
  Owner (unchanged): A08 (the scorer). The consumers that act on HIGH, at the interface: part VO (the flags), part RT (the divert), A11 (the structure exit), A18 (the V3 records).
  Classification (unchanged): ISSUE, with MATCH parts; FACT; HISTORICAL; INTERPRETATION
  Status (unchanged): AGREED  |  Treatment (unchanged): A08 batch 2, group CZ-A, T1: carried forward as a Phase 2 input ("A08 treatment decisions", above)
  Answer -> P4-S025, P4-S026, P4-S027. Support zones (LONG) or resistance zones (SHORT) whose `confidence`, upper-cased, equals min_zone_confidence (committed HIGH), beyond the candle's high or low, the nearest one chosen; the confidence values are A08's scorer's, consumed as labels.
- L1-072  A08 CZ-12 — The confidence class: the label meant to say which layer may be trusted is `ANCHOR_ONLY` everywhere and read by no consumer; the zones the live-capital consumers would a…
  Owner (unchanged): A08 (the class and its default: this part; its assignment in the detector: part VO); part RT (the divert's zone filter), part SC (the export's copy), A11 (the structure exit), A18 (the V3 records and gates), at the interface. Cou…
  Classification (unchanged): ISSUE (latent), with a MATCH part; FACT; HISTORICAL; INTERPRETATION
  Status (unchanged): AGREED  |  Treatment (unchanged): A08 batch 2, group CZ-A, T1: carried forward as a Phase 2 input ("A08 treatment decisions", above)
  Answer -> P4-S026, P4-S027. The selection reads ScoredZone.confidence only; confidence_class is a field of the analysis object, which the structure exit never reads, so the class plays no part in its selection.
- L1-073  A08 FC-05 — A `ZoneSet`'s age counts from its `put`, not from its candles' fetch: at the committed values a set reported at most about 1500 s old can rest on candles about 3000 s ol…
  Owner (unchanged): A08 (the zone cache, the warmer and the interplay of the two TTLs); A02 (the two keys, interface); part RT and A11 (the readers, interface).
  Classification (unchanged): UNKNOWN / NOT ESTABLISHED; FACT; HISTORICAL; INTERPRETATION
  Status (unchanged): UNKNOWN / NOT ESTABLISHED (no treatment)  |  Treatment (unchanged): None (UNKNOWN / NOT ESTABLISHED items receive no treatment)
  Answer -> P4-S024. None of its own: it relies on ZoneCache.get, which returns None when the set's age, counted from its put, exceeds the TTL; it never reads warmed_at. A08's UNKNOWN stays with A08.
- L1-074  A08 FC-06 — Partial and empty results are stored like complete ones: `warm` stores whatever non-empty subset of the intervals came back, and an empty zone set, returning `True`; whe…
  Owner (unchanged): A08 (the zone builder's choice at L99; `warm`); part VO (the V1 detector's use and row); part CZ (the effect on the scores); A18 (the capture's call without a daily series and its record, interface).
  Classification (unchanged): ISSUE (minor), with a MATCH part; KNOWN DEFECT (provisional) for part (i)'s prior-day vote; FACT; HISTORICAL; INTERPRETATION
  Status (unchanged): AGREED  |  Treatment (unchanged): A08 batch 3, group FC-C, T1: carried forward as a Phase 2 input ("A08 treatment decisions", above)
  Answer -> P4-S024, P4-S027. No: it reads only the support and resistance lists and each zone's confidence and band, with no check of intervals, methods or touches.
- L1-075  A08 FC-11 — The zone cache is filled only from signal arrivals: the warmer's only feeds are the dispatcher's hook and its own re-warm scan, and neither reader enqueues, so a positio…
  Owner (unchanged): A08 (the warmer's feed); A11 (the structure exit's read and fallback, interface); A06 (the dispatcher's hook, interface); A01 (the wiring, interface).
  Classification (unchanged): ISSUE (latent), with an UNKNOWN part; FACT; HISTORICAL; INTERPRETATION
  Status (unchanged): AGREED  |  Treatment (unchanged): A08 batch 3, group FC-B, T1: carried forward as a Phase 2 input ("A08 treatment decisions", above)
  Answer -> P4-S021, P4-S174. It returns for that candle without a log line (SEM L204-206): no trail and no break exit until a set is stored for the symbol; after a restart the cache starts empty; the resting legs keep protecting the trade meanwhile.
- L1-076  A08 VO-11 — Three stop-buffer keys for one formula: the V1 proposal's stop uses `retest_sl_buffer_pct` (a loader field with no committed key; 0.3), the V2 structure stop the committ…
  Owner (unchanged): A08 (the V1 proposal and the comparison: this part); A02 (the keys, K-22); part RT (the V2 values, cited); A11 (the structure exit's use of its key, interface); part XW (A08-Q-23, cited).
  Classification (unchanged): ISSUE (minor), with MATCH parts; FACT; HISTORICAL; INTERPRETATION
  Status (unchanged): AGREED  |  Treatment (unchanged): A08 batch 4, group VO-A, T1: carried forward as a Phase 2 input ("A08 treatment decisions", above)
  Answer -> P4-S057, P4-S058, P4-S161. Its own key structure_exit.sl_buffer_pct, in percent: LONG band_low x (1 - pct/100), SHORT band_high x (1 + pct/100), rounded to the nearest tick; the same formula shape as the V2 retest stops, under a different key.
- L1-077  A08 RT-02 — The strong close: five texts describe the threshold as "the UPPER frac", "the strong `confirm_strong_close_frac`", "the strong 60%" or "the strong N" of the range, which…
  Owner (unchanged): A08 (the predicate and its texts in A08's file); A02 (the configuration and loader comments, interface); A11 (the reuse, interface).
  Classification (unchanged): ISSUE (minor, latent), with a MATCH part; FACT; HISTORICAL; INTERPRETATION
  Status (unchanged): AGREED  |  Treatment (unchanged): A08 batch 5, group RT-A, T1: carried forward as a Phase 2 input ("A08 treatment decisions", above)
  Answer -> P4-S028, P4-S029, P4-S030, P4-S164. Imported privately (SEM L67-70) and called with break_strong_close_frac and the polarity inverted (a LONG break uses is_long False); the fraction is a position within the candle's range; it is required only when require_strong_close is true.
- L1-078  A08 XW-01 — No range or sign check on the `sr_detector` block's numbers: the schema validates three fields by set membership and none of its 38 numeric fields, and the readers only…
  Owner (unchanged): A02 (the schema and the file, interface); A08 (the readers and the mechanisms that receive the values; the core's side, CZ-11); A11 (the structure exit's checked fraction, interface).
  Classification (unchanged): ISSUE (minor, latent); FACT; HISTORICAL; INTERPRETATION
  Status (unchanged): AGREED  |  Treatment (unchanged): A08 batch 6, group XW, T1: carried forward as a Phase 2 input ("A08 treatment decisions", above)
  Answer -> P4-S013, P4-S168. None itself; the loader checks min_zone_confidence (set) and break_strong_close_frac ([0, 1]); sl_buffer_pct and break_buffer_pct are taken unchecked.
- L1-079  A08 XW-02 — The four A08 V2 objects never register with the effect telemetry, so the census would print "NEVER-CONSTRUCTED [expected]" for the zone cache, the warmer, the monitor an…
  Owner (unchanged): A08 (the four classes' missing registration: parts FC's and RT's files; counted here as cross-cutting, the registration wiring, by Claude's decision of 29-Nov-2026); A15 (the telemetry mechanism, interface); A02 (the registry fil…
  Classification (unchanged): ISSUE (minor, latent); FACT; HISTORICAL; INTERPRETATION
  Status (unchanged): AGREED  |  Treatment (unchanged): A08 batch 6, group XW, T1: carried forward as a Phase 2 input ("A08 treatment decisions", above)
  Answer -> P4-S018, P4-S019. It does not register with the effect telemetry; the census line for it is the "NEVER-CONSTRUCTED [expected]" form described in P4-S019.
- L1-080  A08 XW-18 — The switch combinations: what `sr_detector.enabled`, `wait_for_retest_enabled` and `structure_exit_enabled` build and start, and the structure exit al
  Owner (unchanged): MATCH: each combination builds and starts what the later comments describe, row 4 included. How zones reach a position with no signal in the current process is FC-11's ISSUE (cited); whether the structure exit was meant to be use…
  Classification (unchanged): MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)
  Status (unchanged): n/a (MATCH)  |  Treatment (unchanged): n/a (MATCH)
  Answer -> P4-S001 to P4-S006, P4-S010. Built and started only when structure_exit_enabled is true and the zone cache and warmer exist; it can run with wait_for_retest_enabled false (its block starts the warmer itself); at the committed values it is not built.
- L1-081  A08 XW-20 — The structure exit's use of A08 objects at the interface: the zone cache, the zone fields and the strong-close predicate (A08-Q-23's consumer half; th
  Owner (unchanged): MATCH at the interface: the exit receives the zone set, the zone fields and the predicate it expects, and uses the predicate as its comments say. Handed to A11 (section 5): the import of a private A08 name, which the July legacy…
  Classification (unchanged): MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)
  Status (unchanged): n/a (MATCH)  |  Treatment (unchanged): n/a (MATCH)
  Answer -> P4-S024, P4-S025, P4-S026, P4-S029. Reads: ZoneCache.get(symbol); ZoneSet.support and .resistance; ScoredZone.confidence, band_low and band_high; _strong_close(candle, frac, is_long).
- L1-086  A09 PD-20 — The two default constants: `EMERGENCY_EXIT_BUFFER_PCT` and `DEFAULT_SL_LIMIT_OFFSET_PCT` (components of STUDY section 3.1; A02 K-47's `capital` keys a
  Owner (unchanged): MATCH (A09 side): the constants hold the committed values their comments name, the offset's constant serves the recovery path its comment names, and the helpers take the configured value wherever a caller passes it, as "Overridab…
  Classification (unchanged): MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)
  Status (unchanged): n/a (MATCH)  |  Treatment (unchanged): n/a (MATCH)
  Answer -> P4-S044, P4-S045, P4-S064, P4-S166. Flatten: the module constant EMERGENCY_EXIT_BUFFER_PCT (PM L124) at SEM L438. Stop-limit: the configured capital.sl_limit_offset_pct passed at main.py L3829-3830 (getattr fallback 0.005); DEFAULT_SL_LIMIT_OFFSET_PCT is only the constructor's default.
- L2-04  A04 CG-02 (D-49) — Quantity and price are documented as "must be > 0" but never checked: a zero is costed as zero, a negative as negative charges, a missing value raises an undocumented ex…
  Owner (unchanged): A04 (the calculator's contract); A10 (the normal exit path's 0.0 default and the gross P&L against it).
  Classification (unchanged): ISSUE; FACT; INTERPRETATION
  Status (unchanged): AGREED  |  Treatment (unchanged): A04 treatment group TG26 (AGREED, 13-Nov-2026)
  Answer -> P4-S093, P4-S101. With entry_actual_price NULL or 0 the entry price is 0.0 (OP L2323): gross P&L = exit x qty (LONG) or -(exit x qty) (SHORT), the buy side is costed at 0.0, close_trade's ceiling is skipped (NULL at OM L590, 0.0 at L593), and that P&L is written and passed on.
- L2-05  A04 CG-05 (D-49) — Every round trip is costed as a BUY at the entry and a SELL at the exit, so for a SHORT trade the sell-side STT and the buy-side stamp duty fall on the opposite legs
  Owner (unchanged): A04 (the round-trip contract); A10 and A12 (callers that pass SHORT trades without a direction).
  Classification (unchanged): ISSUE; FACT; INTERPRETATION
  Status (unchanged): AGREED  |  Treatment (unchanged): A04 treatment group TG26 (AGREED, 13-Nov-2026)
  Answer -> P4-S098, P4-S099. No: the call passes qty, entry_price, exit_price and product only, and the method has no direction parameter; a SHORT is costed as a buy at the entry price and a sell at the exit price.
- L2-06  A04 CG-07 (D-49) — The fail-open zero: a costing failure books `charges = 0.0` and a gross `pnl_delta`, as E4's wrapper intends, but against the fund manager's NET-contract text, and the s…
  Owner (unchanged): A04 (the wrapper and its contract); A10 (the normal path's branch); A09 (the NET contract's readers).
  Classification (unchanged): ISSUE; FACT; INTERPRETATION; HISTORICAL
  Status (unchanged): AGREED  |  Treatment (unchanged): A04 treatment group TG26 (AGREED, 13-Nov-2026)
  Answer -> P4-S098, P4-S102. charges 0.0, net P&L = gross, and the six cost columns NULL; marked only by the ERROR log line and the NULL cost columns; there is no flag.
- L2-07  A09 FL-27 (D-49) — `release_used`'s release and P&L arithmetic (L1264 to L1326, L1376 to L1401); the A09 sides of A04 CG-07 and CG-15
  Owner (unchanged): MATCH (A09 sides; CG-07 and CG-15 keep their records) for the arithmetic against the code's texts; whether the NET contract was adopted is IC-524, counted as an ISSUE part in FL-09 (viii); owner A09; the cost wording against FM17…
  Classification (unchanged): MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)
  Status (unchanged): n/a (MATCH)  |  Treatment (unchanged): n/a (MATCH)
  Answer -> P4-S112, P4-S113. At OP L2448-2458, only after a won close, with the event's exit price and quantity, the derived intent, the 0.0-defaulted entry price, the trade's direction, the charges and the trade id; a failure is logged ERROR and the handler continues; the result is not read.

### 12.2 P4's added side (5; another part answers first)
- L1-048  A04 MO-05 — On COMPLETE, a zero broker quantity or price is silently replaced by the requested quantity or the expected price
  Owner (unchanged): A04 (A10 and A11 for the consumers).
  Classification (unchanged): ISSUE; FACT; HISTORICAL
  Status (unchanged): AGREED  |  Treatment (unchanged): A04 treatment group TG20 (AGREED, 13-Nov-2026)
  Answer -> P4-S096, P4-S097. The exit-fill path receives the substituted figures and has no field to tell them apart (the slippage recorder is P6's).
- L1-052  A04 CG-06 — One calculator, three sources for its `product`: the normal exit path derives it from the order protocol (never "CNC"; an unknown protocol defaults to "MIS"), the reconc…
  Owner (unchanged): A10 (the normal path's derivation and default); A12 (the reconciler's pass-through); A11 (the GTT literal); A04 side: one calculator with three input contracts.
  Classification (unchanged): ISSUE; FACT; INTERPRETATION
  Status (unchanged): AGREED  |  Treatment (unchanged): A04 treatment group TG26 (AGREED, 13-Nov-2026)
  Answer -> P4-S094, P4-S095. The exit-fill path derives "CO" or "MIS" from the cached protocol, defaulting to "MIS" with a WARNING; the GTT close's literal is P5's.
- L1-059  A05 CA-05 — Synthetic flat candles are made as FIX-020 intends, but they continue without limit and with no session check, stay in the 500-candle history until they can push out eve…
  Owner (unchanged): A05 (the store); A11 (the consumers' treatment of synthetic candles); A01 (the process's daily run length).
  Classification (unchanged): ISSUE; FACT; INTERPRETATION; HISTORICAL
  Status (unchanged): AGREED  |  Treatment (unchanged): A05 treatment group TG6 (AGREED, 17-Nov-2026)
  Answer -> P4-S031, P4-S073. The structure exit does not distinguish synthetic candles: with break_buffer_pct >= 0 a synthetic flat candle cannot confirm a break, but it can drive the trail. The smart target's side is P3's.
- L1-089  A09 FL-09 — `release_used` frees the committed margin of the caller's bucket and quantity, with no check against the commit, no exactly-once guard of its own and no validation of it…
  Owner (unchanged): A09 (`release_used`, `_committed_release_margin`); A03 (the store method; Q-18 unchanged); A10 (the placer's 0.0 default and its exit quantity), A11 (the GTT gate; Q-06 unchanged) and A12 (CHECK1, CHECK4), handed off; part LR (th…
  Classification (unchanged): ISSUE, with MATCH parts and latent parts. FACT; HISTORICAL; INTERPRETATION. ISSUE parts: (viii) a conflict between sources that the code resolves one…
  Status (unchanged): OPEN QUESTION  |  Treatment (unchanged): A09 batch 5, group FL-D, T3: treatment OPEN (Open Issues Register A09-54)
  Answer -> P4-S093, P4-S101, P4-S112, P4-S113. The exit-fill path uses entry_actual_price with a 0.0 default and the event's filled quantity for P&L and release; with 0.0 the whole exit value becomes gross P&L and 0.0 goes to release_used as entry_price. The GTT close is P5's.
- L1-092  A10 AS-09 — The entry-failure cancels reach the adapter through the protocols' private attributes by a duplicated lookup, beside the injected `self._adapter` that the comment says t…
  Owner (unchanged): A10 (the placer's holdings, comment and cancel arguments); A04 (the cancel's default, OA-22 unchanged; the injection contract, CS-11 unchanged).
  Classification (unchanged): ISSUE (minor, with a latent part). FACT; HISTORICAL; INTERPRETATION. Part (i): two routes to one adapter, one through private attributes, against the…
  Status (unchanged): OPEN QUESTION  |  Treatment (unchanged): A10 batch 6, item 3, T3: treatment OPEN (Open Issues Register A10-30); its finalised Phase 2 consideration carried forw…
  Answer -> P4-S120, P4-S122, P4-S125. The OCO helper reaches the adapter through the engine's protocols' private `_adapter` (the same object as the placer's `self._adapter` in the committed wiring) and passes each row's variety; at the call the limiter can raise outside the adapter's try and a Kite error returns CancelResult(success=False). The one-argument call at OP L3267 is P1's.

### 12.3 M1 records, P4 first (8)
- R-10  A04 RD-05 [record L2670; AFR L796] ISSUE; FACT; INTERPRETATION | AGREED
  `get_positions` turns a `None` or unexpected response, and five other list reads a `None` one, into `[]`, the same value as "no positions" or "no ord…
  Owner text: A04 (part RD); A11, A12, A13 and part PR for the consumers' decisions (boundary).
  A11-side facts -> P4-S041, P4-S042. The structure exit reads [] (from a None or unexpected response) as flat at the broker and skips the flatten after it has marked EXITING and sent the cancels.
- R-16  A10 AL-10 [record L1800; AFR L1888] UNKNOWN / NOT ESTABLISHED. (AUDIT line 1808) | UNKNOWN / NOT ESTABLISHED (no treatment)
  UNKNOWN: the runtime of the fill lifecycle: partial fills, cancels by each B1 route and their failures, rejections, fills, events dropped for want of…
  Owner text: A10 (its handlers' runtime); A04, A09, A11 for their sides.
  A11-side facts -> P4-S127 to P4-S135. The record stays UNKNOWN / NOT ESTABLISHED; the A11-side static facts for exit legs are these statements, and the runtime is not established (P4-S135).
- R-23  A02 K-66 [table L2333; not in AFR] MATCH (AUDIT table; not in AFR)
  `structure_exit` (L633; 6)
  Owner text: A11, A02
  A11-side facts -> P4-S160 to P4-S165, P4-S168. The six keys of the block (SYS L633-639) and their readers, defaults and checks.
- R-45  A08 FC-24 [table L1517; not in AFR] MATCH (AUDIT table; not in AFR)
  The zone cache's store, its TTL test and its readers' fall-through
  Owner text: MATCH (the store, the TTL test and the fall-through, as the docstrings state). Owner A08 (the cache); part RT and A11 (the readers, interface). The age's clock is FC-02; no eviction FC-03; the re-warm scan FC-04; the "P…
  A11-side facts -> P4-S024, P4-S174. The structure exit is one of the readers: it calls get and, on None, returns for that candle without a log line.
- R-46  A08 XW-12 [table L3272; not in AFR] MATCH (AUDIT table; not in AFR)
  Units at the point of use (A02 K-21's A08 side)
  Owner text: MATCH (A08 side): within the A08 keys each `_pct` is a percentage and each `_frac` and `_mult` a fraction or multiple, as the comments say; the comment that describes the strong-close fraction as a region ("the strong 6…
  A11-side facts -> P4-S029, P4-S057, P4-S161 to P4-S164. At the point of use sl_buffer_pct and break_buffer_pct are percentages (divided by 100) and break_strong_close_frac a fraction of the candle's range.
- R-47  A08 XW-15 [table L3275; not in AFR] MATCH (AUDIT table; not in AFR)
  The switches, the structure-exit boot guard, the processor's arguments and the structure-exit block at the interface (A01 S-33 and A02 V-22 at A08's…
  Owner text: MATCH: the switches, the guard and the structure-exit block behave as their comments state; at the committed values the guard and the structure-exit block do not run. A01 S-33, S-35 and A02 V-22 keep their records. Cite…
  A11-side facts -> P4-S001 to P4-S010. The switches, the boot guard and the block as read at the call sites; at the committed values neither the guard nor the block runs.
- R-48  A08 XW-22 [table L3282; not in AFR] MATCH (AUDIT table; not in AFR)
  The consumer interfaces of A08 code as a whole: the importers, the consumers that receive A08 objects or values, and the readers of A08's tables, sta…
  Owner text: MATCH at the interface: no consumer outside these lists was found, and each receives the A08 object or value that its call names; the consumers' internal logic is their owners' (D-41, P3). Owner the consumers' topics (A…
  A11-side facts -> P4-S024 to P4-S029, P4-S183. The structure exit receives the ZoneCache through its constructor, reads only the fields listed and imports _strong_close; its internal logic is recorded in sections 2 and 3.
- R-51  A10 AS-28 [table L1419; not in AFR] MATCH (AUDIT table; not in AFR)
  The entry row's product posture for an unknown product (A01 M-28's A10 side)
  Owner text: MATCH (A10 side: no fallback, as HIGH #7 states); failure handling; owner A10 (the entry site); A01 (M-28 unchanged); A11 (the exit site's "MIS" fallback)
  A11-side facts -> P4-S094, P4-S095. The exit site falls back to "MIS" with a WARNING for an unknown protocol (OP L2328-2337).

### 12.4 M1 records, P4's added side (5)
- R-07  A03 R-14 [record L2587; AFR L474] UNKNOWN / NOT ESTABLISHED | UNKNOWN / NOT ESTABLISHED (no treatment)
  UNKNOWN: `LIMIT 1` and single-row reads of a trade's ENTRY or SL order without ORDER BY
  Owner text: A10 (multiplicity); A13, A11.
  A11-side facts -> P4-S022, P4-S023, P4-S060, P4-S124. P4's single-row choices: the trade lookup takes the first of several same-symbol trades under an ORDER BY on symbol only; the SL-leg read is ORDER BY placed_at LIMIT 1; the cancel helper and the OCO helper read every qualifying row. Multiplicity stays A10's; the record stays UNKNOWN / NOT ESTABLISHED.
- R-09  A04 OA-16 [record L2283; AFR L780] ISSUE; FACT; INTERPRETATION; OPEN QUESTION | AGREED
  The protection band is opt-in at the chokepoint: only the MIS auto-square-off sends one, and every other MARKET request leaves the adapter without it…
  Owner text: A04 (the chokepoint's default); A10, A11, A12, A13 (each caller's order type and fallback).
  A11-side facts -> P4-S047. The structure exit's MARKET fallback passes no market_protection.
- R-15  A09 PD-04 [record L947; AFR L1662] ISSUE (minor, latent). FACT; HISTORICAL; INTERPRETATION. ISS | OPEN QUESTION
  `calc_sl_limit_price`'s "Always > 0 for a positive trigger" fails for a SELL trigger below about 0.0503 at the default offset and tick; its "Raises"…
  Owner text: A09 (the helpers); A02 (the loader's caps), A10, A11 and A12 (the callers), interface.
  A11-side facts -> P4-S065. On the structure trail a LONG stop trailed to about one tick can produce a 0.0 limit, which the manager does not check before modify_order.
- R-41  A04 CG-23 [table L4963; not in AFR] MATCH (AUDIT table; not in AFR)
  The backstop wiring of `round_trip_costs_or_zero` (E4) and the GTT close's "CNC"
  Owner text: A04 (the wrapper); A12, A11 (the calls)
  A11-side facts -> P4-S098, P4-S102. The normal exit path calls round_trip_breakdown directly inside its own fail-open try (charges 0.0), not the E4 wrapper.
- R-43  A05 CA-25 [table L1092; not in AFR] MATCH (AUDIT table; not in AFR)
  The read API
  Owner text: A05; A11 (the caller)
  A11-side facts -> P4-S015, P4-S016, P4-S183. The structure exit uses only the push registration and no candle read method.

### 12.5 M2 pointers (plan annex 3)
- A05 HA-03 (P3, P4): whether a consumer mixes live and historical candles -> P4-S183 (the structure exit acts on
  pushed live candles, real or synthetic, and on A08's zone sets; the smart target is P3's).
- A08 FC-16 (P4): the structure exit reads both zone sides -> P4-S025 (support for LONG, resistance for SHORT).

## 13. UNKNOWNs (H34) and points for the AUDIT
Statements P4-S185 to P4-S188. Nothing here is classified (no ISSUE, no MATCH): 13.1 lists
what static reading cannot establish; 13.2 indexes points for the AUDIT, each resting on the statements it names,
whose labels stand unchanged. No proposal and no recommendation is made.

### 13.1 What static evidence cannot establish (H34)
- P4-S185 [UNKNOWN / NOT ESTABLISHED] Static reading at the baseline cannot establish, for this code:
  (a) the production values of the keys of section 10 (P4-S160 to P4-S167), and so whether the structure exit was ever
  built or run in production (main.py L3427, L3807; committed false, SYS L634; P4-S010);
  (b) whether the broker ever answered get_positions with None or an unexpected shape, which the structure exit reads
  as flat (ZA L1277; SEM L620-632; P4-S042), and whether it applied a default protection to the MARKET flatten (ZA
  L505, L531-534; P4-S047);
  (c) whether a status event for a flatten order was ever published before its INSERT committed (SEM L462-501;
  P4-S052);
  (d) whether a trade ever had more than one SL row qualifying for the trail's read (SEM L606-611; P4-S060; R-07 stays
  UNKNOWN);
  (e) the broker's answer to a modify carrying price 0.0 (ZA L1111-1112; P4-S065) and to a flatten sent after the
  session's square-off time (SEM L667-672; P4-S148, P4-S149);
  (f) whether any OrderFilled carried a substituted quantity or price (MON L989-990, L1006-1007; EV L93-107; P4-S096,
  P4-S097);
  (g) whether an open trade reaching this path ever lacked entry_actual_price (OP L2323; P4-S101; A10's entry side);
  (h) whether the cost calculator ever failed on this path, leaving charges 0.0 (OP L2354-2360; OM L613; P4-S102);
  (i) whether orders rows of exit legs were in fact written COMPLETE with qty_filled 0 and avg_fill_price NULL (OM
  L148-171; P4-S086, P4-S087);
  (j) whether an exit leg ever filled after its trade was closed, or after an SL or TGT fill won while an EOD leg was
  in flight, and whether two flatten orders were ever live for one position (OP L2379-2385, L4510-4528; P4-S123,
  P4-S131, P4-S149, P4-S152);
  (k) how often exit legs were partly filled, cancelled, failed, expired or orphaned, and how the broker reported
  partial fills (MON L86, L762-765, L785-790; P4-S135; R-16 stays UNKNOWN);
  (l) after a restart, whether the monitor re-tracked rehydrated rows and what became of exit fills that happened while
  the process was down (OP L773-839; SS L1057-1077; P4-S175, P4-S176; FH-37 is cited only and is P7's);
  (m) how long broker calls and SQLite writes held the timer and poll threads (broker/rate_limiter.py L202-246; SS
  L232-237; P4-S171).
  Check (P4 CHECK A): CONFIRMED — Label right: each of (a) to (m) depends on production values, broker answers or runtime timing that the code cannot show. Cited lines checked: EV L93-107 (OrderFilled fields, no substitution flag), OP L2354-2360 and OM L613, MON L86, L762-765, L785-790, SS L232-237 (timeout=30), broker/rate_limiter.py L202-246 (acquire wait loop); the rest were checked under the statements named.

### 13.2 Points for the AUDIT (listed, not classified)
- P4-S186 [FACT] Index of points for the AUDIT, structure exit (reachable only with structure_exit_enabled true,
  P4-S010; each point restates the statements named and adds nothing):
  AP-01 the manager and the zone infrastructure are built only when structure_exit_enabled (for the zones, or
  wait_for_retest_enabled) is true, both false as committed (main.py L3549, L3807; SYS L529, L634) -> P4-S009, P4-S010;
  AP-02 a raise inside the wiring try after start() would leave the callback registered and the stop skipped (main.py
  L3833-3837, L1737) -> P4-S008; the census line reads "NEVER-CONSTRUCTED [expected]" whether or not the manager is
  built (core/effect_telemetry.py L248-256) -> P4-S018, P4-S019;
  AP-03 the EXITING mark has no from-state predicate and no re-read before it, and SEM reads no kill-switch, session or
  square-off state (SEM L192, L317, L351-356, L667-672) -> P4-S035, P4-S148, P4-S149;
  AP-04 the resting-exit cancel's result is not read and CANCELLED is written for each row whatever the broker answered
  (SEM L365-410, L389) -> P4-S037 to P4-S039, P4-S145;
  AP-05 a None or unexpected positions response is read as flat after the mark and the cancels, and the flatten is
  skipped (SEM L420-426, L620-632; ZA L1277) -> P4-S041, P4-S042;
  AP-06 the flatten quantity is the symbol's net MIS quantity at the broker, preferred to the trade's (SEM L420, L429)
  -> P4-S043;
  AP-07 the flatten's buffer is the literal EMERGENCY_EXIT_BUFFER_PCT, not capital.emergency_exit_buffer_pct (SEM L62,
  L438; PM L124; SYS L206) -> P4-S044, P4-S045;
  AP-08 the MARKET branch passes no market_protection (ZA L505, L531-534) -> P4-S047;
  AP-09 the flatten order is tracked before its row is inserted (SEM L462-477, L479-501) -> P4-S052;
  AP-10 the flatten order is not in the placer's fill map, so its fill closes no trade, releases nothing and publishes
  no PositionClosed, and the trade stays EXITING until A12's stuck-EXITING check (ORC L1500-1551) -> P4-S050, P4-S051,
  P4-S139, P4-S140;
  AP-11 the break alert is sent whatever the flatten's outcome, and a failed send leaves no log line (SEM L330-347) ->
  P4-S033, P4-S034;
  AP-12 the trail compares with the stored stop and writes neither the new stop nor an event, so a later, lower zone
  can lower the broker stop (SEM L531-537, L514-598) -> P4-S059, P4-S070, P4-S071;
  AP-13 the trail reads the oldest qualifying SL row; EXPIRED is not excluded and superseded_by is not read (SEM
  L606-611; core/schema.sql L343-346, L364) -> P4-S059, P4-S060;
  AP-14 the trail's limit can come out 0.0 and is not checked before the modify (SEM L565-567; PM L208-210; ZA
  L1111-1112) -> P4-S064, P4-S065;
  AP-15 the debounce map is never pruned, and candles without a ts share the key "" (SEM L517-522, L579-581, L658-665)
  -> P4-S055, P4-S056;
  AP-16 structure_exit.sl_buffer_pct is not tied to sr_detector.sl_buffer_pct (SEM L131; SYS L540) -> P4-S058; and
  neither sl_buffer_pct nor break_buffer_pct is range-checked (SEM L127-134; CL L1595-1607) -> P4-S013, P4-S168,
  P4-S181;
  AP-17 synthetic candles are not told apart: they drive the trail, and with a negative break_buffer_pct one could
  confirm a break (CS L331-347; SEM L281-298) -> P4-S031, P4-S073;
  AP-18 an open trade whose symbol has no zone set is passed over without a log line, after a restart or once the set
  has outlived its TTL (SEM L204-206) -> P4-S024, P4-S174.
  Check (P4 CHECK A): CONFIRMED — AP-01 to AP-18 restate the statements named and the line references read as cited (SEM L62, L192, L204-206, L317, L351-356, L365-410, L420-438, L462-501, L514-611, L620-632, L658-672; main.py L3549, L3807, L3833-3837, L1737; SYS L529, L540, L634; PM L124, L208-210; ZA L505, L531-534, L1111-1112, L1277; core/schema.sql L343-346, L364; CS L331-347; CL L1595-1607; ORC L1500-1551; effect_telemetry.py L248-256). Cross-references to statements match their subjects. Each point keeps the label of its statements (AP-10's KNOWN DEFECT test fails at (c), see P4-S051).
- P4-S187 [FACT] Index of points for the AUDIT, exit-leg events, exit fill, close and OCO cancel (each point restates
  the statements named and adds nothing):
  AP-19 a get_trade exception escapes the fill dispatch; the monitor skips its untrack, does not publish the fill again,
  and this path does not close the trade (OP L2314; EV L325-345; MON L623-630, L1252-1262) -> P4-S080;
  AP-20 the exit-leg branches of the partially-terminated and status handlers remove the entry and log only: no
  write, re-protection, release or alert (OP L1818-1829, L1948-1959) -> P4-S081, P4-S082, P4-S084, P4-S127 to
  P4-S129;
  AP-21 an exit leg that stays PARTIAL meets no timeout, re-placement or alert in the monitor or in this code (MON
  L943-944, L1085-1086) -> P4-S090;
  AP-22 a Kite REJECTED exit leg reaches OP as FAILED and a Kite EXPIRED one not at all (MON L782-790) -> P4-S083,
  P4-S130;
  AP-23 OM writes an exit leg's row with no status predicate, and a COMPLETE row carries qty_filled 0 and
  avg_fill_price NULL unless a PARTIAL was seen; nothing writes the fill to that row afterwards (OM L148-171, L741-752)
  -> P4-S085 to P4-S088;
  AP-24 OrderFilled does not mark a substituted quantity or price (MON L989-990, L1006-1007; EV L93-107) -> P4-S096,
  P4-S097;
  AP-25 the costing call carries no direction, so a SHORT is costed as a buy at the entry price (OP L2346-2353;
  broker/cost_calculator.py L272-290) -> P4-S098, P4-S099;
  AP-26 a costing failure is stored as charges 0.0 with a log line only (OP L2354-2360; OM L613) -> P4-S102;
  AP-27 an entry price of NULL or 0 becomes 0.0 and skips close_trade's ceiling (OP L2323; OM L588-593) -> P4-S101;
  AP-28 one WARNING "order_placer.exit_fill_already_closed" covers a lost compare-and-swap, a missing trade and the
  ceiling, the last two leaving the trade open (OP L2379-2385; OM L593-611) -> P4-S106, P4-S107, P4-S179;
  AP-29 an exit fill smaller than the trade's quantity closes the whole trade, with the WARNING at OM L574-577 as the
  only trace -> P4-S108, P4-S138;
  AP-30 a protocol outside the map is costed and released as MIS/INTRADAY with a WARNING (OP L2328-2337) -> P4-S094,
  P4-S095;
  AP-31 only TGT_HIT and SL_HIT closes send an alert (OP L2406) -> P4-S110, P4-S111;
  AP-32 the trail-count copy uses OM's private `_store`, outside a transaction, with no status predicate and a
  DEBUG-only failure (OP L2493-2506) -> P4-S115, P4-S116;
  AP-33 `_resolve_adapter` reaches the adapter through private attributes (OP L4568-4574) -> P4-S120;
  AP-34 the OCO helper's terminal set lacks EXPIRED, it never cancels EOD legs, and a refused or raised cancel is logged
  WARNING only (OP L4510, L4521-4528, L4531) -> P4-S121 to P4-S124;
  AP-35 a fill after the close is logged "already_closed" and its quantity, price and costs are recorded nowhere, and an
  EOD leg in flight is not cancelled when an SL or TGT fill wins (OP L2379-2385, L4521-4528) -> P4-S131, P4-S152;
  AP-36 an orphaned exit leg leads to a soft kill and a CRITICAL alert, its map entry and row left as they were (MON
  L705-709; main.py L820-843) -> P4-S091, P4-S133;
  AP-37 after a restart a structure-exit flatten row still OPEN is rehydrated and its fill closes the trade as
  EOD_SQUAREOFF, and a resting row marked CANCELLED while live is not rehydrated (OP L773-839; SS L1057-1077) ->
  P4-S173, P4-S175, P4-S176;
  AP-38 none of the routes that leave a trade open after its exit leg filled alerts the operator (OP L2314,
  L2379-2392; SEM L462-501) -> P4-S179;
  AP-39 the OCO cancels and the exit-fill writes run on the poll thread inside the OrderFilled dispatch (MON L618-630)
  -> P4-S126, P4-S171.
  Check (P4 CHECK A): CONFIRMED — AP-19 to AP-39 restate the statements named; cited lines read as stated (OP L1818-1829, L1948-1959, L2314, L2323-2337, L2346-2360, L2379-2392, L2406, L2493-2506, L4510-4531, L4568-4574; OM L148-171, L574-577, L588-611, L741-752; MON L618-630, L705-709, L782-790, L943-944, L989-990, L1006-1007, L1085-1086, L1252-1262; EV L93-107, L325-345; cost_calculator.py L272-290; main.py L820-843; SS L1057-1077). AP-20's cross-reference to P4-S127 is subject to that statement's correction (PARTIAL is published on every PARTIAL poll), which does not change AP-20.
- P4-S188 [FACT] Index of points for the AUDIT, comments and line references that do not match the baseline code
  (intent sources only, BRIEF_COMMON section 6):
  AP-40 SEM L460-461 says the flatten's fill "flows through to close the trade" -> P4-S051;
  AP-41 SEM's "mirror" references to kill_switch.py L956-1017 and breakeven_manager.py L382-398 (SEM L73-74, L350,
  L367) -> P4-S150;
  AP-42 OM L562 points to "order_placer.py:2249" for the ValueError mapping, which is OP L2379 at the baseline ->
  P4-S107;
  AP-43 the schema's comment on EXITING names only the kill switch (core/schema.sql L155-156) -> P4-S146;
  AP-44 `_FillEntry`'s exit-leg protocol and direction are described as "not consulted" (OP L491-492), and the
  exit-fill handler reads both (OP L2324, L2328, L2437, L2490) -> P4-S077.
  (corrected at check: P4 CHECK A, P4-S188)
  Check (P4 CHECK A): CORRECTED — Correct fact (label FACT stands): SEM's kill-switch references are "956-963" (SEM L350), "971-1017" (SEM L367) and "976-981" (SEM L74), so AP-41's span is KS L956-1017, not L956-981 (P4-S150 itself lists them correctly). AP-40 (SEM L460-461), AP-42 (OM L562 "order_placer.py:2249"; the mapping is OP L2379), AP-43 (core/schema.sql L155-157 name only kill_switch hard_kill) and AP-44 (OP L491-492 "not consulted"; OP L2324, L2328, L2437, L2490 read them) read as stated. AP-41's breakeven reference is as corrected under P4-S150.
  Draft wording (changed lines):
  > AP-41 SEM's "mirror" references to kill_switch.py L956-981 and breakeven_manager.py L382-398 (SEM L73-74, L350,

## 14. Boundary pointers met and scope questions
Statements P4-S189 to P4-S193. Pointers only: nothing on the far side of a boundary is
studied here, and the scope questions do not expand the study (BRIEF_COMMON section 3).

### 14.1 Boundary pointers met: other topics
- P4-S189 [FACT] Other topics met by this code, recorded only as far as BRIEF_COMMON section 3 allows (the call, its
  arguments, the contract or value consumed, the predicate):
  (a) A01 (main.py, wiring and call sites): the switches and the boot guard (main.py L3421-3443), the zone
  infrastructure (L3549-3572), the structure-exit block (L3804-3837), its stop in `_shutdown` (L1599, L1617,
  L1737-1741; call L4252), OM built before OP (L3046-3050, L3061), the protocols' adapter and the engine (L3014-3019,
  L3040-3042), the placer's own adapter (L3081) and the orphan callback (L820-843) -> P4-S001 to P4-S008, P4-S076,
  P4-S091, P4-S120;
  (b) A02 (keys, code defaults, committed values; production UNKNOWN): structure_exit.* (SEM L127-134; CL L1577-1607;
  SYS L634-639), capital.sl_limit_offset_pct (main.py L3829-3830; CL L346, L357-363; SYS L204),
  capital.emergency_exit_buffer_pct as not read (CL L351, L374-379; SYS L206), the sr_detector switches (main.py
  L3421-3427; SYS L509, L529) and, at the A12 handoff, order_reconciler.stuck_exiting_timeout_minutes (SYS L474; CL
  L1035, L1061-1066) -> P4-S009, P4-S044, P4-S139, P4-S160 to P4-S168;
  (c) A03 (this code's reads and writes, their order and predicates): get_open_intraday_positions (SS L1207-1250), the
  EXITING mark (SEM L351-356), the resting-exit read and CANCELLED writes (SEM L369-374, L396-402), the EOD row INSERT
  (SEM L479-499), the SL-row read (SEM L606-611), close_trade's UPDATE (OM L640-673), FH-04's row update (OM L741-752),
  the trail-count copy (OP L2499-2502), the rehydration query (SS L1057-1077), and the schema's trigger, CHECK lists and
  superseded_by as consumed (core/schema.sql L155-161, L291-300, L343-346, L364) -> P4-S035, P4-S037, P4-S049, P4-S059,
  P4-S085, P4-S104, P4-S115, P4-S143 to P4-S145, P4-S173;
  (d) A04 (adapter and monitor contracts relied on): place_order (ZA L494-506, L560-562, L567-569), cancel_order (ZA
  L1021-1082), modify_order (ZA L1084-1155), get_positions (ZA L1266, L1277), the adapter's tick fallback (ZA
  L1383-1407); the monitor's publications (MON L999-1012, L1037-1051, L1334-1342), status mapping (MON L85-89,
  L779-790), substitutions (MON L989-990, L1006-1007), exit-leg exemptions (MON L828-829, L911, L943-944, L1085-1086,
  L1149-1150) and orphan path (MON L705-709, L716-733, L746-757); the rate limiter (broker/rate_limiter.py L202-246);
  the cost calculator (broker/cost_calculator.py L272-290, L303-345) -> P4-S041, P4-S046, P4-S047, P4-S066, P4-S083,
  P4-S086, P4-S090, P4-S091, P4-S096, P4-S098, P4-S122, P4-S171;
  (e) A05 (candles): the push registration and the timer thread (SEM L150, L168; CS L233-251, L353-368) and synthetic
  flat candles (CS L331-347) -> P4-S015, P4-S016, P4-S031, P4-S073, P4-S183;
  (f) A06: the signal processor's arrival hook that enqueues the zone warm (signals/signal_processor.py L365-373),
  cited only -> P4-S003;
  (g) A07 (strategy files): met only through the boot guard's A4 rule on each enabled strategy's trailing_sl_enabled
  (core/config_auditor.py L222-239) -> P4-S002;
  (h) A08 (S&R outputs as consumed, never recomputed): ZoneCache.get and its TTL (sr_detector/zone_cache.py L5, L33,
  L41-49), the zone fields read, `_strong_close` (sr_detector/retest_confirm.py L130-137) and the warmer (main.py
  L3549-3572) -> P4-S003, P4-S017, P4-S024 to P4-S031, P4-S174;
  (i) A09 (call site, inputs, value and use only): DEFAULT_TICK (PM L27), EMERGENCY_EXIT_BUFFER_PCT and
  marketable_limit_price (PM L124, L127-153), calc_sl_limit_price (PM L162-217), round_to_tick (SEM L529) and
  release_used (OP L2448-2458; capital/fund_manager.py L1204-1214) -> P4-S044, P4-S057, P4-S064, P4-S065, P4-S112,
  P4-S113;
  (j) A10 (entry side; owner of OP and OM): the fill-map writers and the handlers (OP L1767-1959), entry_actual_price
  as the entry side left it (OP L2323), FH-37 cited with one fact proved (OP L773-839); no answer here relies on FH-36
  or FH-38 -> P4-S077, P4-S078, P4-S101, P4-S173;
  (k) A12 (pointer at the handoff): the stuck-EXITING check (ORC L1500-1551; SS L1468-1508) and the EOD square-off
  (orders/eod_squareoff.py L11-13, L37, L1063) -> P4-S139 to P4-S142;
  (l) A13 (the call and its consequence): the kill switch's EXITING mark and resting-exit cancel, met as another exit
  path (KS L1521, L1598), and the soft kill raised by main.py's orphan callback for an exit leg (main.py L820-843) ->
  P4-S091, P4-S149, P4-S150;
  (m) also met: the effect census (core/effect_telemetry.py L248-256; A15's mechanism) -> P4-S018, P4-S019; and the
  alerts' delivery after `notifier.send` (SEM L330-347; OP L2416-2421), outside A11 (the ledger's owner text for
  L1-093 names A14 for delivery) -> P4-S033, P4-S110.
  Check (P4 CHECK A): CONFIRMED — Pointers checked: main.py L3421-3443, L3549-3572, L3804-3837, L1599, L1617, L1737-1741, L4252, L3014-3019, L3040-3042, L3046-3050, L3061, L3081, L3829-3830, L820-843; CL L346, L351, L357-363, L374-379, L1035, L1061-1066, L1577-1607; SYS L204, L206, L474, L509, L529, L634-639; SS L1207-1250, L1057-1077; OM L640-673, L741-752; OP L2499-2502, L2416-2421, L2448-2458; core/schema.sql L155-161, L291-300, L343-346, L364; ZA L494-506, L560-569, L1021-1082, L1084-1155, L1266, L1277, L1383-1407; MON L1037-1051, L716-733, L746-757; cost_calculator.py L303-345; CS L233-251, L353-368; signal_processor.py L365-373; config_auditor.py L222-239; zone_cache.py L41-49; retest_confirm.py L130-137; PM L27, L124-153, L162-217; fund_manager.py L1204-1214; eod_squareoff.py L11-13, L37, L1063; KS L1521, L1598. Ledger Revision 2 L1-093 owner text names "A14 (delivery)". Minor: zone_cache.py L5 is the class docstring's first line; the TTL is applied at L47-48.

### 14.2 Pointers inside A11 (P1 to P3, P5 to P7) and the leads named in BRIEF_P4
- P4-S190 [FACT] Pointers to the other parts, and where the leads were met (every fact used was proved again from the
  code in the statements named):
  P1: the first SL and TGT placements and their fill-map writes (OP L2634, L3050, L3071, L3278) and the cancel call at
  OP L3267 (P1's). Leads: P1-S112 (the legs' monitor registration; their events return to the exit branches) ->
  P4-S077, P4-S078, P4-S081, P4-S082, P4-S096, P4-S097; P1-S117 (FH-37) -> P4-S173, P4-S175, P4-S176; P1-S119 (the maps
  read at the exit fill) -> P4-S094, P4-S095, P4-S155, P4-S156; P1-S144 as corrected by the P1 check (P1's cancels; the
  OCO helper is P4's) -> P4-S118 to P4-S125; P1-S161 (the pointers inside A11) -> this statement.
  P2: the SL and TGT re-placements and the TGT retry (OP L2786, L3708, L3729; L2699), the emergency exit's EOD leg (OP
  L3977) and its EXITING mark (OP L3817-3829). Leads: P2-S129 and P2-S133 as checked (SEM's own mark and cancel) ->
  P4-S035 to P4-S039, P4-S150; P2's side of L1-011 and L1-045 (P2-S144, P2-S145, P2-S148, P2-S149 as checked) ->
  P4-S044, P4-S045, P4-S064, P4-S166; R-09 (P2-S150, P2-S152) -> P4-S047.
  P3: the managers' own side of the unregistration (SmartTgtManager, BreakevenManager; OP L2489-2526), the other
  modify_order callers (P4-S074), the SL-breach monitor's intent (orders/sl_breach_monitor.py L176), and the first
  answers of L1-059, R-07, R-15 and R-43 -> P4-S074, P4-S115, P4-S183, P4-S184.
  P5: delivery exits and the CNC GTT path (orders/cnc_gtt_monitor.py L296-300, L584), the first answers of L1-052,
  L1-089 and R-41, and the added side of R-10 -> P4-S095, P4-S184.
  P6: the OrderFilled and PositionClosed receivers (orders/slippage_recorder.py L113-114; orders/shadow_tracker.py L194,
  L269), the shadow tracker's unused import (orders/shadow_tracker.py L56) and the first answer of L1-048 -> P4-S076,
  P4-S114, P4-S159.
  P7: FH-37 and the monitor's own rehydration, the races between exit paths, the consolidation of C11 and H29 to H34,
  and the added sides of R-16 and L1-028 -> P4-S135, P4-S147 to P4-S154, P4-S169 to P4-S182, P4-S185.
  Check (P4 CHECK A): CONFIRMED — OP L2634, L2786, L3050, L3071, L3278, L3708, L3729, L3977 (fill-map writes), L3267 (`_cancel_broker_orders` call), L2699 (inside `retry_tgt_for_trade`, L2660), L3817-3829 (OP `_mark_trade_exiting`), L2489-2526; slippage_recorder.py L113-114; shadow_tracker.py L56, L194, L269 read as stated. The leads named exist with the subjects given (P1-S112, P1-S117, P1-S119, P1-S144, P1-S161; P2-S129, P2-S133, P2-S144, P2-S145, P2-S148 to P2-S150, P2-S152).

### 14.3 Scope questions
- P4-S191 [FACT] SQ-1 (the end of a structure exit). The flatten order is not in the placer's fill map (SEM
  L412-510; P4-S050), so in-process its fill reaches no close in A11's code; the trade is finished by A12's stuck-EXITING
  check after the timeout (ORC L1500-1551, L1540-1545; P4-S139, P4-S140) or, after a restart, by the rehydrated EOD row
  closing as EOD_SQUAREOFF (OP L773-839; P4-S175), and a resumed OPEN trade may be flattened again while the earlier
  flatten rests (P4-S140). Allocation note (P7-S126; Round 8 E4 addendum Rev 1, P-8): the end of a structure exit (its
  closure classification, costs and capital release) is left to A12 at the handoff recorded in P4-S142 (the
  stuck-EXITING check is A12's); P7 consolidates A11's side only. Not a question for Rama (STUDY section 19.3).
  (corrected at final check: Claude's Round 10 final check record, F-17)
  Check (P4 CHECK A): CONFIRMED — Scope question: not answered (brief). Cited facts hold: `_flatten_one` SEM L412-510; ORC L1500-1551 with the flat/holding split at L1540-1545; OP L773-839; P4-S050, P4-S139, P4-S140, P4-S175 confirmed.
  Resolution (Claude's Round 10 final check record, F-17): aligned with P7-S126, the allocation note for this question
  (Round 8 E4 addendum Rev 1, P-8, accepted by ChatGPT in its Round 9 readiness review): the label OPEN QUESTION
  becomes FACT; every fact is unchanged; the question sentence is replaced by the allocation note. Not a new scope
  decision.
  Draft wording:
  > - P4-S191 [OPEN QUESTION] SQ-1 (the end of a structure exit). The flatten order is not in the placer's fill map (SEM
  > L412-510; P4-S050), so in-process its fill reaches no close in A11's code; the trade is finished by A12's stuck-EXITING
  > check after the timeout (ORC L1500-1551, L1540-1545; P4-S139, P4-S140) or, after a restart, by the rehydrated EOD row
  > closing as EOD_SQUAREOFF (OP L773-839; P4-S175), and a resumed OPEN trade may be flattened again while the earlier
  > flatten rests (P4-S140). Is the end-to-end outcome of a structure exit (its closure classification, costs and capital
  > release) to be followed further inside A11 (P7), or left to A12 at the handoff recorded in P4-S142?
- P4-S192 [FACT] SQ-2 (exit-leg orders rows written from the monitor's figures). FH-04 writes an exit leg's
  row from the monitor's watch entry, so a COMPLETE row carries qty_filled 0 and avg_fill_price NULL unless a PARTIAL
  poll was seen (OM L148-171; MON L895-908, L989-994; P4-S086, P4-S087), and nothing in A11's code writes the fill to
  that row later. Ledger Revision 3 marks FH-04 "P4 (studied: exit legs, D-52 D1)" (Revision 2 had "P4 (cited)").
  Allocation note (D-52 D1; ledger Revision 3, row FH-04; P7-S127; Round 8 E4 addendum Rev 1, P-8): split by code:
  the exit-leg row write (FH-04's exit-leg branch) is A11's and is studied here (P4-S085 to P4-S087); how the monitor
  fills the event's figures is A04's, cited. Not a question for Rama (STUDY section 19.3).
  (corrected at final check: Claude's Round 10 final check record, F-14)
  Check (P4 CHECK A): CONFIRMED — Scope question: not answered. Cited facts hold: OM L148-171; MON L895-908 (avg and qty kept only when a PARTIAL poll raises filled_qty) and L989-994 (final figures used for the event only); ledger Revision 2 marks FH-04 "P4 (cited)"; BRIEF_P4 L30-31 records that D-52 D1 governs.
  Resolution (Claude's Round 10 final check record, F-14; ChatGPT's Round 9 review, item 1; assembler's note N-07):
  the question rested on ledger Revision 2's marking "P4 (cited)". Ledger Revision 3 (revision note (2)) marks FH-04
  "P4 (studied: exit legs, D-52 D1)", and D-52 D1 puts FH-04's exit-leg branch in A11's study, so the question is
  answered by D-52 D1 and ledger Revision 3, as P7-S127 already records (allocation note under P-8, accepted by
  ChatGPT). The label OPEN QUESTION becomes FACT; every fact is unchanged; the question sentence is replaced by the
  allocation note. Not a new scope decision.
  Draft wording:
  > - P4-S192 [OPEN QUESTION] SQ-2 (exit-leg orders rows written from the monitor's figures). FH-04 writes an exit leg's
  > row from the monitor's watch entry, so a COMPLETE row carries qty_filled 0 and avg_fill_price NULL unless a PARTIAL
  > poll was seen (OM L148-171; MON L895-908, L989-994; P4-S086, P4-S087), and nothing in A11's code writes the fill to
  > that row later. Is the row's content A04's to examine (the monitor's event figures) or A11's (the exit-leg record),
  > given that ledger Revision 2 marks FH-04 "P4 (cited)" and D-52 D1 places its exit-leg branch in A11's study?
- P4-S193 [FACT] SQ-3 (exit legs that nothing ends). An exit leg the broker reports EXPIRED stays watched with
  an "unknown_status" log on every poll (MON L785-790), and one that stays PARTIAL is exempt from every monitor timeout
  and cancel (MON L828-829, L943-944, L1085-1086); no code in A11's scope ends either (P4-S090, P4-S130).
  Allocation note (P7-S128; Round 8 E4 addendum Rev 1, P-8): A11 stops at the consequence recorded in P4-S127 to
  P4-S134; the leg's eventual end is the monitor's (A04; L1-049, A04 MO-16, cited) and the reconciler's (A12):
  pointers. Not a question for Rama (STUDY section 19.3).
  (corrected at final check: Claude's Round 10 final check record, F-17)
  Check (P4 CHECK A): CONFIRMED — Scope question: not answered. Cited facts hold: MON L785-790 (unknown_status WARNING, no transition), L828-829, L943-944, L1085-1086 (exit-leg exemptions).
  Resolution (Claude's Round 10 final check record, F-17): aligned with P7-S128, the allocation note for this question
  (Round 8 E4 addendum Rev 1, P-8, accepted by ChatGPT in its Round 9 readiness review): the label OPEN QUESTION
  becomes FACT; every fact is unchanged; the question sentence is replaced by the allocation note. Not a new scope
  decision.
  Draft wording:
  > - P4-S193 [OPEN QUESTION] SQ-3 (exit legs that nothing ends). An exit leg the broker reports EXPIRED stays watched with
  > an "unknown_status" log on every poll (MON L785-790), and one that stays PARTIAL is exempt from every monitor timeout
  > and cancel (MON L828-829, L943-944, L1085-1086); no code in A11's scope ends either (P4-S090, P4-S130). Is the
  > eventual end of such a leg (the monitor's, A04; the reconciler's, A12) a path the plan should place, or does A11 stop
  > at the consequence recorded in P4-S127 to P4-S134?
