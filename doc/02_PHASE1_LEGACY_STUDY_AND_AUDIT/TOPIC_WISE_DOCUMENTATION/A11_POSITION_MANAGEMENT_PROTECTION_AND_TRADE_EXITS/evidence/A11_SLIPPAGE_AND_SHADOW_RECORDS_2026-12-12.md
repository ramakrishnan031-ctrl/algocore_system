# A11 evidence: slippage and shadow records (part P6)

**Status:** APPROVED — evidence for the A11 STUDY, approved by Rama on 2026-12-21 with the A11 topic package (Decision Register, D-60)
**Date:** 2026-12-12
**Revision history:** First version, 2026-12-12: assembled from part P6 of the A11 fieldwork under D-52 D4. The part was written by one read-only helper (Round 5, run 10, 11-Dec-2026) and checked statement by statement against the baseline by a second read-only helper (Round 6, run 12, 11-Dec-2026); Claude's Round 6 E4 resolution record resolved the check. 143 draft statements are carried with their original IDs and labels, in part order, each followed by the check's verdict and note: 130 as written; 13 in corrected form, with the draft wording kept below as "Draft wording:" (for lists, only the changed lines): the 12 statements with a CORRECTED verdict carry the marker "(corrected at check: P6 CHECK A, P6-Snnn)"; P6-S122 also carries "(corrected at E4: Round 6 record, section 3, S122, precision by Claude)"; P6-S142 is changed at E4 only ("(corrected at E4: Round 6 record, section 4, H5-1)": pointers to A15 and A03 in place of "pointers with no owner"; the check had confirmed it). P6-S048, P6-S087, P6-S093, P6-S102, P6-S122 and P6-S142 carry Resolution lines from the record. 3 items that the check found missing, all adopted by the Round 6 record, are carried under their own IDs in the section they belong to, marked "(added at check: P6 CHECK section B)" (P6-M01, P6-M02, P6-M03; P6-M03 with the record's line fix, BEGIN IMMEDIATE at core/state_store.py L531). The L1-019 and L1-025 answers in section 11.2 follow the P6-S102 and P6-S093 corrections (check section C; Round 6 record, section 3). The draft's abbreviation "MON orders/order_monitor.py" is not carried: that file does not exist and broker/order_monitor.py is written in full (Round 6 record, section 5). No MISSED item of P6 is left unadopted and no sentence is removed. Total: 146 statements. Nothing dropped, merged or renumbered. Second version, 2026-12-13, at Claude's independent final check after the assembly check (Round 10, run 16); each change is marked with its point in Claude's Round 10 final check record (F-nn): P6-S087 and P6-S102 gain their E4 markers (F-03); P6-S142 is answered by the approved index: label FACT, its question removed (F-04). 146 statements. Approved by Rama on 2026-12-21 with the A11 topic package (Decision Register, D-60): status marked APPROVED; content unchanged.
**Purpose and scope:** Part P6 of the A11 STUDY fieldwork (part plan, section D, P6): orders/slippage_recorder.py (14 functions) and orders/shadow_tracker.py (17 functions). Cited: main.py L2945-2969, L3094-3101 and L3605; orders/order_placer.py L247 and its use of `get_price_band`; signals/signal_processor.py L1992 (A06); the A15 data boundary of scripts/reconstruct_excursions.py (only whether an A11 record feeds it; not studied). Questions G26, G28 (their own writes), A3 (shadow tracking); C11 and H29 to H34. Ledger items, primary (12): A03 H-10, H-17, P-01, Q-04, Q-25; A04 RD-01, MO-05, CG-26; A05 LF-12; A06 PQ-12, PQ-13; A09 PD-01.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf`), read on 11-Dec-2026 from the local read-only clone by static reading only; every repository-wide search excluded `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json` (D-07), none of which was opened. Nothing in the clone was written, run, imported, tested or installed, and no broker, scanner, webhook or other endpoint was contacted. Project records: algocore_system `main` at `1c164c94082b37d2eb473807416bcba953c5b878` (written `1c164c9`), read only.
**Related documents:** the A11 STUDY (`A11_STUDY_2026-12-12.md`); the other A11 evidence files (listed in the STUDY, section 20), in particular `A11_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_2026-12-12.md` (P1), `A11_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_2026-12-12.md` (P4), `A11_CNC_GTT_PROTECTION_2026-12-12.md` (P5), `A11_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_2026-12-12.md` (P7), `A11_SOURCE_FILE_INVENTORY_2026-12-12.md` and `A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md`; the Decision Register, D-07, D-17, D-21, D-25, D-42, D-48 B1/B2, D-49, D-52 (D1 to D5); the Master System Investigation Index, entries A03 to A06, A09, A10 to A13 and A15; Documents 06, 07 and 08; the approved A01 to A10 records (cited by ID).

## 0. Conventions

- **Legacy baseline:** `trading-system-prod-snapshot` at commit 970aabf3c78d777d9d34549e021f7c8e756c7bdb (local read-only
  clone). DEAD / REFERENCE ONLY: static reading only; nothing run, imported, tested or installed. Every line reference is
  at the baseline (paths relative to the clone).
- **Abbreviations:** SR orders/slippage_recorder.py; ST orders/shadow_tracker.py; OP orders/order_placer.py; SP
  signals/signal_processor.py (A06); ORC orders/order_reconciler.py (A12); EV core/events.py; SS core/state_store.py;
  SYS config/system_config.yaml (committed values; production values UNKNOWN / NOT ESTABLISHED unless stated); CL
  core/config_loader.py (A02). broker/order_monitor.py is written in full; the draft's "MON orders/order_monitor.py" is not
  carried, since that path does not exist and the draft uses MON nowhere (Round 6 record, section 5).
- **Labels:** FACT, INTERPRETATION, UNKNOWN / NOT ESTABLISHED, HISTORICAL, KNOWN DEFECT (provisional), OPEN QUESTION,
  written in brackets after the statement ID. What the code text shows is FACT; a consequence resting only on Python,
  standard-library or SQLite semantics is INTERPRETATION. No statement in this file carries KNOWN DEFECT (provisional)
  (Round 6 record, section 6); the KNOWN DEFECT test the part made (P6-S093, conditions (a) to (d) of A01_AUDIT section
  1.6) is kept as corrected. An inherited item's own classification is quoted unchanged, whatever it says.
- **Searches:** every git grep in the clone carried the D-07 exclusions; "non-test code" means every tracked *.py file
  outside tests/ (ops_dashboard/, scripts/ and reports/ included). A10 records were used as leads only. The thread of
  each path is named from its caller chain. No finding classification, no V2 proposal, no recommendation.
- **How the check is shown (statement format):** every draft statement is followed by "Check (P6 CHECK A): <VERDICT> —
  <the check's note, verbatim>". A corrected statement shows its final text, the marker line "(corrected at check: P6
  CHECK A, P6-Snnn)" and/or "(corrected at E4: Round 6 record, <point>)", then the Check line, then, where the record
  adds to, narrows or departs from the check, "Resolution (<record>, <section or point>): <what it decided>", then
  "Draft wording:" with the writer's text quoted (for lists, "Draft wording (changed lines):"). A CONFIRMED statement
  shows the draft text and its Check line. An item that the check found missing carries its check ID and "(added at
  check: P6 CHECK section B)", then a "Resolution" line from the Round 6 record.
- **Security:** no credential value, account identifier, personal name other than Rama's, IP address, e-mail address, key
  fingerprint or absolute legacy machine path is written; credential variables by name only (D-07).
- **Working sources (not kept, D-17):** `A11_P6_SLIPPAGE_AND_SHADOW_RECORDS_DRAFT.md` (SHA-256
  `a82ef1bb0f14d5f269d3a046e846ada0e2dbf42a490642e72196ca89c3e9e5f5`), its check `A11_P6_CHECK.md` (SHA-256
  `2da686b8e632f7c0da4648d865b6442a1c5e18fc44633dab81ed2521493c7704`) and Claude's
  `A11_ROUND6_CLAUDE_RESOLUTION_RECORD_2026-12-11.txt` (SHA-256
  `2fc0ccf33cfd3cd767dd1592b1a2ffe85ea47f0d61565f1a7a9a1ad138127b44`); the inherited-handoff ledger, Revision 3, as the
  writer used it.

## 1. Construction, wiring and reachability at the committed configuration

### 1.1 The two files
- P6-S001 [FACT] SR has 299 lines and 14 functions and methods, at the ranges the brief gives (each confirmed at the
  baseline): `_is_long` L40-41, `adverse_entry_slip` L44-47, `adverse_sl_slip` L50-54, `favorable_tgt_slip` L57-61,
  `calc_rr_damage_pct` L64-73, `get_price_band` L76-92, class `SlippageRecorder` L99-299 with `__init__` L103-114,
  `_on_order_filled` L117-152, `_record_context` L154-182, `_on_position_closed` L185-192, `build_trade_slippage_row`
  L194-244 (decorator `@staticmethod` L194, `def` L195), its nested `_pct` L220-221, `_enrich_order` L247-286 and
  `_fetch_trade` L288-299. Imports: `OrderFilled`, `PositionClosed` (L24) and `now_ist` (L25).
  Check (P6 CHECK A): CONFIRMED — SR is 299 lines; the 14 functions and methods sit at the stated ranges (decorator L194, def L195; `_pct` L220-221); imports L24-25.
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
  Check (P6 CHECK A): CONFIRMED — ST is 896 lines; 12 methods plus 5 module functions (17) and the frozen dataclass `Inning` L64-87 with 15 fields L73-87; imports L52-57; `_PRODUCT_TO_INTENT` occurs only at ST L56 (grep of the file).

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
  Check (P6 CHECK A): CONFIRMED — main.py L2945-2958 inside `_main_locked` (L2193) at function-body level (no enclosing try in that function); objects at main.py L2233-2237, L2238, L2320, L40, L2628, L2645, L2927-2938; only `strategies` (ST L128) is left at its default.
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
  Check (P6 CHECK A): CONFIRMED — ST L138-195 as stated; `get_eod_squareoff_log_for_date` read in a try (L173-182); subscriptions at L194-195 without `async_dispatch`; no `enabled` test in `__init__`. Minor: `_store` and `_bus` are stored at L134-135, before the effect handle at L138 (the draft's "in order" list starts at L138).
- P6-S005 [FACT] `shadow_tracker.set_instrument_cache(instrument_cache)` (main.py L2961) passes the `InstrumentCache`
  loaded at main.py L2441; the method only stores it as `self._instrument_cache` (ST L199-201), with no `enabled` test.
  `__init__` does not create that attribute; `on_tick` reads it with `getattr(self, "_instrument_cache", None)`
  (ST L232).
  Check (P6 CHECK A): CONFIRMED — main.py L2961; ST L199-201, L232. Note: the cache is loaded inside a try at main.py L2439-2441 (`instrument_cache` stays `None` on failure), and with `None` `on_tick` returns at ST L233-234.
- P6-S006 [FACT] The tick dispatcher `_tick_dispatcher(ticks)` (main.py L2964-2969) loops over the batch and, for each
  tick, calls `candle_store.on_tick(t["instrument_token"], t["last_price"], ts, volume=vol)` (L2968) and then
  `shadow_tracker.on_tick(t)` with the whole tick dict (L2969); it has no try. It is registered by
  `live_feed.register_callback(_tick_dispatcher)` (L2971); the feed stores a plain function as `weakref.ref(fn)`
  (data/live_feed.py L211-232) and calls each live callback with the validated batch inside a try that logs and swallows
  any exception (data/live_feed.py L602-618), after dropping ticks with no token or a `last_price` of `None` or 0.0
  (L577-586), on the feed's consumer thread "live-feed-consumer" (data/live_feed.py L142-147;
  "live-feed-consumer-restarted" after a restart, L648-651). The feed itself is A05's.
  Check (P6 CHECK A): CONFIRMED — main.py L2964-2971 (the loop also computes `ts` and `vol = int(t.get("volume") or 0)` at L2966-2967 before the two calls); data/live_feed.py L211-232 (weakref.ref for a plain function, L230), L577-586, L602-618, L142-147, L648-651.
- P6-S007 [INTERPRETATION] Because the dispatcher has no try, an exception raised by `candle_store.on_tick` for one tick
  skips `shadow_tracker.on_tick` for that tick and every later tick of the same batch, and an exception raised by
  `on_tick` skips the later ticks of the batch; the feed's handler catches it (P6-S006). The weak reference to the nested
  function stays alive while the `_main_locked` frame that binds the name `_tick_dispatcher` lives (Python semantics;
  A01's and A05's side).
  Check (P6 CHECK A): CONFIRMED — INTERPRETATION is the right label (rests on Python semantics). The `int(...)` of the volume at main.py L2967 is a third raise point in the same unguarded loop.
- P6-M01 [FACT] (construction; L1-017 family, A11 side) The tracker stores `bus` (ST L135) and `live_feed` (ST L139) and never
  reads `self._bus` or `self._live_feed` again (grep of ST: L135 and L139 only; the subscriptions use the parameter `bus`,
  L194-195). The class docstring says "live_feed -- used for last-price fallback in EOD handler" (ST L108), while the EOD
  handler's fallback is the tick-fed `_last_price`, else the inning's entry price (ST L447-448). So main.py's
  `live_feed=live_feed` argument (main.py L2949) has no effect inside ST. P6-S003 and P6-S004 list the argument and the
  store of the attribute but not that it is unused, and the docstring difference is not among the comment differences of
  the L1-017 answer.
  (added at check: P6 CHECK section B)
  Resolution (Round 6 record, section 3, MISSED M01): ADOPTED. ST stores bus (L135) and live_feed (L139) and never reads
  self._bus or self._live_feed; the docstring (L108) says live_feed is the EOD fallback, but the fallback is _last_price,
  else entry price (L447-448).

### 1.3 The slippage recorder's construction (main.py, A01's call site)
- P6-S008 [FACT] main.py builds the recorder at L3093-3101, on the main thread at start-up, inside `try:` (L3093):
  `from orders.slippage_recorder import SlippageRecorder` (L3094) and `SlippageRecorder(store, event_bus,
  get_logger("slippage_recorder"), price_bands=app_config.system.slippage_bands, adapter=broker_adapter)` (L3095-3099),
  where `broker_adapter` is the `ZerodhaAdapter` of main.py L2383-2411. The instance is assigned to no name (L3095).
  `except Exception as _sr_exc:` logs WARNING "slippage_recorder init failed (non-fatal): %s" and start-up continues
  (L3100-3101). No mode test and no configuration switch surrounds the block (L3089-3101).
  Check (P6 CHECK A): CONFIRMED — main.py L3093-3101; adapter built at main.py L2383-2411; no mode test or key around L3089-3101.
- P6-S009 [FACT] The constructor stores `store`, `bus`, `logger`, `list(price_bands or [])` and `adapter` (SR L106-110)
  and subscribes `_on_order_filled` to `OrderFilled` and then `_on_position_closed` to `PositionClosed`, both with
  `async_dispatch=True` (SR L113-114). `EventBus.subscribe` with `async_dispatch=True` creates one
  `ThreadPoolExecutor(max_workers=1, thread_name_prefix=f"ev_{event_type.__name__}")` per subscription and appends
  `(handler, executor)` to `_async_subscribers` (core/events.py L290-296); a synchronous subscription is appended to
  `_subscribers` (L297-298). The recorder therefore has two executors, one per event type.
  Check (P6 CHECK A): CONFIRMED — SR L106-110, L113-114; core/events.py L290-298.
- P6-S010 [INTERPRETATION] After construction the only references to the recorder are the bound methods held in the
  bus's `_async_subscribers` lists (core/events.py L296), which keep the instance alive for the process. What a failure of
  the try leaves: an import failure leaves no subscription; a failure after SR L113 and before L114 would leave the
  `OrderFilled` subscription without the `PositionClosed` one. On the committed wiring no raise is visible in the
  constructor: `price_bands` is a validated `list[str]` (core/config_loader.py L2027-2029) and both event types subclass
  `Event`, so `subscribe`'s TypeError (core/events.py L286-289) cannot fire.
  Check (P6 CHECK A): CONFIRMED — core/events.py L296 holds the bound methods; core/config_loader.py L2027-2029 (`slippage_bands: list[str]` with a default_factory); core/events.py L286-289.

### 1.4 Order of wiring and reachability at the committed configuration
- P6-S011 [FACT] Both components are subscribed before any Live publisher of their events can publish in the new
  process: the tracker at main.py L2946-2958 and the recorder at L3093-3101 precede `eod.post_wire_init()` (L3866, the
  EOD restart-recovery path that can publish `EodSquareoffComplete`, orders/eod_squareoff.py L182-189), the synchronous
  `order_reconciler.reconcile_once()` (L3880), `order_monitor.start()` (L3960), `order_reconciler.start()` (L3961, which
  runs the CNC GTT monitor's start-up reconcile, orders/order_reconciler.py L435-439) and the EOD scheduler thread
  (main.py L4094-4100).
  Check (P6 CHECK A): CONFIRMED — main.py L2946, L3095 precede L3866, L3880, L3960, L3961, L4094-4100; the EOD instance is put into the daily-loss callback's `_eod_ref` only at main.py L3321 (built L3300), so `fire_now` cannot run before both subscriptions either.
- P6-S012 [FACT] Committed values (config/system_config.yaml, SYS): `shadow_tracker.enabled: false` (SYS L504),
  `max_innings: 3` (SYS L505), `alert_per_inning: true` (SYS L506), with the comment that the component was "DISABLED
  25-Jul-2026 — CONFIG ONLY" because "nothing has ever subscribed to the WebSocket" (SYS L493-503); `slippage_bands` the
  six labels "0-100", "100-200", "200-300", "300-500", "500-1000", "1000+" (SYS L712-718). The comment's counts (141
  simulated innings, exit_reason EOD=130, exit_price == entry_price on 130/130) are HISTORICAL intent-source text, not
  evidence this study can check. Production values: UNKNOWN / NOT ESTABLISHED.
  Check (P6 CHECK A): CONFIRMED — SYS L492-506 (texts at L493-503; counts at L497-502) and L712-718. HISTORICAL treatment of the comment's counts is right.
- P6-S013 [FACT] Reachability on the committed wiring. Tracker: constructed on every start (P6-S003), but with
  `enabled` false every handler and public method except `set_instrument_cache` returns at its first statement:
  `is_tracking` returns False (ST L213-214), `on_tick` returns (L228-229), `_on_position_closed` returns (L273-274),
  `_on_eod_complete` returns (L426-427); `_start_simulated_inning`, `_close_inning`, `_compute_sl_tgt` and `_send_alert`
  are reached only from those handlers (call sites L398, L407, L449, L488, L601, L632, L265). So with the committed value
  no innings row is inserted or updated, no inning alert is sent, `_active_innings` stays empty and the only store read is
  the constructor's EOD-log read (P6-S004). Recorder: no key switches it; it is subscribed on every start where the try
  succeeds (P6-S008), and it writes on every `OrderFilled` and `PositionClosed` that reaches it (sections 2 and 4).
  Check (P6 CHECK A): CONFIRMED — ST L213-214, L228-229, L273-274, L426-427; private call sites L265, L398, L407, L449, L488, L601, L632 are all inside the four guarded entry points.
- P6-S014 [INTERPRETATION] At the committed configuration the slippage recorder is the only one of the two components
  that writes records; the tracker writes nothing and influences no decision (section 5). Whether the production
  configuration matched the committed one is UNKNOWN / NOT ESTABLISHED.
  Check (P6 CHECK A): CONFIRMED — INTERPRETATION; rests on P6-S013 and section 5.

## 2. The slippage recorder

### 2.1 Subscriptions and dispatch
- P6-S015 [FACT] `EventBus.publish` first submits each asynchronous subscriber of the event's type to that subscriber's
  executor, `executor.submit(_run_async_handler, handler, event)` (core/events.py L317-319), and only then calls the
  synchronous subscribers in a loop that collects their exceptions and raises `EventDispatchError` after all ran
  (L321-345). `_run_async_handler` calls the handler and, on any `Exception`, logs ERROR "Async subscriber %s failed for
  event %s(id=%s): %r" without re-raising (L354-365). The recorder's two handlers therefore run on two single-worker
  executors of their own, never on the publisher's thread, and no exception of theirs reaches a publisher (lead:
  P1-S157 as checked; P4-S076, P4-S114).
  Check (P6 CHECK A): CONFIRMED — core/events.py L317-319, L321-345, L354-365.
- P6-S016 [INTERPRETATION] Python's `ThreadPoolExecutor` names its worker `<prefix>_<n>`, so the recorder's work runs on
  threads named like "ev_OrderFilled_0" and "ev_PositionClosed_0" (prefix from core/events.py L293). Within one event
  type the single worker handles events in submission order (`max_workers=1`, L292); between the two types nothing
  orders them, so a trade's exit-leg `OrderFilled` record and its `PositionClosed` roll-up can be written in either order.
  Neither handler reads what the other writes (P6-S017 to P6-S030), so the order changes no written figure. The
  executor's queue has no bound in the code (core/events.py L291-294); a slow handler (a rate-limiter wait, P6-S026, or
  a locked database, section 9) delays later records of the same type without affecting the publisher.
  Check (P6 CHECK A): CONFIRMED — INTERPRETATION (CPython names workers `<prefix>_<n>`); core/events.py L291-294; neither SR handler reads `order_execution_log`, `market_execution_context` or `trade_slippage_log` (SR L265-277, L292-296).

### 2.2 The OrderFilled path: event fields, enrichment reads, the row written
- P6-S017 [FACT] `_on_order_filled(ev)` (SR L117-152) wraps its whole body in `try:` (L118) with `except Exception as
  exc:` logging WARNING "slippage_recorder: order-filled record failed: %s" (L151-152). Event fields read:
  `internal_order_id`, `order_id` (L119), `broker_order_id`, `order_id`, `trade_id` (L121-122), `expected_price` (L123),
  `avg_fill_price` (L124), `side` (L125, L135), `signal_id` (L130), `symbol` (L131, L150), `slippage_pct` (L139),
  `filled_qty` (L141-142), `filled_at` (L145). `source_module`, `fill_price` and `ts` are not read.
  Check (P6 CHECK A): CONFIRMED — SR L117-152; field list checked against core/events.py L71-74, L93-107.
- P6-S018 [FACT] The one Live publisher of `OrderFilled` (section 4), the order monitor's `_handle_complete`, sets
  `source_module`, `internal_order_id`, `broker_order_id`, `symbol`, `side`, `filled_qty`, `avg_fill_price`,
  `expected_price`, `slippage_pct` and `filled_at` (broker/order_monitor.py L999-1012) and leaves the legacy fields
  `order_id`, `trade_id`, `signal_id` and `fill_price` at their defaults "" and 0.0 (core/events.py L103-107). So, on
  that route, `order_id = ev.internal_order_id or ev.order_id or None` (SR L119) is the internal `ord_<hex>` id
  (core/events.py L94 comment), the enrichment key `ev.broker_order_id or ev.order_id` (L122) is the broker order id, and
  `ev.trade_id` and `ev.signal_id` are empty.
  Check (P6 CHECK A): CONFIRMED — broker/order_monitor.py L999-1012 sets the ten fields; legacy fields L104-107 (comment L103); `ord_<hex32>` comment L94.
- P6-S019 [FACT] `_enrich_order(broker_order_id, trade_id)` (SR L247-286) sets `trade_id = trade_id or None` (L263) and,
  inside one `try:` (L264), (1) when `broker_order_id` is truthy, reads `self._store.fetch_one("SELECT leg, order_type,
  qty_requested, placed_at, trade_id FROM orders WHERE order_id=?", (str(broker_order_id),))` (L265-268) and on a row
  takes `leg`, `order_type`, `qty_requested`, `placed_at` and, only if the event gave none, the row's `trade_id`
  (L269-273); (2) when a trade id is then known, reads `fetch_one("SELECT signal_id, strategy, tolerance_fraction_used,
  tolerance_source FROM trades WHERE trade_id=?", (trade_id,))` (L274-277) and takes the four values (L278-282). `except
  Exception: pass` (L283-284) swallows any failure without a log, and the method returns the nine values (L285-286).
  `fetch_one` is a plain `SELECT` on the calling thread's own connection (core/state_store.py L564-574, L215-225).
  `orders.order_id` is the broker-assigned primary key (core/schema.sql, `orders` table, `order_id TEXT PRIMARY KEY --
  broker-assigned ID`).
  Check (P6 CHECK A): CONFIRMED — SR L247-286; core/state_store.py L564-574, L215-225; core/schema.sql L316 (`order_id TEXT PRIMARY KEY, -- broker-assigned ID`).
- P6-S020 [INTERPRETATION] The docstring says "all None on any miss — never raises" (SR L250); the code keeps the values
  already read when the second read fails (the assignments at L270-273 happen before the trades read), so a failure of
  the trades read leaves `leg`, `order_type`, `qty_requested` and `placed_at` filled and the strategy and tolerance fields
  `None`. A miss of the orders row (no row for that broker id) leaves `leg` `None`, and, with the monitor's empty
  `ev.trade_id` (P6-S018), the trade id `None` too, so the trades read does not run.
  Check (P6 CHECK A): CONFIRMED — INTERPRETATION; SR L250, L265-284.
- P6-S021 [FACT] For OP's own placements the `orders` row is committed before the order is handed to the monitor, so it
  exists before any `OrderFilled` for it: `_persist_entry_orders` (OP L1525) precedes `track` (OP L1609, L1640, L1665),
  and `insert_orders_atomic` precedes `track` at OP L2600/L2643, L2769/L2795, L3025/L3059, L3253/L3287, L3691/L3717 and
  `insert_order` at OP L3965/L3986 (OP is A10's file; these are pointers). Other code also hands exit orders to the
  monitor (orders/eod_squareoff.py L1314, L1562, L1673; orders/structure_exit_manager.py L464); whether an `orders` row
  exists for each of those at enrichment time is not traced here (P4 and A12; P7).
  Check (P6 CHECK A): CONFIRMED — OP L1525 before L1609/L1640/L1665; atomic inserts L2600, L2769, L3025, L3253, L3691 each return on failure before their `track` calls, and L3965 shares one try with its `track` (L3986). The draft's pairs omit the second `track` calls at OP L3080 and L3738, which follow the same atomic inserts at L3025 and L3691 (no change to the fact). Other `track` callers: orders/eod_squareoff.py L1314, L1562, L1673; orders/structure_exit_manager.py L464 (git grep of `.track(`).
- P6-S022 [FACT] The row passed to `self._store.insert_order_execution_log(row)` (SR L149) has 20 keys (L127-148):
  `order_id` (event internal id, P6-S018); `parent_trade_id` (event trade id, else the orders row's); `signal_id`
  (`ev.signal_id or` the trades row's); `symbol` (`ev.symbol`); `strategy_name` (trades); `leg` (orders row's, else
  the literal "UNKNOWN", L33, L133); `order_type` (orders); `side` (`ev.side or None`); `intended_price`
  (`ev.expected_price or None`); `actual_price` (`ev.avg_fill_price or None`); `slippage_rs` (P6-S023); `slippage_pct`
  (`round(ev.slippage_pct, 4) if ev.slippage_pct else None`, L139); `qty` (orders `qty_requested`); `filled_qty`
  (`ev.filled_qty or None`); `is_partial` (`1 if (qty_req and ev.filled_qty and ev.filled_qty < qty_req) else 0`,
  L142); `status` (the literal "COMPLETE", L143); `order_timestamp` (orders `placed_at`); `fill_timestamp`
  (`ev.filled_at or None`); `tolerance_fraction_used` and `tolerance_source` (trades). The table's other columns get
  their DDL defaults: `retry_count` 0, `exchange_timestamp` NULL, `created_at` CURRENT_TIMESTAMP (core/schema.sql,
  TABLE 31). The return value of the insert is not read (L149).
  Check (P6 CHECK A): CONFIRMED — 20 keys at SR L127-148; core/schema.sql L1050-1077 (`retry_count` DEFAULT 0 L1067, `exchange_timestamp` L1071, `created_at` DEFAULT CURRENT_TIMESTAMP L1076); `_OEL_COLS` core/state_store.py L2531-2538 holds all 20.
- P6-S023 [FACT] `slip_rs = adverse_entry_slip(ev.side, intended, actual) if (intended and actual) else None`
  (SR L125-126), stored as `round(slip_rs, 4)` (L138). `adverse_entry_slip` returns `actual - intended` when
  `_is_long(side)` and `intended - actual` otherwise (L44-47), and `_is_long` is true for "LONG" or "BUY", case-folded,
  with `None` read as "" (L40-41). The monitor's `side` is the order's "BUY" or "SELL" (core/events.py L97), so for every
  leg, entry or exit, a positive `slippage_rs` means a worse fill for that order's own side (a BUY filled higher, a SELL
  filled lower), which matches the sign of the monitor's `slippage_pct` (broker/order_monitor.py L136-148) and the DDL
  comment "adverse = positive (paid worse)" (core/schema.sql, TABLE 31).
  Check (P6 CHECK A): CONFIRMED — SR L40-47, L125-126, L138; broker/order_monitor.py L136-148; core/schema.sql L1062. ("Case-folded" is `.upper()`.)
- P6-S024 [INTERPRETATION] Two figures lose information on the way: `ev.slippage_pct` of exactly 0.0 is stored as NULL
  (the test at SR L139 is truthiness), so a zero-slippage fill and a missing figure look the same in the table; and an
  `expected_price` or `avg_fill_price` of 0.0 makes `intended_price` or `actual_price` NULL (L123-124) and
  `slippage_rs` NULL (L125-126). `fill_timestamp` is the monitor's `now_ist()` at the poll that saw COMPLETE
  (broker/order_monitor.py L997, L1010), not an exchange time; `order_id` holds the internal id while `orders` is keyed
  by the broker id (P6-S018, P6-S019).
  Check (P6 CHECK A): CONFIRMED — INTERPRETATION; SR L123-126, L139; broker/order_monitor.py L997, L1010.

### 2.3 The quote read and the market-context row
- P6-S025 [FACT] After the execution-log insert, `_on_order_filled` calls `self._record_context(trade_id, order_id,
  ev.symbol, leg, actual)` (SR L150): the enriched trade id, the internal order id, the symbol, the enriched `leg`
  (NOT the "UNKNOWN" substitute; `None` when enrichment missed) and the fill price as `ltp`. `_record_context`
  (L154-182) sets the seven context values to `None` (L156) and, inside `try:` (L157), when the adapter is not `None` and
  has `get_quote_raw` (L158), calls `self._adapter.get_quote_raw([f"NSE:{symbol}"])` and takes `.get(f"NSE:{symbol}")`
  of the result or of `{}` (L159). The exchange prefix is the literal "NSE". From a truthy quote it reads `depth.buy[0]`
  `price` and `quantity` as bid and bid quantity, `depth.sell[0]` as ask and ask quantity (L161-166), `volume` or
  else `volume_traded` (L167), computes `spread_rs = ask - bid` and `spread_pct = spread_rs / bid * 100.0` only when
  bid and ask are truthy and `bid > 0` (L168-170), and replaces `ltp` with the quote's `last_price` only when `ltp` is
  `None` (L171-172). `except Exception: pass` (L173-174) swallows every failure of the quote block without a log.
  Check (P6 CHECK A): CONFIRMED — SR L150, L154-174.
- P6-S026 [FACT] A04's contract relied on (call site only): in Live, `get_quote_raw` takes a token from the rate
  limiter's "quote" bucket outside its try (broker/zerodha_adapter.py L1818, `_CATEGORY_MAP["get_quote"]` = "quote",
  L262), calls `self._kite.quote(*instrument_keys)` (L1820), raises the translated exception on failure (L1821-1824),
  resets the quote bucket's 429 attempts on success (L1825) and returns the raw dict or `{}` (L1826); in paper mode it
  returns `{}` (L1816-1817). The limiter's `acquire` raises `BrokerRateLimitError` (a `BrokerError`) on capacity or
  timeout and `RateLimitAbortedError` (a `TradingSystemError`) once shutdown is set (broker/rate_limiter.py L177-246;
  core/exceptions.py L243, L284); both subclass `Exception` (core/exceptions.py L30, L158), so the recorder's
  `except Exception` (SR L173) catches them, as it catches the translated broker errors.
  Check (P6 CHECK A): CONFIRMED — broker/zerodha_adapter.py L1816-1826, L262; broker/rate_limiter.py L177-246 (capacity raise L191, timeout raise L215, shutdown abort L239); core/exceptions.py L30, L158, L243, L284.
- P6-S027 [FACT] The market-context insert is outside the quote try: `self._store.insert_market_execution_context({...})`
  (SR L175-182) always runs once `_record_context` is reached, with `trade_id` (`or None`), `order_id`, `symbol`, `leg`,
  `captured_at` (`now_ist().isoformat()` at the time of the insert, L177), `ltp`, `bid_price`, `ask_price`, `spread_rs`
  and `spread_pct` (each rounded to 4 places when not `None`), `bid_qty`, `ask_qty` and `volume_traded`; the table's
  `recent_range_pct` is never supplied (core/state_store.py L2548-2552 lists it; SR L175-182 omits it). The return value
  is not read. A failed or rate-limited quote read therefore still writes a row, with NULL bid, ask, spread and volume
  and with `ltp` equal to the fill price.
  Check (P6 CHECK A): CONFIRMED — SR L175-182 sits after the quote `try`/`except` (L157-174); `_MEC_COLS` core/state_store.py L2548-2552 includes `recent_range_pct`, which SR never supplies. When the event's fill price was 0.0 and the quote read failed, `ltp` is NULL as well (consistent with "equal to the fill price", which is then `None`).
- P6-S028 [INTERPRETATION] The column named `ltp` holds the order's average fill price whenever the event carried one
  (SR L124, L150, L171), not a market last price; `captured_at` is the time the recorder's worker reached the insert,
  after any wait for a rate-limiter token, not the fill time.
  Check (P6 CHECK A): CONFIRMED — INTERPRETATION; SR L124, L150, L171-172, L177; the limiter wait is inside `acquire` (broker/rate_limiter.py L177-246).

### 2.4 The PositionClosed roll-up
- P6-S029 [FACT] `_on_position_closed(ev)` (SR L185-192), inside `try:` (L186): `t = self._fetch_trade(ev.trade_id)`
  (L187); `if not t: return` with no log (L188-189); otherwise
  `self._store.insert_trade_slippage_log(self.build_trade_slippage_row(t, self._bands))` (L190), whose return value is
  not read; `except Exception as exc:` logs WARNING "slippage_recorder: position-closed roll-up failed: %s"
  (L191-192). The only event field read is `trade_id`; `exit_price`, `realized_pnl`, `symbol` and `signal_id` of the
  event are not read.
  Check (P6 CHECK A): CONFIRMED — SR L185-192.
- P6-S030 [FACT] `_fetch_trade(trade_id)` (SR L288-299) returns `None` for an empty id (L289-290); otherwise it reads
  `fetch_one("SELECT trade_id, symbol, strategy, direction, qty_filled, created_at, entry_target_price,
  entry_actual_price, sl_initial, tgt_initial, exit_price, exit_reason, net_pnl FROM trades WHERE trade_id=?",
  (trade_id,))` and returns `dict(r)` or `None` (L291-297); `except Exception: return None` (L298-299). A failed trades
  read and a missing trade row therefore both end the roll-up silently (P6-S029).
  Check (P6 CHECK A): CONFIRMED — SR L288-299.
- P6-S031 [FACT] `build_trade_slippage_row(t, bands)` (SR L194-244) is a static method that reads only the trades-row
  dict and the bands (and `now_ist()` for one fallback). From the row: `side = direction or ""` (L197); `e_sig =
  entry_target_price`, `e_fill = entry_actual_price` (L198); `sl0 = sl_initial`, `tgt0 = tgt_initial` (L199); `exit_px =
  exit_price`, `exit_reason = exit_reason or ""` (L200); `net = net_pnl` (L201). It returns a dict of 25 keys (L223-244),
  all in the store's `_TSL_COLS` whitelist (core/state_store.py L2539-2547): `trade_id`; `trade_date` = the first 10
  characters of `created_at`, else today's IST date (L225); `symbol`; `strategy_name` = `strategy or "?"`; `side` =
  `side or "?"`; `qty` = `qty_filled`; `price_band` = `get_price_band(e_sig, bands)` when `e_sig` is truthy (L228); the
  entry, stop and target prices, fills, slippages and percentages; `planned_sl_distance`, `planned_rr`, `actual_rr`,
  `rr_damage_pct`; `trade_result`; and `exit_reason or None` (L243).
  Check (P6 CHECK A): CONFIRMED — SR L194-244; 25 keys, all in `_TSL_COLS` (core/state_store.py L2539-2547).

### 2.5 The arithmetic (sign conventions, price band, reward-to-risk damage)
- P6-S032 [FACT] Entry: `entry_slip = adverse_entry_slip(side, e_sig, e_fill)` when both are truthy (SR L203); with
  `side` the trade's "LONG" or "SHORT", this is `e_fill - e_sig` for LONG and `e_sig - e_fill` for SHORT (L44-47).
  `planned_dist = abs(e_sig - sl0)` when both are truthy (L204).
  Check (P6 CHECK A): CONFIRMED — SR L203-204, L44-47.
- P6-S033 [FACT] Exit: `sl_fill = exit_px` only when `exit_reason == "SL_HIT"` and `tgt_fill = exit_px` only when
  `exit_reason == "TGT_HIT"` (SR L205-206). `sl_slip = adverse_sl_slip(side, sl0, sl_fill)` = `sl0 - fill` for LONG and
  `fill - sl0` for SHORT (L50-54, L207), positive when the stop filled worse than `sl_initial`; `tgt_slip =
  favorable_tgt_slip(side, tgt0, tgt_fill)` = `fill - tgt0` for LONG and `tgt0 - fill` for SHORT (L57-61, L208),
  positive when the target filled better than `tgt_initial`. For every other `exit_reason` (for example "EOD_SQUAREOFF"
  from OP's exit-fill handler, OP L415-419; "MANUAL" from the reconciler's manual-close setter,
  core/state_store.py L1813-1815; "GTT_EXIT" from the GTT close, orders/cnc_gtt_monitor.py L506-528,
  core/state_store.py L2423-2435) the stop and target fill and slippage fields are NULL.
  Check (P6 CHECK A): CONFIRMED — SR L205-208, L50-61; OP L415-419 (`_LEG_TO_EXIT_REASON`); core/state_store.py L1813-1815 (`exit_reason = 'MANUAL'`); orders/cnc_gtt_monitor.py L506, L526, L528 pass `reason="GTT_EXIT"` to `mark_trade_closed_gtt` (core/state_store.py L2423-2435). The list is "for example"; orders/eod_squareoff.py L1729 also writes `exit_reason = 'EOD_EXIT_FAILED'` (another value that leaves the stop and target fields NULL).
- P6-S034 [FACT] Ratios: `planned_rr = abs(tgt0 - e_sig) / planned_dist` (SR L210-211); `actual_rr = move / risk` with
  `risk = abs(e_fill - sl0)` and `move = exit_px - e_fill` (LONG) or `e_fill - exit_px` (SHORT), only when `e_fill`,
  `sl0` and `exit_px` are truthy and `risk` is non-zero (L212-217). `trade_result` is "WIN" for `net > 0`, "LOSS" for
  `net < 0`, "BREAKEVEN" for 0, and `None` when `net_pnl` is NULL (L218). `_pct(rs, base)` = `round(rs / base * 100.0,
  4)` when `rs` is not `None` and `base` is truthy (L220-221), applied as entry slippage over `e_sig`, stop slippage over
  `sl0` and target slippage over `tgt0` (L231, L234, L237).
  Check (P6 CHECK A): CONFIRMED — SR L210-221, L231, L234, L237.
- P6-S035 [FACT] `calc_rr_damage_pct(entry_slip, sl_slip, tgt_slip, planned_dist)` (SR L64-73) returns `None` when the
  distance is falsy and otherwise `((entry or 0) + (sl or 0) - (tgt or 0)) / planned_dist * 100.0`; the roll-up rounds it
  to 4 places (L241-242). A positive value is the share of the planned stop distance lost to execution; a favourable
  target fill reduces it. This is the recorder's own formula, not one of A09's (A09's `calc_sl_price` and
  `calc_tgt_price` are not called in SR; grep of SR: no `price_math` import, SR L20-25).
  Check (P6 CHECK A): CONFIRMED — SR L64-73, L241-242; SR imports only core.events and core.time_authority (L24-25).
- P6-S036 [FACT] `get_price_band(price, bands)` (SR L76-92) returns `None` when `bands` is empty or `price` is `None`
  (L79-80); otherwise, in list order, a label ending in "+" matches `price >= float(label[:-1])` (L83-85) and any other
  label is split once on "-" into `lo` and `hi` and matches `float(lo) <= price < float(hi)` (L87-89); a label that
  raises `ValueError` or `AttributeError` is skipped (L90-91); no match returns `None` (L92). With the committed six
  labels (SYS L712-718): a price below 0 gives `None`; 0 to below 100 "0-100"; 100 to below 200 "100-200"; 200 to below
  300 "200-300"; 300 to below 500 "300-500"; 500 to below 1000 "500-1000"; 1000 and above "1000+"; a NaN price matches
  nothing (every comparison with NaN is false; INTERPRETATION, Python semantics). The first matching label wins, so
  overlapping labels resolve by list order.
  Check (P6 CHECK A): CONFIRMED — SR L76-92; SYS L712-718. The NaN remark is correctly marked as INTERPRETATION inside the statement.
- P6-S037 [INTERPRETATION] The roll-up's stop and target references are the trade's initial values: no runtime code
  rewrites `trades.sl_initial` or `trades.tgt_initial` after `create_trade` inserts them (git grep of both names in
  non-test runtime code: writes only in the INSERT, orders/order_manager.py L214-218, from OP L1004-1005). A stop moved
  later (breakeven, smart-target or structure trail; P3, P4) or a target recomputed from the actual fill (the fill-time
  `calc_tgt_price` calls, FH-36, cited only; the retry path's comment "Recompute the TGT the way the original placement
  did (preserve R:R from the actual fill)", OP L2711-2724, P2's) is not what `sl_slippage_*` and `tgt_slippage_*` compare
  with; the resting leg's own price is in `orders.price` or `orders.trigger_price`, which the roll-up does not read.
  Check (P6 CHECK A): CONFIRMED — INTERPRETATION. git grep of `sl_initial`/`tgt_initial` in non-test code: the only write is the INSERT of orders/order_manager.py L214-262 (columns L218, values L250) fed from OP L1004-1005; no `UPDATE trades` sets either column (git grep of every `UPDATE trades` in non-test code). OP L2711 holds the quoted comment.

### 2.6 The substituted-fill case (L1-048, P6 side)
- P6-S038 [FACT] On COMPLETE the monitor publishes `filled_qty = filled_qty if filled_qty > 0 else entry.qty` and
  `avg_fill_price = avg_price if avg_price > 0 else entry.expected_price` (broker/order_monitor.py L989-990,
  L1006-1007), with a missing broker average read as 0.0 (L765) and `slippage_pct` computed from the substituted price
  (L996, L136-148). `OrderFilled` has no field that marks a substitution (core/events.py L93-107).
  (The monitor's `final_qty`/`final_price` are passed at L1006-1007; `expected_price` unchanged at L1008.) For an order tracked
  with no price the monitor's `expected_price` is the LTP fetched at track time, or 0.0 when that fetch fails
  (broker/order_monitor.py L284-285, L318-338).
  Check (P6 CHECK A): CONFIRMED — broker/order_monitor.py L989-990, L996, L1006-1008, L765, L136-148, L284-285; core/events.py L93-107. Minor: `_ltp_expected_fallback` starts at L316 (def), not L318.
- P6-S039 [INTERPRETATION] (L1-048, P6 side) The recorder receives the substituted figures and cannot tell them: when the
  broker price was 0, `actual_price` equals `intended_price`, `slippage_rs` is 0.0 and `slippage_pct` NULL (P6-S024);
  when the expected price was also 0.0, both prices and `slippage_rs` are NULL; when the broker quantity was 0,
  `filled_qty` is the tracked quantity and `is_partial` is 0 unless that quantity is below `orders.qty_requested`. The
  recorder reads no broker status, quantity or price of its own besides the optional quote (P6-S025). The roll-up
  inherits the same figures through the trades row: OP passes the event's `avg_fill_price` and `filled_qty` to
  `record_entry_fill` (OP L2139-2144; orders/order_manager.py L412-420 writes `entry_actual_price`, `entry_time`,
  `qty_filled`) and the exit event's `avg_fill_price` to `close_trade` as `exit_price` (OP L2340, L2370-2378; P4-S096).
  Check (P6 CHECK A): CONFIRMED — INTERPRETATION; SR L123-126, L139-142; OP L2139-2144; orders/order_manager.py L412-420; OP L2340, L2370-2378.

## 3. The shadow tracker

### 3.1 Subscriptions, dispatch and the `enabled` flag
- P6-S040 [FACT] Both handlers are synchronous subscribers (ST L194-195; P6-S004), so each runs on the thread of the
  publisher's `publish` call, after the bus has submitted the asynchronous subscribers (core/events.py L317-327). An
  exception escaping either handler is logged ERROR by the bus "Subscriber %s failed for event %s(id=%s): %r", collected,
  and raised to the publisher as one `EventDispatchError` after every synchronous subscriber ran (L321-345). In Live the
  tracker is the only synchronous subscriber of `PositionClosed` and of `EodSquareoffComplete` (the adapter's
  `PositionClosed` subscription exists only in paper mode, broker/zerodha_adapter.py L476-477; git grep of `.subscribe(`
  in non-test code lists no other subscriber of either type). Where each publisher catches that error: section 4.
  Check (P6 CHECK A): CONFIRMED — ST L194-195; core/events.py L317-345; broker/zerodha_adapter.py L476-477 (paper only); git grep of `.subscribe(` in non-test code finds no other subscriber of either type.
- P6-S041 [FACT] What `enabled` does (ST L147 stores it): `is_tracking` returns False without taking the lock
  (L213-214); `on_tick` returns before resolving the symbol (L228-229); `_on_position_closed` returns before any read
  (L273-274); `_on_eod_complete` returns before the date test (L426-427). `__init__` (P6-S004), `set_instrument_cache`
  (L199-201), `_now` and `_today_ist` do not test it, and the private methods `_start_simulated_inning`, `_close_inning`,
  `_compute_sl_tgt` and `_send_alert` do not test it either; they are reached only from the four guarded entry points
  (P6-S013). The docstring's "enabled=False: all public methods are no-ops" (ST L34, SH13) is met by the four entry
  points; the constructor's EOD-log read and subscriptions still run.
  Check (P6 CHECK A): CONFIRMED — ST L147, L213-214, L228-229, L273-274, L426-427, L34.

### 3.2 The PositionClosed path (inning 1)
- P6-S042 [FACT] Event fields read: `trade_id` and `exit_price` (ST L276-277); `symbol`, `signal_id`, `realized_pnl`
  and `source_module` are not read. Store read, outside any try: `self._store.fetch_all("SELECT * FROM trades WHERE
  trade_id = ?", (trade_id,))` (L280-283; core/state_store.py L576-586). No row: ERROR "trade_id=%s not found in DB for
  PositionClosed" and return (L284-289).
  (corrected at check: P6 CHECK A, P6-S042)
  Check (P6 CHECK A): CORRECTED — Reference only: `fetch_all` is core/state_store.py L576-586 (its last line `cur.close()` is L586). Facts and label stand: ST L276-289.
  Draft wording:
  > - P6-S042 [FACT] Event fields read: `trade_id` and `exit_price` (ST L276-277); `symbol`, `signal_id`, `realized_pnl`
  > and `source_module` are not read. Store read, outside any try: `self._store.fetch_all("SELECT * FROM trades WHERE
  > trade_id = ?", (trade_id,))` (L280-283; core/state_store.py L576-585). No row: ERROR "trade_id=%s not found in DB for
  > PositionClosed" and return (L284-289).
- P6-S043 [FACT] From the trade row (`rows[0]`, L291): `direction` (L292); `entry_actual_price` and `entry_target_price`
  (L296-297), with ERROR and return when both are falsy (L298-303) and `entry_price = float(entry_actual)` if truthy,
  else `float(entry_target)` (L304); `sl_initial` and `tgt_initial` (L306-307), with ERROR and return when either is
  `None` (L308-314), then `float` of each (L315-316); `strategy` when the row has that key, else "" (L320-326);
  `exit_reason or "EOD"` (L347), mapped by `{"SL_HIT": "SL", "TGT_HIT": "TGT", "EOD": "EOD"}` with default "EOD"
  (L350-355); `entry_time or created_at` parsed by `_parse_ts` (L358-359); `exit_time` parsed, or, when empty,
  `self._now().replace(tzinfo=None)` (L360-361); `symbol` (L371, L409 uses `trade["strategy"]`). The DDL makes
  `sl_initial`, `tgt_initial`, `entry_target_price`, `direction`, `symbol` and `strategy` NOT NULL (core/schema.sql,
  `trades` table), so the `None` test at L308 cannot fire for a stored row; a 0.0 value passes it.
  Check (P6 CHECK A): CONFIRMED — ST L291-361, L371, L409; core/schema.sql L122-124, L130, L132-133 (NOT NULL).
- P6-S044 [FACT] Inning 1's figures: `entry_price` as P6-S043; `sl_price = sl_initial`; `tgt_price` = `tgt_initial` from
  the row, or, only when a strategy dict is wired and holds the trade's strategy with `tgt_method == "RISK_REWARD"`, A09's
  `calc_tgt_price(direction=direction, entry_price=entry_price, sl_price=sl_initial,
  rr_ratio=float(strategy.tgt_risk_reward))` (L327-341; on the committed wiring `self._strategies` is `None`, P6-S003,
  so L346 applies); `exit_price` = the EVENT's `exit_price` (L277, L377), not `trades.exit_price`; `exit_reason` as
  mapped; `duration_sec = max(0, int((exit_ts - entry_ts).total_seconds()))` (L363); `pnl_per_share, pnl_pct =
  _calc_pnl(direction, entry_price, exit_price)` (L366); `is_real=True` (L383).
  Check (P6 CHECK A): CONFIRMED — ST L327-346, L363, L366, L377, L383.
- P6-S045 [FACT] `_calc_pnl(direction, entry, exit_p)` (ST L803-810): `exit_p - entry` for "LONG", `entry - exit_p` for
  anything else, and `pnl_pct = pnl_per_share / entry * 100.0` when `entry` is truthy, else 0.0. `_parse_ts(ts_str)`
  (L864-881) returns `now_ist()` without tzinfo for an empty string or on `ValueError`/`TypeError` (silently, no log);
  otherwise `datetime.fromisoformat`, converted to IST when aware, with tzinfo removed. `_make_naive(now, ts)`
  (L884-896) converts an aware `ts` to IST and strips tzinfo, and returns a naive `ts` unchanged.
  Check (P6 CHECK A): CONFIRMED — ST L803-810, L864-881, L884-896.
- P6-S046 [FACT] Persist and alert: `self._store.insert_inning(inning1)` inside `try:`; on any exception ERROR "failed to
  insert inning 1 for trade_id=%s: %s" and return, so no alert and no cascade follow (L387-394). `insert_inning`
  (core/state_store.py L2796-2834) runs one `INSERT INTO innings` of all 15 fields in a `BEGIN IMMEDIATE` transaction
  (core/state_store.py L505-543), writing `entry_ts` and `exit_ts` by `isoformat()` and `is_real` as 1/0; its docstring says it "Raises
  sqlite3.IntegrityError on UNIQUE(trade_id, inning_number) violation" (L2803-2805; DDL `UNIQUE(trade_id,
  inning_number)` and `FOREIGN KEY (trade_id) REFERENCES trades(trade_id)`, core/schema.sql TABLE 16). With
  `alert_per_inning` true, `_send_alert(inning1)` follows (L397-398).
  Check (P6 CHECK A): CONFIRMED — ST L387-398; core/state_store.py L2796-2834 (isoformat at L2823 and L2827; `1 if inning.is_real else 0` L2832), L505-543; core/schema.sql L761-762.
- P6-S047 [FACT] Cascade to inning 2 (L401-413) only when all four hold, tested in this order: the mapped reason is "SL"
  or "TGT"; `1 < self._max_innings`; `not self._eod_fired` (read without the lock); and
  `self._market_windows.is_market_open(self._now())` (core/market_windows.py L132-141: not a trading holiday and the
  time within the effective open and close of the day). Then `_start_simulated_inning(prev_inning=inning1,
  strategy_name=trade["strategy"], trade_entry=entry_price, trade_sl=sl_initial, trade_tgt=tgt_initial)`.
  Check (P6 CHECK A): CONFIRMED — ST L401-413; core/market_windows.py L132-141.
- P6-S048 [INTERPRETATION] A repeated `PositionClosed` for a trade that already has inning 1 cannot add a second inning
  1: the INSERT violates the UNIQUE constraint, the error is logged and the handler returns (P6-S046). The handler has
  no other idempotence check. The only exceptions that leave the handler (and reach the publisher as
  `EventDispatchError`, P6-S040) are those raised outside its try blocks: the trades read (L280-283), the row and float
  conversions (L292-316), an exception of another class than `ValueError` and `TypeError` from `_parse_ts` (it catches
  only those, L880; for example an `OverflowError` from `astimezone`, L877, Python semantics), the timestamp subtraction (L363, both naive by P6-S045),
  `is_market_open` (L405) and the parts of `_start_simulated_inning` outside its try (P6-S055).
  (corrected at check: P6 CHECK A, P6-S048)
  Check (P6 CHECK A): CORRECTED — INTERPRETATION stands, one item corrected: "`_parse_ts` cannot raise" is too strong and contradicts P6-S123. `_parse_ts` catches only `ValueError` and `TypeError` (ST L880); an exception of another class from L874-879 (for example an `OverflowError` from `astimezone`, L877, Python semantics) would escape the handler like the other unguarded steps. The rest of the list (ST L280-283, L292-316, L363, L405, and `_start_simulated_inning` outside its try) is right.
  Resolution (Round 6 record, section 3, S048): UPHELD; Claude adds that `astimezone` (ST L877) can raise OverflowError
  for a timestamp near year 1 (standard library check), so "cannot raise" is too strong. INTERPRETATION.
  Draft wording:
  > - P6-S048 [INTERPRETATION] A repeated `PositionClosed` for a trade that already has inning 1 cannot add a second inning
  > 1: the INSERT violates the UNIQUE constraint, the error is logged and the handler returns (P6-S046). The handler has
  > no other idempotence check. The only exceptions that leave the handler (and reach the publisher as
  > `EventDispatchError`, P6-S040) are those raised outside its try blocks: the trades read (L280-283), the row and float
  > conversions (L292-316), `_parse_ts` cannot raise, the timestamp subtraction (L363, both naive by P6-S045),
  > `is_market_open` (L405) and the parts of `_start_simulated_inning` outside its try (P6-S055).

### 3.3 Ticks, the hit test and the price used (L1-057, P6 side)
- P6-S049 [FACT] `on_tick(tick)` (ST L221-265): returns when disabled (L228-229) or when no instrument cache is set
  (L232-234, silently); resolves `cache.get_by_token(tick["instrument_token"]).symbol` inside `try:` and, on any
  exception, logs WARNING "shadow_tracker.on_tick: unknown instrument_token=%s" and returns (L235-243); then, outside any
  try, `ltp = float(tick["last_price"])` (L245), `bid = float(tick.get("bid", 0.0) or 0.0)` and the same for `ask`
  (L248-249). Under `self._lock` it stores `self._last_price[symbol] = ltp` and copies the active innings whose symbol
  matches (L252-259); outside the lock it calls `_check_hit(ing, ltp, bid=bid, ask=ask)` for each and, on a hit,
  `self._close_inning(ing, ltp, hit)` (L262-265). The close price is the tick's `last_price` even when the stop was
  detected on the bid or ask.
  Check (P6 CHECK A): CONFIRMED — ST L221-265.
- P6-S050 [FACT] `_check_hit` (ST L768-800): for `direction == "LONG"`, `sl_ref = bid if bid > 0.0 else ltp`; "SL" when
  `sl_ref <= sl_price`, else "TGT" when `ltp >= tgt_price` (L788-793); for any other direction (treated as SHORT),
  `sl_ref = ask if ask > 0.0 else ltp`; "SL" when `sl_ref >= sl_price`, else "TGT" when `ltp <= tgt_price` (L794-799);
  else `None` (L800). The stop is tested first, so a tick that satisfies both returns "SL"; equality counts as a hit.
  Check (P6 CHECK A): CONFIRMED — ST L768-800.
- P6-S051 [FACT; INTERPRETATION] (L1-057) The bid and ask come from the feed's parser, which sets both to 0.0 unless the raw tick has a
  `depth` with buy or sell levels (data/live_feed.py L283-300). The feed subscribes every token in `KiteTicker.MODE_LTP`
  (data/live_feed.py L191) and sets MODE_LTP again on reconnect (L353); its `set_mode` wrapper (L206-209) has no non-test
  caller (git grep of `set_mode(` in non-test code: data/live_feed.py L191, L206, L209, L353; it also matches
  core/effect_telemetry.py L123 and main.py L2585, a different function, `effect_telemetry.set_mode`). A05 LF-12 records that
  an LTP-mode tick carries no depth (A05's statement; the SDK's payload is outside A11). So, in Live, the tracker's bid
  and ask are 0.0 (INTERPRETATION, resting on A05 LF-12; the code facts above are FACT) and `_check_hit` tests the stop on the LTP for both directions (the "falls back to LTP" branch,
  ST L789, L795, documented at L781-782).
  (corrected at check: P6 CHECK A, P6-S051)
  Check (P6 CHECK A): CORRECTED — Two corrections, conclusion unchanged. (1) Search report: git grep of `set_mode(` in non-test code also matches core/effect_telemetry.py L123 (`def set_mode(is_paper)`) and main.py L2585 (`effect_telemetry.set_mode(is_paper)`), a different function; `LiveFeedManager.set_mode` (data/live_feed.py L206-209) still has no non-test caller. (2) Label: the code facts (data/live_feed.py L191, L283-300, L353; ST L248-249, L789, L795) are FACT; the conclusion "in Live, the tracker's bid and ask are 0.0" rests on A05 LF-12's statement about the SDK's LTP-mode payload, which the A11 code does not show, so it is INTERPRETATION (resting on A05 LF-12).
  Draft wording:
  > - P6-S051 [FACT] (L1-057) The bid and ask come from the feed's parser, which sets both to 0.0 unless the raw tick has a
  > `depth` with buy or sell levels (data/live_feed.py L283-300). The feed subscribes every token in `KiteTicker.MODE_LTP`
  > (data/live_feed.py L191) and sets MODE_LTP again on reconnect (L353); its `set_mode` wrapper (L206-209) has no non-test
  > caller (git grep of `set_mode(` in non-test code: data/live_feed.py L191, L206, L209, L353 only). A05 LF-12 records that
  > an LTP-mode tick carries no depth (A05's statement; the SDK's payload is outside A11). So, in Live, the tracker's bid
  > and ask are 0.0 and `_check_hit` tests the stop on the LTP for both directions (the "falls back to LTP" branch,
  > ST L789, L795, documented at L781-782).
- P6-S052 [INTERPRETATION] Which tokens produce ticks at all is outside the tracker: the only non-test caller of
  `LiveFeedManager.subscribe` is OP's exit-retry path (OP L3404, P2's; git grep of `live_feed.subscribe(` and
  `.subscribe([`), and the committed comment says no token was ever subscribed in production (SYS L494-497,
  HISTORICAL). Even with `enabled` true, a simulated inning on a symbol that no other path subscribed would receive no
  tick, so it could close only at EOD, at its entry price (P6-S061); whether ticks flowed in production is UNKNOWN /
  NOT ESTABLISHED.
  Check (P6 CHECK A): CONFIRMED — INTERPRETATION; OP L3404 is the only non-test `LiveFeedManager.subscribe` call (git grep); SYS L494-497 HISTORICAL; UNKNOWN for production is right. Note: OP also registers its own feed callback at OP L3408 on that path.

### 3.4 Inning start (innings 2 onwards)
- P6-S053 [FACT] `_start_simulated_inning(prev_inning, strategy_name, trade_entry, trade_sl, trade_tgt)` (ST L465-532)
  first calls `self._fx_inning.inc()` (L481), then takes `entry_price = prev_inning.exit_price` (L482), `entry_ts =
  prev_inning.exit_ts or self._now()` (L483), the direction (L484) and `inning_number = prev_inning.inning_number + 1`
  (L485). For inning 2 the entry is the `PositionClosed` event's exit price (P6-S044); for inning 3 it is always the tick LTP
  at which inning 2 closed, never an EOD price, because a cascade needs reason "SL" or "TGT" (ST L605) and the EOD path
  closes with "EOD" (ST L449) (P6-S056).
  (corrected at check: P6 CHECK A, P6-S053)
  Check (P6 CHECK A): CORRECTED — ST L481-485 confirmed; one fact corrected: inning 3's entry is always the tick LTP at which inning 2 closed, never an EOD price, because a cascade needs reason "SL" or "TGT" (ST L605) and the EOD path closes with "EOD" (ST L449), which never cascades (as P6-S060 and P6-S123 themselves say). FACT.
  Draft wording:
  > - P6-S053 [FACT] `_start_simulated_inning(prev_inning, strategy_name, trade_entry, trade_sl, trade_tgt)` (ST L465-532)
  > first calls `self._fx_inning.inc()` (L481), then takes `entry_price = prev_inning.exit_price` (L482), `entry_ts =
  > prev_inning.exit_ts or self._now()` (L483), the direction (L484) and `inning_number = prev_inning.inning_number + 1`
  > (L485). For inning 2 the entry is the `PositionClosed` event's exit price (P6-S044); for inning 3 it is the tick LTP or
  > EOD price at which inning 2 closed (P6-S056).
- P6-S054 [FACT] It derives `sl_price, tgt_price = self._compute_sl_tgt(entry_price=..., direction=...,
  strategy_name=..., trade_entry=..., trade_sl=..., trade_tgt=...)` (L488-495; P6-S065) and builds an `Inning` with
  `is_real=False` and the exit fields `None` (L497-513).
  Check (P6 CHECK A): CONFIRMED — ST L488-513.
- P6-S055 [FACT] `self._store.insert_inning(new_inning)` runs inside `try:`; on any exception it logs ERROR "failed to
  insert inning %d for trade_id=%s: %s" and returns, so the inning is not registered (L516-523). On success it registers
  the inning under the lock as `self._active_innings[prev_inning.trade_id] = new_inning`, keyed by trade id, replacing
  any entry for that trade (L526-527), and logs INFO "started inning %d for %s entry=%.2f sl=%.2f tgt=%.2f" (L529-532).
  Outside the try are the counter increment, `_compute_sl_tgt`, the `Inning` construction and the registration. The
  method does not test the market hours, the EOD flag or `max_innings`; its two callers do (P6-S047, P6-S059).
  Check (P6 CHECK A): CONFIRMED — ST L516-532; the callers' tests at L401-406 and L604-609.

### 3.5 Inning close
- P6-S056 [FACT] `_close_inning(inning, exit_price, exit_reason)` (ST L534-644) takes `now = self._now()` (aware IST) and
  `now_naive` (L543-544); `pnl_per_share, pnl_pct = _calc_pnl(inning.direction, inning.entry_price, exit_price)`
  (L546); `duration_sec = max(0, int((now_naive - _make_naive(now_naive, entry_ts)).total_seconds()))`, with `entry_ts`
  replaced by `now_naive` if `None` (L548-551); and `exit_ts_str = now.isoformat()` (L553). The exit time written is
  the time of the close call, not a tick or exchange time. Callers pass the tick LTP (L265), or the EOD price (L449).
  Check (P6 CHECK A): CONFIRMED — ST L543-553, L265, L449.
- P6-S057 [FACT] Under `self._lock` (L560) it calls `self._store.update_inning_close(trade_id=inning.trade_id,
  inning_number=inning.inning_number, exit_price=..., exit_ts=exit_ts_str, exit_reason=..., duration_sec=...,
  pnl_pct=..., pnl_per_share=...)` inside `try:` (L561-571); on any exception it logs ERROR
  "SHADOW_INNING_CLOSE_DB_FAILED: leaving inning in active set for reconciler recovery ..." and returns without removing
  the inning and without cascading (L572-579); on success it removes the inning, `self._active_innings.pop(trade_id,
  None)` (L580). `update_inning_close` runs `UPDATE innings SET exit_price=?, exit_ts=?, exit_reason=?, duration_sec=?,
  pnl_pct=?, pnl_per_share=? WHERE trade_id = ? AND inning_number = ?` in one transaction (core/state_store.py
  L2836-2870): no predicate on the row's exit state and no row-count check, and the method returns `None`.
  Check (P6 CHECK A): CONFIRMED — ST L560-580; core/state_store.py L2836-2870 (`WHERE trade_id = ? AND inning_number = ?`, L2863; no rowcount read; returns None).
- P6-S058 [INTERPRETATION] The "reconciler recovery" that the log text and the H-13 comment name (ST L556-559, L574-575)
  has no counterpart in code: no non-test code outside ST reads or updates `innings` for recovery (git grep of `innings`
  in non-test code: the store's helpers, reports/daily_report.py L127, ops_dashboard/backend/readers/db_reader.py L956,
  L1541, scripts/backup_restore_drill.py L58, and comments in orders/order_reconciler.py L2387-2388). An inning whose
  close failed stays in memory and is retried only if a later tick hits again, or at EOD (P6-S062).
  Check (P6 CHECK A): CONFIRMED — INTERPRETATION. git grep -w `innings` in non-test, non-doc files also lists core/migrations.py L41, L118 (rebuild list), core/schema.sql, ops_dashboard/backend/api/analytics.py L160 (passes the db_reader count on) and reports/daily_report.py L80, L201, L644 (report use); none reads or updates innings for recovery, so the conclusion stands. orders/order_reconciler.py L2385-2388 is a docstring that names "an inning".
- P6-S059 [FACT] After a successful close it logs INFO (L582-586), builds `closed_inning` with `exit_ts=now` (aware)
  by `dc_replace` (L589-597), sends the alert when `alert_per_inning` (L600-601), and cascades when the reason is "SL" or
  "TGT", `inning.inning_number < self._max_innings`, `not self._eod_fired` (unlocked read) and the market is open
  (L604-609): it reads `fetch_all("SELECT strategy, entry_actual_price, entry_target_price, sl_initial, tgt_initial FROM
  trades WHERE trade_id = ?")` outside any try (L611-615), takes `trade_entry` = `entry_actual_price`, else
  `entry_target_price`, else `None` (L618-622), logs ERROR and does not cascade when the entry, `sl_initial` or
  `tgt_initial` is `None` (L623-630), and otherwise calls `_start_simulated_inning(prev_inning=closed_inning,
  strategy_name=t["strategy"], trade_entry=..., trade_sl=float(sl_raw), trade_tgt=float(tgt_raw))` (L631-638); no row:
  ERROR (L639-644).
  Check (P6 CHECK A): CONFIRMED — ST L582-644.
- P6-S060 [INTERPRETATION] A failure of the cascade's trades read (L611-615) leaves `_close_inning` after the update and
  the removal: the inning is closed in the table and in memory, the next inning is not started, and the exception goes
  to the caller: from `on_tick` through the dispatcher to the feed's handler, which logs CRITICAL (P6-S006). From
  `_on_eod_complete` no cascade is attempted (reason "EOD").
  Check (P6 CHECK A): CONFIRMED — INTERPRETATION; ST L604-615; data/live_feed.py L605-618.

### 3.6 The EOD completion
- P6-S061 [FACT] `_on_eod_complete(event)` (ST L415-461) reads no field of the event (not `fired_date`). It returns when
  disabled (L426-427); computes `today_iso = self._today_ist()` (L429) and returns with INFO "EOD already fired today
  (%s), skipping" when `_eod_fired_date == today_iso` (L430-435); under the lock sets `_eod_fired = True`,
  `_eod_fired_date = today_iso` and copies the active innings (L437-442); for each copy reads, under the lock, `ltp =
  self._last_price.get(ing.symbol, ing.entry_price)` and calls `self._close_inning(ing, ltp, "EOD")` (L445-450); then
  clears `_active_innings` under the lock (L455-456) and logs INFO with the count (L458-461). With no tick for the symbol
  the close price is the inning's own entry price, so `pnl_per_share` and `pnl_pct` are 0.0 (P6-S045).
  Check (P6 CHECK A): CONFIRMED — ST L415-461.
- P6-S062 [INTERPRETATION] A failed EOD update (P6-S057) leaves that inning's row open in the table, and the clear at
  L455-456 then removes it from memory, so this process never closes it (the FIX-023 comment at L452-454 accepts this).
  An exception escaping `_close_inning` (only its arithmetic is outside a try when the reason is "EOD") would leave the
  loop before the clear, reach the EOD publisher as `EventDispatchError` (P6-S040; caught there, section 4), and leave
  the remaining innings in memory with `_eod_fired` already true; a second event the same day is skipped by the date
  test (L430).
  Check (P6 CHECK A): CONFIRMED — INTERPRETATION; ST L437-456, L543-553. Minor: besides the arithmetic, `self._now()` (L543), the INFO log and `dc_replace` (L589-597) are also outside a try on the EOD route; the conclusion is unchanged.
- P6-S063 [FACT] `_eod_fired` is assigned only at ST L164 (False), L185 and L440 (True); nothing resets it. The cascade
  tests read `_eod_fired` with no date comparison (L404, L607); only the duplicate-event test compares
  `_eod_fired_date` with today (L430).
  Check (P6 CHECK A): CONFIRMED — grep of ST: `_eod_fired` assigned only at L164, L185, L440; read at L404, L607; `_eod_fired_date` compared only at L430.
- P6-S064 [INTERPRETATION] In a process that stays up past midnight after an EOD, `_eod_fired` stays true, so no inning 2
  or 3 is started on any later day of that process, while a new day's `EodSquareoffComplete` is still handled (its date
  differs). Whether a Live process ever spans two trading days is A01's (service window) and is not established here.
  Check (P6 CHECK A): CONFIRMED — INTERPRETATION; ST L404, L430, L440, L607.

### 3.7 The stop and target derivation (L1-010 and L1-082, P6 side)
- P6-S065 [FACT] `_compute_sl_tgt` (ST L648-685): when `self._strategies` is truthy and holds `strategy_name`, it returns
  `_derive_sl_tgt_from_strategy(entry_price, direction, strategy)` (L666-668). Otherwise it uses the trade's effective
  percentages: `sl_pct = abs(trade_entry - trade_sl) / trade_entry` and `tgt_pct = abs(trade_tgt - trade_entry) /
  trade_entry` when `trade_entry` is truthy and positive, else the literals 0.01 and 0.02 (L671-676); then for "LONG"
  `sl = entry * (1 - sl_pct)`, `tgt = entry * (1 + tgt_pct)` and for any other direction `sl = entry * (1 + sl_pct)`,
  `tgt = entry * (1 - tgt_pct)` (L678-685). No tick rounding, band clamp or A09 call is made on this path.
  Check (P6 CHECK A): CONFIRMED — ST L648-685.
- P6-S066 [FACT] (L1-010, P6 side) On the committed wiring no strategy dict reaches the tracker: main.py passes no
  `strategies` (L2946-2958), the parameter defaults to `None` (ST L128) and is stored as `None` (L144), and main.py
  L2946 is the only non-test construction (git grep of `ShadowTracker(`). So the strategy-derived reads are dead on that
  wiring: the inning-1 test at L327 is false and the row's `tgt_initial` is used (L346); the strategy test at L666 is
  false and the effective-percentage fallback is used (L670-685). The strategy fields named at those sites
  (`tgt_method`, `tgt_risk_reward` at L329, L334; `sl_method`, `sl_pct`, `sl_min_pct`, `sl_max_pct`, `tgt_method`,
  `tgt_pct`, `tgt_risk_reward` at L825-855) are read by no A11 reader on the committed wiring.
  Check (P6 CHECK A): CONFIRMED — git grep of `ShadowTracker(` in non-test code: main.py L2946 only; ST L128, L144, L327, L346, L666, L670-685, L825-855.
- P6-S067 [FACT] `_derive_sl_tgt_from_strategy(entry_price, direction, strategy)` (ST L813-861), unreachable as P6-S066:
  maps `sl_method` "ATR" to "FIXED_PCT" (L825-827); for "FIXED_PCT" calls A09's `calc_sl_price(direction, entry_price,
  float(strategy.sl_pct))` (L829-830), else `sl = entry_price` (L831-832); clamps the stop distance into
  `[sl_min_pct, sl_max_pct]` of the entry (L835-841); maps `tgt_method` "ATR" to "FIXED_PCT" (L844-846); "FIXED_PCT"
  gives `entry * (1 ± tgt_pct)` (L848-853), "RISK_REWARD" calls A09's `calc_tgt_price(direction, entry_price, sl,
  float(strategy.tgt_risk_reward))` (L854-855), and any other method gives twice the stop distance (L856-859). The
  docstrings name the type `StrategySchema` (ST L113, L660); the strategies model is `StrategyConfig`
  (strategies/schema.py L42), which declares these fields (L85-95). A09's formulas are not re-audited here.
  Check (P6 CHECK A): CONFIRMED — ST L813-861, L113, L660; strategies/schema.py L42 (`StrategyConfig`), fields L85-95.
- P6-S068 [FACT] (L1-082, P6 side) The tracker's stop and target come from two places: the FIXED_PCT/RISK_REWARD copy in
  `_derive_sl_tgt_from_strategy` (above) and the effective-percentage fallback in `_compute_sl_tgt` (P6-S065), plus the
  inning-1 `calc_tgt_price` recalculation (P6-S044). On the committed wiring only the fallback is reachable, and only
  when `enabled` is true; with the committed `enabled: false` none of them runs (P6-S013).
  Check (P6 CHECK A): CONFIRMED — ST L327-341, L648-685, L813-861; P6-S013.

### 3.8 Alerts and effect telemetry
- P6-S069 [FACT] `_send_alert(inning)` (ST L689-747) returns when `self._notifier` is `None` (L691-692); otherwise, inside
  `try:`, it picks the label and emoji from the exit reason (L694-700), reads `fetch_all("SELECT qty_filled FROM trades
  WHERE trade_id = ?")` inside a nested try that sets the total to `None` on failure (L703-713), formats the title
  `f"[{self._mode}] {emoji} {reason} — {inning.symbol}"` and a body with exit price, direction, P&L and inning number
  (L715-736), and calls A14's `self._notifier.send(severity="INFO", title=title, body=body,
  source_module="shadow_tracker")` (L737-742); `except Exception` logs ERROR "alert failed for inning %d %s: %s"
  (L743-747). The send runs on the caller's thread: the publisher's (inning 1, P6-S040) or the feed consumer's (tick
  closes) or the EOD publisher's (EOD closes).
  Check (P6 CHECK A): CONFIRMED — ST L689-747.
- P6-S070 [FACT] Effect telemetry (A15's; call and consequence only): `_effect_handle("shadow_tracker")` at
  construction registers the name as constructed (ST L138; core/effect_telemetry.py L102-114), and `self._fx_inning.inc()`
  adds 1 to an in-memory counter at every simulated-inning start, before the row write (ST L481;
  core/effect_telemetry.py L84-87, "Cannot raise"). It changes no trading state. The registry entry
  (config/expected_managers.yaml L205-211) declares the tracker "expected-dormant" with the texts "ctor: main.py:2524",
  "effect_point: orders/shadow_tracker.py:461 _start_simulated_inning" and "shadow.enabled=false (yaml:402)"; at the
  baseline the construction is main.py L2946, the method starts at ST L465 with the increment at L481, and the key is
  SYS L504 (intent-source line numbers that do not match the baseline).
  Check (P6 CHECK A): CONFIRMED — ST L138, L481; core/effect_telemetry.py L84-87, L102-114; config/expected_managers.yaml L205-211 (texts quoted exactly).

### 3.9 Time and market-hours reads
- P6-S071 [FACT] `_now()` returns `time_authority.now_ist()` when the injected object has that attribute, else the module
  function (ST L751-755); with the module injected (P6-S003) it is `datetime.now(tz=IST)` (core/time_authority.py
  L94-99). `_today_ist()` likewise returns `today_ist()`, "YYYY-MM-DD" (ST L757-761; core/time_authority.py L107-109).
  The market-hours read is `self._market_windows.is_market_open(self._now())`, only in the two cascade tests (L405, L608).
  `_parse_ts` falls back to `now_ist()` (L871-872, L880-881).
  Check (P6 CHECK A): CONFIRMED — ST L751-761, L405, L608, L871-872, L880-881; core/time_authority.py L94-99, L107-109.
- P6-S072 [INTERPRETATION] The `exit_ts` text differs by path: inning 1's is the naive value from `_parse_ts` or
  `_now().replace(tzinfo=None)` written by `isoformat()` (no offset; P6-S043, P6-S046), while every later close writes
  `now.isoformat()` of an aware time (with "+05:30"; P6-S056), and inning 3's `entry_ts` is that aware time (P6-S059).
  The date prefix is the same, so `get_innings_for_date`'s `substr(entry_ts, 1, 10)` filter (core/state_store.py
  L2889-2904) is unaffected.
  Check (P6 CHECK A): CONFIRMED — INTERPRETATION; ST L361, L553, L589-597, L483; core/state_store.py L2823, L2827, L2889-2904.

## 4. Events: publishers reaching these handlers, thread and dispatch mode (G26)

Search: git grep of `OrderFilled(`, `PositionClosed(` and `EodSquareoffComplete(` and of every mention of the three class
names in non-test `.py` files (D-07 exclusions applied); constructions found only at the lines below, plus the
docstring example at core/events.py L251. The publishers' own logic is their owners' (pointers only).

- P6-S073 [FACT] `OrderFilled`, Live: one publisher, `OrderMonitor._handle_complete` (broker/order_monitor.py
  L981-1020, publish L999-1012; A04's), called from `_process_order` on a COMPLETE status (L777), from `_poll_cycle`
  (L624), from `_poll_loop` (L594-600), on the daemon thread "order-monitor" (L508-512). It reaches
  `SlippageRecorder._on_order_filled` asynchronously (SR L113; P6-S015) and, synchronously, OP's handler (OP L693; A10's,
  P1's and P4's). The publish in `_handle_complete` is not wrapped in a try; an `EventDispatchError` from a synchronous
  subscriber reaches `_poll_cycle`'s `except Exception` (L625-630). The recorder's job is already submitted by then
  (core/events.py L317-319), so nothing of the recorder's depends on that outcome.
  Check (P6 CHECK A): CONFIRMED — broker/order_monitor.py L981-1020, L777, L624-630, L594-600, L508-512 (only caller chain of `_handle_complete`, grep of the file); OP L693.
- P6-S074 [FACT] `OrderFilled`, paper only: `broker/zerodha_adapter.py` L2393-2406 (the paper fill synthesiser; A04's).
  Paper mode is out of scope (Document 08, section 2); not traced.
  Check (P6 CHECK A): CONFIRMED — broker/zerodha_adapter.py L2393-2406 (paper synthesiser); paper out of scope.
- P6-S075 [FACT] `PositionClosed`, publisher 1: `OrderPlacer._handle_exit_fill` (OP L2275), publish at OP L2472-2480
  inside `try:` with `except Exception` logging `log_exception` and ERROR "order_placer.publish_position_closed_failed"
  (L2481-2486); fields `source_module="order_placer"`, `symbol`, `trade_id`, `signal_id`, `exit_price` (the event's
  `avg_fill_price`, L2340) and `realized_pnl` (net). `_handle_exit_fill` is called only from OP's `_on_order_filled`
  (OP L1786), a synchronous `OrderFilled` subscriber, so this publish runs on the "order-monitor" thread (P6-S073; lead:
  P4-S114 as checked). It reaches `ShadowTracker._on_position_closed` synchronously on that thread and
  `SlippageRecorder._on_position_closed` asynchronously. An `EventDispatchError` from the tracker is logged by OP and
  OP continues with its remaining steps (L2488 onwards; P4's).
  Check (P6 CHECK A): CONFIRMED — OP L2275, L1786 (only call of `_handle_exit_fill`; OP's `_on_order_filled` is reached only through the subscription at OP L693), L2340, L2472-2486.
- P6-S076 [FACT] `PositionClosed`, publisher 2: the reconciler's manual-close path `_check1_manual_close`
  (orders/order_reconciler.py L1194), publish at L1406-1414 inside `try:` with `except Exception` logging
  `log_exception` and ERROR "reconciler.manual_close_publish_position_closed_failed" (L1416-1421); it publishes only
  after `release_used` succeeded (the publish is in the `else:` of that try, L1365-1385) and after the attempt to write
  the exit financials (L1391-1405). `_check1_manual_close` is called from `_reconcile` (L889), `_check_stuck_exiting`
  (L1542) and `_check4_partial_close` (L2400), all within `reconcile_once` (L633), which runs on the main thread at
  start-up (main.py L3880; `order_reconciler.start`, orders/order_reconciler.py L442) and on the daemon thread
  "order_reconciler_poll" (L446-450, `_poll_loop` L660-666). A12's code; pointer only. Reaches the tracker synchronously
  on that thread and the recorder asynchronously.
  Check (P6 CHECK A): CONFIRMED — orders/order_reconciler.py L1194, L1365-1385 (publish in the `else:` of the `release_used` try), L1391-1405, L1406-1421, callers L889, L1542, L2400 (the latter two reached from `_reconcile` L955 and L912), `reconcile_once` L633-656, `start` L442 and L446-450, `_poll_loop` L660-666; main.py L3880.
- P6-S077 [FACT] `PositionClosed`, publisher 3: the CNC GTT monitor's `_finalize_gtt_exit` (orders/cnc_gtt_monitor.py
  L544), publish at L597-601 inside `try:` with `except Exception` logging ERROR "cnc_gtt_monitor: PositionClosed
  publish failed: %s" (L602-603), called from `_handle_row` (L506, L526, L528) within `reconcile` (L108). `reconcile`
  runs from `order_reconciler.start` on the main thread at start-up (orders/order_reconciler.py L435-439) and from
  `_maybe_run_cnc_monitor` (L669-689, call at L687) on the "order_reconciler_poll" thread (L667). P5's and A12's code;
  pointer only.
  Check (P6 CHECK A): CONFIRMED — orders/cnc_gtt_monitor.py L544, L597-603; `_finalize_gtt_exit` is called only at L506, L526, L528 inside `_handle_row` (L486), which only `reconcile` calls (L147; def L108); `reconcile` is called only at orders/order_reconciler.py L437 (inside `start`, L435-439) and L687 (inside `_maybe_run_cnc_monitor`, L669-689, called at L667). `adopt_orphan_gtts` (L159; called at orders/order_reconciler.py L705) does not reach the publish.
- P6-S078 [FACT] `EodSquareoffComplete`: one publisher, `EodSquareoff._fire` (orders/eod_squareoff.py L326), step 6,
  publish at L514-525 inside `try:` (L513) with `except Exception: log_exception(...)` (L526-527); it runs after the
  eod_squareoff_log write of step 8 (L459-497), whatever that write's outcome. `_fire` is called by `check_and_fire`
  (L230) on the "eod_squareoff_poll" thread started by `start_polling` (L290-312; started from the "eod-scheduler"
  thread, main.py L4094-4100); by `fire_now` (L274), which main.py's daily-loss callback calls (main.py L797) and which
  FundManager invokes from `release_used` (capital/fund_manager.py L1204, L1356-1361), so on the thread of whichever path
  released capital; and by `_check_restart_recovery` (L1788, L1887) through `post_wire_init` (L182-189) on the main thread
  at main.py L3866. It reaches only `ShadowTracker._on_eod_complete`, synchronously (P6-S040). A12's and A13's code;
  pointer only.
  (corrected at check: P6 CHECK A, P6-S078)
  Check (P6 CHECK A): CORRECTED — Reference only: in orders/eod_squareoff.py the `try:` is L513, the publish L514-525 and `except Exception as exc: log_exception(...)` L526-527 (the draft gives publish L513-524 and except L525-526). The rest stands: `_fire` L326; step 8 L459-497 precedes it; `check_and_fire` L230; `start_polling` L290-312 ("eod_squareoff_poll", L308); `fire_now` L274 (only non-test caller main.py L797); `_check_restart_recovery` L1788, L1887 via `post_wire_init` L182-189; main.py L3866, L4094-4100; capital/fund_manager.py L1204, L1356-1361.
  Draft wording:
  > - P6-S078 [FACT] `EodSquareoffComplete`: one publisher, `EodSquareoff._fire` (orders/eod_squareoff.py L326), step 6,
  > publish at L513-524 inside `try:` with `except Exception: log_exception(...)` (L525-526); it runs after the
  > eod_squareoff_log write of step 8 (L459-497), whatever that write's outcome. `_fire` is called by `check_and_fire`
  > (L230) on the "eod_squareoff_poll" thread started by `start_polling` (L290-312; started from the "eod-scheduler"
  > thread, main.py L4094-4100); by `fire_now` (L274), which main.py's daily-loss callback calls (main.py L797) and which
  > FundManager invokes from `release_used` (capital/fund_manager.py L1204, L1356-1361), so on the thread of whichever path
  > released capital; and by `_check_restart_recovery` (L1788, L1887) through `post_wire_init` (L182-189) on the main thread
  > at main.py L3866. It reaches only `ShadowTracker._on_eod_complete`, synchronously (P6-S040). A12's and A13's code;
  > pointer only.
- P6-S079 [INTERPRETATION] One ordering follows from P6-S078: when an exit fill's `release_used` crosses the daily-loss
  limit, `fire_now` runs nested on the "order-monitor" thread inside OP's exit-fill handler (OP L2448-2458, P4's) before
  that handler's own `PositionClosed` publish (L2472), so the tracker would see `EodSquareoffComplete` first and then
  that trade's `PositionClosed` with `_eod_fired` already true (no cascade). With the committed `enabled: false` neither
  handler acts (P6-S041).
  Check (P6 CHECK A): CONFIRMED — INTERPRETATION; OP L2448-2458 (`release_used`) precedes OP L2472 (publish); capital/fund_manager.py L1361 calls the breach callback inside `with self._lock:` (L1261); main.py L797.
- P6-S080 [FACT] Dispatch summary. `OrderFilled` -> SR `_on_order_filled`, asynchronous (own executor). `PositionClosed`
  -> ST `_on_position_closed`, synchronous on the publisher's thread (order-monitor, main or order_reconciler_poll), and
  SR `_on_position_closed`, asynchronous (own executor), submitted before the synchronous call (core/events.py
  L317-336). `EodSquareoffComplete` -> ST `_on_eod_complete`, synchronous on the publisher's thread (eod_squareoff_poll,
  main, or a `release_used` caller's thread). The recorder does not subscribe to `EodSquareoffComplete` and the tracker
  does not subscribe to `OrderFilled` (SR L113-114; ST L194-195).
  Check (P6 CHECK A): CONFIRMED — Summary of P6-S073 to P6-S078; core/events.py L317-336; SR L113-114; ST L194-195.

## 5. Decisions influenced (G26)

### 5.1 `is_tracking` at the signal processor (L1-069, L1-070)
- P6-S081 [FACT] `is_tracking(symbol)` (ST L203-219) returns False when `enabled` is false, without taking the lock
  (L213-214); otherwise, under `self._lock`, returns True if any value of `_active_innings` has `ing.symbol == symbol`
  (exact string equality) and False otherwise (L215-219). It reads only `_enabled` and `_active_innings`: no store,
  broker or clock read. `_active_innings` holds only simulated innings (2 and later), registered at ST L526-527 after a
  successful insert and removed at L580 (successful close) and L455-456 (EOD clear); inning 1 is never in it.
  Check (P6 CHECK A): CONFIRMED — ST L203-219, L526-527, L580, L455-456.
- P6-S082 [FACT] The caller: main.py passes the tracker as `shadow_tracker=shadow_tracker` to `SignalProcessor`
  (main.py L3605); SP stores it (SP L185, L228). `_reject_if_shadow_inning_active(symbol)` (SP L1976-2008) returns when
  no tracker is set (L1988-1990), raises `_PipelineReject("SHADOW_INNING_ACTIVE", ...)` when `tracker.is_tracking(symbol)`
  is True (L1991-1997), re-raises `_PipelineReject` (L1998-1999), and turns any other exception into an ERROR log and
  `_PipelineReject("SHADOW_TRACKER_ERROR", ...)` (L2000-2008). It is called at SP L928 in `_process_one` (L867), at SP
  L2048 in `continue_from_gate` (L2010) and at SP L2405 in `continue_from_retest` (L2375). The gate's own logic, its
  position in each pipeline and what a reject does are A06's and A07's (and A18's for the retest path).
  Check (P6 CHECK A): CONFIRMED — main.py L3605; SP L185, L228, L1976-2008; calls SP L928 (`_process_one` L867), L2048 (`continue_from_gate` L2010), L2405 (`continue_from_retest` L2375).
- P6-S083 [INTERPRETATION] (L1-069, L1-070, P6 side) At the committed `enabled: false`, `is_tracking` returns False on
  all three entry paths and cannot raise, so the shadow guard never rejects a signal. With `enabled` true, it would
  reject a new entry on a symbol while a simulated inning of an earlier, closed trade on that symbol is active; it would
  also wait for the tracker's lock while `_close_inning` holds it during the innings UPDATE (ST L560-580), and an
  exception (none is raised inside `is_tracking` itself) would reject with SHADOW_TRACKER_ERROR. The thread is the
  caller's: the processor's worker for `_process_one`, and the gate-release and retest callers for the resume paths
  (A06's, A07's, A18's).
  Check (P6 CHECK A): CONFIRMED — INTERPRETATION; ST L213-219, L560-580; SP L1991-2008.

### 5.2 `get_price_band` at the order placer
- P6-S084 [FACT] OP imports `get_price_band` from SR (OP L247) and calls `get_price_band(_band_price,
  self._slippage_bands)` (OP L989) only when the slippage control is set, `enabled` and in mode "sl_fraction" (OP
  L983-985), with `_band_price = signal_trigger_price` when positive, else `entry_price` (L986-988), and passes the
  label to `resolve_slippage_fraction(_scfg0, symbol, strategy, _band0)` (L990-991). OP's bands are the same key as the
  recorder's: `slippage_bands=app_config.system.slippage_bands` (main.py L3077; stored at OP L680). The function
  returns the first matching label or `None` (P6-S036). `resolve_slippage_fraction` uses the band only as the third
  override level, `by_price_band`, after `by_symbol` and `by_strategy`, and returns the global `max_slippage_fraction`
  with source "global" when nothing matches (OP L251-276). OP's use of the fraction is A10's.
  Check (P6 CHECK A): CONFIRMED — OP L247, L983-991, L251-276; main.py L3077; OP L588, L680. Not named: `resolve_slippage_fraction` consults the three maps only when `overrides.enabled` is truthy (OP L266); committed `true` (SYS L690-691). The only non-test call of `get_price_band` outside SR is OP L989 (git grep).
- P6-S085 [INTERPRETATION] At the committed values the band influences no fraction: the control is enabled in mode
  `sl_fraction` (SYS L669-670), so `get_price_band` runs on every entry, but `overrides.by_price_band`, `by_strategy`
  and `by_symbol` are all `{}` (SYS L697, L701, L706), so `resolve_slippage_fraction` returns the global value whatever
  the label. A non-empty `by_price_band` in production would make the label decide the entry-slippage tolerance;
  production values are UNKNOWN / NOT ESTABLISHED. The roll-up's own `price_band` (P6-S031) is computed from
  `entry_target_price`, while OP's input is the signal trigger price when positive (L986-988), so the two labels for
  one trade can differ.
  Check (P6 CHECK A): CONFIRMED — INTERPRETATION; SYS L669-670, L691, L697, L701, L706; OP L264-276, L986-988; SR L228.

### 5.3 Other readers, and the records that influence no decision
- P6-S086 [FACT] Search (git grep, non-test files, D-07 exclusions): no module other than main.py (construction, the
  dispatcher, the SP argument) and OP L247 imports from `orders.slippage_recorder` or `orders.shadow_tracker`; none of
  SR's other functions (`adverse_entry_slip`, `adverse_sl_slip`, `favorable_tgt_slip`, `calc_rr_damage_pct`,
  `build_trade_slippage_row`) and none of ST's methods other than `is_tracking`, `on_tick` and `set_instrument_cache` is
  called outside its file (the names appear elsewhere only in comments or docstrings: PATHS.md L600,
  ops_dashboard/backend/services/slippage_analytics.py L45, reports/daily_trade_review.py L1755,
  ops_dashboard/backend/readers/db_reader.py L1763, orders/price_math.py L7). No attribute of the tracker
  (`_active_innings`, `_last_price`, `_eod_fired`) is read outside ST (git grep).
  Check (P6 CHECK A): CONFIRMED — git grep (non-test, docs/ excluded): imports only at main.py L75, L3094 and OP L247; the SR function names and ST method names appear elsewhere only in comments and docstrings; no `_active_innings`, `_last_price` or `_eod_fired` outside ST (any form).
- P6-S087 [FACT] The tables written by this code are read in non-test code only by reporting and dashboard modules:
  `order_execution_log` by ops/control_tower/freshness.py L100-103 and ops_dashboard/backend/readers/db_reader.py
  (L1497, L2256, L2441, L3053, L3599, L3643); `trade_slippage_log` by ops_dashboard/backend/readers/db_reader.py
  (L1482, L1729, L1791) and reports/daily_trade_review.py (L379, L1442, L1797, L1863-1868); `innings` by
  reports/daily_report.py L127 (through `get_innings_for_date`) and ops_dashboard/backend/readers/db_reader.py
  (L956, L1541), and listed by scripts/backup_restore_drill.py L58; `market_execution_context` by no code at all
  besides its DDL, the store's insert and the recorder. Apart from these, the four names occur in non-test code in the
  store's own methods (core/state_store.py), in the migration runner's rebuild lists (core/migrations.py L118
  `innings`, L126 `order_execution_log`), which rebuild a table's definition, and in comments, docstrings and display
  strings that read nothing (for example main.py L3091, config/system_config.yaml L710, core/config_loader.py L2027,
  core/schema.sql L205, ops_dashboard/backend/api/analytics.py L4; the check lists the others); no other module in any directory reads
  them (same search over every non-test `.py`, `.sql`, `.sh`, `.js` and `.html` file).
  (corrected at check: P6 CHECK A, P6-S087)
  (corrected at E4: Round 6 record, section 3, S087; marker added at final check, F-03)
  Check (P6 CHECK A): CORRECTED — The reader lists are right (ops/control_tower/freshness.py L100-103; ops_dashboard/backend/readers/db_reader.py L1482, L1497, L1729, L1791, L2256, L2441, L3053, L3599, L3643, L956, L1541; reports/daily_trade_review.py L379, L1442, L1797, L1863-1868; reports/daily_report.py L127; scripts/backup_restore_drill.py L58), but "Apart from these, the four names occur in non-test code only in the store's own methods ... and in the migration runner's rebuild lists" is too strong: the names also occur in comments, docstrings and display strings that read nothing (for example main.py L3091; config/system_config.yaml L710; core/config_loader.py L2027; core/schema.sql L205; core/migrations.py L41, L53, L58; ops_dashboard/backend/api/analytics.py L4; ops_dashboard/backend/services/execution_analytics.py L29-31, L102, L755; ops_dashboard/backend/services/slippage_analytics.py L84; ops_dashboard/frontend/templates/execution.html L25 and trade_explorer.html L1074; reports/daily_trade_review.py L14, L1733, L1752, L1795). The conclusion that no other module reads the tables, and that `market_execution_context` has no reader, stands. FACT.
  Resolution (Round 6 record, section 3, S087): UPHELD; the record names the examples used in the corrected sentence
  (main.py L3091, SYS L710, CL L2027, core/schema.sql L205, ops_dashboard/backend/api/analytics.py L4); the conclusion
  (no other reader; market_execution_context has none) stands.
  Draft wording:
  > - P6-S087 [FACT] The tables written by this code are read in non-test code only by reporting and dashboard modules:
  > `order_execution_log` by ops/control_tower/freshness.py L100-103 and ops_dashboard/backend/readers/db_reader.py
  > (L1497, L2256, L2441, L3053, L3599, L3643); `trade_slippage_log` by ops_dashboard/backend/readers/db_reader.py
  > (L1482, L1729, L1791) and reports/daily_trade_review.py (L379, L1442, L1797, L1863-1868); `innings` by
  > reports/daily_report.py L127 (through `get_innings_for_date`) and ops_dashboard/backend/readers/db_reader.py
  > (L956, L1541), and listed by scripts/backup_restore_drill.py L58; `market_execution_context` by no code at all
  > besides its DDL, the store's insert and the recorder. Apart from these, the four names occur in non-test code only in
  > the store's own methods (core/state_store.py) and in the migration runner's rebuild lists (core/migrations.py L118
  > `innings`, L126 `order_execution_log`), which rebuild a table's definition; no other module in any directory reads
  > them (same search over every non-test `.py`, `.sql`, `.sh`, `.js` and `.html` file).
- P6-S088 [INTERPRETATION] (G26) The four records this code writes, `order_execution_log`,
  `market_execution_context`, `trade_slippage_log` and `innings`, influence no trading decision: their only readers
  are reports, dashboards and a freshness check (P6-S087). The two influences on decisions are not records: the
  tracker's in-memory `_active_innings` through `is_tracking` (P6-S081 to P6-S083; inert at the committed `enabled:
  false`) and the pure function `get_price_band` at OP (P6-S084, P6-S085; inert at the committed empty override maps).
  The recorder's role in the A11 lifecycle is a raw-data layer written after fills and closes (sections 2 and 4); the
  tracker's is a post-close simulation, disabled as committed (P6-S013).
  Check (P6 CHECK A): CONFIRMED — INTERPRETATION; rests on P6-S081 to P6-S087.

## 6. Writes and status setters, predicates and sources of written figures (G28 input; A4 input)

### 6.1 Every write, in execution order per path
- P6-S089 [FACT] The code writes six things, all through A03's store (call sites only); no other SQL write is issued
  from SR or ST (grep of both files: no `execute(`; the only store calls are those below plus the reads of sections 2
  and 3):
  (W1) `insert_order_execution_log(row)` (SR L149), an INSERT of the supplied whitelisted columns (core/state_store.py
  L2573-2574, L2554-2571); (W2) `insert_market_execution_context({...})` (SR L175-182; L2579-2580); (W3)
  `insert_trade_slippage_log(row)` (SR L190; L2576-2577); (W4) `insert_inning(inning1)` (ST L388; L2796-2834); (W5)
  `insert_inning(new_inning)` (ST L517); (W6) `update_inning_close(...)` (ST L562-571; L2836-2870). Order on the
  `OrderFilled` path: W1 then W2, on the recorder's OrderFilled worker (P6-S022, P6-S027). On the `PositionClosed`
  path: W3 on the recorder's PositionClosed worker, and, independently, on the publisher's thread, W4 and, when the
  cascade conditions hold, W5 (P6-S046, P6-S047). On a tick: W6 and, on a cascade, W5 (P6-S049, P6-S059). At EOD: W6
  for each active inning (P6-S061).
  Check (P6 CHECK A): CONFIRMED — grep of SR and ST: no `execute(`; the only store calls are SR L149, L175, L190, L266, L275, L292 and ST L174, L280, L388, L517, L562, L611, L705; core/state_store.py L2554-2580, L2796-2870.
- P6-S090 [FACT] Predicates and match checks. W1 to W5 are plain INSERTs with no predicate. W1, W2 and W3's tables
  have no UNIQUE constraint and no FOREIGN KEY on their trade or order columns (core/schema.sql TABLES 31 to 33;
  `parent_trade_id`, `trade_id`, `order_id` are plain TEXT); `leg` and `symbol` of W1, `trade_date`, `symbol`,
  `strategy_name` and `side` of W3, and `symbol` of W2 are NOT NULL, which the recorder's literals "UNKNOWN", "?" and
  the date fallback satisfy (SR L133, L225-227). W4 and W5 meet `UNIQUE(trade_id, inning_number)` and `FOREIGN KEY
  (trade_id) REFERENCES trades(trade_id)` with `PRAGMA foreign_keys = ON` (core/state_store.py L107-113). W6 matches the
  natural key `trade_id = ? AND inning_number = ?` only, with no test of the row's current exit fields and no row-count
  check (P6-S057).
  Check (P6 CHECK A): CONFIRMED — core/schema.sql L1050-1077, L1083-1115, L1123-1140 (no UNIQUE, no FOREIGN KEY; NOT NULL at L1055, L1057, L1086-1089, L1127), L761-762; core/state_store.py L107-113. W3's `symbol` has no recorder fallback; it is satisfied by `trades.symbol NOT NULL` (core/schema.sql L122).
- P6-S091 [FACT] Results and failures. W1, W2 and W3 go through `_best_effort_insert`, which returns False on any
  exception without a log (core/state_store.py L2554-2571); the recorder reads none of the three results (SR L149, L175,
  L190). W4 and W5 raise on failure and the tracker catches it, logs ERROR and returns (ST L387-394, L516-523). W6
  raises on failure and the tracker catches it, logs ERROR and keeps the inning in memory (ST L561-579).
  Check (P6 CHECK A): CONFIRMED — core/state_store.py L2554-2571; SR L149, L175, L190; ST L387-394, L516-523, L561-579.

### 6.2 Status setters on innings (L1-025, P6 side; A4 input)
- P6-S092 [FACT] The innings table has no status column; an inning's state is carried by its exit fields (DDL
  `exit_reason TEXT -- SL | TGT | EOD | OPEN; null until closed`, core/schema.sql TABLE 16). The tracker writes:
  inning 1 already closed, with `exit_reason` "SL", "TGT" or "EOD" from the mapping (P6-S043); innings 2 and later open,
  with the six exit fields NULL (ST L506-511); and, at close, "SL" or "TGT" from `_check_hit` or "EOD" from the EOD
  handler (ST L265, L449). It never writes "OPEN" (grep of ST: the literal occurs nowhere). In memory an open inning is
  an entry of `_active_innings` (P6-S081).
  Check (P6 CHECK A): CONFIRMED — core/schema.sql L755; ST L350-355, L506-511, L265, L449; grep of ST: no "OPEN" literal.
- P6-S093 [INTERPRETATION] (L1-025, innings side) The close setter W6 has neither a from-state predicate nor a match
  check: a repeated or late call for the same trade and inning number overwrites all six exit fields of a row that is
  already closed. Two such callers exist: the tick path (`on_tick`, feed consumer thread, ST L262-265, which calls
  `_close_inning` outside the lock for innings copied under it) and the EOD path (`_on_eod_complete`, EOD publisher's
  thread, ST L445-449, for innings copied at L442). Each call updates and then pops under the lock (L560-580) without
  testing whether the inning is still active, so when both reach the same inning the later write wins: an "SL" or "TGT"
  close can be replaced by "EOD" at the fallback price, or the reverse. A tick close that passed its cascade test
  before the EOD handler set `_eod_fired` can register a new inning after the EOD copy was taken; if it registers before
  the clear at L455-456 it is dropped from memory while its row stays open, and if after, it stays active after EOD.
  The insert setters W4 and W5 cannot overwrite (UNIQUE). KNOWN DEFECT test (A01_AUDIT section 1.6): (a) fails: the
  code implements no mechanism for a second close of an inning already closed (no still-active test before the UPDATE,
  no predicate in core/state_store.py L2850-2866, the pop result at ST L580 unused); the lock and pop (ST L560-580) only
  keep one close's write and removal together, and this is a requirement the path omits (A01 AUDIT section 1.6;
  precedent A01 C10e); (b) holds for the case "both callers reach the same
  inning", since the second UPDATE has no predicate and always writes; (c) fails: every path needs `enabled` true, which
  the committed configuration does not select (SYS L504) and no documented option sets (precedent A01 C7c); (d) is not
  examined further once (c) fails (the H-13 comment, ST L556-559, addresses only the failed-write case). So FACT and
  INTERPRETATION only.
  (corrected at check: P6 CHECK A, P6-S093)
  Check (P6 CHECK A): CORRECTED — Facts and final label (FACT and INTERPRETATION, no KNOWN DEFECT) confirmed: `_close_inning` is called only at ST L265 and L449; the UPDATE (core/state_store.py L2856-2863) has no from-state predicate and no rowcount read; the pop result at ST L580 is not tested; the register-after-copy race (L437-442, L455-456, L526-527) is as described. KNOWN DEFECT test corrected: (a) FAILS as well: the code implements no mechanism for the case "a second close of an inning already closed" (no still-active test before the UPDATE, no predicate); the lock and pop only keep one close's write and removal together; this is a requirement the path omits (A01 AUDIT section 1.6 last paragraph; precedent A01 C10e). (b) holds for the case (the second UPDATE always writes). (c) fails as the writer says: every route needs `shadow_tracker.enabled: true`, which the committed configuration does not select (SYS L504) and no documented option, flag or bypass sets (BRIEF_P6 rule 5; precedent A01 C7c). (d) not needed.
  Resolution (Round 6 record, section 3, S093 and L1-025, open point 7): UPHELD; (a) fails as well as (c): no
  still-active test, no predicate in SS L2850-2866, the pop at ST L580 unused (A01 AUDIT section 1.6; precedent C10e);
  (c) fails at `enabled: false` (SYS L504; precedent C7c). Label unchanged: FACT and INTERPRETATION, no KNOWN DEFECT.
  Draft wording:
  > - P6-S093 [INTERPRETATION] (L1-025, innings side) The close setter W6 has neither a from-state predicate nor a match
  > check: a repeated or late call for the same trade and inning number overwrites all six exit fields of a row that is
  > already closed. Two such callers exist: the tick path (`on_tick`, feed consumer thread, ST L262-265, which calls
  > `_close_inning` outside the lock for innings copied under it) and the EOD path (`_on_eod_complete`, EOD publisher's
  > thread, ST L445-449, for innings copied at L442). Each call updates and then pops under the lock (L560-580) without
  > testing whether the inning is still active, so when both reach the same inning the later write wins: an "SL" or "TGT"
  > close can be replaced by "EOD" at the fallback price, or the reverse. A tick close that passed its cascade test
  > before the EOD handler set `_eod_fired` can register a new inning after the EOD copy was taken; if it registers before
  > the clear at L455-456 it is dropped from memory while its row stays open, and if after, it stays active after EOD.
  > The insert setters W4 and W5 cannot overwrite (UNIQUE). KNOWN DEFECT test (A01_AUDIT section 1.6): (a) holds (the
  > close mechanism: update and pop under the lock, ST L560-580); (b) holds for the case "both callers reach the same
  > inning", since the second UPDATE has no predicate and always writes; (c) fails: every path needs `enabled` true, which
  > the committed configuration does not select (SYS L504) and no documented option sets (precedent A01 C7c); (d) is not
  > examined further once (c) fails (the H-13 comment, ST L556-559, addresses only the failed-write case). So FACT and
  > INTERPRETATION only.

### 6.3 Sources of each written figure, and where two sources can disagree (G28 input)
- P6-S094 [FACT] W1 `order_execution_log`: event (internal order id, symbol, side, expected and fill prices, monitor's
  slippage percentage, filled quantity, fill time), `orders` row (leg, order type, requested quantity, placed time, trade
  id fallback), `trades` row (signal id fallback, strategy, tolerance fields), and the recorder's own arithmetic
  (`slippage_rs`, `is_partial`) and literals (`status` "COMPLETE", `leg` "UNKNOWN") (P6-S022). W2
  `market_execution_context`: the enrichment (trade id, leg), the event (symbol, fill price as `ltp`), the broker quote
  (bid, ask, quantities, volume, `ltp` only when the fill price is missing) and the clock (`captured_at`) (P6-S025,
  P6-S027). W3 `trade_slippage_log`: the `trades` row only, plus the bands and, for a missing `created_at`, the clock
  (P6-S031).
  Check (P6 CHECK A): CONFIRMED — P6-S022, P6-S025, P6-S027, P6-S031 as checked.
- P6-S095 [FACT] W4 inning 1: the `trades` row (direction, symbol, entry price, `sl_initial`, `tgt_initial`,
  `exit_reason`, `entry_time` or `created_at`, `exit_time`), the `PositionClosed` event (`exit_price`), and the clock
  when `exit_time` is empty (P6-S043, P6-S044). W5 inning 2 or later: the previous inning (entry price and time) and
  the `trades` row's entry, stop and target through the effective percentages (P6-S053 to P6-S055, P6-S065). W6: the tick
  `last_price` (tick close) or `_last_price`, else the inning's entry price (EOD close), and the clock for `exit_ts` and
  `duration_sec` (P6-S049, P6-S056, P6-S061).
  Check (P6 CHECK A): CONFIRMED — P6-S043, P6-S044, P6-S053 to P6-S056, P6-S061, P6-S065 as checked.
- P6-S096 [INTERPRETATION] Pairs of sources that can disagree (P7 consolidates G28):
  (1) exit price: inning 1 takes the event's `exit_price` while the roll-up takes `trades.exit_price`. OP writes the
  same float to both (OP L2340, L2370-2378, L2472-2480); the reconciler publishes even when its financials write failed
  (orders/order_reconciler.py L1391-1405, then L1406), and the GTT close publishes even when its release and financials
  failed (orders/cnc_gtt_monitor.py L581-596, then L597), leaving `trades.exit_price` NULL while the event carries a
  price, so the roll-up then has NULL exit figures and `actual_rr` while inning 1 has a price.
  (2) stop and target: both records use `sl_initial` and `tgt_initial` (P6-S037, P6-S044), which can differ from the
  stop in force at exit and from the target leg recomputed from the fill (FH-36; P1, P2).
  (3) exit reason: the roll-up stores `trades.exit_reason` as written ("SL_HIT", "EOD_SQUAREOFF", "MANUAL",
  "GTT_EXIT", ...), the inning maps every value other than "SL_HIT" and "TGT_HIT" to "EOD" (P6-S043).
  (4) trade and signal ids on W1: the event's value wins over the `orders` and `trades` rows (SR L130, L272-273).
  (5) times: W1's `fill_timestamp` is the monitor's poll time, W2's `captured_at` the recorder's insert time, inning
  1's `exit_ts` the trade's `exit_time` (P6-S024, P6-S028, P6-S043).
  (6) price band: the roll-up's label from `entry_target_price` against OP's from the signal trigger price (P6-S085).
  (7) quantities and prices substituted by the monitor reach W1, W3 and W4 unmarked (P6-S039).
  Check (P6 CHECK A): CONFIRMED — INTERPRETATION; OP L2340, L2370-2378, L2472-2480; orders/order_reconciler.py L1391-1406 (the CLOSED_MANUAL update, core/state_store.py L1813-1818, writes no `exit_price`); orders/cnc_gtt_monitor.py L552, L567-603 (`mark_trade_closed_gtt` writes no `exit_price`; the financials are also skipped when `entry_price <= 0` or `qty <= 0`, L567); SR L198-201, L212-217; ST L277, L347-355.
- P6-M02 [FACT; consequence INTERPRETATION] (G28 / A4 input) The recorder has no duplicate or idempotence check: every
  `OrderFilled` and `PositionClosed` that reaches it inserts new rows (SR L149, L175, L190), the three tables have no
  UNIQUE key (core/schema.sql L1050-1077, L1083-1115, L1123-1140), and the store's insert has no predicate
  (core/state_store.py L2554-2571). So a repeated event for one order or trade (for example a fill published again after a
  restart, the case P6-S103 leaves to FH-37 and P7) adds a second `order_execution_log`, `market_execution_context` or
  `trade_slippage_log` row, which the readers of P6-S087 then count. The draft records the missing UNIQUE (P6-S090) and the
  tracker's protection by UNIQUE (P6-S048), but not this consequence for the recorder's own rows.
  (added at check: P6 CHECK section B)
  Resolution (Round 6 record, section 3, MISSED M02): ADOPTED. The three tables have only an AUTOINCREMENT id and no
  UNIQUE (core/schema.sql L1050-1140; no UNIQUE index in any .sql or .py), so a repeated event adds rows.

## 7. Tracking and restart (A3, H31, P6 side)

### 7.1 In-memory and durable state
- P6-S097 [FACT] Tracker, in memory only: `_active_innings` (dict trade id -> simulated `Inning`, ST L152),
  `_last_price` (dict symbol -> last tick LTP, L156; written at L253, never pruned: no `pop`, `del` or `clear` of it in
  ST), `_eod_fired` and `_eod_fired_date` (L164-165), `_instrument_cache` (L201), all guarded by one `threading.RLock`
  (L153) where they are touched under it (L215, L252, L437, L447, L455, L526, L560), except the unlocked reads of
  `_eod_fired` (L404, L607) and of `_eod_fired_date` (L430). Durable: the `innings` rows (W4 to W6, P6-S089).
  Check (P6 CHECK A): CONFIRMED — ST L152-165, L201, L215, L252-253, L437, L447-448, L455, L526, L560, L404, L430, L607; `_last_price` is written only at L253 and read only at L448 (grep). `_instrument_cache` is written and read without the lock (L201, L232).
- P6-S098 [FACT] Recorder, in memory only: the bands list (SR L109) and the events waiting in its two executors'
  queues (P6-S016); nothing is persisted before a handler runs, and no handler keeps state between events. Durable: the
  three slippage tables (W1 to W3).
  Check (P6 CHECK A): CONFIRMED — SR L106-110; core/events.py L291-296.

### 7.2 What start-up restores (H31)
- P6-S099 [FACT] The tracker's constructor restores exactly one thing: `_eod_fired` and `_eod_fired_date` from
  `get_eod_squareoff_log_for_date(today)` (ST L172-191), which is `SELECT * FROM eod_squareoff_log WHERE fired_date = ?`
  with no status condition (core/state_store.py L1300-1308), so a row in status IN_PROGRESS (the write-ahead row of a
  fire that did not finish, orders/eod_squareoff.py L360-378) sets the flag as a COMPLETE row does. A failed read leaves
  the flag False with an ERROR log (P6-S004). It reads no `innings` row: neither ST nor any store method it calls
  selects from `innings` (grep of ST: the only innings store calls are `insert_inning` and `update_inning_close`), so
  `_active_innings` and `_last_price` start empty.
  Check (P6 CHECK A): CONFIRMED — ST L172-191; core/state_store.py L1300-1308 (no status condition); the IN_PROGRESS row is written by `insert_eod_squareoff_log_start` (core/state_store.py L1348-1368, `'IN_PROGRESS'` at L1365) called at orders/eod_squareoff.py L363-367 (the draft's L360-378 starts in the comment above the try); ST's only innings store calls are L388, L517, L562 (grep).
- P6-S100 [FACT] (L1-027, P6 side) Innings left open by an earlier process (rows of innings 2 or later whose exit
  fields are NULL) are neither loaded nor closed nor updated by a new process: `__init__` does not read them (P6-S099),
  `is_tracking` and `on_tick` see only `_active_innings` (P6-S081, P6-S049), the EOD handler closes only
  `_active_innings` (P6-S061), and no other non-test code writes `innings` (the only writers are W4 to W6; git grep of
  `insert_inning`, `update_inning_close`, `UPDATE innings`, `INSERT INTO innings`). A later `PositionClosed` for the same
  trade cannot reopen the sequence, because inning 1 already exists (P6-S048). Such rows therefore stay open for good,
  and `is_tracking` returns False for their symbols. Whether such rows exist in production is UNKNOWN / NOT
  ESTABLISHED; at the committed `enabled: false` no new open row is written (P6-S013).
  Check (P6 CHECK A): CONFIRMED — git grep of `insert_inning`, `update_inning_close`, `UPDATE innings`, `INSERT INTO innings` in non-test code: only ST L388, L517, L562 and the store's own SQL (core/state_store.py L2810, L2856).
- P6-S101 [FACT] (L1-019, P6 side) How the tracker learns that the EOD square-off completed: (1) in the running process,
  from `EodSquareoffComplete`, which `_fire` publishes at step 6 whatever happened to the eod_squareoff_log write of step 8
  (orders/eod_squareoff.py L459-497 then L512-526; P6-S078); (2) after a restart, only from the presence of the day's
  eod_squareoff_log row (P6-S099). `_fire` updates the row with `update_eod_squareoff_log_complete` (L464-475), whose
  `UPDATE ... WHERE fired_date = ?` reports no missing row (core/state_store.py L1370-1406, no row-count check; A03's
  P-01), and falls back to `insert_eod_squareoff_log` only when that UPDATE raises (orders/eod_squareoff.py L476-497).
  Check (P6 CHECK A): CONFIRMED — orders/eod_squareoff.py L459-497, L463-497 (UPDATE L465-475; fallback only in its `except`, L476-497), L512-527 (step 6); core/state_store.py L1370-1406 (`UPDATE ... WHERE fired_date = ?`, no rowcount read); ST L172-191.
- P6-S102 [INTERPRETATION] (L1-019, P6 side) A missing row therefore changes nothing for the tracker in the process that
  fired EOD (the event arrives). After a restart the same day with no row, `_eod_fired` stays False, and the cascade
  tests then rely on `is_market_open` and on the EOD module's restart check: with no row, `_check_restart_recovery` fires
  again when the EOD time has passed, it is a trading day and the market has not closed (orders/eod_squareoff.py
  L1819, L1822, L1825, L1887), and that fire publishes the event on the main thread (main.py L3866), after the tracker
  subscribed (P6-S011), so the flag is set before any other publisher starts; after the close `is_market_open` is False
  and no cascade starts. If that recovery fire raises before its step 6, the start-up itself ends: the no-row recovery fire
  (orders/eod_squareoff.py L1887) has no try, `_fire`'s steps 2 to 4 (L380-432) are not wrapped, and `post_wire_init`
  (L182-189) runs at main.py L3866 in `_main_locked`, whose caller has only try/finally (main.py L2187-2192); no tracker
  runs in that process (Python semantics; what the process then does is A01's). Innings open in memory at the time of the earlier process's stop are lost from memory
  in any case (P6-S100). All of this applies only with `enabled` true.
  (corrected at check: P6 CHECK A, P6-S102)
  (corrected at E4: Round 6 record, section 3, S102; marker added at final check, F-03)
  Check (P6 CHECK A): CORRECTED — INTERPRETATION stands except the last "window" sentence. The no-row recovery fire at orders/eod_squareoff.py L1887 has no try (unlike the IN_PROGRESS branch, L1787-1816), `_fire`'s steps 2 to 4 are not wrapped (L380-432: `soft_kill`, `_cancel_pending_entries`, `_cancel_pending_exit_legs`, `_exit_open_positions`), and `post_wire_init` (L182-189) is called at main.py L3866 at the body level of `_main_locked`, whose caller only has `try/finally` (main.py L2187-2190). So a raise before step 6 on that route ends the start-up itself; no tracker runs in that process, and "cascades stay possible until the close" does not follow (Python semantics; what the process then does is A01's). The rest (L1819, L1822, L1825, L1887; main.py L3866 after the subscriptions) is right.
  Resolution (Round 6 record, section 3, S102): UPHELD; the record gives the caller's try/finally as main.py L2187-2192
  (the check: L2187-2190); the statement uses the record's lines. A raise there ends start-up; the "window" sentence
  does not follow; what the process then does is A01's.
  Draft wording:
  > - P6-S102 [INTERPRETATION] (L1-019, P6 side) A missing row therefore changes nothing for the tracker in the process that
  > fired EOD (the event arrives). After a restart the same day with no row, `_eod_fired` stays False, and the cascade
  > tests then rely on `is_market_open` and on the EOD module's restart check: with no row, `_check_restart_recovery` fires
  > again when the EOD time has passed, it is a trading day and the market has not closed (orders/eod_squareoff.py
  > L1819, L1822, L1825, L1887), and that fire publishes the event on the main thread (main.py L3866), after the tracker
  > subscribed (P6-S011), so the flag is set before any other publisher starts; after the close `is_market_open` is False
  > and no cascade starts. A window remains only if that recovery fire raises before its step 6 (then no event; cascades
  > stay possible until the close). Innings open in memory at the time of the earlier process's stop are lost from memory
  > in any case (P6-S100). All of this applies only with `enabled` true.

### 7.3 Lost and repeated events across a stop (H31)
- P6-S103 [INTERPRETATION] The bus has no durable queue (core/events.py L262-266, L317-319) and no non-test code calls
  `EventBus.shutdown` (git grep of `bus.shutdown`, `event_bus.shutdown`, `_bus.shutdown`: no match), so events still
  waiting in the recorder's executors when the process stops are lost with the process unless the interpreter's exit
  runs them (Python's `concurrent.futures` exit handling; how the Live process stops is A01's). Nothing re-publishes a
  `PositionClosed` for a trade already closed, so a roll-up lost this way is not written later; whether an `OrderFilled`
  is published again after a restart for a fill that completed while the process was down depends on the monitor's
  re-tracking and OP's fill-map rehydration (FH-37, cited only; P7).
  Check (P6 CHECK A): CONFIRMED — INTERPRETATION; core/events.py L262-266, L317-319, L347-351; git grep of `bus.shutdown(`, `event_bus.shutdown(`, `_bus.shutdown(` and `EventBus.shutdown` in non-test code: no match.
- P6-S104 [INTERPRETATION] The start-up reconcile can publish `PositionClosed` on the main thread (P6-S011, P6-S076,
  P6-S077): only the reconciler's synchronous `reconcile_once()` (main.py L3880) runs before the order monitor starts;
  the CNC GTT monitor's start-up reconcile runs inside `order_reconciler.start()` (orders/order_reconciler.py L435-439),
  which main.py calls at L3961, just after `order_monitor.start()` (L3960), still on the main thread. So a restart can produce roll-up rows (and, if enabled, inning-1 rows) for
  trades the reconciler or the GTT monitor closes at start-up; with exit reasons "MANUAL" and "GTT_EXIT" these carry no
  stop or target fill (P6-S033) and start no simulated inning (P6-S043, P6-S047).
  (corrected at check: P6 CHECK A, P6-S104)
  Check (P6 CHECK A): CORRECTED — INTERPRETATION; one ordering fact corrected: only the reconciler's synchronous `reconcile_once()` (main.py L3880) runs before the order monitor starts; the CNC GTT monitor's start-up reconcile runs inside `order_reconciler.start()` (orders/order_reconciler.py L435-439), which main.py calls at L3961, just after `order_monitor.start()` (L3960), still on the main thread. The rest (rows for start-up closures; "MANUAL" and "GTT_EXIT" carry no stop or target fill and start no inning) stands.
  Draft wording:
  > - P6-S104 [INTERPRETATION] The start-up reconcile can publish `PositionClosed` on the main thread before the order
  > monitor starts (P6-S011, P6-S076, P6-S077), so a restart can produce roll-up rows (and, if enabled, inning-1 rows) for
  > trades the reconciler or the GTT monitor closes at start-up; with exit reasons "MANUAL" and "GTT_EXIT" these carry no
  > stop or target fill (P6-S033) and start no simulated inning (P6-S043, P6-S047).

## 8. Configuration keys read (H29)

### 8.1 How the keys reach the two components
- P6-S105 [FACT] Neither SR nor ST reads a configuration file, an environment variable or the config object itself
  (grep of both files for `environ`, `getenv`, `yaml`, `config`, `open(`: only ST docstring L109 and the
  `is_market_open` calls L405, L608 match). Every key reaches them as a constructor argument from main.py (P6-S003,
  P6-S008). The source is `config/system_config.yaml`, loaded by `load_all` with `yaml.safe_load` and validated against
  `SystemConfig` (core/config_loader.py L2441-2442, L2457-2516; "No env-var interpolation, no includes", L20).
  `SystemConfig` has `extra="forbid"` (L1987-1988).
  Check (P6 CHECK A): CONFIRMED — grep of SR (no match) and ST (L109 docstring, L405, L608) for `environ`, `getenv`, `yaml`, `config`, `open(`; core/config_loader.py L20, L1987-1988, L2441-2442, L2457-2516.

### 8.2 The keys, one row each (reader file:line; code default or fallback; committed value; production value)
- P6-S106 [FACT] `shadow_tracker.enabled`: read at main.py L2956 (through `sh_cfg = app_config.system.shadow_tracker`,
  L2945) into ST `enabled` (stored L147). Model: `ShadowTrackerConfig.enabled: bool`, required, no default
  (core/config_loader.py L1139-1143, `extra="forbid"` L1140); the section itself is required
  (`shadow_tracker: ShadowTrackerConfig` with no default, L2011). Code default: ST `enabled: bool = True` (ST L131),
  used only by a caller that omits the argument; main.py L2946-2958, the only non-test construction (P6-S066), passes
  it. Used at ST L213, L228, L273, L426 (P6-S013); not in the constructor's EOD-log read or subscriptions (P6-S004,
  P6-S005). Committed: `false` (SYS L504). Production: UNKNOWN / NOT ESTABLISHED.
  Check (P6 CHECK A): CONFIRMED — main.py L2945, L2956; core/config_loader.py L1139-1143, L1140, L2011; ST L131, L147, L213, L228, L273, L426; SYS L504.
- P6-S107 [FACT] `shadow_tracker.max_innings`: read at main.py L2954 into ST `max_innings` (stored L145). Model:
  `max_innings: int`, required (core/config_loader.py L1142), validated `1 <= v <= 5` else `ValueError("max_innings must
  be between 1 and 5 inclusive")` (L1145-1150). Code default: ST `max_innings: int = 3` (ST L129; docstring "int 1–5
  (default 3)", L114), not used on the committed wiring. Used at ST L403 (inning 1 cascades only when `1 <
  self._max_innings`) and L606 (a closed inning cascades only when `inning.inning_number < self._max_innings`).
  Committed: `3` (SYS L505, comment "total innings (1 real + up to 2 simulated)"). Production: UNKNOWN / NOT
  ESTABLISHED.
  Check (P6 CHECK A): CONFIRMED — main.py L2954; core/config_loader.py L1142, L1145-1150; ST L114, L129, L145, L403, L606; SYS L505.
- P6-S108 [FACT] `shadow_tracker.alert_per_inning`: read at main.py L2955 into ST `alert_per_inning` (stored L146).
  Model: `alert_per_inning: bool`, required (core/config_loader.py L1143). Code default: ST `True` (L130), not used on
  the committed wiring. Used at ST L397 and L600 (an alert per inning close, P6-S069). Committed: `true` (SYS L506).
  Production: UNKNOWN / NOT ESTABLISHED.
  Check (P6 CHECK A): CONFIRMED — main.py L2955; core/config_loader.py L1143; ST L130, L146, L397, L600; SYS L506.
- P6-S109 [FACT] `slippage_bands` (top-level system key): read at main.py L3097 into SR `price_bands` (stored as
  `list(price_bands or [])`, SR L104, L109), and at main.py L3077 into OP `slippage_bands` (OP L588, L680; A10's reader,
  used at OP L989, P6-S084). Model: `slippage_bands: list[str]` with `default_factory` returning the same six labels as
  the committed file (core/config_loader.py L2027-2029); no validator on the labels' form (grep of the loader:
  `slippage_bands` at L2027 only). Code fallback: SR `price_bands=None` gives `[]` (SR L104, L109), and with `[]`
  `get_price_band` returns `None` (SR L79-80), so the roll-up's `price_band` would be NULL; on the committed wiring the
  argument is passed. Used in SR only at L190 (passed to `build_trade_slippage_row`) and L228 (`get_price_band(e_sig,
  bands)`). Committed: "0-100", "100-200", "200-300", "300-500", "500-1000", "1000+" (SYS L712-718). Production:
  UNKNOWN / NOT ESTABLISHED.
  Check (P6 CHECK A): CONFIRMED — main.py L3077, L3097; SR L104, L109, L79-80, L190, L228; OP L588, L680, L989; core/config_loader.py L2027-2029 (only occurrence in the loader).
- P6-S110 [FACT] Non-key inputs that act as settings, for completeness: the run mode label (`mode=mode_label`, main.py
  L2957, from the command line, main.py L2645; ST default "LIVE", L132; used only in the alert title, L730); the
  `strategies` dict (never passed, P6-S066); and the recorder's `adapter` (main.py L3098, P6-S008). Literal values that no
  key controls: the "NSE:" quote prefix (P6-S025), the 4-place rounding (P6-S034, P6-S035), the stop and target fallback
  percentages 0.01 and 0.02 (ST L671-676, P6-S065) and the EOD fallback to the entry price (P6-S061).
  Check (P6 CHECK A): CONFIRMED — main.py L2645, L2957; ST L132, L148, L730; SR L159, L138-139, L179-180; ST L671-676, L448.

### 8.3 Settings these modules do not read (L1-056, A11 side)
- P6-S111 [FACT] SR and ST read no `entry_gate` or `slippage_control` key (grep of both files for `slippage_control`,
  `entry_gate`, `slippage_bands`: SR L109 `price_bands` only; ST none). The entry-slippage settings (`entry_gate.
  slippage_buffer`, `max_entry_slippage_pct`, `slippage_control` with its `overrides`, main.py L3074-3076; SYS L648-708)
  go to OP (A10's); the cost-model file `slippage_model.yaml` (`SlippageConfig`, core/config_loader.py L2445) goes to
  `SlippageEngine` (main.py L2515) and is not passed to SR or ST. The recorder has no `enabled` key of its own: it is
  constructed whenever the try at main.py L3093-3101 succeeds (P6-S013).
  Check (P6 CHECK A): CONFIRMED — grep of SR and ST for `slippage_control`, `entry_gate`, `slippage_bands`: no match (SR's own parameter is `price_bands`, L104, L109); main.py L3074-3076, L2513-2516 (`SlippageEngine(app_config.slippage, instrument_cache)` at L2515); core/config_loader.py L2445; SYS L648-708.
- P6-S112 [INTERPRETATION] (L1-056, A11 side) The execution-slippage recorder's own settings and tables are therefore one
  key, `slippage_bands` (P6-S109), and three tables, `order_execution_log`, `market_execution_context` and
  `trade_slippage_log`, which it writes and no trading code reads (P6-S087, P6-S088). It is a raw-data layer separate
  from the entry-slippage control that OP applies; the one shared input is the band list, which OP also reads (main.py
  L3077) and uses through the same `get_price_band` function (OP L247, L989). The cross-check of an override key against
  the band labels (SYS L695 "Price-band keys MUST match a label in `slippage_bands`") is not made by
  `validate_slippage_overrides`, whose parameters are the overrides, symbols and strategies (OP L279-286); that check is
  A10's (pointer only).
  Check (P6 CHECK A): CONFIRMED — INTERPRETATION; SYS L695; OP L279-286.

### 8.4 The schema comment against the innings cap (L1-017 item 8)
- P6-S113 [FACT] (L1-017 item 8) The tracker takes its innings cap from `shadow_tracker.max_innings` (main.py L2954;
  committed 3, SYS L505), validated to 1..5 (core/config_loader.py L1145-1150); its code default 3 (ST L129) is not used
  on the committed wiring (P6-S107). The schema says "UNIQUE(trade_id, inning_number): each trade can have at most 3
  innings." (core/schema.sql L738) and "Innings 2 and 3 are simulated" (L735-736). The DDL has `UNIQUE(trade_id,
  inning_number)` (L761) and no CHECK on `inning_number` (L743-763).
  Check (P6 CHECK A): CONFIRMED — main.py L2954; SYS L505; core/config_loader.py L1145-1150; ST L129; core/schema.sql L735-736, L738, L743-763, L761.
- P6-S114 [INTERPRETATION] (L1-017 item 8) The comment agrees with the committed value and with the code default (3),
  but not with the validated range: with `max_innings` 4 or 5 the tracker would cascade to innings 4 and 5 (ST L606),
  and the table would accept them, since a UNIQUE constraint only forbids a second row with the same pair (SQLite
  semantics). The constraint does not enforce "at most 3"; the cap is the configuration value alone.
  Check (P6 CHECK A): CONFIRMED — INTERPRETATION (SQLite semantics of UNIQUE); ST L403, L606.
- P6-S115 [FACT] (R-22, R-25, A11 side) `shadow_tracker` (SYS L492, three keys): all three keys are read (main.py
  L2954-2956) and each is used by ST (P6-S106 to P6-S108). `slippage_bands` (SYS L712, one key): read at main.py L3097
  (SR) and L3077 (OP), used by SR at L190 and L228 (P6-S109). Other non-test readers of the YAML key, for display only:
  ops_dashboard/backend/services/config_view.py L50, L266, L527-528 and reports/daily_trade_review.py L1278 (A15's,
  pointer); the dashboard's slippage panel uses five buckets of its own and says that they are not the configured
  bands (ops_dashboard/backend/services/slippage_analytics.py L82-91).
  Check (P6 CHECK A): CONFIRMED — main.py L2954-2956, L3077, L3097; SR L190, L228; ops_dashboard/backend/services/config_view.py L50, L266, L527-528; reports/daily_trade_review.py L1278; ops_dashboard/backend/services/slippage_analytics.py L82-91. The same config view also files the `shadow_tracker` section under "Execution" for display (config_view.py L45).

## 9. Locks, threads, callbacks and errors (H30, H32); precision and invalid values (C11)

### 9.1 Threads per path (H30)
- P6-S116 [FACT] Summary of the threads named in sections 2 to 5. SR `_on_order_filled`: the single worker of the
  `OrderFilled` executor (core/events.py L290-296, prefix "ev_OrderFilled"). SR `_on_position_closed`: the single worker
  of the `PositionClosed` executor (prefix "ev_PositionClosed"). ST `_on_position_closed`: the publisher's thread,
  "order-monitor" (OP), the main thread or "order_reconciler_poll" (reconciler and CNC GTT monitor) (P6-S075 to
  P6-S077). ST `_on_eod_complete`: "eod_squareoff_poll", the main thread (restart recovery) or the thread of a
  `release_used` caller (daily-loss `fire_now`) (P6-S078). ST `on_tick`: "live-feed-consumer" (data/live_feed.py
  L142-147; P6-S006). ST `is_tracking`: the signal processor's caller threads (P6-S083). ST `__init__` and
  `set_instrument_cache`: the main thread at start-up (P6-S003, P6-S005). SR `__init__`: the main thread (P6-S008).
  Check (P6 CHECK A): CONFIRMED — Summary of the threads in P6-S003 to P6-S083 as checked; the feed thread is "live-feed-consumer-restarted" after a restart (data/live_feed.py L648-651).
- P6-S117 [FACT] SR is the only asynchronous subscriber in the code base: `async_dispatch` is keyword-only
  (core/events.py L268-274), git grep of `async_dispatch` in non-test `.py` files outside core/events.py finds SR
  L113-114 only, and every non-test bus `.subscribe(` call (broker/zerodha_adapter.py L477, main.py L3847, L3858,
  orders/order_manager.py L144, OP L693, L697, L700, ST L194-195, SR L113-114) passes no other `async_dispatch`. So
  the recorder's two executors are the only threads the bus creates (core/events.py L291-295).
  Check (P6 CHECK A): CONFIRMED — core/events.py L268-274, L290-298; git grep of `async_dispatch` in non-test `.py` files outside core/events.py: SR L113-114 only; every non-test bus `.subscribe(` call is at broker/zerodha_adapter.py L477, main.py L3847, L3858, orders/order_manager.py L144, OP L693, L697, L700, ST L194-195, SR L113-114 (data/live_feed.py L190, L352 and OP L3404 are feed subscriptions, not bus ones).
- P6-M03 [INTERPRETATION] (H30) The tracker's synchronous handlers delay their publishers' threads. With `enabled` true,
  `_on_position_closed` runs on the publisher's thread (core/events.py L325-327) the trades read (ST L280-283), the
  inning-1 INSERT in a `BEGIN IMMEDIATE` transaction that can wait up to the 30 s busy timeout (core/state_store.py L112,
  L2807; L531 opens the transaction), the alert's trades read and the synchronous `notifier.send` call (ST L705-708,
  L737-742; what `send` does is A14's), `is_market_open` and possibly the inning-2 INSERT (ST L517). For OP's publish this
  is the "order-monitor" thread inside `_handle_exit_fill` (P6-S075), so the monitor's poll cycle for every watched order
  and OP's remaining exit-fill steps (OP L2488 onwards) wait for it; for the reconciler and the CNC GTT monitor it is
  their reconcile pass. `_on_eod_complete` likewise runs every close's UPDATE (under the tracker's lock) and alert on the
  EOD publisher's thread, inside FundManager's RLock on the daily-loss path (P6-S120). The draft names the threads
  (P6-S040, P6-S069, P6-S116) and the waits on the tracker's lock (P6-S120), but not this delay of the publishers. Not
  reached at the committed `enabled: false` (P6-S013).
  (added at check: P6 CHECK section B)
  (corrected at E4: Round 6 record, section 3, MISSED M03, line fix)
  Resolution (Round 6 record, section 3, MISSED M03): ADOPTED, with one line fix: BEGIN IMMEDIATE is SS L531 (the check
  says L536, which is the ROLLBACK). Not reached at `enabled: false` (SYS L504).
  Check wording (changed text):
  > L2807; L536 opens the transaction), the alert's trades read and the synchronous `notifier.send` call (ST L705-708,

### 9.2 Locks (H30)
- P6-S118 [FACT] SR has no lock (grep of SR: no `threading` or `Lock`); its instance state, `_store`, `_bus`, `_log`,
  `_bands` and `_adapter`, is assigned only in `__init__` (SR L106-110) and only read afterwards. Each handler runs on
  one worker (P6-S015), so no two executions of the same handler overlap. The store has no Python lock (grep of
  core/state_store.py: no `Lock()`); each thread uses its own SQLite connection (L215-225), writes run in `BEGIN
  IMMEDIATE` transactions (L505-543), and every connection sets `busy_timeout = 30000` (L107-113).
  Check (P6 CHECK A): CONFIRMED — grep of SR: no `threading` or `Lock`; SR L106-110; grep of core/state_store.py: no `Lock(` (only `threading.local`, L192); core/state_store.py L215-225, L505-543, L107-113.
- P6-S119 [FACT] ST has one `threading.RLock` (ST L153), taken at L215 (`is_tracking`), L252 (`on_tick`), L437, L447
  and L455 (`_on_eod_complete`), L526 (`_start_simulated_inning`) and L560 (`_close_inning`). Under it the code reads or
  changes only the in-memory dicts and flags, except at L560-580, where it calls `self._store.update_inning_close(...)`
  (L562-571, a write in a `BEGIN IMMEDIATE` transaction, core/state_store.py L2836-2870) with the lock held (comment
  L555-559 "Update DB + remove from active under lock"). The comment at L261, "Process hits outside lock to avoid
  holding lock during DB writes", describes only `on_tick`'s loop, which calls `_close_inning` after releasing the lock
  of L252. Not under the lock: `insert_inning` (L387-394, L516-523), the trade reads (L280-283, L611-615), the alert's
  read and `notifier.send` (L705-708, L737-742) and `is_market_open` (L405, L608).
  Check (P6 CHECK A): CONFIRMED — Every `with self._lock` in ST: L215, L252, L437, L447, L455, L526, L560 (grep); the store write at L562-571 is inside the `with` of L560; comments L261 and L555-559; `_close_inning` is never called with the lock held (L262-265 and L449 are outside their `with` blocks).
- P6-S120 [INTERPRETATION] With `enabled` true, a thread in `update_inning_close` can hold the tracker's lock for as long
  as SQLite waits for the database write lock, up to the 30 s busy timeout, and every other thread that needs the lock
  waits with it: the signal processor's `is_tracking` (P6-S083), the feed consumer's `on_tick` (and with it the candle
  store's next ticks, since both share the dispatcher, main.py L2964-2969) and the EOD handler. No lock-order cycle is
  visible from ST: under its lock it takes no other Python lock and calls nothing that calls back into ST. The EOD
  handler can be entered with FundManager's RLock held, because the daily-loss callback runs inside `with self._lock:`
  of `release_used` (capital/fund_manager.py L1261, L1356-1361; A13's), so that path takes FundManager's lock and then
  the tracker's; nothing under the tracker's lock calls FundManager. At the committed `enabled: false` the lock is never
  taken after start-up (P6-S013).
  Check (P6 CHECK A): CONFIRMED — INTERPRETATION (SQLite busy-wait semantics); core/state_store.py L112 (`busy_timeout = 30000`), L2853; main.py L2964-2969; capital/fund_manager.py L354 (`RLock`), L1261, L1361 (no store transaction is open around the callback in `release_used`).

### 9.3 Exceptions and their final handlers (H32)
- P6-S121 [FACT] Recorder, by failure: (1) enrichment reads: `except Exception: pass` (SR L283-284), no trace; (2) the
  quote read, including a rate-limit error: `except Exception: pass` (L173-174), no trace (P6-S026); (3) the three
  inserts: `_best_effort_insert` returns False without a log (core/state_store.py L2554-2571), result unread (P6-S091);
  (4) the trade read of the roll-up: `except Exception: return None` (SR L298-299), then a silent return (L188-189);
  (5) anything else in either handler body: WARNING "slippage_recorder: order-filled record failed: %s" (L151-152) or
  "slippage_recorder: position-closed roll-up failed: %s" (L191-192); (6) an exception escaping a handler (none can
  escape the two `try` blocks above except one raised by the WARNING call itself): `_run_async_handler` logs ERROR and
  drops it (core/events.py L354-365). No path of the recorder raises into a publisher.
  Check (P6 CHECK A): CONFIRMED — SR L283-284, L173-174, L298-299, L188-189, L151-152, L191-192; core/state_store.py L2554-2571; core/events.py L354-365.
- P6-S122 [INTERPRETATION] One recorder-related exception can reach publishers: `publish` submits to the recorder's
  executors with no try (core/events.py L317-319) before it runs the synchronous subscribers (L321-336). Python's
  `ThreadPoolExecutor.submit` raises `RuntimeError` after its executor is shut down or once the interpreter's exit
  sequence has begun. No non-test code calls `EventBus.shutdown` (P6-S103), so in the committed code this can occur
  while the process exits with daemon threads still running, and also when a submit made before a worker has been
  started cannot start the worker thread (`Thread.start` raises `RuntimeError`; Python semantics); then a `publish(OrderFilled)` or
  `publish(PositionClosed)` raises before OP's or the tracker's synchronous handler runs, and the publisher's handler
  receives a `RuntimeError` instead of an `EventDispatchError` (for the monitor, `_poll_cycle`'s `except Exception`,
  broker/order_monitor.py L625-630). Whether a fill can be published in that window is A01's (how the Live process
  stops) and A04's.
  (corrected at check: P6 CHECK A, P6-S122)
  (corrected at E4: Round 6 record, section 3, S122, precision by Claude)
  Check (P6 CHECK A): CORRECTED — INTERPRETATION stands; the exclusive clause "this can occur only while the process exits" is corrected: `ThreadPoolExecutor.submit` also raises when no worker exists yet and the worker thread cannot be started (a `RuntimeError` from `Thread.start`, Python semantics), whenever the executor has no live worker. The rest (core/events.py L317-319 before L321-336; no `EventBus.shutdown` call; the monitor's `_poll_cycle` catch, broker/order_monitor.py L625-630) is right.
  Resolution (Round 6 record, section 3, S122): UPHELD, with a precision by Claude: the case applies to a submit made
  before a worker has been started (the check: "whenever the executor has no live worker").
  Draft wording:
  > - P6-S122 [INTERPRETATION] One recorder-related exception can reach publishers: `publish` submits to the recorder's
  > executors with no try (core/events.py L317-319) before it runs the synchronous subscribers (L321-336). Python's
  > `ThreadPoolExecutor.submit` raises `RuntimeError` after its executor is shut down or once the interpreter's exit
  > sequence has begun. No non-test code calls `EventBus.shutdown` (P6-S103), so in the committed code this can occur
  > only while the process exits with daemon threads still running; then a `publish(OrderFilled)` or
  > `publish(PositionClosed)` raises before OP's or the tracker's synchronous handler runs, and the publisher's handler
  > receives a `RuntimeError` instead of an `EventDispatchError` (for the monitor, `_poll_cycle`'s `except Exception`,
  > broker/order_monitor.py L625-630). Whether a fill can be published in that window is A01's (how the Live process
  > stops) and A04's.
- P6-S123 [FACT] Tracker, by entry point (handlers at their final level): (1) `_on_position_closed`: the trades read
  (ST L280-283), the `float` conversions (L304, L315-316), `_parse_ts`'s non-`ValueError`/`TypeError` failures, the
  cascade's `is_market_open` (L405) and anything raised in `_start_simulated_inning` outside its insert try (L481-513)
  are not caught in ST; they reach the bus, which logs ERROR and raises `EventDispatchError` to the publisher
  (core/events.py L321-345), whose handlers are OP L2481-2486, orders/order_reconciler.py L1416-1421 and
  orders/cnc_gtt_monitor.py L602-603 (P6-S075 to P6-S077); the inning-1 insert and the alert are caught in ST (L387-394,
  L743-747). (2) `_on_eod_complete`: `_today_ist` (L429) and `_close_inning`'s steps before its update try (L543-553)
  are not caught; the update (L561-579) and the alert are; "EOD" never cascades (L605); an escaping exception reaches
  the EOD publisher's `except Exception: log_exception(...)` (orders/eod_squareoff.py L526-527). (3) `on_tick`: an
  unknown token is caught (WARNING, L235-243); `float(tick["last_price"])` (L245), `float` of `bid`/`ask` (L248-249),
  and in `_close_inning` the cascade's `fetch_all` (L611-615), `is_market_open` (L608) and `_start_simulated_inning`
  outside its insert try are not caught; they leave `on_tick`, then the dispatcher (no try, main.py L2964-2969), and
  are caught by the feed's callback guard, which logs `log_exception` and CRITICAL "LiveFeedManager: subscriber callback
  raised exception and was caught to protect consumer thread" (data/live_feed.py L602-618; A05's). (4) `is_tracking`
  raises nothing of its own; the signal processor turns any exception into SHADOW_TRACKER_ERROR (P6-S082). (5)
  Construction: the EOD-log read is caught (L173-182); anything else raised in `__init__` reaches main.py, which has no
  try there (P6-S003; A01's).
  (corrected at check: P6 CHECK A, P6-S123)
  Check (P6 CHECK A): CORRECTED — Reference only: the EOD publisher's `except Exception: log_exception(...)` is orders/eod_squareoff.py L526-527 (not L525-526). The rest stands: ST L280-283, L304, L315-316, L405, L481-513, L387-394, L743-747, L429, L543-553, L561-579, L605, L235-249, L611-615, L608; OP L2481-2486; orders/order_reconciler.py L1416-1421; orders/cnc_gtt_monitor.py L602-603; data/live_feed.py L602-618; core/events.py L321-345.
  Draft wording:
  > - P6-S123 [FACT] Tracker, by entry point (handlers at their final level): (1) `_on_position_closed`: the trades read
  > (ST L280-283), the `float` conversions (L304, L315-316), `_parse_ts`'s non-`ValueError`/`TypeError` failures, the
  > cascade's `is_market_open` (L405) and anything raised in `_start_simulated_inning` outside its insert try (L481-513)
  > are not caught in ST; they reach the bus, which logs ERROR and raises `EventDispatchError` to the publisher
  > (core/events.py L321-345), whose handlers are OP L2481-2486, orders/order_reconciler.py L1416-1421 and
  > orders/cnc_gtt_monitor.py L602-603 (P6-S075 to P6-S077); the inning-1 insert and the alert are caught in ST (L387-394,
  > L743-747). (2) `_on_eod_complete`: `_today_ist` (L429) and `_close_inning`'s steps before its update try (L543-553)
  > are not caught; the update (L561-579) and the alert are; "EOD" never cascades (L605); an escaping exception reaches
  > the EOD publisher's `except Exception: log_exception(...)` (orders/eod_squareoff.py L525-526). (3) `on_tick`: an
  > unknown token is caught (WARNING, L235-243); `float(tick["last_price"])` (L245), `float` of `bid`/`ask` (L248-249),
  > and in `_close_inning` the cascade's `fetch_all` (L611-615), `is_market_open` (L608) and `_start_simulated_inning`
  > outside its insert try are not caught; they leave `on_tick`, then the dispatcher (no try, main.py L2964-2969), and
  > are caught by the feed's callback guard, which logs `log_exception` and CRITICAL "LiveFeedManager: subscriber callback
  > raised exception and was caught to protect consumer thread" (data/live_feed.py L602-618; A05's). (4) `is_tracking`
  > raises nothing of its own; the signal processor turns any exception into SHADOW_TRACKER_ERROR (P6-S082). (5)
  > Construction: the EOD-log read is caught (L173-182); anything else raised in `__init__` reaches main.py, which has no
  > try there (P6-S003; A01's).
- P6-S124 [INTERPRETATION] Consequence of P6-S123 (3): an exception from the tracker for one tick ends the dispatcher's
  loop for the rest of that batch, so neither the candle store nor the tracker receives the remaining ticks of the batch
  (main.py L2965-2969). This requires `enabled` true (false as committed, P6-S013) and ticks reaching the tracker
  (UNKNOWN / NOT ESTABLISHED in production, P6-S052).
  Check (P6 CHECK A): CONFIRMED — INTERPRETATION; main.py L2965-2969 (no try); data/live_feed.py L602-618 (the feed's loop then goes on to its next callback).

### 9.4 Precision (C11)
- P6-S125 [FACT] Recorder: prices are stored as received, unrounded: `intended_price`, `actual_price` (SR L136-137),
  `ltp`, `bid_price`, `ask_price` (L177-178), and in the roll-up the trade's own `entry_signal_price`,
  `entry_fill_price`, `sl_trigger_price`, `sl_fill_price`, `tgt_price`, `tgt_fill_price` (L229-235). Derived figures
  are rounded to 4 places: `slippage_rs`, `slippage_pct` (L138-139), `spread_rs`, `spread_pct` (L179-180), the roll-up's
  slippage amounts and percentages, `planned_sl_distance`, `planned_rr`, `actual_rr` and `rr_damage_pct` (L230-242).
  No tick-size value is read or applied (grep of SR for `tick`: no match).
  Check (P6 CHECK A): CONFIRMED — SR L136-139, L177-180, L229-242; grep of SR for `tick`: no match.
- P6-S126 [FACT] Tracker: no figure is rounded or snapped (grep of ST for `round(` and `tick_size`: no match). Inning 1
  takes the trade row's floats and the event's `exit_price` (P6-S043, P6-S044); a simulated inning's entry is the
  previous inning's exit price (ST L482), its stop and target are `entry * (1 ± pct)` (L678-683), so in general not on
  the instrument's tick grid; `pnl_per_share` and `pnl_pct` are unrounded (L803-810); only the log and alert texts format
  2 places (L530-531, L583-585, L717, L721, L725). `_check_hit` compares with `<=` and `>=`, an equal price counting as a
  hit (L784-799).
  Check (P6 CHECK A): CONFIRMED — grep of ST for `round(` and `tick_size`: no match; ST L482, L678-683, L803-810, L530-531, L583-585, L717, L721, L725; comparisons at L790-799 (L784-786 is the docstring).

### 9.5 Invalid and missing values (C11)
- P6-S127 [FACT] Recorder: a zero or missing figure is treated as absent through `or None` or a truthiness test:
  `expected_price` 0 gives `intended_price` NULL and no slippage (L123, L125-126); `slippage_pct` 0 gives NULL (L139);
  `filled_qty` 0 gives NULL (L141); in the roll-up a 0.0 `entry_target_price`, `entry_actual_price`, `sl_initial`,
  `tgt_initial` or `exit_price` suppresses every figure that needs it (L203-217), and an `entry_target_price` equal to
  `sl_initial` gives `planned_sl_distance`, `planned_rr` and `rr_damage_pct` NULL (L204, L210-211, L238, L64-73). A side
  other than "LONG" or "BUY" (case-folded) is computed as short (L40-41), so an empty or unknown side is not rejected;
  the roll-up stores an empty direction as "?" (L227). No check rejects a negative price. A band label that does not
  parse is skipped (L90-91; P6-S036).
  Check (P6 CHECK A): CONFIRMED — SR L123-126, L139, L141, L203-217, L204, L210-211, L238, L64-73, L40-41, L227, L90-91.
- P6-S128 [FACT] Tracker: a direction other than "LONG" is handled as SHORT in `_check_hit` (L788-799), `_calc_pnl`
  (L805-808) and `_compute_sl_tgt` (L678-683); `_calc_pnl` returns `pnl_pct` 0.0 for a falsy entry (L809);
  `_compute_sl_tgt` falls back to 0.01 and 0.02 for a falsy or non-positive trade entry (L671-676); `_parse_ts` returns
  the current time for an empty or unparseable timestamp, without a log (L864-881); durations are clamped at 0 (L363,
  L551); bid or ask that is 0.0, `None`, negative or not a number falls back to the LTP because the test is `bid > 0.0`
  or `ask > 0.0` (L248-249, L789, L795). The feed discards a tick whose `last_price` is `None` or 0.0 before dispatch
  (data/live_feed.py L577-586) and checks nothing else; ST checks nothing further on `last_price`.
  Check (P6 CHECK A): CONFIRMED — ST L788-799, L805-809, L671-683, L864-881, L363, L551, L248-249, L789, L795; data/live_feed.py L577-586. ("Not a number" holds for NaN; a non-numeric string would raise at L248-249, which P6-S123 (3) already lists as uncaught.)
- P6-S129 [INTERPRETATION] A NaN `last_price` would pass both checks: every comparison with NaN is false, so
  `_check_hit` returns no hit, while the value is stored in `_last_price` (L253) and would become an inning's EOD close
  price (L448), with NaN profit figures; SQLite stores a NaN bound as a double as NULL. A NaN `slippage_pct` from the
  monitor is truthy and would be written the same way (SR L139). Whether the broker's tick or order data can carry NaN
  is A05's and A04's; not established here.
  Check (P6 CHECK A): CONFIRMED — INTERPRETATION (Python and SQLite semantics); ST L253, L448; SR L139.

## 10. The A15 boundary

- P6-S130 [FACT] scripts/reconstruct_excursions.py (538 lines; boundary only, not studied): it reads `trades`
  (`SELECT trade_id, symbol, direction, entry_actual_price, entry_time, exit_time FROM trades WHERE status IN
  ('CLOSED','CLOSED_MANUAL') ...`, L244-252) and `candles` (L105, L128, L323), and its header names its output
  "INSERT OR REPLACE trade_excursions" (L11). The file contains none of `innings`, `order_execution_log`,
  `trade_slippage_log`, `market_execution_context` or `slippage` (grep of the file). So no record of the recorder or
  the tracker feeds it; the `trades` rows it reads are written by A11's other parts (the close path, P4's), and OP's
  comment names the script as the place where MFE/MAE are reconstructed after EOD (OP L2396-2402).
  Check (P6 CHECK A): CONFIRMED — scripts/reconstruct_excursions.py is 538 lines; `SELECT {cols} FROM trades WHERE status IN ('CLOSED','CLOSED_MANUAL') ...` at L244-252; `candles` reads L105, L128, L323; header L11; grep of the file for the four table names and `slippage`: no match; OP L2396-2402.
- P6-S131 [FACT] Other non-test readers of the four tables (re-searched with a recursive grep over `.py`, `.sh`, `.sql`
  and `.js` files, D-07 exclusions, non-test paths; P6-S087), as pointers, not studied:
  (1) ops/control_tower/freshness.py L99-103: count and latest fill time of `order_execution_log` (A15, Control Tower;
  the L1-018 and L1-019 owner texts name A15 for the Control Tower and freshness);
  (2) ops_dashboard/backend/readers/db_reader.py: `order_execution_log` (L1497, L2256, L2441, L3053, L3599, L3643),
  `trade_slippage_log` (L1482, L1729, L1791), `innings` (L956, L1541) (A15: "ops_dashboard readers (A15)", study plan
  B3); the dashboard's services ops_dashboard/backend/services/execution_analytics.py, slippage_analytics.py and
  ops_dashboard/backend/api/analytics.py name the tables only in comments and strings;
  (3) reports/daily_report.py L127 (`innings`, through `get_innings_for_date`) and reports/daily_trade_review.py L379,
  L1442, L1797, L1863-1868 (`trade_slippage_log`): the owner is not named in the P6 inputs;
  (4) scripts/backup_restore_drill.py L58: `innings` in a table list; the owner is not named in the P6 inputs;
  (5) the order reconciler (ORC, A12's): no read; only its docstring at orders/order_reconciler.py L2385-2388 names the
  recorder and the tracker as `PositionClosed` subscribers.
  `market_execution_context` has no reader at all (P6-S087).
  Check (P6 CHECK A): CONFIRMED — ops/control_tower/freshness.py L99-103; db_reader lines as listed; reports/daily_report.py L127; reports/daily_trade_review.py L379, L1442, L1797, L1863-1868; scripts/backup_restore_drill.py L58; orders/order_reconciler.py L2385-2388 (docstring). The plan's B3 names "ops_dashboard readers (A15)" (plan L56-60); the L1-018 and L1-019 owner texts name A15 as stated (ledger Revision 3).
- P6-S132 [FACT] The tracker's one call into A15's code is the effect-telemetry handle (ST L138, L481; P6-S070), whose
  registry entry is config/expected_managers.yaml L205-211 (A15's); the recorder makes no such call (grep of SR for
  `effect`: no match).
  Check (P6 CHECK A): CONFIRMED — ST L52, L138, L481; grep of SR for `effect`: no match; config/expected_managers.yaml L205-211.
- P6-S133 [INTERPRETATION] None of the readers in P6-S130 and P6-S131 feeds a trading decision (P6-S088); what each
  does with the rows, and whether the reports' figures are right, are their owners' questions.
  Check (P6 CHECK A): CONFIRMED — INTERPRETATION; rests on P6-S087, P6-S088, P6-S130, P6-S131.

## 11. Inherited items and M1 records (ID -> statements)

Each entry copies the item's ID, original owner, classification, status and treatment from ledger Revision 3
unchanged (an ellipsis "…" is the ledger's own); nothing is reclassified. The answers are A11-side facts only.

### 11.1 Statements added for this section
- P6-S134 [FACT] (L1-038, P6 side) SR L159 is the recorder's only call of `get_quote_raw` (grep of SR), made on the
  `OrderFilled` executor's worker (P6-S116), inside the quote `try:` (L157-174). A failed read raises out of
  `get_quote_raw` as the translated exception (broker/zerodha_adapter.py L1821-1824); for a 429 the translator
  `_translate_broker_exception` (L2035) takes `category = _CATEGORY_MAP.get(operation, "order")` with operation
  "get_quote_raw" (L1823, L2053), and `_CATEGORY_MAP` (L254-269) has no "get_quote_raw" key, so it penalizes the
  "order" category (L2054-2056) and returns `BrokerRateLimit429Error` (L2071-2075), while the call had taken its token
  from the "quote" bucket (L1818) and resets the "quote" attempts only on success (L1825). The recorder catches every
  such error with `except Exception: pass` (SR L173-174): no log, no retry, and the context row is still written with
  `bid_price`, `ask_price`, the spreads, the quantities and `volume_traded` NULL (P6-S027). A refusal by the limiter
  before the call is caught the same way (P6-S026).
  Check (P6 CHECK A): CONFIRMED — SR L157-174 (only `get_quote_raw` call, L159; grep of SR); broker/zerodha_adapter.py L1818, L1821-1825, L2035-2077, L2053 (`_CATEGORY_MAP.get(operation, "order")` with operation "get_quote_raw"), L2054 (`_compute_429_backoff_delay` also increments the "order" attempt counter, L2010-2028), L2056 (`penalize`), L2071-2077; `_CATEGORY_MAP` L254-269 has no "get_quote_raw" key. Writer's open point 1: see section D.
- P6-S135 [INTERPRETATION] (L1-038, P6 side) Because the recorder reads a quote after every Live `OrderFilled`
  (P6-S025), a broker 429 on that read penalizes the "order" category, which is the category of the order calls
  (`place_order`, `cancel_order`, `modify_order`, `get_order_history`, `delete_gtt`, broker/zerodha_adapter.py L255-258,
  L268) that A11's protection and exit paths make. The size and effect of that freeze are A04's (part RL); at A11's side
  the recorder's post-fill quote is one route by which a rate-limit response to a telemetry read reaches the order
  category. The recorder sets no limit of its own on these reads (grep of SR: no counter or delay).
  Check (P6 CHECK A): CONFIRMED — INTERPRETATION; broker/zerodha_adapter.py L255-258, L268; grep of SR: no counter or delay.
- P6-S136 [FACT] (R-04, A11 side) The store's three innings readers are `get_innings_for_trade` (core/state_store.py
  L2872-2887), `get_innings_for_date` (L2889-2904) and `get_inning_summary_by_date` (L2906-2942). Search: git grep of
  the three names over every file except tests (D-07 exclusions; code, ops_dashboard/, scripts/, reports/, docs/). The
  one non-test call is reports/daily_report.py L127 (`get_innings_for_date`). `get_innings_for_trade` and
  `get_inning_summary_by_date` occur only at their definitions, in ST's module docstring (L30-31, "SH10 -- 4
  state_store helpers: insert_inning, update_inning_close, get_innings_for_trade, get_innings_for_date") and in docs/
  (for example docs/report_data_contract.md L421 and docs/phase_c_cutover_runbook.md L142: "backfillable via
  `state_store.get_inning_summary_by_date`"). The summary method's docstring names a caller that "pivots this flat list
  ... (the multi-inning report view — deferred to W13; formerly reports/daily_review.py, retired)" (L2912-2913).
  Neither SR nor ST calls any of the three (P6-S099).
  Check (P6 CHECK A): CONFIRMED — core/state_store.py L2872-2887, L2889-2904, L2906-2942, L2912-2913; git grep (tests excluded, docs included): only call reports/daily_report.py L127; ST L30-31; docs/report_data_contract.md L421; docs/phase_c_cutover_runbook.md L142; also older specs under docs/web_claude/ name the methods (no caller).

### 11.2 Primary items (12)
- L1-017 A03 H-10 — Comments, banners and defaults that differ from the DDL or from what the writers do.
  Owner: A03 (comments); A15 (items 6 and 7), A11 (item 8), A09 or A18 (item 3), A20 (item 5), A01 (item 2, with
  W-18), A10 and A12 (item 9, the values). Classification: ISSUE; FACT; HISTORICAL. Status: AGREED. Treatment: A03
  treatment group TG13 (AGREED, 11-Nov-2026). Question [P6], item 8: the innings cap's source and the schema comment.
  Answer: P6-S107, P6-S113, P6-S114 (the cap is `shadow_tracker.max_innings`, committed 3, validated 1..5, code default
  3 unused; the comment "at most 3 innings" matches 3 but not the range, and the UNIQUE constraint does not enforce it);
  related comment and writer differences at A11's side: P6-S092 ("OPEN" never written), P6-S070 (registry line
  numbers), P6-S041 (the `enabled` docstring).
- L1-018 A03 H-17 — Tables written but never read in non-test code. Owner: A11 (`market_execution_context`), A15
  (`trade_journal`, Control Tower), A12 (`eod_broker_reconciliation`), A05 (`fno_ban`); A03 (tables). Classification:
  ISSUE; FACT. Status: AGREED. Treatment: A03 treatment group TG7 (AGREED, 11-Nov-2026). Question [P6]: which A11 code
  writes `market_execution_context`, and does any A11 code read it. Answer: P6-S025, P6-S027, P6-S089 (written only
  by `SlippageRecorder._record_context`, SR L175-182, through `insert_market_execution_context`, once per Live
  `OrderFilled`); P6-S087, P6-S131 (no reader in any non-test file, A11's included).
- L1-019 A03 P-01 — `update_eod_squareoff_log_complete` does not signal a missing row, so the documented fallback
  cannot run on the route it exists for. Owner: A03 (the method's contract and rowcount); A12 (the `_fire` fallback and
  `_check_restart_recovery`); A01 (`detect_startup_scenario`); A11 (`ShadowTracker`); A15 (freshness). Classification:
  ISSUE; KNOWN DEFECT (provisional); FACT; INTERPRETATION; HISTORICAL. Status: AGREED. Treatment: A03 treatment group
  TG5 (AGREED, 11-Nov-2026). Question [P6]: how the tracker learns that EOD completed, and what happens to its open
  innings when the row is missing. Answer: P6-S099, P6-S101, P6-S102 (in-process from the event, which `_fire`
  publishes whatever the log write did; after a restart only from the row, read without a status test; with no row
  `_eod_fired` stays False; before the close the EOD module's recovery fire publishes the event on the main thread
  before other publishers start, and after the close `is_market_open` stops any cascade; a raise before step 6 on that
  no-row recovery route ends the start-up itself (orders/eod_squareoff.py L1887; main.py L3866), so no window with a
  running tracker remains on that route; innings open in the stopped process are lost from memory); P6-S061 to P6-S064,
  P6-S078, P6-S100.
  Answer corrected at check: P6 CHECK section C, L1-019 ("A raise before step 6 on the no-row recovery route ends the
  start-up (orders/eod_squareoff.py L1887; main.py L3866), so no "window" with a running tracker remains on that
  route."); Resolution (Round 6 record, section 3, section C): L1-019's note follows S102. Draft wording: the answer
  had no clause between "stops any cascade;" and "innings open in the stopped process"; the other fields are unchanged.
- L1-021 A03 Q-04 — `_best_effort_insert` swallows every failure without a trace, and every caller discards its
  result. Owner: A03 (the store method); A11 (the recorder's use of the result). Classification: ISSUE; FACT;
  INTERPRETATION. Status: AGREED. Treatment: A03 treatment group TG9 (AGREED, 11-Nov-2026). Question [P6]: does the
  recorder read the result, and what trace is left when an insert fails. Answer: P6-S022, P6-S027, P6-S029, P6-S091,
  P6-S121 (the recorder reads none of the three results, SR L149, L175, L190; a failed insert leaves no log, no counter
  and no row; the recorder's own WARNING lines, SR L151-152 and L191-192, are not reached by an insert failure).
- L1-027 A03 Q-25 — UNKNOWN: open shadow innings at a restart. Owner: A11. Classification: UNKNOWN / NOT ESTABLISHED.
  Status: UNKNOWN / NOT ESTABLISHED (no treatment). Treatment: OPEN. Question [P6]: what the tracker does at start-up
  with innings left open by an earlier process. Answer at A11's side: P6-S099, P6-S100 (A11 code establishes that the
  tracker neither loads nor closes nor updates them: `__init__` reads only the eod_squareoff_log row, and no non-test
  code reads `innings` back into the tracker or writes it outside W4 to W6); whether such rows exist in production
  stays UNKNOWN / NOT ESTABLISHED (P6-S100, section 12). The record's classification and status are unchanged.
- L1-038 A04 RD-01 — `get_quote_raw`: a broker 429 freezes and counts the `order` bucket, not the `quote` bucket the
  call took. Owner: A04 (part RD for this read; part OA for the translator's default category, P02-S327; part RL for
  the freeze and the bucket budget). Classification: ISSUE; KNOWN DEFECT (provisional); FACT; INTERPRETATION;
  HISTORICAL. Status: AGREED. Treatment: A04 treatment group TG11 (AGREED, 13-Nov-2026). Question [P6]: where the
  recorder calls `get_quote_raw` and what it does with a failed or rate-limited read. Answer: P6-S025, P6-S026,
  P6-S027, P6-S134, P6-S135.
- L1-048 A04 MO-05 [P6, P4] — On COMPLETE, a zero broker quantity or price is silently replaced by the requested
  quantity or the expected price. Owner: A04 (A10 and A11 for the consumers). Classification: ISSUE; FACT;
  HISTORICAL. Status: AGREED. Treatment: A04 treatment group TG20 (AGREED, 13-Nov-2026). Question [P6, P4]: do the
  recorder and the exit-fill path receive the substituted figures, and can they tell. Answer (recorder's side; P4
  answers the exit-fill path, P4-S096, P4-S097): P6-S038, P6-S039 (the recorder receives them and cannot tell; they
  reach `order_execution_log`, `market_execution_context.ltp` and, through the trades row, `trade_slippage_log`;
  P6-S096 item 7).
- L1-056 A04 CG-26 — The other "slippage" settings are not this part's modules'. Owner: A04 (A10, A11 for their
  settings). Classification: MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only). Status: n/a
  (MATCH). Treatment: n/a (MATCH). Question [P6]: the execution-slippage recorder's own settings and tables. Answer:
  P6-S109, P6-S111, P6-S112 (one key, `slippage_bands`; three tables written and read by no trading code; no
  `slippage_control`, `entry_gate` or `slippage_model.yaml` setting is read by SR); P6-S087, P6-S088.
- L1-057 A05 LF-12 — LTP mode only: in the published parser an LTP tick has no exchange time, volume or depth, so the
  LF6 fallback key matches nothing, the dispatcher substitutes the dispatc…. Owner: A05 (the feed); A01 (the
  dispatcher in `main.py`); part CA (what the candle store does with time and volume); A11 (the shadow tracker's use of
  `bid` and `ask`). Classification: ISSUE; FACT; INTERPRETATION; HISTORICAL. Status: AGREED. Treatment: A05 treatment
  group TG2 (AGREED, 17-Nov-2026). Question [P6]: where the tracker uses bid and ask, and what it does when they are
  0.0. Answer: P6-S049, P6-S050, P6-S051 (read at ST L248-249, used only for the stop test at L789 and L795; at 0.0 the
  stop is tested on the LTP for both directions; the close price is the LTP in every case), P6-S052, P6-S128.
- L1-069 A06 PQ-12 — Worker-side expiry: order of checks, limit, time zone, base. Owner: MATCH. Owner A06. Not
  counted here: the two base times and the stored `expires_at` (WA-10, IC-12), the missing lower bound (WA-06), the
  retry's re-test against the original age (PQ-04), the stale 60 s and 90 s texts (PQ-08); STUD…. Classification:
  MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only). Status: n/a (MATCH). Treatment: n/a
  (MATCH). Question [P6]: what `is_tracking` decides when the signal processor calls it, and what state it reads.
  Answer: P6-S081, P6-S082, P6-S083 (it reads `_enabled` and, under the lock, `_active_innings` only; False at the
  committed `enabled: false`; with `enabled` true, True while a simulated inning of that symbol is active), P6-S119,
  P6-S120 (lock wait).
- L1-070 A06 PQ-13 — Expiry on the resume paths (A07's gate path, A18's retest path; the A06 expiry rule). Owner: MATCH
  (no age check, as the retest docstring states and the gate docstring's list of checks implies). Owners A07 (gate)
  and A18 (retest); A06 (the expiry rule). The stale ":607 60s" text is PQ-08 (4); STUDY question 22's resumpti….
  Classification: MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only). Status: n/a (MATCH).
  Treatment: n/a (MATCH). Question [P6]: as PQ-12, on the two resume paths. Answer: P6-S082 (calls at SP L2048 in
  `continue_from_gate` and SP L2405 in `continue_from_retest`, through the same `_reject_if_shadow_inning_active`),
  P6-S083 (same reads and results as on the main path; the thread is the resume caller's).
- L1-082 A09 PD-01 — The module's "Single source of truth for SL and target price calculations" against the copies:
  the signal-time stop and targets written inline in the processor, the shad…. Owner: A09 (the module and its claim;
  the processor's formulas as A09 decision content, D-44 P1); A11 (the shadow tracker's derivation and its
  reachability); A13 (the kill switch's formula); A10 (its calls), interface. Classification: ISSUE (minor), with
  MATCH parts. FACT; HISTORICAL; INTERPRETATION. ISSUE part: the docstring's headline, "Single source of truth for SL
  and target pr…. Status: OPEN QUESTION. Treatment: A09 batch 2, group PD-B, T3: treatment OPEN (Open Issues Register
  A09-38). Question [P6]: where the tracker derives its stop and target, and whether that path is reachable on the
  committed wiring. Answer: P6-S065, P6-S066, P6-S067, P6-S068 (FIXED_PCT copy at ST L848-853 and A09 calls at L829-830
  and L854-855 inside `_derive_sl_tgt_from_strategy`, unreachable because no strategies dict is passed; the reachable
  path is the effective-percentage fallback at L670-685, and only with `enabled` true), P6-S044 (inning 1's
  `calc_tgt_price` site, also unreachable). A09's formulas are not re-audited. The A09 Open Issues Register entry
  A09-38 stays with A09.

### 11.3 Added sides (2)
- L1-010 A02 T-14 [P3, P6] — Strategy fields that are configured and that nothing reads (A02's part of the A07
  handoff). Owner: A02 (fields and files); A06, A07, A10, A11 (consumers). Classification: ISSUE; FACT; OPEN QUESTION.
  Status: AGREED. Treatment: Batch T3 group G3 (AGREED, 09-Nov-2026). P6's side (the shadow tracker's strategy-derived
  fields, ST L144, L327, L666): P6-S066 (no strategy dict reaches the tracker; `tgt_method`, `tgt_risk_reward`,
  `sl_method`, `sl_pct`, `sl_min_pct`, `sl_max_pct`, `tgt_pct` are read by no A11 reader on the committed wiring; the
  values used instead are the trade row's `tgt_initial` for inning 1 and the effective percentages, else 0.01 and 0.02,
  for later innings), P6-S003, P6-S065, P6-S110. P3 answers the smart_tgt fields first.
- L1-025 A03 Q-09 [P5, P6, P3] — Status setters without a from-state predicate or a match check (GTT, PB-01, retest,
  innings, order reconciliation), and the GTT legs update against its caller's "ACTIVE"…. Owner: A03 (setters); A11
  (GTT, innings, smart target), A18 (PB-01), A08 (retest), A12 (order reconciliation status). Classification: ISSUE;
  FACT; INTERPRETATION. Status: AGREED. Treatment: A03 treatment group TG5 (AGREED, 11-Nov-2026). P6's side (innings):
  P6-S057, P6-S090, P6-S092, P6-S093 (the innings close `update_inning_close` matches `trade_id` and `inning_number`
  only, with no from-state predicate and no row-count check; a late or repeated close overwrites all six exit fields;
  the KNOWN DEFECT test fails conditions (a) and (c), (c) at the committed `enabled: false`, and (b) holds); P6-S048
  (inning 1's INSERT is protected by the UNIQUE constraint). P5 answers the GTT side and P3 the smart-target side.
  Answer corrected at check: P6 CHECK section C, L1-025 ("KNOWN DEFECT condition analysis corrected: (a) and (c) fail,
  (b) holds (P6-S093, section A)."); Resolution (Round 6 record, section 3, S093 and L1-025; section C): L1-025's note
  follows S093. Draft wording: "the KNOWN DEFECT test fails condition (c) at the committed `enabled: false`"; the other
  fields are unchanged.

### 11.4 M1 records (ledger section 7), P6 first
- R-02 A03 H-03 [record L756; AFR L385] ISSUE; FACT; INTERPRETATION | AGREED. "All FK relationships are explicit"
  against identifier columns without a FOREIGN KEY. Owner text: A03; A09 (`fm_ledger` meaning), A11 (slippage tables),
  A20 (pre-flight tables). A11-side facts: P6-S090 (the three slippage tables have no FOREIGN KEY and no UNIQUE on
  `parent_trade_id`, `trade_id` or `order_id`; `innings` has its FOREIGN KEY, O1 v26); P6-S018, P6-S020, P6-S022
  (`order_execution_log.order_id` holds the internal `ord_<hex>` id, not the broker id that `orders.order_id` holds,
  and `parent_trade_id` is NULL when enrichment misses, so no key the recorder writes is checked against `orders` or
  `trades`).
- R-04 A03 Q-22 [record L2183; AFR L456] ISSUE; FACT | AGREED. Eight methods without a non-test caller, two of them
  with docstrings that describe a wiring that does not exist. Owner text: A03; A07 (screener), A11 (innings), A12
  (reconciliation readers), A16 (heartbeat reader). A11-side facts: P6-S136 (`get_innings_for_trade` and
  `get_inning_summary_by_date` have no non-test caller; `get_innings_for_date` is called by reports/daily_report.py
  L127; neither SR nor ST reads innings back), P6-S099.
- R-22 A02 K-60 [table L2327; not in AFR] MATCH (AUDIT table; not in AFR). `shadow_tracker` (L492; 3). Owner text: A11.
  A11-side facts: P6-S106, P6-S107, P6-S108, P6-S115 (three keys, each read at main.py L2954-2956 and used by ST),
  P6-S012, P6-S013.
- R-25 A02 K-69 [table L2336; not in AFR] MATCH (AUDIT table; not in AFR). `slippage_bands` (L712; 1). Owner text:
  A10, A11, A15. A11-side facts: P6-S109, P6-S115 (read at main.py L3097 for SR and L3077 for OP; used at SR L190 and
  L228), P6-S036 (what each label maps), P6-S084, P6-S085 (OP's use, A10's).
- R-34 A03 Q-44 [table L2271; not in AFR] MATCH (AUDIT table; not in AFR). Innings. Owner text: A11; A03. A11-side
  facts: P6-S046, P6-S055, P6-S056, P6-S057 (the three innings writes and their columns), P6-S089 to P6-S093
  (predicates, results, states), P6-S099, P6-S100 (no read-back at start-up), P6-S113, P6-S114 (DDL and cap).
- R-38 A04 RD-34 [table L2886; not in AFR] MATCH (AUDIT table; not in AFR). `get_quote_raw`: the raw return contract.
  Owner text: A04 (A10, A11, A13 callers). A11-side facts for the recorder (P6 answers first): P6-S025, P6-S026 (the
  call, `[f"NSE:{symbol}"]`, `.get(f"NSE:{symbol}")` of the raw dict or `{}`, `depth.buy[0]` and `depth.sell[0]`
  `price` and `quantity`, `volume` or `volume_traded`, `last_price` only when no fill price; `{}` in paper), P6-S027,
  P6-S134. P2 adds OP's `_fetch_ltp` side (P2-S143, as checked).

## 12. UNKNOWNs (H34) and points for the AUDIT

Nothing here is classified (no ISSUE, no MATCH). 12.1 lists what static reading cannot establish; 12.2 indexes points
for the AUDIT, each resting on the statements it names, whose labels stand unchanged. No proposal and no
recommendation is made.

### 12.1 What static evidence cannot establish (H34)
- P6-S137 [UNKNOWN / NOT ESTABLISHED] Static reading at the baseline cannot establish, for this code:
  (a) the production values of `shadow_tracker.enabled`, `max_innings`, `alert_per_inning` and `slippage_bands`
  (committed SYS L504-506, L712-718; P6-S106 to P6-S109), and so whether the tracker ran in production after the
  committed disable;
  (b) whether any tick reached the tracker in production and which tokens the feed subscribed (data/live_feed.py L191;
  OP L3404; P6-S052); the committed comment says none did (SYS L494-497, HISTORICAL);
  (c) whether innings left open by an earlier process (inning 2 or later with NULL exit fields) exist in the production
  database (P6-S100); L1-027 stays UNKNOWN / NOT ESTABLISHED on that point;
  (d) whether a Live process ever spans two trading days (P6-S064);
  (e) how the Live process stops, whether events still queued in the recorder's executors are then run or lost, and
  whether a publish can happen during the interpreter's exit (core/events.py L317-319, L347-351; P6-S103, P6-S122);
  (f) the content of an LTP-mode tick as the SDK delivers it (A05's; P6-S051);
  (g) whether broker tick or order data can carry NaN, negative or other invalid prices (P6-S129);
  (h) whether any `OrderFilled` carried a substituted quantity or price (broker/order_monitor.py L989-990, L1006-1007;
  P6-S039);
  (i) whether the recorder's construction ever failed at a production start (main.py L3100-3101; P6-S008) and whether any
  best-effort insert failed, since neither leaves a durable trace (P6-S121);
  (j) whether the recorder's quote reads ever received a 429 or a limiter refusal (P6-S134, P6-S135);
  (k) whether an `OrderFilled` is published again after a restart for a fill completed while the process was down
  (P6-S103; FH-37, P7);
  (l) the counts in the committed comment (141 simulated innings and the rest, SYS L497-502; P6-S012, HISTORICAL);
  (m) whether a same-day restart with no eod_squareoff_log row ever happened, and whether a recovery fire ever raised
  before its publish (P6-S102).
  Check (P6 CHECK A): CONFIRMED — UNKNOWN / NOT ESTABLISHED is the right label for every item (a) to (m); references checked. Item (m)'s second half is narrowed by the correction to P6-S102 (a raise before step 6 on the no-row route ends the start-up).

### 12.2 Points for the AUDIT (listed, not classified)
- P6-S138 [FACT] Index of points for the AUDIT, shadow tracker (every point needs `enabled` true, false as committed,
  P6-S013; each point restates the statements named and adds nothing):
  AP-01 the tracker is built and subscribed and reads the EOD log on every start whatever `enabled` says, against the
  docstring "enabled=False: all public methods are no-ops" (ST L34, L172-195) -> P6-S004, P6-S041;
  AP-02 the innings cap is the configuration value alone; the schema comment says "at most 3 innings" (core/schema.sql
  L738) while the loader accepts 1 to 5 (core/config_loader.py L1145-1150) -> P6-S113, P6-S114 (L1-017 item 8);
  AP-03 the schema lists an exit reason "OPEN" (core/schema.sql L755) that the tracker never writes -> P6-S092;
  AP-04 the innings close has no from-state predicate and no row-count check, so a late or repeated close overwrites a
  closed row (ST L560-580; core/state_store.py L2836-2870); the KNOWN DEFECT test fails condition (c) -> P6-S057,
  P6-S093 (L1-025);
  AP-05 the close holds the tracker's lock across the innings UPDATE, while the comment at ST L261 says hits are
  processed outside the lock to avoid that (ST L555-580) -> P6-S119, P6-S120;
  AP-06 a failed close keeps the inning in memory "for reconciler recovery" (ST L556-559, L574-575), which no code
  performs, and the EOD clear then drops it with its row still open -> P6-S058, P6-S062;
  AP-07 an inning with no tick closes at EOD at its entry price (ST L448), the mechanism the committed comment gives for
  the disabled component's rows (SYS L497-502, HISTORICAL) -> P6-S061, P6-S052;
  AP-08 `_eod_fired` is never reset, so after midnight in the same process no inning cascades (ST L164, L185, L440, L607)
  -> P6-S063, P6-S064;
  AP-09 at start-up an IN_PROGRESS eod_squareoff_log row sets `_eod_fired` as a COMPLETE row does (ST L172-191;
  core/state_store.py L1300-1308) -> P6-S099;
  AP-10 innings left open by an earlier process are neither loaded, closed nor updated (ST L119-195) -> P6-S100
  (L1-027);
  AP-11 the tick close uses the LTP even when the stop was found on the bid or ask, and in LTP mode bid and ask are
  always 0.0 (ST L248-249, L262-265, L789, L795; data/live_feed.py L191, L283-300) -> P6-S049, P6-S051 (L1-057);
  AP-12 an exception in the tracker's tick path ends the dispatcher's batch for the candle store too (main.py
  L2964-2969; data/live_feed.py L602-618) -> P6-S123, P6-S124;
  AP-13 exceptions in the tracker's `PositionClosed` handler outside its insert and alert tries reach the publishers as
  `EventDispatchError` (ST L280-283, L304, L315-316, L405; core/events.py L321-345) -> P6-S048, P6-S123;
  AP-14 the strategy-derived stop and target (the FIXED_PCT copy and the two A09 calls) are unreachable on the committed
  wiring, and the docstrings name a `StrategySchema` type (ST L113, L660, L813-861) -> P6-S066 to P6-S068 (L1-010,
  L1-082);
  AP-15 the effect-telemetry registry entry carries line numbers that do not match the baseline
  (config/expected_managers.yaml L205-211) -> P6-S070;
  AP-16 simulated stops and targets are neither rounded nor snapped to the tick (ST L678-683) -> P6-S126.
  Check (P6 CHECK A): CONFIRMED — Index only; each AP-01 to AP-16 points to the statements named and cites the right lines. Apply the corrections of P6-S048, P6-S053, P6-S093 (AP-04: condition (a) fails as well as (c)) and P6-S051 (AP-11's "always 0.0" rests on A05 LF-12, INTERPRETATION) when the points are used.
- P6-S139 [FACT] Index of points for the AUDIT, slippage recorder (always constructed, P6-S013):
  AP-17 four silent failure routes: the enrichment reads (SR L283-284), the quote read (L173-174), the trade read
  (L298-299) and the three best-effort inserts, whose results are not read (SR L149, L175, L190; core/state_store.py
  L2554-2571) -> P6-S019, P6-S026, P6-S030, P6-S091, P6-S121 (L1-021);
  AP-18 a 429 on the recorder's post-fill quote penalizes the "order" category (SR L159; broker/zerodha_adapter.py L1818,
  L2053-2056) -> P6-S134, P6-S135 (L1-038);
  AP-19 a `slippage_pct` of 0.0 is stored as NULL and zero figures are read as absent (SR L123-126, L139, L141) ->
  P6-S024, P6-S127;
  AP-20 the `ltp` column holds the fill price, `captured_at` is the insert time, and `recent_range_pct` and
  `exchange_timestamp` are never written (SR L150, L171, L177; core/state_store.py L2536, L2548-2552) -> P6-S022,
  P6-S027, P6-S028;
  AP-21 the enrichment docstring "all None on any miss — never raises" against the values kept after a partial miss
  (SR L250, L270-273) -> P6-S020;
  AP-22 substituted fill figures reach the recorder unmarked (broker/order_monitor.py L989-990, L1006-1007;
  core/events.py L93-107) -> P6-S038, P6-S039 (L1-048);
  AP-23 the roll-up measures stop and target slippage against `sl_initial` and `tgt_initial`, not the stop or target in
  force at the exit (SR L199, L205-208) -> P6-S033, P6-S037;
  AP-24 sources that can disagree: the roll-up's exit price from the trades row against inning 1's from the event, and
  the roll-up's band from `entry_target_price` against OP's from the trigger price (SR L198-200, L228; ST L277; OP
  L983-991) -> P6-S085, P6-S096;
  AP-25 the three slippage tables have no FOREIGN KEY and no UNIQUE, and `order_execution_log.order_id` holds the
  internal id (core/schema.sql TABLES 31 to 33; SR L119) -> P6-S018, P6-S090 (R-02);
  AP-26 `market_execution_context` is written on every Live fill and read by no code (SR L175-182) -> P6-S087,
  P6-S131 (L1-018);
  AP-27 `publish` submits to the recorder's executors with no try, so a `RuntimeError` at interpreter exit would come
  before the synchronous handlers (core/events.py L317-319) -> P6-S122;
  AP-28 events queued in the recorder's executors may be lost at a stop (P6-S103), and nothing calls `EventBus.shutdown` (core/events.py
  L347-351) -> P6-S103;
  AP-29 a failure of the recorder's construction is logged as non-fatal and the process runs on with no slippage records
  (main.py L3093-3101) -> P6-S008;
  AP-30 two of the store's innings readers have no non-test caller (core/state_store.py L2872-2887, L2906-2942) ->
  P6-S136 (R-04).
  (corrected at check: P6 CHECK A, P6-S139)
  Check (P6 CHECK A): CORRECTED — Index; AP-17 to AP-27, AP-29 and AP-30 restate their statements correctly. AP-28 does not: "events queued in the recorder's executors are lost at a stop" drops P6-S103's qualification; P6-S103 says they are lost unless the interpreter's exit handling runs them (Python's executor exit hook drains and joins the workers at a normal interpreter exit; INTERPRETATION). AP-28 should read "may be lost at a stop (P6-S103)". AP-27 rests on P6-S122 as corrected.
  Draft wording (changed lines):
  > AP-28 events queued in the recorder's executors are lost at a stop, and nothing calls `EventBus.shutdown` (core/events.py

## 13. Boundary pointers met and scope questions

### 13.1 Boundary pointers met: other topics (call sites only; not studied)
- P6-S140 [FACT] Pointers, by topic:
  A01 (main.py wiring and the process): the tracker's construction, cache and tick dispatcher (main.py L2945-2971),
  the recorder's construction in its try (L3093-3101), the signal processor argument (L3605), the order of start-up
  calls (L3866, L3880, L3960-3961, L4094-4100), the daily-loss callback (L797), how the process stops (no
  `EventBus.shutdown` call) -> P6-S003, P6-S005 to P6-S008, P6-S011, P6-S103, P6-S122.
  A02 (configuration): `ShadowTrackerConfig` and `slippage_bands` (core/config_loader.py L1139-1150, L2011,
  L2027-2029), committed SYS L492-506 and L712-718, the strategy fields (L1-010) -> P6-S012, P6-S066, P6-S105 to
  P6-S115.
  A03 (store and schema): `_best_effort_insert` and the three insert wrappers (core/state_store.py L2554-2580),
  `insert_inning` (L2796-2834), `update_inning_close` (L2836-2870), the innings readers (L2872-2942),
  `get_eod_squareoff_log_for_date` (L1300-1308), `update_eod_squareoff_log_complete` (L1370-1406), `transaction`
  (L505-543), the pragmas (L107-113); core/schema.sql TABLE 16 (L733-769) and TABLES 31 to 33 (L1049 onwards) ->
  P6-S046, P6-S057, P6-S089 to P6-S093, P6-S099, P6-S101, P6-S136.
  A04 (broker): the monitor's `_handle_complete` and its substitution (broker/order_monitor.py L981-1020, L989-990,
  L1006-1007), `get_quote_raw` (broker/zerodha_adapter.py L1808-1826), the translator (L2035-2075), the category map
  (L254-269), the rate limiter (broker/rate_limiter.py L177-246); other `get_quote_raw` callers, not studied:
  capital/kill_switch.py L1355 (A13's), OP L4051 and L4078 (P2's) -> P6-S018, P6-S026, P6-S038, P6-S073, P6-S134,
  P6-S135.
  A05 (live feed): the consumer thread, LTP mode, the parser's bid and ask, the hollow-tick filter and the callback
  guard (data/live_feed.py L142-147, L191, L283-300, L353, L577-586, L602-618) -> P6-S006, P6-S051, P6-S123,
  P6-S128.
  A06, A07, A18 (the signal processor's shadow guard): SP L1976-2008, called at L928 (`_process_one`, A06), L2048
  (`continue_from_gate`, A07) and L2405 (`continue_from_retest`, A18) -> P6-S082, P6-S083.
  A08: not met by this code (no S&R read in SR or ST).
  A09 (price math): `calc_sl_price` and `calc_tgt_price` imported at ST L57 and called at L329-341, L829-830 and
  L854-855 -> P6-S044, P6-S067, P6-S068 (formulas not re-audited).
  A10 (order placer and order manager): OP's `get_price_band` import and use (OP L247, L983-991), the override
  resolution and validator (OP L251-286), OP's `OrderFilled` handler and exit-fill `PositionClosed` publish (OP L693,
  L1786, L2275, L2472-2486), the entry-slippage settings (main.py L3074-3077), the trades writes the roll-up reads
  (orders/order_manager.py L214-218, L412-420) -> P6-S037, P6-S039, P6-S075, P6-S084, P6-S085, P6-S111, P6-S112.
  A12 (reconciliation and square-off): the reconciler's manual-close publish (orders/order_reconciler.py L1194,
  L1406-1421) and its docstring (L2385-2388); the EOD `_fire`, its log write and publish and its restart recovery
  (orders/eod_squareoff.py L326, L459-497, L513-526, L1788-1887); the CNC GTT monitor's publish (orders/cnc_gtt_monitor.py
  L544, L597-603, with P5) -> P6-S076 to P6-S078, P6-S101, P6-S102, P6-S131.
  A13 (capital): `release_used` and its daily-loss callback under FundManager's lock (capital/fund_manager.py L1204,
  L1261, L1356-1361) -> P6-S078, P6-S079, P6-S120.
  A14 (alerts): `notifier.send(severity="INFO", ...)` (ST L737-742) -> P6-S069.
  A15 (telemetry and data readers): core/effect_telemetry.py L84-87 and L102-114, config/expected_managers.yaml
  L205-211, ops/control_tower/freshness.py L99-103, ops_dashboard/backend/readers/db_reader.py,
  scripts/reconstruct_excursions.py (boundary only) -> P6-S070, P6-S130 to P6-S133.
  A16, A19, A20: named in the owner texts of R-04 and R-02 or in BRIEF_COMMON; not met by this code.
  Check (P6 CHECK A): CONFIRMED — Pointers checked; get_quote_raw's other callers are capital/kill_switch.py L1355 and OP L4051, L4078 (git grep). Minor: the EOD publish is orders/eod_squareoff.py L513-527 (see P6-S078).

### 13.2 Pointers inside A11 (P1 to P5, P7) and the leads named in BRIEF_P6
- P6-S141 [FACT] P1: the bus's dispatch order and the recorder's executor thread; lead P1-S157 as checked agrees
  (P6-S015, P6-S016). P2: OP's `_fetch_ltp` side of R-38 (P2-S143 as checked, not repeated here) and OP's exit-retry
  feed subscription, the only non-test `LiveFeedManager.subscribe` call (OP L3404) (P6-S052, P6-S140). P3: the stop
  moves that the roll-up does not see (P6-S037) and the smart_tgt side of L1-010 and L1-025. P4: the exit-fill path and
  its `PositionClosed` publish (P6-S075; leads P4-S076, P4-S114 as checked agree), the exit-fill side of L1-048
  (P4-S096, P4-S097 as checked agree with P6-S039), and the unused import at ST L56 (L1-008; P4-S159 as corrected by
  P4's check; P6-S002). P5: the CNC GTT monitor's `PositionClosed` publish (P6-S077) and the GTT side of L1-025. P7:
  the consolidation of G28 (P6-S094 to P6-S096), of H31 (P6-S097 to P6-S104) and the fill-map rehydration after a
  restart (FH-37, P6-S103). No lead was found to differ from the code at the points used here.
  Check (P6 CHECK A): CONFIRMED — Leads read only where cited: P1-S157 (CONFIRMED in P1/A11_P1_CHECK.md L184), P2-S143 (CONFIRMED, P2 check L161), P4-S076, P4-S096, P4-S097, P4-S114 (CONFIRMED) and P4-S159 (CORRECTED on an unrelated line; its shadow_tracker.py L56 fact holds); every fact P6 relies on was re-proved from the code above.

### 13.3 Scope questions
- P6-S142 [FACT] SQ-1 (owners of report readers of A11 records). Besides the A15 readers that the plan names
  (ops_dashboard/ and the Control Tower, study plan B3; P6-S131), two report modules read A11's records:
  reports/daily_report.py L127 (`innings`, through `get_innings_for_date`) and reports/daily_trade_review.py L379,
  L1442, L1797, L1863-1868 (`trade_slippage_log`); scripts/backup_restore_drill.py L58 lists `innings`. The plan and
  BRIEF_P6 name no owner for reports/ or for that script; the Master System Investigation Index gives reports/ to A15
  (Paths, index L183) and scripts/backup_restore_drill.py to A03 (Appendix A, L290), so they are recorded here as
  pointers to A15 (reports/daily_report.py, reports/daily_trade_review.py) and to A03 (scripts/backup_restore_drill.py).
  None of them feeds a trading decision (P6-S088, P6-S133). Answered by the approved index (Round 6 record, section 4,
  H5-1; P7-S131; STUDY section 19.2): not a scope question and not a question for Rama.
  (corrected at E4: Round 6 record, section 4, H5-1)
  (corrected at final check: Claude's Round 10 final check record, F-04)
  Check (P6 CHECK A): CONFIRMED — OPEN QUESTION (scope question; not answered here, as the checker brief says). Cited facts checked: reports/daily_report.py L127; reports/daily_trade_review.py L379, L1442, L1797, L1863-1868; scripts/backup_restore_drill.py L58; the four input files and BRIEF_P6 name no owner for reports/ or that script (grep).
  Resolution (Round 6 record, section 4, H5-1): answered by the approved index, not a scope question: reports/ is in
  A15's Paths (index L183) and scripts/backup_restore_drill.py is A03's (Appendix A, L290). Assembly replaces "recorded
  here as pointers with no owner" with pointers to A15 and A03, as the record directs. For the label and the question
  sentence, see the final check's Resolution line below.
  Resolution (Claude's Round 10 final check record, F-04; ChatGPT's Round 9 review, item 3; assembly check AC-04):
  H5-1 answers SQ-1 by the approved index, so the statement no longer presents it as open: the label OPEN QUESTION
  becomes FACT, the question "Which topic holds them?" and the closing words "so this is a question of placement, not
  of material omitted behaviour" are removed, and the answer is stated. The index clause that the assembly added gives
  H5-1's own grounds (index L183 and Appendix A, L290, both read at final check) and is kept under this correction.
  Every fact is unchanged; no owner, classification or status of another topic changes.
  Draft wording:
  > - P6-S142 [OPEN QUESTION] SQ-1 (owners of report readers of A11 records). Besides the A15 readers that the plan names
  > (ops_dashboard/ and the Control Tower, study plan B3; P6-S131), two report modules read A11's records:
  > reports/daily_report.py L127 (`innings`, through `get_innings_for_date`) and reports/daily_trade_review.py L379,
  > L1442, L1797, L1863-1868 (`trade_slippage_log`); scripts/backup_restore_drill.py L58 lists `innings`. The plan and
  > BRIEF_P6 name no owner for reports/ or for that script, so they are recorded here as pointers with no owner. Which
  > topic holds them? None of them feeds a trading decision (P6-S088, P6-S133), so this is a question of placement, not
  > of material omitted behaviour.
- P6-S143 [FACT] Apart from SQ-1, no potentially material path that the plan omitted was found: every publisher of the
  three events (section 4), every non-test reader of the recorder's and tracker's functions, methods and tables
  (P6-S086, P6-S087, P6-S131) and every configuration reader (P6-S106 to P6-S115) lies in a file the plan places in
  A11's study or names as another topic's boundary.
  Check (P6 CHECK A): CONFIRMED — No potentially material omitted path found by this check either; the MISSED items of section B lie inside the plan's files.
