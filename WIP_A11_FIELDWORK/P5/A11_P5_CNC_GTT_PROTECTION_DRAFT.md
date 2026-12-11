# A11 PART P5 — CNC GTT PROTECTION — WRITER DRAFT (Round 5)

Part: P5 (CNC GTT protection). Role: writer. Baseline: legacy clone at 970aabf3c78d777d9d34549e021f7c8e756c7bdb;
project records at algocore_system main 1c164c94082b37d2eb473807416bcba953c5b878. Ledger: Revision 3.
Abbreviations: OP orders/order_placer.py; OM orders/order_manager.py; FEE orders/full_entry_engine.py; LIM
orders/order_protocol_limit.py; CG orders/cnc_gtt.py; CGM orders/cnc_gtt_monitor.py; ORC orders/order_reconciler.py;
ZA broker/zerodha_adapter.py; SS core/state_store.py; SYS config/system_config.yaml.
Labels: FACT, INTERPRETATION, UNKNOWN / NOT ESTABLISHED, HISTORICAL, KNOWN DEFECT (provisional), OPEN QUESTION.
No ISSUE / MATCH classification is made in this STUDY draft.

## 1. Construction, wiring and reachability of the placer and the monitor; selection of the GTT route (F22, B6, B8)
STATUS: DONE

### 1.1 The placer's construction and boot hydration
- P5-S001 FACT (construction): main.py builds the placer once, in straight-line start-up code with no enclosing
  condition (main.py L3014-3045 sit at one indentation level), as `CncGttPlacer(broker_adapter,
  gtt_sl_limit_offset_pct=app_config.system.capital.gtt_sl_limit_offset_pct, gtt_tgt_limit_offset_pct=
  app_config.system.capital.sl_limit_offset_pct, delivery_enabled=app_config.system.delivery_enabled,
  logger=get_logger("cnc_gtt"), quote_fn=broker_adapter.get_quote, tick_fn=broker_adapter._resolve_tick,
  store=store)` (main.py L3027-3036). The TGT leg's limit offset is the intraday stop-limit offset
  `capital.sl_limit_offset_pct` (main.py L3030; comment main.py L3024-3025 "gtt_tgt offset reuses the small intraday
  sl_limit_offset_pct"). The tick function is the adapter's private `_resolve_tick` (main.py L3034; the M2 pointer
  A04 CL-10, section 12).
- P5-S002 FACT (what __init__ keeps): CG L58-85 stores the adapter (CG L70), an effect-telemetry handle
  `_effect_handle("cnc_gtt_placer")` (CG L73), `float(gtt_sl_limit_offset_pct)` (CG L74),
  `float(gtt_tgt_limit_offset_pct)` (CG L75), `bool(delivery_enabled)` as `self._delivery_enabled` (CG L76), the
  logger (CG L77), `quote_fn or getattr(adapter, "get_quote", None)` (CG L78), `tick_fn or (lambda _s: DEFAULT_TICK)`
  (CG L79), the store (CG L83), the hot cache `self._trade_gtts: Dict[str, str] = {}` (CG L84) and
  `self._lock = threading.Lock()` (CG L85). No argument is validated in __init__ (CG L58-85).
- P5-S003 FACT (the placer's `delivery_enabled` has no effect): `self._delivery_enabled` is assigned at CG L76 and is
  read nowhere in orders/cnc_gtt.py; place_for_fill (CG L98-164) contains no delivery test. A `git grep` of
  `_delivery_enabled` over all non-test files (D-07 exclusions; scripts/, ops_dashboard/ and reports/ included) finds
  only CG L76 and the adapter's own attribute (broker/zerodha_adapter.py L420, read at L593 by place_order); a search
  for `delivery_enabled` in getattr/hasattr/.get forms finds no reader of the placer's attribute (the getattr reader at
  main.py L3458 and core/config_auditor.py L271 read `app_config.system`, not the placer). The comment at CG L111-112
  ("any call before the flip is an alarm (delivery_enabled=false today)") and the module docstring's "Phase 1 scope"
  (CG L9-12) are intent text; the committed value is true (P5-S010).
- P5-S004 FACT (boot hydration): main.py calls `cnc_gtt_placer.hydrate_from_store()` once, right after the
  construction (main.py L3039), and does not read its return value; the engine is then built with
  `cnc_gtt_placer=cnc_gtt_placer` (main.py L3040-3045). A `git grep` of `hydrate_from_store` (non-test files) finds
  this call and scripts/t2_cnc_gtt_realtest.py L592 (A19's, section 11) only. What hydration does: section 8.
  Thread: the main thread at start-up (main.py L3039 is in start-up code before `order_reconciler.start()` at
  main.py L3961).

### 1.2 The monitor's construction and its callers
- P5-S005 FACT (construction): main.py defines `_market_hours_fn = lambda: market_windows.is_market_open(_now_ist_mh())`
  (main.py L3107-3108) and builds `CncGttMonitor(store=store, adapter=broker_adapter, placer=cnc_gtt_placer,
  fund_manager=fund_manager, kill_switch=kill_switch, notifier=notifier, bus=event_bus,
  logger=get_logger("cnc_gtt_monitor"), mode=mode_label, market_hours_fn=_market_hours_fn,
  cost_calculator=cost_calculator)` (main.py L3109-3121), unconditionally, and passes it to the reconciler as
  `cnc_gtt_monitor=cnc_gtt_monitor` with the same `market_hours_fn` (main.py L3124-3139, L3136-3137). `mode_label` is
  `str(args.mode or "live").upper()` (main.py L2645), so "LIVE" in a Live run; CGM's own default is "LIVE"
  (CGM L69). The monitor and the placer share one CncGttPlacer instance (main.py L3112).
- P5-S006 FACT (__init__): CGM L58-105 stores store, adapter, placer, fund manager, kill switch (CGM L73-77), an
  effect-telemetry handle (CGM L80), notifier, bus, logger, mode (CGM L81-84), the cost calculator (CGM L88), the
  in-hours predicate `market_hours_fn or (lambda: True)` (CGM L91), the pre-open queue `Dict[str, dict]` (CGM L94),
  the adoption warn-once set `_adopt_warned` (CGM L100), the paper warn-once set `_paper_carry_warned` (CGM L104) and
  `self._lock = threading.Lock()` (CGM L105).
- P5-S007 FACT (the monitor's callers; exclusive claim): a `git grep` (non-test files, D-07 exclusions, scripts/,
  ops_dashboard/ and reports/ included) for `cnc_gtt_monitor`, `_cnc_gtt_monitor`, `adopt_orphan_gtts` and `CncGttMonitor`
  finds three call sites, all in A12's reconciler: (a) ORC.start: `self._cnc_gtt_monitor.reconcile()` inside
  `try ... except Exception` that logs ERROR "cnc_gtt_monitor startup reconcile failed" (ORC L435-439), after
  `_check_cnc_overnight_positions()` (ORC L428) and before the first `reconcile_once()` (ORC L442) and the poll
  thread's start (ORC L446-451); (b) `_maybe_run_cnc_monitor` (ORC L669-689), called by the poll loop after each
  `reconcile_once()` (ORC L660-667): it returns unless `self._market_hours_fn()` is true (an exception there counts as
  out of hours, ORC L676-681), counts cycles (ORC L682) and calls `reconcile(in_hours=True)` on the first in-hours
  cycle or every `_cnc_monitor_every` cycles, a literal 60 (ORC L335, L683-687), inside `try ... except Exception` that
  logs ERROR (ORC L686-689); (c) `_run_gtt_adoption_prepass` (ORC L691-707), the first step of `_reconcile` (ORC L833),
  calls `adopt_orphan_gtts()` inside `try ... except Exception` that logs ERROR (ORC L704-707). No other caller of
  reconcile, adopt_orphan_gtts or any CGM method exists outside tests (config/expected_managers.yaml L325-329 names
  the class as data only). The reconciler's scheduling and checks are A12's (pointers only).
- P5-S008 INTERPRETATION (cadence at the committed configuration): with `order_reconciler.poll_interval_sec: 15`
  (SYS L469; the poll loop waits that long, ORC L663) and the literal 60 (ORC L335), the in-hours monitor pass runs on
  the first in-hours poll and then about every 15 minutes (60 x 15 s), the figure ORC L335's comment gives; the
  adoption prepass runs on every reconcile_once, that is about every 15 s plus the startup pass. Python's `%` on a
  counter that is incremented only in hours (ORC L682) makes "every 60th in-hours cycle"; the exact wall-clock
  spacing depends on each cycle's duration (UNKNOWN / NOT ESTABLISHED at runtime).

### 1.3 Selection of the GTT route (F22) and its reachability at the committed configuration
- P5-S009 FACT (the decision source): the one test that sends a trade's protection to the GTT route is
  `if intent == "DELIVERY" and self._cnc_gtt is not None:` in FEE.place_deferred_exits (FEE L151), evaluated before
  and independently of `order_protocol` (FEE L179-187). `self._cnc_gtt` is the placer passed at construction (FEE L62,
  L70; main.py L3044). `intent` is the caller's argument; every OP caller passes `intent=fill_entry.intent`
  (OP L2904, L3198, L3582), and `_FillEntry.intent` is set in OP.place from place()'s own `intent` parameter
  (OP L879, L1603). place() is called by A06's signal processor with `intent=strategy_obj.intent`
  (signals/signal_processor.py L1446-1452; also L2251-2257 and L2553-2556; call sites only). (lead: A10 P5-S007;
  P1-S060)
- P5-S010 FACT (the effective configuration at the readers): `delivery_enabled: true` (SYS L155; code default False,
  core/config_loader.py L2037) is read by main.py into the adapter (main.py L2406), the placer (main.py L3031; no
  effect, P5-S003) and a boot log (main.py L3190-3214); `force_intraday_only: false` (SYS L142; code default True,
  core/config_loader.py L2030) is read into the adapter (main.py L2410), the strategy loader (main.py L3161) and the
  signal processor (main.py L3621); `trade_type: BOTH` (SYS L149; code default "INTRADAY", core/config_loader.py L2044)
  is read into the signal processor (main.py L3620). The readers' predicates: the signal processor's gate calls
  `strategy_will_trade(strategy_obj, trade_type=..., force_intraday_only=...)` (signals/signal_processor.py L959-963),
  which returns WILL TRADE for an enabled DELIVERY strategy when `force_intraday_only` is false and `trade_type` is
  BOTH (strategies/control.py L76-116); the loader no longer rewrites intent (strategies/loader.py L134-149); the
  adapter coerces a non-INTRADAY intent only when `force_intraday_only` is true (broker/zerodha_adapter.py L578-584)
  and refuses a CNC order only when `delivery_enabled` is false (broker/zerodha_adapter.py L593-602). These gates are
  A02's, A06's and A04's; P5 records the readers only. Production values: UNKNOWN / NOT ESTABLISHED.
- P5-S011 FACT (committed strategies that produce a DELIVERY entry): three committed strategy files declare
  `intent: "DELIVERY"`, `enabled: true`, `order_protocol: "LIMIT_TRIPLE"` and `smart_tgt_enabled: false`:
  config/strategies/positional_momentum_long.yaml L10-12, L32; positional_sector_rotation.yaml L10-12, L32;
  positional_swing_long.yaml L10-12, L32. Each is mapped to a scanner in config/scan_webhook_map.yaml L65-75. All other
  committed strategy files declare `intent: "INTRADAY"` (config/strategies/*.yaml, `intent:` lines).
- P5-S012 FACT (the protocol of a DELIVERY trade): OP.place takes no protocol argument (OP L871-889) and sets
  `order_protocol = self._default_protocol` (OP L961), which is the constructor's `default_order_protocol` default
  "LIMIT_TRIPLE" (OP L572, L617); main.py passes no `default_order_protocol` (main.py L3061-3087). The fill dispatcher
  calls `_place_limit_triple_exits` when `fill_entry.order_protocol == "LIMIT_TRIPLE"` (OP L2156-2163; also OP L1882,
  L2072) and `_place_co_tgt_exit` only for "CO_PLUS_TGT" (OP L2164-2171; also L1890, L2080). So at the committed wiring
  every trade, DELIVERY included, reaches the protective placement through `_place_limit_triple_exits` (P1's), whose
  call at OP L2897 is the GTT route's first entrance (section 3). The strategies' own `order_protocol` field is not
  read by OP.place (OP L871-889); whether any other code reads it is outside P5 (A06/A10).
- P5-S013 INTERPRETATION (reachability, said plainly): at the committed configuration the GTT route is reachable:
  an enabled DELIVERY strategy passes the strategy gate (P5-S010, P5-S011), its intent travels unchanged to
  `_FillEntry.intent` (P5-S009), its entry is not coerced or refused by the adapter (P5-S010), and on a fill the
  LIMIT_TRIPLE placement calls FEE with `intent="DELIVERY"` and a wired placer (P5-S009, P5-S012). Whether a
  DELIVERY signal arrives and passes A06's and A09's other gates (scanner, risk, sizing) is outside P5. The monitor is
  reachable whatever the configuration: it is wired unconditionally (P5-S005) and runs at start-up and in hours
  (P5-S007). Intent sources state that delivery has traded (main.py L3105-3106; CGM L26-28; config/expected_managers.yaml
  L323, L331): HISTORICAL intent text only; whether and how often the route ran in production is UNKNOWN / NOT
  ESTABLISHED. The rest of this draft describes what the code does on this route.
- P5-S014 FACT (B6, the trigger of the first GTT placement): the first GTT placement for a trade is triggered by the
  entry fill handled in A10's code (OP `_handle_entry_fill` L2156-2163, the status-change fallback L2072 and the
  partial-terminated handler L1882; FH-01, P1's), which calls `_place_limit_triple_exits` (OP L2825-3126), which calls
  FEE.place_deferred_exits with `order_protocol="LIMIT_TRIPLE"`, `qty=qty_filled`, `sl_price=fill_entry.sl_price`,
  `tgt_price=actual_tgt_price` (recomputed by calc_tgt_price from the fill price, OP L2872-2879; FH-36, cited only)
  and `intent=fill_entry.intent` (OP L2897-2908). The two later entrances are the exit retry (OP L3575, P2's) and
  the monitor's recreate (CGM L633, section 6). Thread: the fill path's thread (the order monitor's poll thread or the
  event-bus handler that delivers OrderFilled; P1's; P7 consolidates).
- P5-S015 FACT and INTERPRETATION (B8, what the code treats as protected on the GTT route and where it is recorded):
  FACT: the placer treats the value returned by `adapter.place_gtt` or `modify_gtt` as the GTT id (CG L134-141) with no
  check of its form and no read-back from the broker (no get_gtt or get_gtts call in CG L98-164); it records the id in
  the hot cache (CG L140-141), attempts a gtt_state ACTIVE insert or update (CG L145-149, L190-227) and returns it;
  OP then writes `trades.exits_verified = 1` with detail "GTT placed (CNC overnight protection); gtt_id=<id>"
  (OP L2546-2550; OM L272-287) without an after-check (P1-S102). The first broker-side verification is the monitor's
  next pass, which counts a row "healthy" when the broker lists the GTT as active and the held quantity equals the row's
  qty, and then stamps `last_verified_at` (CGM L509-512; section 4). INTERPRETATION: between the placement and the
  next monitor pass (start-up, or the in-hours cadence of P5-S008) protection rests on the returned id alone.

## 2. The placer: prices, place or modify, validation, broker calls, result, cache and durable state
STATUS: IN PROGRESS

## 3. The hand-back to A10's code: FH-08's DELIVERY branch and FH-34 at their callers
STATUS: IN PROGRESS

## 4. The monitor: each reconcile pass, gathering, matching and every outcome (F21, F23, F24)
STATUS: IN PROGRESS

## 5. The GTT exit finalization: close, price, financials, capital release, publication, writes
STATUS: IN PROGRESS

## 6. Recreate, re-protect, pre-open queue, adoption of orphan GTTs, orphan sweep and cap, soft kill and alerts
STATUS: IN PROGRESS

## 7. Guards and status writes in this code (from-state predicates; A4 input)
STATUS: IN PROGRESS

## 8. Tracking and restart (A3, H31, P5 side)
STATUS: IN PROGRESS

## 9. Configuration keys read (H29)
STATUS: IN PROGRESS

## 10. Locks, threads, callbacks and errors (H30, H32); precision and invalid values (C11)
STATUS: IN PROGRESS

## 11. The A19 boundary (F25)
STATUS: IN PROGRESS

## 12. Inherited items, M1 records and the M2 pointer (ID -> statements)
STATUS: IN PROGRESS

## 13. UNKNOWNs (H34) and points for the AUDIT
STATUS: IN PROGRESS

## 14. Boundary pointers met and scope questions
STATUS: IN PROGRESS
