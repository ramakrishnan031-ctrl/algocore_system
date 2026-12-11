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
STATUS: DONE

### 2.1 Inputs, tick and prices (A09's helpers at their call sites)
- P5-S016 FACT (signature and stated contract): `place_for_fill(self, *, symbol, exit_side, qty, sl_price, tgt_price,
  trade_id, tag="") -> CncGttResult` (CG L98-108); the docstring says "Place (or modify, if a GTT already exists for
  this trade) the OCO GTT. Raises BrokerError on a missing LTP or a C8 distance/straddle violation." (CG L109-110).
  Its first statement increments the effect-telemetry counter `self._fx_place.inc()` (CG L113), so the counter counts
  calls, including calls that later raise. Callers (exclusive, `git grep place_for_fill` in non-test files): FEE L153
  (section 3), CGM L633 (`_recreate`, section 6) and scripts/t2_cnc_gtt_realtest.py L377, L492 (A19's, section 11).
- P5-S017 FACT (the tick): `tick = self._safe_tick(symbol)` (CG L114). `_safe_tick` (CG L229-234) returns
  `float(self._tick_fn(symbol))` when it is > 0, else `DEFAULT_TICK`, and returns `DEFAULT_TICK` on any exception
  (`except Exception`, CG L233); `DEFAULT_TICK = 0.05` (orders/price_math.py L27). At the committed wiring `_tick_fn`
  is the adapter's `_resolve_tick` (main.py L3034), whose contract (A04's) is to return the instrument cache's tick, or
  `DEFAULT_TICK` with a once-per-symbol WARNING when the cache is unwired, the symbol unknown or the tick
  non-positive; it never returns a non-positive value (broker/zerodha_adapter.py L1383-1407). INTERPRETATION: on this
  wiring `_safe_tick`'s own fallbacks are reached only if `_resolve_tick` raises outside its own try (its
  unguarded steps are the comparison `tick <= 0`, a set operation and a log call, broker/zerodha_adapter.py
  L1397-1406; the comparison would raise TypeError only for a non-numeric tick from the instrument cache), so the
  tick used is `_resolve_tick`'s value.
- P5-S018 FACT (trigger prices): `sl_trigger = round_to_tick(sl_price, tick, mode="nearest")` and
  `tgt_trigger = round_to_tick(tgt_price, tick, mode="nearest")` (CG L115-116). A09's `round_to_tick`
  (orders/price_math.py L30-57) quantizes `price / tick` with ROUND_HALF_UP for "nearest" using Decimal on the string
  forms and returns a float; for `tick <= 0` it returns `round(price, 2)` (L46-47), not reachable here (P5-S017).
  Inputs: from the fill path, `sl_price=fill_entry.sl_price` (the strategy stop as placed) and
  `tgt_price=actual_tgt_price` (calc_tgt_price from the fill price, OP L2872-2879, L2902-2903; FH-36, cited only); from
  the monitor's recreate, the row's stored `sl_trigger` and `tgt_trigger` (CGM L635). No check that `sl_price` or
  `tgt_price` is positive, finite or on the expected side precedes the rounding (CG L113-116).
- P5-S019 FACT (limit prices): `sl_limit = calc_gtt_limit_price(exit_side, sl_trigger, self._gtt_sl_off, tick)` and
  `tgt_limit = calc_gtt_limit_price(exit_side, tgt_trigger, self._gtt_tgt_off, tick)` (CG L117-118). A09's helper
  (orders/price_math.py L220-252) returns, for "SELL", `round_to_tick(trigger * (1 - offset), tick, mode="down")` and,
  for "BUY", `round_to_tick(trigger * (1 + offset), tick, mode="up")`, and raises ValueError when `trigger_price <= 0`,
  `offset_pct < 0` or the side is neither (L243-252). The returned values are used unchanged as the two legs' LIMIT
  prices (CG L126-130). Offsets at the committed configuration: SL leg `capital.gtt_sl_limit_offset_pct: 0.03`
  (SYS L205), TGT leg `capital.sl_limit_offset_pct: 0.005` (SYS L204; P5-S001); their validators are A02's
  (core/config_loader.py L357-372). (lead: A09 PD-19, R-49, section 12)
- P5-S020 FACT and INTERPRETATION (checks absent on the computed prices): CG checks none of `sl_limit > 0`,
  `tgt_limit > 0`, `sl_limit <= sl_trigger` or `tgt_limit <= tgt_trigger` (CG L114-121); nothing re-checks the
  rounding after the helpers return. INTERPRETATION (Decimal ROUND_FLOOR arithmetic): for a SELL leg whose
  `trigger * (1 - offset)` is below one tick the limit rounds down to 0.0 (for example a 0.05 trigger with the 3%
  offset gives 0.0485, floored to 0.0 on a 0.05 tick) and is sent as the leg price (ZA L693-700); whether the broker
  rejects such a leg is A04's and the broker's (UNKNOWN / NOT ESTABLISHED). A non-positive trigger (from a
  non-positive `sl_price` or `tgt_price` rounded at CG L115-116) makes calc_gtt_limit_price raise ValueError at CG L117
  or L118, before any broker call; that ValueError is not the BrokerError the docstring names (CG L110).
  (L1-084, section 12)

### 2.2 The mandatory LTP and the distance validation
- P5-S021 FACT (fresh LTP): `last_price = self._fresh_ltp(symbol)` (CG L120). `_fresh_ltp` (CG L236-248): when a quote
  function exists it calls `q = self._quote_fn([symbol]) or {}`, `v = q.get(symbol)`,
  `ltp = getattr(v, "last_price", None)`, and returns `float(ltp)` only if `ltp and float(ltp) > 0` (CG L238-244); any
  exception inside is caught (`except Exception`), logged WARNING "cnc_gtt: LTP fetch failed for %s: %s" (CG L245-246)
  and dropped. In every other case (no quote function, symbol absent from the answer, `last_price` absent, None, 0.0 or
  negative, or an exception) it raises `BrokerError("cnc_gtt: no LTP for <symbol>; cannot place GTT (last_price is
  mandatory)")` (CG L247-248). At the committed wiring the quote function is `broker_adapter.get_quote` (main.py L3033);
  A04's contract: Live calls `kite.quote` after the rate limiter, sets `last_price=float(data.get("last_price", 0.0))`
  (0.0 when absent) and omits a symbol the broker did not return (broker/zerodha_adapter.py L1757-1806); its errors
  are translated broker errors, and the rate limiter outside the adapter's try may raise BrokerRateLimitError or
  RateLimitAbortedError (rule 7) — all caught at CG L245 and converted into the BrokerError of CG L247.
  (L1-040, section 12)
- P5-S022 FACT (distance validation, "C8"): `self._validate_trigger_distance(symbol, last_price, sl_trigger,
  tgt_trigger)` (CG L121; method CG L250-262) raises BrokerError (a) when `not (sl_trigger < ltp < tgt_trigger)`, with
  the text "cnc_gtt: OCO triggers must straddle LTP for <symbol> (need sl<ltp<tgt); got sl=..., tgt=... (SL/TGT
  already breached at fill — handle via emergency exit)" (CG L253-257), and (b) when either `abs(ltp - sl_trigger) / ltp`
  or `abs(tgt_trigger - ltp) / ltp` is below `_MIN_TRIGGER_DISTANCE_PCT = 0.0025` (CG L33, L258-262), with "a trigger
  is within 0.25% of LTP ... Kite rejects". The threshold is a module literal, not configuration (CG L30-33). The
  validation uses the rounded triggers (after CG L115-116) and the fresh LTP, not the fill price. It does not look at
  `exit_side`: it always requires the stop below and the target above the LTP (CG L253).
- P5-S023 INTERPRETATION (the side the validation admits): for a SHORT entry (exit_side "BUY") a stop above and a
  target below the LTP fail test (a) (CG L253), so a GTT for a short position is never placed by this code (BrokerError
  at CG L254). At the committed configuration the three DELIVERY strategies are LONG (`direction: "LONG"`,
  config/strategies/positional_momentum_long.yaml L9, positional_sector_rotation.yaml L9, positional_swing_long.yaml
  L9; config/strategy_direction_registry.yaml L99-121), so the SELL exit side is the one reached. (L1-037, section 12)

### 2.3 Place or modify, the broker calls and the result
- P5-S024 FACT (the decision): under `self._lock` the method reads `existing = self._trade_gtts.get(trade_id)`
  (CG L123-124) and releases the lock. It builds `common = dict(symbol, exit_side, qty=int(qty), sl_trigger, sl_limit,
  tgt_trigger, tgt_limit, last_price)` (CG L126-130). If `existing` is truthy it calls
  `self._adapter.modify_gtt(gtt_id=existing, **common)` and sets `modified = True` (CG L131-135); otherwise it calls
  `self._adapter.place_gtt(tag=tag, **common)` and sets `modified = False` (CG L136-138). No `product` is passed, so the
  adapter's default `product: str = "CNC"` applies to both actions (broker/zerodha_adapter.py L713, L768); `tag` is
  passed to place_gtt only. The modify sends the caller's `qty` as the GTT's new quantity (CG L127): the quantity is
  replaced, not added (comment CG L132-133 "MODIFIES the existing GTT to the new cumulative qty"). There is no check
  that the existing GTT is still active at the broker before the modify, and no comparison of the new prices or
  quantity with the cached or stored ones (CG L123-138). The committed product map's DELIVERY code is "CNC"
  (SYS L157-160; the resolver that reads it is A04's broker/product_resolver.py, pointer); no P5 code compares the
  GTT's product with the trade's ENTRY orders row (CG L98-164; CGM L486-541). INTERPRETATION: at the committed
  configuration the GTT's default "CNC" and the map's DELIVERY code agree. (L1-050, section 12)
- P5-S025 FACT (A04's contract as relied on): in Live, `place_gtt` acquires the rate limiter outside its try
  (broker/zerodha_adapter.py L739), calls `kite.place_gtt(trigger_type=<OCO>, tradingsymbol=symbol, exchange="NSE",
  trigger_values=[sl_trigger, tgt_trigger], last_price=..., orders=legs)` (L740-744), where the legs are two
  `exit_side` LIMIT orders of `int(qty)` at `sl_limit` and `tgt_limit` with the product (L693-700); it raises the
  translated broker exception on failure (L745-748) and returns `str(resp.get("trigger_id") if isinstance(resp, dict)
  else resp)` (L750), so a dict answer without "trigger_id" returns the string "None". `tag` is a parameter
  (L714) that the method does not use (L726-754). `modify_gtt` acquires the rate limiter outside its try (L787), calls
  `kite.modify_gtt(trigger_id=int(gtt_id), ...)` inside the try (L789-796; a non-numeric id raises inside the try and
  is translated) and returns `str(gtt_id)`, the id it was given (L801). Neither method is gated on `delivery_enabled`
  (L722-725, L773). CG relies on the returned value only; it checks neither its form nor its truthiness (CG L134-141).
  (L1-034, L1-036, section 12)
- P5-S026 FACT (after the broker call): under the lock the cache is set `self._trade_gtts[trade_id] = gtt_id`, the raw
  returned string (CG L140-141); then `_persist_state(...)` (CG L145-149), an INFO log "cnc_gtt.placed" with trade_id,
  symbol, gtt_id, modified, qty, exit_side, the four prices and last_price (CG L151-160), and
  `return CncGttResult(gtt_id=str(gtt_id), sl_trigger, sl_limit, tgt_trigger, tgt_limit, modified)` (CG L161-164).
  CncGttResult is a frozen dataclass with exactly those six fields (CG L36-44).
- P5-S027 FACT (every exception path out of place_for_fill): place_for_fill has no try of its own (CG L98-164). It can
  raise (a) ValueError from calc_gtt_limit_price (CG L117-118; P5-S020); (b) BrokerError from `_fresh_ltp` (CG L247)
  or `_validate_trigger_distance` (CG L254, L260); (c) whatever modify_gtt or place_gtt raise (CG L134, L137): the
  adapter's translated broker exceptions, and the rate limiter's BrokerRateLimitError or RateLimitAbortedError
  (rule 7); (d) any exception from the logging call (CG L151). `_safe_tick` and `_persist_state` swallow their own
  exceptions (CG L233-234, L222-227). Cases (a) and (b) occur before any broker write; in case (c) the cache and
  gtt_state are not written (they follow the broker call, CG L140-149). What the callers do with each: section 3 (FEE
  and OP) and section 6 (`_recreate`).

### 2.4 The hot cache and the durable gtt_state writes (A03's store methods at their call sites)
- P5-S028 FACT (`_persist_state`, CG L190-227): with no store it returns (CG L198-199; not the committed wiring,
  main.py L3035). It takes `now = now_ist().isoformat()` (CG L200). For a modify it calls
  `self._store.update_gtt_state_legs(gtt_id=..., qty, sl_trigger, sl_limit, tgt_trigger, tgt_limit, updated_at=now)`
  (CG L202-206), whose SQL is `UPDATE gtt_state SET qty, sl_trigger, sl_limit, tgt_trigger, tgt_limit, updated_at
  WHERE gtt_id = ?` in its own transaction, returning the row count (core/state_store.py L2345-2368): the predicate is
  the gtt_id only, with no `status = 'ACTIVE'` condition, although CG's docstring says "UPDATEs the existing ACTIVE
  row" (CG L194-195). If no row was affected it calls `insert_gtt_state(...)` (CG L207-215). For a fresh place it calls
  `insert_gtt_state(gtt_id, trade_id, symbol, exit_side, qty, sl_trigger, sl_limit, tgt_trigger, tgt_limit,
  created_at=now)` (CG L216-221), whose SQL inserts the row with `status` 'ACTIVE' (the parameter default),
  `needs_review` 0 and `last_verified_at = created_at = updated_at` in its own transaction (core/state_store.py
  L2314-2343). Any exception is caught (`except Exception`), logged ERROR "cnc_gtt: gtt_state persist FAILED (broker
  GTT stands; reconcile heals)" with trade_id, gtt_id, modified and the error text, and dropped (CG L222-227);
  place_for_fill then returns success (CG L161-164). (R-31, section 12)
- P5-S029 FACT and INTERPRETATION (what the persist cannot store): `gtt_state.gtt_id` is `INTEGER PRIMARY KEY`
  (core/schema.sql L1220; A03's DDL) and `trade_id` carries a FOREIGN KEY to trades (L1237). INTERPRETATION (SQLite
  semantics): an id string that converts to an integer (a numeric broker trigger id) is stored as that integer; a
  non-numeric id, such as the "None" of P5-S025, cannot be stored in an INTEGER PRIMARY KEY column and the INSERT fails;
  an id already present fails the primary key. Either failure is swallowed (P5-S028): the broker GTT (if any), the hot
  cache entry (P5-S026) and OP's `exits_verified = 1` (section 3) then exist with no gtt_state row. What follows for
  such a trade: the reconciler's delivery exclusion is built from ACTIVE gtt_state rows only (ORC L865-870; A12's,
  pointer) and the monitor's per-row ladder never sees it (CGM L128, L144-147); the adoption prepass may later insert a
  row for a broker-active GTT without one (section 6). (L1-016, L1-034, section 12)
- P5-S030 FACT (the hot cache): `self._trade_gtts` maps a trade_id to the last returned gtt_id string (CG L84, L141).
  It is read by place_for_fill (CG L123-124) and by `gtt_for` (CG L87-89), which has no non-test caller (`git grep
  gtt_for(`), and emptied for one trade by `forget` (CG L91-96), called only by CGM L606 (after a GTT exit) and CGM L632
  (before a recreate). It is filled by place_for_fill (CG L141) and by `hydrate_from_store` (CG L178-185). Nothing
  removes an entry when a trade closes by any route other than the monitor's GTT exit (no other caller of `forget`).
- P5-S031 FACT and INTERPRETATION (the lock's scope): `self._lock` is held only for the cache read (CG L123-124), the
  cache write (CG L140-141), `gtt_for`, `forget` and the hydration loop (CG L179-185); it is not held across the LTP
  fetch, the validation, the broker call or the persist (CG L120-149). INTERPRETATION: two place_for_fill calls for the
  same trade that both read no cache entry before either writes one would each call place_gtt; the later cache write
  wins and each call inserts its own ACTIVE gtt_state row under its own gtt_id. Which callers can overlap (the fill
  path, the exit retry and the monitor's recreate run on different threads, P5-S014 and section 10) is listed in
  section 10; P7 consolidates the race. (L1-016, section 12)

## 3. The hand-back to A10's code: FH-08's DELIVERY branch and FH-34 at their callers
STATUS: DONE

### 3.1 FH-08's DELIVERY branch (FEE L146-177; the file stays A10's)
- P5-S032 FACT (what place_for_fill receives there): when `intent == "DELIVERY" and self._cnc_gtt is not None`
  (FEE L151), FEE sets `exit_side = "SELL" if entry_side == "BUY" else "BUY"` (FEE L152; any other `entry_side` value
  gives "BUY") and calls `self._cnc_gtt.place_for_fill(symbol=symbol, exit_side=exit_side, qty=qty,
  sl_price=sl_price, tgt_price=tgt_price, trade_id=trade_id, tag=tag)` (FEE L153-156). `order_protocol` and
  `entry_fill` (FEE L124, L133) are not passed; `qty`, `sl_price` and `tgt_price` are passed as received, with no check
  in FEE. Every OP caller passes `tag=trade_id` (OP L2906, L3200, L3584), which place_for_fill forwards to place_gtt
  (CG L137), where it is not used (P5-S025). (lead: A10 P5-S007; P1-S060, CONFIRMED at check)
- P5-S033 FACT (what it returns there): FEE logs INFO "full_entry_engine.cnc_gtt_exit" with trade_id, symbol,
  `res.gtt_id`, `res.modified`, qty, exit_side, `res.sl_trigger`, `res.tgt_trigger` (FEE L157-164) and returns
  `ExitLegsResult(sl_broker_order_id=f"gtt:{res.gtt_id}", sl_internal_id=f"gtt:{res.gtt_id}", sl_order_type="GTT",
  sl_trigger_price=res.sl_trigger, sl_price=res.sl_limit, tgt_broker_order_id=f"gtt:{res.gtt_id}",
  tgt_internal_id=f"gtt:{res.gtt_id}", tgt_price=res.tgt_trigger, tgt_placed=True, is_gtt=True, gtt_id=res.gtt_id)`
  (FEE L165-177). `sl_clamped` and `tgt_clamped` keep their default False (LIM L102-103); `res.tgt_limit` and
  `res.modified` are not carried into the result (FEE L165-177). The ExitLegsResult fields `is_gtt` and `gtt_id` are
  declared at LIM L104-109 (FH-11, P1's).
- P5-S034 FACT (exceptions at FEE): FEE.place_deferred_exits has no try (FEE L121-211), so every exception of
  place_for_fill (P5-S027) leaves FEE unchanged and reaches the OP caller's except clause. The FEE docstring names only
  ValueError (bad protocol) and BrokerError (FEE L142-144); the GTT branch can also pass on calc_gtt_limit_price's
  ValueError and the rate limiter's RateLimitAbortedError (P5-S027). (P1-S060)
- P5-S035 FACT (the callers; exclusive claim): `git grep place_deferred_exits` over all non-test files (D-07
  exclusions; scripts/, ops_dashboard/ and reports/ included) finds three calls, OP L2897 (`_place_limit_triple_exits`,
  the fill path), OP L3191 (`_place_co_tgt_exit`, the CO_PLUS_TGT path) and OP L3575 (`_retry_limit_triple_exits`, the
  exit retry); the other matches are the definition (FEE L121) and comments or docstrings (OP L117, L490, L2852,
  L3149). No getattr form with the name as a string exists (same search). The TGT-only retry goes through
  `place_deferred_tgt_only` (FEE L213-236), which has no DELIVERY gate (P2-M02, P2's check; pointer to P2 and SQ-1).
  The comment above the gate calls it "the SINGLE centralized gate — all order_placer call sites (full / partial /
  retry) flow through here" (FEE L146-150); it is intent text, and the TGT-only route does not pass through the gate.

### 3.2 What each caller does with an `is_gtt` result and with an exception
- P5-S036 FACT (caller 1, the fill path, OP L2896-2953): on success, `if getattr(legs, "is_gtt", False):` calls
  `self._finalize_cnc_gtt(trade_id, fill_entry, qty_filled, legs, reason)` and returns (OP L2951-2953): no orders row,
  no fill-map entry, no order-monitor tracking, no after-check on this route (comment OP L2947-2950; P1-S038). On any
  exception (`except Exception`, OP L2909): if `self._is_ltp_validation_error(exc)` it calls `_add_to_exit_retry(...)`
  and returns (OP L2911-2919; P2's FH-22); otherwise it logs the exception and CRITICAL
  "LIMIT_TRIPLE_EXITS_FAILED_POSITION_UNPROTECTED" with the trade's intent (OP L2922-2938), calls
  `_emergency_market_exit(trade_id, fill_entry, qty_filled, reason=f"sl_placement_failed: {type(exc).__name__}")`
  (OP L2940-2943; P2's FH-29) and `_fire_hard_kill_for_unprotected_position(trade_id, exc)` (OP L2944; P2's FH-26;
  A13's kill switch), and returns (OP L2945). Nothing is re-raised.
- P5-S037 FACT and INTERPRETATION (how the placer's own exceptions are classified there): `_is_ltp_validation_error`
  (OP L3330-3359) returns True only for a BrokerError or OrderRejectedError whose `context["kite_status_code"]` is 16418,
  or whose lower-cased message or `context["rejection_reason"]` contains "trigger price" or "ltp cannot be validated"
  (OP L3345-3357); `BrokerError(message)` built with no keyword arguments has an empty context (core/exceptions.py
  L47-49, L158). FACT from the literals: the placer's three BrokerError texts ("cnc_gtt: no LTP for ...", "cnc_gtt: OCO
  triggers must straddle LTP ...", "cnc_gtt: a trigger is within ... of LTP ...", CG L247-248, L254-257, L260-262)
  contain neither phrase, so they return False; calc_gtt_limit_price's ValueError and RateLimitAbortedError are not
  BrokerError or OrderRejectedError and return False. INTERPRETATION: on the fill path a DELIVERY fill whose GTT is
  refused by the placer's own checks (no LTP, triggers not straddling the LTP, a trigger within 0.25%) or whose prices
  make the helper raise is followed by the emergency market exit and the hard kill, as the straddle message itself
  says ("handle via emergency exit", CG L257); a broker rejection from place_gtt or modify_gtt goes to the exit retry
  only if its translated context or text matches (which texts the broker returns is A04's and the broker's: UNKNOWN /
  NOT ESTABLISHED). What the emergency exit sends for a DELIVERY trade (its product from `fill_entry.intent`,
  OP L3935, L3964) is P2's (FH-29).
- P5-S038 FACT and INTERPRETATION (caller 2, `_place_co_tgt_exit`, OP L3190-3326): on any exception it logs CRITICAL
  "CO_TGT_FAILED_POSITION_UNPROTECTED", calls `_fire_hard_kill_for_unprotected_position` and returns (OP L3202-3220): no
  emergency exit and no retry. On success it has no `is_gtt` test (OP L3222-3326): a GTT result would be persisted as a
  TGT orders row with `broker_order_id=legs.tgt_broker_order_id` ("gtt:<id>"), order type LIMIT, the product resolved
  from the intent and `price=legs.tgt_price` (the TGT trigger) (OP L3235-3253), registered in the fill map under
  `legs.tgt_internal_id` ("gtt:<id>") (OP L3277-3286), tracked by the order monitor with broker id "gtt:<id>"
  (OP L3287-3296) and passed to the after-check (OP L3322-3326). INTERPRETATION (what the code would do): this
  combination needs a DELIVERY trade whose `fill_entry.order_protocol` is "CO_PLUS_TGT"; at the committed wiring every
  trade's protocol is "LIMIT_TRIPLE" (P5-S012), so it is not reached. KNOWN DEFECT test: (c) fails (no committed or
  documented option sets a per-trade CO_PLUS_TGT protocol in OP.place, OP L961); recorded as FACT and INTERPRETATION.
- P5-S039 FACT (caller 3, the exit retry, OP L3491-3654): before the FEE call the retry drops a queue entry older than
  `_EXIT_RETRY_TTL_SEC` (OP L3510-3520), skips a trade whose status is not OPEN or PARTIAL (OP L3522-3530) and, when
  `store.get_sl_order_for_trade(trade_id)` finds an SL orders row, calls `retry_tgt_for_trade` instead and returns
  (OP L3532-3542) (P2's FH-24). It then calls FEE with `intent=fill_entry.intent` (OP L3575-3586). With an `is_gtt`
  result it calls `self._finalize_cnc_gtt(trade_id, fill_entry, qty_filled, legs, "exit_retry")` and returns
  (OP L3650-3654; P2-S109). On an exception: an LTP-validation error with retries left re-queues (OP L3590-3606); an
  LTP-validation error with retries exhausted, or any other error, runs the emergency exit and the hard kill
  (OP L3607-3648). The classification of the placer's exceptions is as in P5-S037. INTERPRETATION: on the GTT route
  the SL-row guard at OP L3536 never diverts, because the GTT route writes no SL orders row (P5-S041); for a
  DELIVERY trade the exit retry is entered only after a first attempt that raised an LTP-validation error (OP
  L2911-2919), which by P5-S037 can come only from the broker's answer, not from the placer's own checks.

### 3.3 FH-34: OP._finalize_cnc_gtt (OP L2530-2552) at its calls OP L2952 and OP L3653
- P5-S040 FACT (what it logs and writes): `_finalize_cnc_gtt(trade_id, fill_entry, qty_filled, legs, reason)` logs
  INFO "order_placer.cnc_gtt_placed" with trade_id, `fill_entry.symbol`, `legs.gtt_id`, qty_filled, `legs.sl_trigger_price`
  as sl_trigger, `legs.sl_price` as sl_limit, `legs.tgt_price` as tgt_trigger and reason (OP L2538-2545), then calls
  `self._om.record_exits_verification(trade_id, 1, f"GTT placed (CNC overnight protection); gtt_id={legs.gtt_id}")`
  inside `try ... except Exception: pass` (OP L2546-2552): a failure of that write is dropped with no log. OM's method
  runs `UPDATE trades SET exits_verified = ?, exits_verify_detail = ?, updated_at = ? WHERE trade_id = ?` in its own
  transaction, with no status predicate (OM L272-287; FH-16, P1's, as consumed). The two calls pass `reason` (the fill
  path's "entry_fill" or the partial path's reason, OP L2952) and the literal "exit_retry" (OP L3653). It reads no
  state and checks nothing about `legs.gtt_id` (OP L2530-2552). (lead: A10 P5-S009; P1-S102)
- P5-S041 FACT (what it does not do): it inserts no orders row (no `insert_orders_atomic`), adds no fill-map entry,
  calls no `order_monitor.track`, runs no `_verify_exits_placed`, registers no manager and writes no trades.status or
  gtt_state (OP L2530-2552); its docstring says so (OP L2532-2537). The docstring's "DURABLE gtt_id persistence
  (carry-state columns) lands in Phase 2 — P1 is schema-neutral" (OP L2536-2537) is intent text: the durable mirror is
  written by the placer itself (P5-S028), not by OP. After it returns the trade stays in the status the fill path left
  (OPEN or PARTIAL; P1's) with `exits_verified = 1` and no SL, TGT or EOD orders rows.
- P5-S042 INTERPRETATION (what this means for the later paths; pointers only): (a) P4's exit-fill path
  (`_handle_exit_fill`, OP L2275-2528, FH-30) is driven by fill-map entries of exit legs; a GTT trade has none, so the
  order the broker creates when a GTT triggers is not dispatched by OP, and the trade is closed by the monitor's GTT
  exit instead (section 5), not by OM.close_trade (FH-33); (b) P2's exit retry and TGT retry read SL orders rows
  (OP L3536; OP L2687-2695 per P2-M02), which the GTT route never writes (P2-M02, SQ-1); (c) P1's after-check never runs
  for a GTT result (P1-S038, P1-S102); (d) the manager registrations in `_handle_entry_fill` (OP L2172-2240, FH-05) follow the placement call and do not
  look at the GTT result; their own conditions (a breakeven manager and a strategy object, OP L2174-2179; protocol
  "CO_PLUS_TGT" for the smart target, OP L2204-2205) decide, and P1-S115 records that none is reached on the committed
  wiring (P1's and P3's); (e) the reconciler excludes a trade with an ACTIVE gtt_state row from its
  position, SL and exit checks (ORC L860-883, L975-981; A12's), so a trade whose gtt_state persist failed (P5-S029) is
  not excluded. Each consequence beyond these pointers belongs to the part or topic named.

## 4. The monitor: each reconcile pass, gathering, matching and every outcome (F21, F23, F24)
STATUS: DONE

### 4.1 One reconcile pass, in execution order
- P5-S043 FACT (entry and the in-hours flag): `reconcile(self, *, in_hours=None) -> List[str]` (CGM L108). With
  `in_hours` None it calls `bool(self._in_hours())` (CGM L111-112), the market-hours predicate of main.py L3108
  (`market_windows.is_market_open(now)`; A01's); the start-up call passes nothing (ORC L437) and the poll call passes
  `in_hours=True` (ORC L687). CGM does not guard the predicate: an exception there leaves reconcile and is caught by
  ORC L438 (start-up), which logs ERROR and skips the whole pass.
- P5-S044 FACT (the order of a pass): (1) if `in_hours` and the pre-open queue is not empty, `_drain_preopen()` runs
  first, before any broker read (CGM L119-120; section 6); (2) `_gather()` (CGM L122); if it returns None the pass
  returns `[*actions, "deferred:broker_unavailable"]` with nothing else done (CGM L123-125); (3)
  `rows = self._store.get_active_gtt_states()` (CGM L128; `SELECT * FROM gtt_state WHERE status = 'ACTIVE'`,
  core/state_store.py L2379-2382), not inside a try; (4) `_announce_paper_carry_blind_spot(rows)` (CGM L132), which
  returns `[]` at once unless `self._mode == "PAPER"` (CGM L393-394), so in Live it does nothing (the rest of that
  method is paper-only and is not traced, rule 9); (5) the rows are grouped by trade_id and every trade with more than
  one ACTIVE row gets `_soft_kill(...)` (CGM L135-142); (6) every row of a trade with exactly one ACTIVE row goes to
  `_handle_row(r, broker_gtts, held_qty, in_hours)` (CGM L144-147); (7) `_orphan_sweep_and_cap(broker_gtts, rows)`
  (CGM L150; section 6); (8) the effect counter adds `len(actions)` if any (CGM L154-155), and the list is returned
  (CGM L156). Neither caller reads the returned list (ORC L437, L687).
- P5-S045 FACT (exceptions inside a pass): there is no try around steps (3) to (7) (CGM L128-150) and none per row
  (CGM L144-147). An exception from the ACTIVE-row read, from a store write inside `_handle_row` that is not itself
  guarded (for example `touch_gtt_state_verified` at CGM L511, `set_gtt_state_needs_review` at CGM L661, the store
  calls of `_finalize_gtt_exit` outside its try, section 5) or from the orphan sweep's row read (CGM L339) leaves
  reconcile; the later rows of that pass are not handled, the orphan sweep and the counter are skipped, and the
  reconciler's catch logs ERROR "cnc_gtt_monitor startup reconcile failed" (ORC L438-439) or "cnc_gtt_monitor.reconcile
  failed" (ORC L688-689); no alert is sent by either catch. The next pass starts again from step (1).

### 4.2 Gathering (A04's reads at their call sites)
- P5-S046 FACT (`_gather`, CGM L434-483): inside one try it calls `self._adapter.get_gtts() or []`,
  `self._adapter.get_holdings() or []` and `self._adapter.get_positions() or []` (CGM L437-440); any exception
  (`except Exception`) is logged ERROR "cnc_gtt_monitor: broker gather failed", alerted WARNING "GTT reconcile
  deferred" and turned into a None return (CGM L441-445), so one failed read defers the whole pass. The rate limiter's
  errors (rule 7) are caught here too. A04's contracts as relied on: `get_gtts` returns `list(res or [])`
  (broker/zerodha_adapter.py L945), so a None SDK answer is an empty list; `get_holdings` iterates `raw or []`
  (L993) and `get_positions` takes `raw.get("net", [])` only when the answer is a dict, else `[]` (L1277). The Y4 rule
  in the docstrings ("never treat no-data as no-positions", CGM L24-26, L435-436) is implemented for exceptions only;
  an empty list from any of the three reads is used as the broker's answer (CGM L437-440). (L1-034, R-10, section 12)
- P5-S047 FACT (the broker-GTT map): for each element `g`, `gid = g.get("id")` when `g` is a dict, else
  `getattr(g, "id", None)`; when `gid` is not None the map gets `broker_gtts[str(gid)] = g` (CGM L447-451). An element
  without an id is skipped silently; a repeated id keeps the last element. The GTT payload is the SDK's own dict,
  not translated by the adapter (broker/zerodha_adapter.py L941-945; A04 CS-12). (L1-046, section 12)
- P5-S048 FACT (the held quantity per symbol): for every holdings row `sym = getattr(h, "symbol", None) or
  h.get("symbol")` (dict only) and `qty = getattr(h, "qty", 0) or h.get("qty", 0)` (dict only), and when `sym` is
  truthy `held[sym] = held.get(sym, 0) + int(qty)` (CGM L453-458): every row counts, whatever its product or sign,
  and repeated symbols are summed. For every positions row whose `str(product).upper()` is "CNC" (CGM L459-462),
  `held[sym] += max(0, int(qty))` (CGM L463-482): a negative (sold) same-day CNC position adds 0, a positive one adds its
  quantity; non-CNC positions are ignored. Only the product is upper-cased; symbols are used as the broker gives them
  (CGM L455, L463). A04's Live rows: Holding objects with `qty = quantity + t1_quantity`, rows whose total is 0 dropped,
  product as given (default "CNC") (broker/zerodha_adapter.py L992-1002); Position objects from the "net" list with
  quantity 0 dropped and product as given (L1277-1288). (L1-041, L1-042, L1-051, section 12)
- P5-S049 INTERPRETATION and UNKNOWN (what the held figure means): `held` is the account's whole quantity of the
  symbol (all holdings rows plus same-day CNC buys), not the trade's: shares of the same symbol held for any other
  reason (a human holding, another trade) are included (CGM L453-482). Whether the broker can report the same shares
  both in holdings (`t1_quantity`) and in the net positions on the day after a buy, which this sum would count twice,
  is the broker's behaviour: UNKNOWN / NOT ESTABLISHED (A04; the comment at CGM L466-481 describes one T+1 case as
  intent text). A negative holdings total is not dropped by the adapter (it drops only 0, L995) nor by the monitor, and
  would lower `held` (A04 RD-16's UNKNOWN stays).

### 4.3 Matching a gtt_state row with the broker (F23)
- P5-S050 FACT (keys compared): a row is matched with the broker GTT by `str(r["gtt_id"])` against the map's string
  keys (CGM L488, L498), with the held quantity by the exact symbol string `r["symbol"]` (CGM L489, L491), and its
  quantity `int(r["qty"])` is compared with `held` by equality (CGM L490, L510, L515, L531). The broker GTT's status is
  read as `str(bg.get("status", "")).lower()` when the entry is a dict, else "" (CGM L499). `_handle_row` does not read
  or compare the broker GTT's trigger values, leg prices, leg quantities, transaction type or exchange
  (CGM L486-541), does not read the trades row (status, qty_filled, direction) and does not compare the row with the
  placer's hot cache. (L1-046, section 12)
- P5-S051 INTERPRETATION (what the matching cannot see): a GTT whose prices or leg quantity were changed at the broker
  (for example by hand) is "healthy" if it is active and the account holds exactly the row's quantity (CGM L510-512);
  a trade whose status is no longer OPEN or PARTIAL but whose gtt_state row is still ACTIVE is handled by the same
  ladder (the trade status is tested only inside `_finalize_gtt_exit`, section 5).

### 4.4 Every outcome of `_handle_row` (F21, F24), in the order of the code
- P5-S052 FACT (rows flagged for review): `if r["needs_review"]: return f"needs_review:{symbol}"` (CGM L495-496) runs
  before any broker comparison: no action, no alert, no write. Such a row still counts in the M2 grouping (CGM
  L135-142) and in the orphan sweep's set of ACTIVE ids (CGM L323), so its broker GTT is neither recreated nor
  swept. No A11 code clears the flag (section 7, P5-S093).
- P5-S053 FACT (rung 1, the broker reports "triggered"): `triggered = bg is not None and bg_status == "triggered"`
  (CGM L500). If triggered and `held == 0`: `_finalize_gtt_exit(r, reason="GTT_EXIT")` (CGM L504-506; section 5); if
  triggered and `held != 0` (including a negative `held`): `_reprotect(r, held, why="F6: GTT triggered but holding
  still > 0")` (CGM L507; section 6). The code does not read which leg fired or the result of the leg's order in the
  payload (CGM L498-507).
- P5-S054 FACT (rung 2, healthy): if the broker reports "active" (CGM L501) and `held == row_qty`:
  `self._store.touch_gtt_state_verified(r["gtt_id"], self._now())` (`UPDATE gtt_state SET last_verified_at = ?,
  updated_at = ? WHERE gtt_id = ?`, core/state_store.py L2414-2421) and `return f"healthy:{symbol}"` (CGM L510-512).
- P5-S055 FACT (rung 3, quantity mismatch): if `held > 0 and held != row_qty` (whatever the broker status, except
  "triggered", which rung 1 took): `_qty_mismatch(r, held, gtt_present=present_active)` (CGM L515-516; section 6).
- P5-S056 FACT (rung 4, nothing held): if `held == 0`: when the GTT is active, a forensic log
  "orphan_active_gtt_flat" (CGM L523-524), `_safe_delete_gtt(r["gtt_id"])` (CGM L525) and `_finalize_gtt_exit(r,
  reason="GTT_EXIT")` (CGM L526); otherwise (GTT absent or in any status other than active or triggered)
  `_finalize_gtt_exit(r, reason="GTT_EXIT")` (CGM L527-528). The finalization runs whether or not the delete succeeded
  (`_safe_delete_gtt` swallows its errors, CGM L714-718).
- P5-S057 FACT (rung 5, GTT not active or triggered and the holding equals the row): if `held == row_qty`: in hours,
  `_recreate(r, held, old_status="EXPIRED", why="GTT missing; holding intact")` (CGM L531-534); out of hours,
  `_queue_preopen(r, held)`, a WARNING alert "GTT missing pre-open — <symbol>" and `return f"queued_preopen:{symbol}"`
  (CGM L535-539) (section 6).
- P5-S058 FACT (fall-through): any other case returns `f"noop:{symbol}"` (CGM L541) with no action. INTERPRETATION
  (from the five conditions): it is reached only when the GTT is not triggered, `held < 0` and `held != row_qty`
  (a positive `held` is taken by rung 2, 3 or 5, a zero `held` by rung 4); `held` can be negative only through a
  negative holdings row (P5-S049). A row whose stored qty is zero or negative is not prevented by place_for_fill
  (CG L127 applies `int(qty)` only; section 10).
- P5-S059 FACT (the broker statuses the code names, and the others): `_handle_row` names only "triggered" and "active"
  (CGM L500-501); `adopt_orphan_gtts` and the orphan sweep name only "active" (CGM L185, L326). Every other value the
  broker may send (for example "cancelled", "expired", "rejected", "deleted" or "disabled"; A04's paper record lists
  "active|triggered|cancelled|expired|rejected|deleted", broker/zerodha_adapter.py L813), an empty or missing status,
  a non-dict entry and a GTT absent from the list are all treated alike, as "neither active nor triggered": rung 3,
  4 or 5 then decides on `held` alone. Consequences in the code: a broker-cancelled or broker-rejected GTT with the
  holding intact is recreated in hours and its old row marked "EXPIRED" (CGM L531-534, L631); with nothing held the
  trade is finalised as "GTT_EXIT" (CGM L527-528). The gtt_state statuses that A11 code writes are CLEANED (CGM L555, L605),
  EXPIRED and TRIGGERED (CGM L631, with `old_status` "EXPIRED" from CGM L533 and L687, "TRIGGERED" from CGM L621) and
  ACTIVE by insert (CG L210-221; CGM L234-240); `git grep` of
  `set_gtt_state_status` in non-test files finds no production write of CANCELLED or REJECTED (the only CANCELLED write
  is A19's script, scripts/t2_cnc_gtt_realtest.py L345). (L1-016, R-27, section 12)
- P5-S060 INTERPRETATION (empty answers through the ladder): because an empty `get_gtts`, `get_holdings` or
  `get_positions` answer is used as data (P5-S046), an empty holdings-and-positions answer while the GTTs are listed
  would send every ACTIVE row to rung 4: an active GTT would be deleted at the broker and the trade finalised as
  "GTT_EXIT" (CGM L519-526); an empty GTT list with the holdings intact would send every row to rung 5 and place a
  second GTT while the first may still stand at the broker (CGM L531-534; section 6). Whether the broker or SDK ever
  answers a successful call with an empty or None body while positions exist is UNKNOWN / NOT ESTABLISHED (A04 RD-05 and
  OA-17 stay with A04).
- P5-S061 FACT (more than one ACTIVE row for a trade, "M2"): for every trade_id with more than one ACTIVE row the pass
  calls `_soft_kill(">1 ACTIVE GTT for trade <id> (gtt_ids=[...]) — ownership ambiguity")` (CGM L138-142) and skips
  those rows in the ladder (CGM L144-146): no broker comparison, no delete, no status write. The soft kill and its
  CRITICAL alert repeat on every pass while the rows stay ACTIVE (no once-latch for this case, CGM L134-147, L720-728;
  section 6).

## 5. The GTT exit finalization: close, price, financials, capital release, publication, writes
STATUS: DONE

- P5-S062 FACT (callers and reason): `_finalize_gtt_exit(r, *, reason)` (CGM L544-613) is called only from
  `_handle_row`: rung 1 (triggered, nothing held, CGM L506) and rung 4 (nothing held, GTT active, CGM L526; GTT not
  active, CGM L528), each with `reason="GTT_EXIT"` (`git grep _finalize_gtt_exit`, non-test files). INTERPRETATION:
  a position closed outside the system while its GTT still rests (the "external close" of CGM L521-524) is recorded with
  the same exit reason "GTT_EXIT" as a GTT that fired; the docstring calls the GTT exit "SYSTEM-OWNED (not human)"
  (CGM L13-14, L547-548).
- P5-S063 FACT (the close gate): first `self._store.mark_trade_closed_gtt(trade_id, exit_reason=reason)` (CGM L552):
  `UPDATE trades SET status = 'CLOSED', exit_reason = ?, updated_at = ? WHERE trade_id = ? AND status IN ('OPEN',
  'PARTIAL')` in its own transaction, returning `rowcount > 0` (core/state_store.py L2423-2437). If it returns False
  the method writes `set_gtt_state_status(r["gtt_id"], "CLEANED", now)` and returns `f"gtt_exit_dup:{symbol}"`
  (CGM L552-556): no exit price, no financials, no release, no publication, no `forget`, no alert. Neither call is in a
  try (P5-S045). INTERPRETATION: a trade in any status other than OPEN or PARTIAL (for example EXITING, written by
  P2's `_mark_trade_exiting`, or already CLOSED or CLOSED_MANUAL by another path) takes the "dup" branch, and its
  ACTIVE row is retired as CLEANED without any capital step on this path. (R-32, L1-022, section 12)
- P5-S064 FACT (the inputs read back): `trade = self._store.fetch_one("SELECT * FROM trades WHERE trade_id = ?",
  (trade_id,))` (CGM L558-559); `entry_price = float(trade["entry_actual_price"] or 0.0)` or 0.0 without a row
  (CGM L560); `qty = int(trade["qty_filled"] or 0)`, or `int(r["qty"])` without a row (CGM L561);
  `direction = (trade["direction"] if trade else "LONG") or "LONG"` (CGM L562); `exit_side = r["exit_side"]` (CGM L563).
  INTERPRETATION: the quantity used for P&L and release is the trade's `qty_filled`, not the gtt_state row's qty nor
  the quantity that fired; after a re-protect for a smaller remainder (section 6), the final close releases and books
  the whole `qty_filled` at one exit price, and the earlier partly filled leg has no release of its own on this path.
  (L1-089, section 12)
- P5-S065 FACT (the exit price, `_resolve_exit_price`, CGM L692-712): (1) it walks `reversed(self._adapter.get_trades()
  or [])` and returns `float(t["average_price"])` for the first trade with `tradingsymbol == symbol`,
  `transaction_type == exit_side`, `float(quantity) > 0` and `float(average_price) > 0` (CGM L695-701); (2) failing
  that, `get_quote([symbol])`'s `last_price` when truthy and > 0 (CGM L704-709); (3) else `float(entry_price or 0.0)`
  (CGM L712). Each broker step's exceptions are swallowed with `except Exception: pass` (CGM L702-703, L710-711), with
  no log. A04's `get_trades` returns the day's trades from `kite.trades()` translated to dicts (broker/zerodha_adapter.py
  L1828-1862), and `[]` in paper (L1841-1842). No label of the source used is stored or logged (the log at CGM
  L607-609 and the trades row carry only the price). A `grep` of CG and CGM for `history`, `get_order`,
  `get_orders` and `.orders(` finds no order-history read; CGM L696 is the only read of the broker's trades list in
  P5 code (`grep get_trades`, CG and CGM; CGM L372 is a docstring). (R-37, L1-039, L1-055, section 12)
- P5-S066 INTERPRETATION (what the exit price can be): the trade match ignores the order id, the quantity and the time,
  so the chosen fill is the last same-symbol, same-side fill in the list's order — possibly another order's (for
  example a same-day intraday SELL of the same symbol); "last in the list is the latest" rests on the broker's
  ordering (A04 RD-08: UNKNOWN / NOT ESTABLISHED). A GTT that fired on an earlier day (for example while the process was
  down) is not in the day's trades, so the price falls back to the current LTP, or to the entry price when the quote
  fails or gives 0.0 (A04 RD-12's 0.0 convention), which makes the gross P&L zero.
- P5-S067 FACT (costs, release and financials): `pnl = 0.0` (CGM L566); only `if entry_price > 0 and qty > 0`
  (CGM L567): `charges = round_trip_costs_or_zero(self._cost_calculator, qty=qty, entry_price=..., exit_price=...,
  product="CNC", logger=self._log, context=f"gtt_exit trade_id={trade_id}")` (CGM L572-580) — the product is the
  literal "CNC" (comment CGM L568-571) — then, inside one try, `rr = self._fm.release_used(symbol=symbol,
  exit_price=float(exit_price), exit_qty=qty, intent=PRODUCT_TO_INTENT.get("CNC", "DELIVERY"),
  entry_price=float(entry_price), direction=direction, costs=charges, trade_id=trade_id)` (CGM L581-587; the map gives
  "DELIVERY", core/constants.py L5-10), `pnl = float(rr.pnl_delta)` (CGM L588) and
  `self._store.record_gtt_close_financials(trade_id=trade_id, exit_price=float(exit_price), net_pnl=pnl,
  gross_pnl=pnl + charges, charges=charges)` (CGM L591-593). Any exception in that try is logged ERROR
  "cnc_gtt_monitor: capital release failed for %s: %s" and dropped (CGM L594-596). With a 0.0 or missing entry price,
  or a zero quantity, no cost, release or financials step runs and `pnl` stays 0.0 (CGM L566-567). A04's wrapper
  returns 0.0 and logs ERROR when the calculator is None or raises (broker/cost_calculator.py L303-353); the committed
  wiring passes the shared calculator (main.py L3120). A09's `release_used` raises ValueError for a direction other
  than LONG or SHORT and CapitalInvariantViolation on its own invariant, and returns a ReleaseResult with `pnl_delta`
  (capital/fund_manager.py L1204-1260; call site only). The return value of `record_gtt_close_financials` is not read.
  (R-33, R-41, L1-052, L1-055, L1-089, section 12)
- P5-S068 FACT (the financials write): `UPDATE trades SET exit_price = ?, exit_time = COALESCE(exit_time, ?),
  gross_pnl = ?, charges = ?, net_pnl = ?, updated_at = ? WHERE trade_id = ? AND status = 'CLOSED' AND exit_reason LIKE
  'GTT%'` in its own transaction, with the time `_now_ist_iso()` when no exit_time is passed (core/state_store.py
  L2439-2468); CGM passes none (CGM L591-593). INTERPRETATION: the exit time recorded is the monitor pass's time, not
  the trigger or fill time.
- P5-S069 FACT (publication): inside `try ... except Exception` the method publishes `PositionClosed(source_module=
  "cnc_gtt_monitor", symbol=symbol, trade_id=trade_id, signal_id=(trade["signal_id"] if trade else "") or "",
  exit_price=float(exit_price), realized_pnl=pnl)` (CGM L597-601); an exception is logged ERROR "PositionClosed publish
  failed" (CGM L602-603). It publishes whether or not the release succeeded and with `realized_pnl` 0.0 when the
  release was skipped or failed. EventBus.publish submits async subscribers and runs sync subscribers in the caller's
  thread, collecting their errors into one EventDispatchError (core/events.py L300-345). The non-test subscribers of
  PositionClosed are the ShadowTracker (sync, orders/shadow_tracker.py L194; built at main.py L2946), the
  SlippageRecorder (async, orders/slippage_recorder.py L114; built at main.py L3095) and, in paper only, the adapter
  (broker/zerodha_adapter.py L476-477) (`git grep PositionClosed`, non-test files); what they do is P6's.
- P5-S070 FACT (the closing writes and the alert): after the publication, `self._store.set_gtt_state_status(r["gtt_id"],
  "CLEANED", self._now())` (CGM L605; no try; `UPDATE gtt_state SET status = ?, updated_at = ? WHERE gtt_id = ?`,
  core/state_store.py L2394-2402), `self._placer.forget(trade_id)` (CGM L606), an INFO log "cnc_gtt_monitor.gtt_exit"
  with trade_id, symbol, gtt_id, exit_price, pnl and reason (CGM L607-609), a WARNING alert "GTT exit — <symbol>" whose
  body ends "Capital released." (CGM L610-612) — sent also when the release was skipped or failed — and
  `return f"gtt_exit:{symbol}"` (CGM L613). The finalization does not call OM.close_trade (FH-33), cancel any order
  or unregister any manager (CGM L544-613).
- P5-S071 FACT and INTERPRETATION (the commit order and what a stop leaves; L1-022): in execution order the path makes
  (1) the trades CLOSED gate (own transaction, CGM L552), (2) A09's release (its own persistence; A09's), (3) the trades
  financials (own transaction, CGM L591-593), (4) the PositionClosed publication and its sync subscribers' writes
  (CGM L598-601), (5) the gtt_state CLEANED write (own transaction, CGM L605), (6) the cache `forget` (CGM L606) and
  (7) the alert (CGM L610-612). INTERPRETATION: once (1) has committed, any later pass takes the "dup" branch
  (P5-S063), which writes only CLEANED; so a process stop or an exception between (1) and (3) leaves a CLOSED trade
  without financials and, if before (2), without capital release, and no A11 path performs them later; a failure of
  (2) or (3) is logged only (CGM L594-596) and the alert still says "Capital released."; an exception at (5) leaves the
  row ACTIVE, and the next pass reaches the "dup" branch and cleans it. Whether A12's or A09's code later repairs such a
  trade is outside P5 (pointer). (L1-022, R-32, R-33, section 12)

## 6. Recreate, re-protect, pre-open queue, adoption of orphan GTTs, orphan sweep and cap, soft kill and alerts
STATUS: DONE

### 6.1 Re-protect and recreate
- P5-S072 FACT (`_reprotect`, CGM L615-621): sends a CRITICAL alert "GTT partial/no-fill re-protect — <symbol>" with
  the reason, `held`, the row's qty and the trade id (CGM L618-620), then returns `self._recreate(r, held,
  old_status="TRIGGERED", why=why, critical=True)` (CGM L621). It does not close the trade, book a partial P&L or
  release any capital for a part that may have filled (CGM L615-621). `held` here is any non-zero value, negative
  included (P5-S053), and is passed on as the new quantity with no sign check (CGM L621, L634).
- P5-S073 FACT (`_recreate`, CGM L623-650): inside one try it (1) writes the OLD row's status
  `set_gtt_state_status(r["gtt_id"], old_status, now)` (CGM L631; own transaction, no from-state predicate), (2) calls
  `self._placer.forget(trade_id)` (CGM L632), (3) calls `self._placer.place_for_fill(symbol=symbol,
  exit_side=r["exit_side"], qty=held, sl_price=float(r["sl_trigger"]), tgt_price=float(r["tgt_trigger"]),
  trade_id=trade_id, tag="recreate")` (CGM L633-636), (4) logs INFO "cnc_gtt_monitor.recreated" with the new gtt_id
  (CGM L637-639) and (5) unless `critical`, alerts WARNING "GTT recreated — <symbol>" (CGM L640-643), returning
  `f"recreated:{symbol}"` (CGM L644). On any exception (`except Exception`, CGM L645) it writes
  `set_gtt_state_needs_review(r["gtt_id"], 1, now)` on the OLD row's id (CGM L646; not inside a try), alerts CRITICAL
  "GTT re-protect FAILED — <symbol>" ending "Manual intervention required." (CGM L647-649) and returns
  `f"recreate_failed:{symbol}"` (CGM L650). Because `forget` emptied the cache, place_for_fill takes the place_gtt
  branch and, through `_persist_state`, inserts a NEW ACTIVE row under the new gtt_id (CG L131-138, L216-221). The new
  GTT reuses the stored triggers (re-rounded, P5-S018), recomputes both limits with the current offsets and tick,
  fetches a fresh LTP and re-runs the distance validation (CG L114-121). (L1-023, section 12)
- P5-S074 INTERPRETATION (which row the next pass reads; L1-023): (a) success: the old row is TRIGGERED or EXPIRED, the
  new row ACTIVE, and the next pass's `get_active_gtt_states` returns the new row (core/state_store.py L2379-2382);
  (b) place_for_fill raises (for example the stored stop is now above the LTP after a gap, or no LTP, P5-S021,
  P5-S022): the old row has already left ACTIVE (step 1 committed in its own transaction) and receives
  `needs_review = 1`, but the next pass reads ACTIVE rows only, so the latch on a non-ACTIVE row has no effect on the
  ladder: the trade has no ACTIVE row, drops out of the monitor's ladder and out of the reconciler's delivery exclusion
  (ORC L865-870; A12's, pointer), and only the CRITICAL alert remains; (c) the status write itself raises (step 1):
  the except latches `needs_review` on the still-ACTIVE row (if that write succeeds), so later passes stand down on it
  (P5-S052); (d) the broker accepts the new GTT but its row is not persisted (P5-S028, P5-S029): `_recreate` reports
  success, the trade has no ACTIVE row, the orphan sweep logs the new GTT as an unknown GTT and leaves it (P5-S083), and
  the adoption prepass may adopt it (P5-S078).
- P5-S075 INTERPRETATION (the quantity recreated): the new GTT's quantity is `held`, the account's quantity of the
  symbol (P5-S049), passed unchanged (CGM L533, L621, L634, L687), not the trade's `qty_filled`.

### 6.2 The pre-open queue
- P5-S076 FACT (`_queue_preopen`, CGM L668-673): under `self._lock` it stores `self._preopen_queue[r["trade_id"]] =
  {"gtt_id", "symbol", "exit_side", "sl_trigger", "tgt_trigger", "qty": held}` (a later entry for the same trade
  replaces the earlier); the queue lives in memory only (CGM L94). It is reached from rung 5 when `in_hours` is false
  (CGM L535), together with a WARNING alert "GTT missing pre-open — <symbol>" (CGM L536-538). INTERPRETATION: since the
  poll path calls the monitor only in hours and with `in_hours=True` (ORC L677-687), this branch is reached only from
  the start-up pass when the market-hours predicate is false (P5-S043).
- P5-S077 FACT (`_drain_preopen`, CGM L675-689): run first in a pass when `in_hours` is true and the queue is not
  empty (CGM L119-120); under the lock it copies and clears the queue (CGM L678-680); for each entry it reads
  `get_active_gtt_for_trade(trade_id)` (CGM L683; `... WHERE trade_id = ? AND status = 'ACTIVE' ORDER BY created_at
  DESC LIMIT 1`, core/state_store.py L2370-2377; not in a try) and, when a row exists, calls `_recreate(r,
  int(spec["qty"]), old_status="EXPIRED", why="Y1 pre-open queue drain")` (CGM L687-688), else records
  `preopen_skip:<symbol>` (CGM L684-686). It does not re-read the broker before recreating: the GTT list and the
  holding are not re-checked (the gather follows the drain, CGM L119-122), and the quantity is the queued one.
  INTERPRETATION: an exception from the row read leaves the pass after the queue was cleared, so the remaining queued
  entries are lost for this process (the next start-up pass re-detects, section 8); if the GTT had in fact reappeared,
  the drain still places a new GTT and the same pass's orphan sweep then finds the old GTT active with a non-ACTIVE
  row and deletes it as a leak (CGM L336-357).

### 6.3 Adoption of orphan GTTs (FIX-183 prepass)
- P5-S078 FACT (`adopt_orphan_gtts`, CGM L159-253): `gtts = self._adapter.get_gtts() or []` in a try; an exception is
  logged ERROR "cnc_gtt_adoption: get_gtts failed" and the method returns `["adopt_deferred:broker_unavailable"]`
  without an alert (CGM L173-177). For each element it skips non-dicts (CGM L183-184), statuses other than "active"
  (CGM L185-186) and a None id (CGM L187-189), and skips any GTT that has a gtt_state row in any status
  (`get_gtt_state_by_id(gid)`, CGM L190-191; the store converts the id to int when it can, core/state_store.py
  L2384-2392). It then reconstructs the GTT (CGM L193; P5-S079), finds the open delivery trades of its symbol
  (CGM L203-205; P5-S080) and warns once instead of adopting when the GTT is unreadable (CGM L194-200), has no
  candidate trade (CGM L207-213), more than one (CGM L214-220), or a candidate that already has an ACTIVE row
  (`get_active_gtt_for_trade`, CGM L222-231). Otherwise it inserts an ACTIVE row with the reconstructed fields,
  `trade_id` of the one candidate and `created_at=now` (CGM L233-240; core/state_store.py L2314-2343, which sets
  `last_verified_at = created_at`); an insert failure is logged ERROR and labelled `adopt_insert_failed` (CGM
  L241-245); on success it clears the gid's warn latch, logs INFO "cnc_gtt_adoption.adopted" and returns
  `adopted:<symbol>` (CGM L246-252). The row reads at CGM L190 and L224 are not in a try: an exception leaves the method
  and is caught by ORC L706-707 (ERROR log). Adoption never deletes or modifies a broker GTT (CGM L159-253).
- P5-S079 FACT (`_reconstruct_from_broker_gtt`, CGM L255-282; a staticmethod, decorator L255): it reads
  `g["condition"]["tradingsymbol"]`, `g["condition"]["trigger_values"]` and `g["orders"]` (CGM L261-264) and returns
  None unless there is a symbol, at least two trigger values and at least two orders (CGM L265-266); it pairs triggers
  with orders by position, sorts by trigger value, takes the lowest as the SL leg and the highest as the TGT leg
  (CGM L268-269), reads each leg's `price` as its limit, the quantity from the SL leg or else the TGT leg, and the
  transaction type likewise (CGM L270-273); TypeError, ValueError or AttributeError give None (CGM L274-275), as do an
  empty side or a quantity <= 0 (CGM L276-277). It does not check the legs' product, the exchange, the trigger type,
  that both legs share one side and one quantity, or that the SL is below and the TGT above any price (CGM L255-282).
  These are the broker payload fields that A11 parses itself (A04 CS-12). (L1-046, section 12)
- P5-S080 FACT (`_delivery_open_trades_by_symbol`, CGM L284-302): `self._store.get_all_open_trades() or []` in a try;
  an exception is logged ERROR and an empty index returned (CGM L289-293), so every orphan GTT then reads as "no
  trade". The store returns OPEN and PARTIAL trades with the ENTRY orders row's `product` through a LEFT JOIN
  (core/state_store.py L1432-1466). A row is kept when `PRODUCT_TO_INTENT.get(str(t["product"] or "").upper(), "")` is
  "DELIVERY" (CGM L295-300), that is product "CNC" or "NRML" (core/constants.py L5-10); a trade with no ENTRY row
  (product None) is dropped. Trades are indexed by the exact symbol string (CGM L301). The docstring's "DUPLICATE_SYMBOL
  guarantees ≤1 open trade per symbol" (CGM L286-287) is intent text (A06/A09's gate; not verified here).
  (L1-051, L1-052, section 12)
- P5-S081 INTERPRETATION (what adoption can bind): the match is by symbol only; the GTT's quantity, side and trigger
  levels are not compared with the trade's `qty_filled`, direction, stop or target (CGM L201-240). A GTT placed outside
  the system for a symbol in which the system has exactly one open delivery trade without an ACTIVE row is adopted
  as that trade's protection and from then on managed by the ladder (deleted on a flat holding, recreated, finalised).
  The insert stamps `last_verified_at` although no holding was compared (core/state_store.py L2329-2330).
  FACT: adoption writes no entry in the placer's hot cache (CGM uses the placer only at L606 and L632-633;
  `grep _placer`, CGM). INTERPRETATION: until a restart's hydration (P5-S097), a later place_for_fill for the adopted
  trade (from the fill path or the exit retry) finds no cache entry, places a new GTT and inserts a second ACTIVE row
  (CG L123-138, L216-221), which the next pass reports through the M2 soft kill (P5-S061). (L1-016, section 12)
- P5-S082 FACT (`_warn_adopt_once`, CGM L304-311): the WARNING alert (source "cnc_gtt_adoption") is sent once per gtt
  id per process (in-memory set `_adopt_warned`, CGM L100, L308-310); the label is returned every time (CGM L311). The
  checks themselves rerun on every prepass; only the alert is latched. The set is emptied for a gid only on adoption
  (CGM L246) and is lost on restart.

### 6.4 The orphan sweep and the 50-GTT cap
- P5-S083 FACT (`_orphan_sweep_and_cap`, CGM L314-358): `active_ids = {str(r["gtt_id"]) for r in active_rows}`, the
  ACTIVE rows read at the start of the same pass (CGM L128, L150, L323); `active_broker` = broker entries whose status is
  "active" (CGM L324-327). If their number `n >= _GTT_CAP_WARN` (45) it alerts WARNING, or CRITICAL when
  `n >= _GTT_CAP_MAX` (50), "GTT count approaching broker cap" on every such pass, with no once-latch (CGM L49-51,
  L329-334); both limits are module literals. For each active broker GTT whose id is not in `active_ids` it reads
  `get_gtt_state_by_id(gid)` (CGM L339; not in a try): with no row it logs forensic "unknown_gtt_left_alone" and
  records `unknown_gtt:<gid>`, with no alert and no delete (CGM L340-346); with a row in any non-ACTIVE status it logs
  forensic "orphan_gtt_leak", alerts WARNING "Orphan GTT cleaned — <symbol>" stating "-> deleted", calls
  `_safe_delete_gtt(gid)` and records `orphan_deleted:<gid>` (CGM L347-357); the alert precedes the delete and does not
  depend on its outcome.
- P5-S084 INTERPRETATION (the sweep's snapshot): because `active_ids` comes from the rows read before the ladder ran,
  a row that the ladder moved out of ACTIVE in the same pass still protects its old GTT from the sweep in that pass;
  the next pass sweeps it if it is still active at the broker. GTTs placed during the pass are not in `broker_gtts`
  (gathered earlier) and are not examined until the next pass.

### 6.5 Deletion, quantity mismatch, soft kill, alerts and forensic logs
- P5-S085 FACT (`_safe_delete_gtt`, CGM L714-718): `self._adapter.delete_gtt(gtt_id)` in a try; any exception is logged
  ERROR "delete_gtt(%s) failed" and dropped. Callers: rung 4 (CGM L525), the sweep (CGM L356) and the quantity mismatch
  (CGM L660); none checks the outcome. A04's Live contract: the rate limiter outside its try, then
  `kite.delete_gtt(trigger_id=int(gtt_id))`, errors translated (broker/zerodha_adapter.py L957-965).
- P5-S086 FACT (`_qty_mismatch`, CGM L652-666): a forensic log "qty_mismatch" (CGM L657-658); if the GTT is active at
  the broker, `_safe_delete_gtt(r["gtt_id"])` (CGM L659-660); `set_gtt_state_needs_review(r["gtt_id"], 1, now)`
  (CGM L661; not in a try); a CRITICAL alert "GTT qty mismatch — <symbol>" whose body says "Wrong-qty GTT cancelled;
  flagged for manual review. NO auto-recreate, intraday unaffected." (CGM L662-665), sent also when no GTT was present
  or the delete failed; it returns `qty_mismatch:<symbol>`. The row stays ACTIVE with the latch set. INTERPRETATION:
  after a mismatch the position has no broker GTT (deleted when present) and the row is skipped by every later pass
  (P5-S052); because the row stays ACTIVE the reconciler keeps excluding the trade from its own SL checks (ORC
  L865-883, L975-981; A12's); any extra holding of the same symbol (P5-S049) is enough to trigger this branch.
- P5-S087 FACT (`_soft_kill`, CGM L720-728): logs CRITICAL "cnc_gtt_monitor SOFT_KILL: %s" (CGM L721), calls
  `self._ks.soft_kill(reason=f"cnc_gtt_monitor: {reason}", triggered_by="cnc_gtt_monitor")` in a try whose exception is
  logged ERROR (CGM L722-726), alerts CRITICAL "GTT ownership ambiguity — SOFT_KILL" (CGM L727; sent even if the call
  raised) and returns `f"soft_kill:{reason[:40]}"` (CGM L728). A13's contract at the call: SOFT_KILL blocks new entry
  orders and allows exits and monitoring; it is a no-op when already SOFT_KILL and is ignored under HARD_KILL
  (capital/kill_switch.py L563-584). Consequence for the position (INTERPRETATION): the trade's rows and broker GTTs are
  left as they are (P5-S061); the monitor never clears the soft kill. Its only caller is the M2 check (CGM L140).
- P5-S088 FACT (`_alert`, CGM L742-750): with no notifier it returns silently (CGM L744-745); otherwise it calls
  `self._notifier.send(severity=..., title=f"[{self._mode}] {title}", body=..., source_module=source)` in a try whose
  exception is logged ERROR (CGM L746-750) (A14's notifier: the call only). The monitor's alerts: WARNING "GTT reconcile
  deferred" (CGM L443), "GTT missing pre-open" (L536), "GTT recreated" (L641), "GTT exit" (L610), "Orphan GTT cleaned"
  (L353), the cap at 45 (L331-333) and the adoption warnings (L310); CRITICAL "GTT partial/no-fill re-protect" (L618),
  "GTT re-protect FAILED" (L647), "GTT qty mismatch" (L662), "GTT ownership ambiguity — SOFT_KILL" (L727) and the cap at
  50 (L331-333); the paper-only CRITICAL (L428) is out of scope (rule 9). The placer sends no alert (CG L1-262).
- P5-S089 FACT (forensic logs and time): `_forensic_log` and `_forensic_log_gtt` write WARNING log records
  "cnc_gtt_monitor.forensic" with the event, ids, symbol and detail, and nothing else (CGM L730-740); no forensic
  record is written to the database. `_now()` returns `now_ist().isoformat()` (CGM L752-753), the timestamp of every
  monitor store write.

## 7. Guards and status writes in this code (from-state predicates; A4 input)
STATUS: DONE

- P5-S090 FACT (every gtt_state write made by A11 code, with its predicate; exclusive claim): a `git grep -i` for
  `INSERT INTO gtt_state`, `UPDATE gtt_state` and `DELETE FROM gtt_state` over all non-test files (D-07 exclusions;
  scripts/, ops_dashboard/ and reports/ included) finds only the five store methods at core/state_store.py L2334,
  L2361, L2399, L2409 and L2418 (no DELETE anywhere); their non-test callers are CG and CGM only (plus A19's script,
  section 11). In execution terms:

  | Write (A03's method) | SQL predicate | A11 call sites | Value written |
  |---|---|---|---|
  | insert_gtt_state (SS L2314-2343) | none (INSERT; PRIMARY KEY on gtt_id) | CG L210-215, L217-221; CGM L234-240 | status 'ACTIVE', needs_review 0 |
  | update_gtt_state_legs (SS L2345-2368) | `WHERE gtt_id = ?` | CG L203-206 | qty, four prices, updated_at |
  | set_gtt_state_status (SS L2394-2402) | `WHERE gtt_id = ?` | CGM L555, L605 ('CLEANED'); CGM L631 (old_status 'EXPIRED' or 'TRIGGERED') | status |
  | set_gtt_state_needs_review (SS L2404-2412) | `WHERE gtt_id = ?` | CGM L646, L661 | 1 |
  | touch_gtt_state_verified (SS L2414-2421) | `WHERE gtt_id = ?` | CGM L511 | last_verified_at, updated_at |

  None of the four UPDATEs has a from-state (status) predicate or a check of the row's current values; each runs in
  its own transaction. The gtt_state CHECK constraint admits ACTIVE, TRIGGERED, CANCELLED, EXPIRED, REJECTED and
  CLEANED (core/schema.sql L1229-1231; A03's DDL). (L1-025, R-27, R-31, section 12)
- P5-S091 FACT (trades writes made on the GTT route, with predicates): OP's `_finalize_cnc_gtt` through
  `record_exits_verification` (`WHERE trade_id = ?`, no status predicate; OM L282-287); the monitor's close gate
  `mark_trade_closed_gtt` (`WHERE trade_id = ? AND status IN ('OPEN', 'PARTIAL')`, core/state_store.py L2429-2437) and
  the financials `record_gtt_close_financials` (`WHERE trade_id = ? AND status = 'CLOSED' AND exit_reason LIKE 'GTT%'`,
  core/state_store.py L2458-2467). The close gate is the only from-state predicate on the GTT route (CGM L544-613;
  CG L98-227; OP L2530-2552). Neither closure axis is written on this route: `grep -i closure` over CG, CGM and FEE
  and over OP L2525-2556 finds nothing, the two trades UPDATEs of the monitor set only the columns quoted above
  (core/state_store.py L2432-2433, L2461-2464), and `git grep set_trade_closure_axes` in non-test Python files finds
  only the reconciler's CHECK1 call (ORC L1340; A12's) and A19's scripts/backfill_closure_source_w8.py L246.
  (R-32, R-33, L1-022, section 12)
- P5-S092 INTERPRETATION (what a late or repeated call can overwrite; L1-025): because the gtt_state UPDATEs match on
  the id alone (P5-S090), (a) the finalization's CLEANED write (CGM L555, L605) overwrites whatever status the row has,
  including a TRIGGERED or EXPIRED set by a concurrent recreate; (b) `_recreate`'s old-status write (CGM L631)
  overwrites a CLEANED row back to EXPIRED or TRIGGERED if it runs late on a row read earlier; (c) `touch` (CGM L511)
  stamps `last_verified_at` on a row whatever its status; (d) the placer's leg update (CG L203-206) rewrites the qty and
  prices of a row whatever its status when the hot cache still names that gtt_id (for example after the monitor marked
  it EXPIRED or TRIGGERED in another thread but before its `forget` ran) and then does not insert, because a row was
  affected (CG L207). Each case needs two paths to act on the same row in an interleaving; which interleavings the
  threads of section 10 allow is P7's consolidation. The close gate (P5-S091) is the one guard against a double
  capital release by this path: a second finalization reaches the "dup" branch (P5-S063).
- P5-S093 FACT (the needs_review latch; L1-024): the latch is set to 1 only at CGM L646 (failed recreate) and CGM L661
  (quantity mismatch), and set to 0 only by the INSERT (core/state_store.py L2338); `git grep` of
  `set_gtt_state_needs_review` and of `needs_review` over all non-test files finds no call with 0 and no other UPDATE
  of the column; its readers are CGM L495 (the stand-down rung) and the dashboard's read-only query
  (ops_dashboard/backend/readers/db_reader.py L972; A15's, pointer). No A11 path clears it; the store's docstring
  "latch (1) / clear (0)" (core/state_store.py L2405) and CGM's comment "until the operator clears it" (CGM L493-494)
  are intent text. (L1-024, section 12)
- P5-S094 FACT (the code-defined states on this route, for P7's A4; no model invented): gtt_state.status values written
  by A11: ACTIVE (insert), TRIGGERED (re-protect's old row), EXPIRED (recreate's old row), CLEANED (finalization,
  either branch) (P5-S090); CANCELLED and REJECTED are admitted by the DDL and written by no A11 code (P5-S059).
  gtt_state.needs_review: 0 at insert, 1 on a failed recreate or a mismatch, never back to 0 (P5-S093). trades on this
  route: OPEN or PARTIAL (left by the fill path) with `exits_verified = 1` (P5-S040), then CLOSED with exit_reason
  "GTT_EXIT" and financials (P5-S063, P5-S068). In memory: the placer's trade-to-gtt map (P5-S030), the pre-open queue
  (P5-S076) and the monitor's two warn-once sets (P5-S006, P5-S082).
- P5-S095 FACT and INTERPRETATION (guards between paths acting on one trade's GTT; F24, H30): FACT: the placer's lock
  covers the cache read and write only (P5-S031); the monitor's lock covers the pre-open queue only (CGM L669-673,
  L678-680); the reconciler's non-blocking lock wraps `reconcile_once` (ORC L640-656), so it covers the adoption
  prepass (ORC L833) but not the monitor's own pass, which the poll loop calls after `reconcile_once` returns
  (ORC L666-667) and start-up calls before the first `reconcile_once` (ORC L435-442); no lock is shared by the fill
  path, the exit retry and the monitor (CG L85; CGM L105; ORC L640). The status predicates are those of P5-S090 and
  P5-S091. Adoption's "trade already holds an ACTIVE row" test (CGM L224) and its insert (CGM L234) are two separate
  store calls under no lock that the placer also takes, so a placement for the same trade between them is not
  excluded by any A11 guard. INTERPRETATION: the only cross-path guards are the trades close gate and, after the fact, the M2 detector
  of two ACTIVE rows (P5-S061), which stops nothing but raises the soft kill. P7 consolidates the races (D16, E20).

## 8. Tracking and restart (A3, H31, P5 side)
STATUS: DONE

- P5-S096 FACT (A3: what associates a trade with its GTT): (1) the placer's in-memory map trade_id -> gtt_id string
  (CG L84; P5-S030); (2) the durable gtt_state rows, one per broker GTT id, carrying trade_id, symbol, exit side, qty,
  the four prices, status, needs_review and timestamps (core/schema.sql L1219-1238; P5-S090); (3) the monitor's
  in-memory pre-open queue keyed by trade_id (CGM L94; P5-S076). The trades row carries the id only as free text in
  `exits_verify_detail` ("GTT placed (CNC overnight protection); gtt_id=<id>", OP L2549), which no A11 code reads back
  (`git grep exits_verify_detail`, non-test files: the write at OM L284, a docstring at OP L4228, the migration notes
  core/migrations.py L72, L129 and one reader outside A11, reports/daily_trade_review.py L490; P1-S102). No orders row, fill-map entry or order-monitor
  registration exists for a GTT (P5-S041). The broker's own GTT list is read fresh on every monitor pass and adoption
  prepass and is not stored (CGM L437-451, L174).
- P5-S097 FACT (boot hydration, `hydrate_from_store`, CG L166-187): with a store it reads `get_active_gtt_states()` in a
  try (an exception is logged ERROR "cnc_gtt: hydrate_from_store failed" and 0 returned, CG L173-177) and, under the
  lock, sets `self._trade_gtts[str(tid)] = str(gid)` for every row whose trade_id is truthy and gtt_id is not None
  (CG L178-185), logs INFO "cnc_gtt.hydrated" with the count and returns it (CG L186-187). It hydrates rows flagged
  `needs_review` like any other ACTIVE row, consults no broker and does not compare rows with each other.
  INTERPRETATION: the SELECT has no ORDER BY (core/state_store.py L2382), so with two ACTIVE rows for one trade the
  row SQLite returns last wins the cache entry, an order SQLite does not define.
- P5-S098 FACT (start-up order on the main thread): main.py hydrates the cache (main.py L3039) before it constructs the
  OrderPlacer (main.py L3061-3087), so no fill path of this process can call place_for_fill before hydration; it then
  starts the reconciler at main.py L3961, whose `start()` runs `_check_cnc_overnight_positions()` (ORC L428, L743-;
  A12's advisory check), the monitor's start-up pass (ORC L435-439), the first `reconcile_once()` with the adoption
  prepass at its top (ORC L442, L833) and then the poll thread (ORC L446-451). INTERPRETATION: at start-up the monitor's
  ladder runs before the adoption prepass, so a GTT adopted by that first prepass is first checked by the ladder at
  the next monitor pass (the first in-hours poll, P5-S007).
- P5-S099 FACT (what a restart loses): the pre-open queue (CGM L94), the warn-once sets (CGM L100, L104) and the hot
  cache (CG L84) are memory only; the cache is rebuilt from ACTIVE rows (P5-S097), the queue is not rebuilt as such but
  re-derived by the next pass's rung 5 (CGM L531-539), and the warn-once alerts fire once again. A trade whose GTT
  exists at the broker without an ACTIVE row (persist failure, P5-S029) has no cache entry after a restart, so a later
  place_for_fill for it would place a second GTT rather than modify (CG L123-138), and only the adoption prepass can
  bind the existing GTT to it (P5-S078).
- P5-S100 INTERPRETATION (H31, restart cases on the P5 side; P7 consolidates): (a) GTT active, row ACTIVE: hydrated;
  the start-up pass finds it healthy, or, if the GTT fired while the process was down and nothing is held, finalises it
  with the exit price from the day's trades, normally absent for an earlier trigger, so the LTP or the entry price
  (P5-S066); (b) GTT placed, row missing (stop between the broker call and the insert, CG L134-149, or a failed
  insert): no cache entry, no ladder; the adoption prepass adopts it if exactly one open delivery trade of the symbol
  has no ACTIVE row (P5-S078), and until then the trade is outside the reconciler's delivery exclusion (ORC L865-870;
  A12's); (c) stop inside a finalization: P5-S071; (d) stop inside a recreate after the old row's status write and
  before the new GTT's insert: the trade has no ACTIVE row and drops out of the monitor (P5-S074 (b)); a broker GTT
  placed in that window is case (b); (e) a DELIVERY trade waiting in OP's exit-retry queue (P2's, memory) when the
  process stops has no GTT and no row: P5 code has nothing that finds it (the monitor reads gtt_state rows and the
  prepass reads broker GTTs) — the later finder, if any, is A12's (pointer); (f) a row latched `needs_review`
  survives the restart and keeps standing down (P5-S052, P5-S093); (g) a trade in the M2 state (two ACTIVE rows)
  raises the soft kill again at the first pass after the restart (P5-S061).
- P5-S101 FACT (what the restart path does not re-verify): neither hydration nor the start-up pass re-reads the trades
  row's status before acting on a row (CG L166-187; CGM L486-541), and hydration does not drop rows of trades that
  are CLOSED (P5-S051).

## 9. Configuration keys read (H29)
STATUS: DONE

- P5-S102 FACT (the keys that reach P5 code, at their readers; A02 keeps the definitions). Production values: UNKNOWN /
  NOT ESTABLISHED for every row.

  | Key | Reader (file:line) | Use in P5 code | Code default or fallback | Committed value |
  |---|---|---|---|---|
  | system.capital.gtt_sl_limit_offset_pct | main.py L3029 -> CG L74 | SL leg limit offset (CG L117) | 0.03 (core/config_loader.py L350; validator 0 < v < 0.20, L365-372) | 0.03 (SYS L205) |
  | system.capital.sl_limit_offset_pct | main.py L3030 -> CG L75 | TGT leg limit offset (CG L118) | 0.005 (core/config_loader.py L346; validator 0 <= v < 0.10, L357-363) | 0.005 (SYS L204) |
  | system.delivery_enabled | main.py L3031 -> CG L76 | none (stored, never read, P5-S003) | False (core/config_loader.py L2037) | true (SYS L155) |
  | system.order_reconciler.poll_interval_sec | ORC L663 (A12's poll loop) | spacing of the monitor's and prepass's calls (P5-S008) | none (required field, core/config_loader.py L1008) | 15 (SYS L469) |

  The selection gates that decide whether a DELIVERY trade exists (`system.force_intraday_only`, `system.trade_type`,
  and `delivery_enabled` at the adapter) are read by A06's, A04's and A01's code, not by P5's (P5-S010); each strategy
  file's `intent`, `enabled`, `order_protocol` and `smart_tgt_enabled` are not read by P5 code (P5-S011, P5-S012).
  `mode` comes from the command line, not configuration (main.py L2645 -> CGM L84). (R-19, R-50, section 12)
- P5-S103 FACT (absence of other configuration reads): a `git grep` of `app_config`, `cfg`, `config`, `.get(` and
  `getattr(` in CG and CGM finds no configuration read: CG reads only its constructor arguments (CG L58-85) and
  `getattr(adapter, "get_quote", None)` (CG L78), and CGM only its constructor arguments (CGM L58-105); the `getattr`
  and `.get` calls in CGM read broker payloads, holdings and positions rows (CGM L185-189, L261-273, L326, L449-464,
  L499, L697-700, L706-707, L738), the monitor's own in-memory maps (CGM L145, L205, L491, L498) and the constant map
  PRODUCT_TO_INTENT (CGM L299, L584; core/constants.py L5-10), not configuration.
- P5-S104 FACT (fixed values in code, not configurable): `_MIN_TRIGGER_DISTANCE_PCT = 0.0025` (CG L33);
  `_GTT_CAP_MAX = 50`, `_GTT_CAP_WARN = 45` (CGM L50-51); the monitor cadence divisor 60 (ORC L335; A12's); the default
  tick 0.05 (orders/price_math.py L27; via CG L28, L79, L232-234); the product "CNC" (the adapter's defaults,
  broker/zerodha_adapter.py L713, L768; CGM L577 and L584's map lookup); the exchange "NSE" (broker/zerodha_adapter.py
  L743, L792; A04's); the default market-hours predicate `lambda: True` when none is given (CGM L91; main.py passes
  one, L3119); the in-hours default of `reconcile` (CGM L111-112).

## 10. Locks, threads, callbacks and errors (H30, H32); precision and invalid values (C11)
STATUS: DONE

### 10.1 Threads and locks (H30)
- P5-S105 FACT (the threads that run P5 code): (a) hydration: the main thread at start-up (main.py L3039); (b) the
  first GTT placement: the thread that publishes the fill, in Live the order monitor's daemon thread "order-monitor"
  (broker/order_monitor.py L508-511), through OP's synchronous OrderFilled subscription (OP L693) and the protective
  call chain (P1-S023; P5-S014); (c) the exit retry's placement: the live feed's single tick-consumer thread
  (data/live_feed.py L526-535; P2-S094); (d) the monitor's start-up pass: the thread that calls
  `order_reconciler.start()` (main.py L3961), the main thread at start-up (ORC L435-439); (e) the monitor's in-hours
  passes, the recreate they call and the adoption prepass: the reconciler's daemon thread "order_reconciler_poll"
  (ORC L446-451, L660-707); (f) PositionClosed sync subscribers run on the monitor's thread, async ones on their
  executors (core/events.py L317-327; P5-S069). No P5 method starts a thread or registers a callback (CG L1-262;
  CGM L1-753).
- P5-S106 FACT (the locks): CG `_lock` (CG L85) guards the hot cache only (P5-S031); CGM `_lock` (CGM L105) guards the
  pre-open queue only (CGM L669-673, L678-680); `_adopt_warned` and `_paper_carry_warned` are read and written without a
  lock (CGM L246, L308-309, L405-407). The reconciler's non-blocking `_lock` covers `reconcile_once` and so the
  adoption prepass, not the monitor's pass (ORC L640-656, L666-667; P5-S095). No P5 lock is held across a broker call,
  a store write or an alert (CG L120-149; CGM L119-156). INTERPRETATION: the two monitor entry points cannot overlap with
  each other on the poll thread (one thread runs them in sequence, ORC L666-667, L833), but the start-up pass (main
  thread) ends before the poll thread starts (ORC L437-451); the fill path (b), the exit retry (c) and a monitor
  recreate (e) can run place_for_fill at the same time for different or the same trade (P5-S031); P7 consolidates.
- P5-S107 FACT (blocking calls on these threads): every broker read or write of P5 code acquires the rate limiter
  inside the adapter (broker/zerodha_adapter.py L739, L787, L939, L957, L986, L1266, L1757, L1844) and every alert goes
  through the notifier on the calling thread (CGM L746-748), so a pass or a placement waits on them; their limits and
  timeouts are A04's and A14's. The durations are UNKNOWN / NOT ESTABLISHED (no surviving runtime evidence).

### 10.2 Errors (H32): every except clause of P5 code and every unguarded call
- P5-S108 FACT (caught and converted or dropped): CG L175-177 (hydration read: ERROR, returns 0); CG L222-227 (persist:
  ERROR, dropped, placement reported successful); CG L233-234 (tick: silent fallback to 0.05); CG L245-246 (LTP:
  WARNING, then the BrokerError of CG L247); CGM L175-177 (adoption's get_gtts: ERROR, label, no alert); CGM L241-245
  (adoption insert: ERROR, label); CGM L274-275 (payload parse: None, silent); CGM L291-293 (open trades: ERROR, empty
  index); CGM L297-298 (product key: "" silently); CGM L441-445 (gather: ERROR plus WARNING alert, pass deferred);
  CGM L594-596 (release or financials: ERROR only); CGM L602-603 (publication: ERROR only); CGM L645-650 (recreate:
  needs_review plus CRITICAL alert); CGM L702-703 and L710-711 (exit-price sources: silent); CGM L717-718 (delete:
  ERROR); CGM L725-726 (soft kill: ERROR); CGM L749-750 (notifier: ERROR). OP L2551-2552 drops a failed verification
  write silently (P5-S040).
- P5-S109 FACT (raised to the caller): place_for_fill raises as listed in P5-S027, to FEE (no try, P5-S034) and then to
  OP's except clauses (OP L2909, L3202, L3587; P5-S036 to P5-S039) or to `_recreate`'s except (CGM L645). Inside the
  monitor, the unguarded store calls of P5-S045 and the unguarded row reads at CGM L190, L224, L339, L683 raise out of
  `reconcile` or `adopt_orphan_gtts` to the reconciler's catches (ORC L438, L688, L706), which log ERROR and send no
  alert. RateLimitAbortedError (not a BrokerError, rule 7) is caught wherever P5 code uses `except Exception`
  (CG L245; CGM L175, L441) and passes through `_is_ltp_validation_error` as "not LTP" (P5-S037).
- P5-S110 INTERPRETATION (what is lost on the way): a monitor pass that raises loses the rest of its rows, the orphan
  sweep and the effect counter for that pass, and the reconciler's catch adds only an ERROR log (P5-S045); a failed
  release or financials write is never retried by this code (P5-S071); a failed delete is retried only by a later
  orphan sweep, and only when the row is non-ACTIVE (P5-S083); a failed persist leaves a broker GTT that only the
  adoption prepass can bind (P5-S029, P5-S078).

### 10.3 Precision, tick size and invalid values at P5 call sites (C11)
- P5-S111 FACT (rounding and types): triggers and limits are rounded by A09's helpers (P5-S018, P5-S019) to the tick
  from `_resolve_tick` (P5-S017); place_for_fill converts the quantity with `int(qty)` (CG L127, L147) and passes
  prices as floats; the adapter converts them again with `float(...)`/`int(...)` (broker/zerodha_adapter.py L693-700,
  L727, L744). The gtt_id is a string in the cache and the result (CG L141, L162), an INTEGER in gtt_state (core/schema.sql
  L1220), compared as strings by the monitor (CGM L323, L451, L488) and converted to int by the store's lookup
  (core/state_store.py L2388-2391) and by the adapter's modify and delete (broker/zerodha_adapter.py L791, L959).
  The monitor converts quantities with `int()` (CGM L456-458, L464, L482, L490-491, L561) and prices with `float()`
  (CGM L268-271, L560, L699-701, L708-709).
- P5-S112 FACT and INTERPRETATION (invalid values): no P5 code checks that `qty` is positive (CG L98-164; CGM L623-650),
  that `sl_price` or `tgt_price` is positive or finite (CG L113-116), or that a computed limit is positive
  (P5-S020). INTERPRETATION (Python and Decimal semantics): a fractional quantity is truncated by `int()`; a zero or
  negative quantity reaches place_gtt or modify_gtt as the legs' quantity (the broker's answer is UNKNOWN / NOT
  ESTABLISHED); a NaN price survives the Decimal rounding as NaN and is then refused by the straddle test (a comparison
  with NaN is false, CG L253), giving the BrokerError of CG L254; an infinite price makes Decimal's quantize raise
  InvalidOperation (an ArithmeticError, not a BrokerError) inside round_to_tick, which OP treats as a non-LTP error
  (P5-S037). The 0.25% distance test divides by the LTP, which `_fresh_ltp` guarantees positive (CG L243-244, L258).
  The monitor's `int(r["qty"])` (CGM L490) and `float(r["sl_trigger"])` (CGM L635, L672) read NOT NULL columns
  (core/schema.sql L1224-1228).
- P5-S113 FACT (precision of the comparisons): the straddle and distance tests compare floats directly (CG L253,
  L258-259); the monitor compares integer quantities by equality (CGM L505, L510, L515, L519, L531); trigger values from
  the broker payload are `float()`-converted and sorted (CGM L268). No tolerance or tick-based comparison is used.

## 11. The A19 boundary (F25)
STATUS: DONE

- P5-S114 FACT (what the script constructs and calls in A11 code; mapped only, not studied, not run): a `git grep` of
  scripts/t2_cnc_gtt_realtest.py for A11 names (CncGttPlacer, CncGttMonitor, place_for_fill, hydrate_from_store,
  gtt_for, forget, place_deferred_exits, _finalize_cnc_gtt, full_entry_engine, order_placer) finds: the import
  `from orders.cnc_gtt import CncGttPlacer` (L583); one construction `CncGttPlacer(adapter, gtt_sl_limit_offset_pct=...,
  gtt_tgt_limit_offset_pct=..., delivery_enabled=True, logger=log, quote_fn=adapter.get_quote,
  tick_fn=adapter._resolve_tick, store=store)` (L586-591); one `gtt_placer.hydrate_from_store()` (L592); and two
  `gtt_placer.place_for_fill(symbol=..., exit_side="SELL", qty=...` calls (L377, L492). It names no other A11 class or
  method (no CncGttMonitor, no FEE or OP method); its only other `orders` import is A09's `orders.price_math` (L265).
  The script's own steps, its adapter and its store are A19's and are not described here. The script is a test
  script, not production behaviour (BRIEF_COMMON section 3).
- P5-S115 FACT (the store use those calls make, from A11's side; L1-032): constructed with a store, the placer touches
  the database only through that object: `hydrate_from_store` calls `store.get_active_gtt_states()` (CG L174), and
  `place_for_fill` calls, through `_persist_state`, `store.insert_gtt_state(...)` on a fresh place or
  `store.update_gtt_state_legs(...)` (then possibly `insert_gtt_state`) on a modify (CG L202-221). orders/cnc_gtt.py
  imports no store or database module: its imports are `threading`, `dataclasses`, `typing`, `core.effect_telemetry`,
  `core.exceptions`, `core.time_authority` and `orders.price_math` (CG L19-28), and it opens no connection itself
  (CG L1-262). Which database the script's store object opens, and whether any module the script imports opens the live
  database, is not established from A11's side: A03 U-28's UNKNOWN stays with A19 (and A03) (UNKNOWN / NOT
  ESTABLISHED).
- P5-S116 HISTORICAL (the boundary as the legacy texts frame it; intent text only): the script's first docstring line
  calls it "SLICE2.5-P1 T2: REAL-API proof (MARKET HOURS ONLY)" (scripts/t2_cnc_gtt_realtest.py L3), and the
  repository map PATHS.md L359 lists it as the "market-hours real-API/TPIN proof — the blocker before enabling
  delivery". Whether the script was ever run against the broker is UNKNOWN / NOT ESTABLISHED and is A19's question.

## 12. Inherited items, M1 records and the M2 pointer (ID -> statements)
STATUS: DONE

Each item's ID, title, owner, classification, status, treatment and receiving-side question are copied unchanged from ledger
Revision 3; nothing is reclassified. The answers cite this draft's statements, which carry the evidence.

### 12.1 Primary items (20) and the added side of L1-040
- L1-016  A03 H-05 — UNKNOWN: whether more than one ACTIVE `gtt_state` row can exist for an open trade
  Original owner (AUDIT Owner text): A11 (the flows); A03 (the DDL).
  Classification: UNKNOWN / NOT ESTABLISHED; FACT
  Status: UNKNOWN / NOT ESTABLISHED (no treatment)  |  Treatment: OPEN
  A11 receiving-side question [P5]: UNKNOWN at A03: can CncGttPlacer.place_for_fill or the monitor's _recreate leave more than one ACTIVE gtt_state row for an open trade, and which A11 path writes each GTT status (ACTIVE, TRIGGERED, EXPIRED; REJECTED is never written)? The UNKNOWN stays unless A11 code establishes it.
  P5 answer (A11 side; the item keeps its UNKNOWN classification): FACT: gtt_state has no uniqueness on trade_id or on
  (trade_id, status): its only key is `gtt_id INTEGER PRIMARY KEY` and its two indexes, on trade_id and on status, are
  not unique (core/schema.sql L1220, L1240-1244; a `git grep -i` for `on gtt_state` and for unique indexes in non-test
  .py and .sql files finds no other). A11 code contains three ways in which a second ACTIVE row for one open trade can
  be inserted, each needing a particular interleaving or prior state (INTERPRETATION): (a) two place_for_fill calls
  for the trade that both find no cache entry (P5-S031); (b) adoption's test-then-insert against a placement for the
  same trade (P5-S095, P5-S078); (c) a place_for_fill for a trade whose ACTIVE row has no cache entry, after adoption
  (P5-S081) or after a start-up whose hydration failed (CG L173-177; P5-S097). place_for_fill's own fallback insert reuses the
  modified id (P5-S028), and `_recreate` moves the old row out of ACTIVE before it places (P5-S073), so neither adds a
  second ACTIVE row by itself. The monitor detects the state after the fact and raises the soft kill on every pass
  (P5-S061, P5-S087). Status writers (P5-S090, P5-S059, P5-S094): ACTIVE by insert (CG L210-221; CGM L234-240),
  TRIGGERED by `_reprotect` (CGM L621 -> L631), EXPIRED by the in-hours recreate and the pre-open drain (CGM L533,
  L687 -> L631), CLEANED by the finalization (CGM L555, L605); CANCELLED and REJECTED are written by no A11 code
  (CANCELLED only by A19's scripts/t2_cnc_gtt_realtest.py L345). Whether such interleavings occur and whether two
  ACTIVE rows for one trade ever existed stays UNKNOWN / NOT ESTABLISHED (P7 consolidates the races).
- L1-022  A03 Q-06 — The GTT exit is a sequence of separate commits: a stop or a failure after the CLOSED gate leaves a closed trade without financials or capital release, which no later pas…
  Original owner (AUDIT Owner text): A11 (sequence and alert); A09 (capital release); A03 (the separate transactions and the guard predicates); the closure-axis wiring with part P (`set_trade_closure_axes`).
  Classification: ISSUE; FACT; INTERPRETATION
  Status: AGREED  |  Treatment: A03 treatment group TG2 (AGREED, 11-Nov-2026)
  A11 receiving-side question [P5]: In the CNC GTT close path, in what order are the CLOSED gate, the financials, the capital release and the 'Capital released.' alert committed, and what does a stop or failure between them leave?
  P5 answer: commit order and what a stop leaves: P5-S071 (CLOSED gate CGM L552, then A09's release CGM L581-587, the
  financials CGM L591-593, the PositionClosed publication CGM L597-601, the CLEANED write CGM L605, `forget` CGM L606
  and the alert CGM L610-612); the gate and its "dup" branch, after which no A11 path performs the release or the
  financials: P5-S063; costs, release and financials: P5-S067, P5-S068; publication: P5-S069; closing writes and the
  "Capital released." alert, sent also when the release was skipped or failed: P5-S070; the route writes no closure
  axis (in non-test code `set_trade_closure_axes` is called only at ORC L1340, A12's, and by A19's
  backfill script): P5-S091. Whether A12's or A09's code later
  repairs such a trade is outside P5 (pointer A12, A09).
- L1-023  A03 Q-07 — The GTT recreate commits the old row's status before the new GTT is placed; a persist failure of the new row is only logged; the failure mark can land on a row the recon…
  Original owner (AUDIT Owner text): A11; A03 (the separate transactions).
  Classification: ISSUE; FACT; INTERPRETATION
  Status: AGREED  |  Treatment: A03 treatment group TG2 (AGREED, 11-Nov-2026)
  A11 receiving-side question [P5]: Trace _recreate: the old row's status write, the new place_gtt, the new row's persist and the failure mark; which row does the next reconcile read?
  P5 answer: the old row's status write first (CGM L631), then `forget` (CGM L632) and place_for_fill (CGM L633-636),
  whose new-row persist failure is logged and dropped inside the placer (CG L222-227): P5-S073, P5-S028, P5-S029; the
  failure mark `needs_review = 1` lands on the OLD row's id (CGM L646): P5-S073; which row the next pass reads in each
  case (success; place_for_fill raises; the status write raises; the broker accepts but no row is persisted): P5-S074
  (a) to (d); a late old-status write can turn a CLEANED row back to EXPIRED or TRIGGERED: P5-S092 (b); the quantity
  used: P5-S075.
- L1-024  A03 Q-08 — The `needs_review` latch has a clear operation in the API but no code path clears it
  Original owner (AUDIT Owner text): A11; A03 (the setter).
  Classification: ISSUE; FACT; INTERPRETATION
  Status: AGREED  |  Treatment: A03 treatment group TG5 (AGREED, 11-Nov-2026)
  A11 receiving-side question [P5]: Which A11 code sets or reads the needs_review latch, and does any A11 path clear it?
  P5 answer: set to 1 only at CGM L646 (failed recreate, on the old row) and CGM L661 (quantity mismatch); read at CGM
  L495 (the stand-down rung) and by A15's dashboard query; no A11 path clears it (only the INSERT writes 0): P5-S093,
  P5-S052, P5-S073, P5-S086; a latch on a row that has already left ACTIVE has no effect on the ladder: P5-S074 (b);
  hydration ignores the flag and it survives a restart: P5-S097, P5-S100 (f).
- L1-025  A03 Q-09 — Status setters without a from-state predicate or a match check (GTT, PB-01, retest, innings, order reconciliation), and the GTT legs update against its caller's "ACTIVE"…
  Original owner (AUDIT Owner text): A03 (setters); A11 (GTT, innings, smart target), A18 (PB-01), A08 (retest), A12 (order reconciliation status).
  Classification: ISSUE; FACT; INTERPRETATION
  Status: AGREED  |  Treatment: A03 treatment group TG5 (AGREED, 11-Nov-2026)
  A11 receiving-side question [P5, P6, P3]: For each A11 status setter (GTT state, innings, smart-target state), which from-state predicate or match check exists, and what can a late or repeated call overwrite?
  P5 answer (the GTT state side): none of the four gtt_state UPDATEs that A11 code calls has a from-state predicate or
  a check of the row's current values; all match on gtt_id alone: P5-S090 (table), P5-S028 (the leg update, against
  the docstring's "ACTIVE row"); on trades, the GTT close gate `status IN ('OPEN', 'PARTIAL')` is the route's only
  from-state predicate, and the financials write requires status CLOSED and exit_reason LIKE 'GTT%': P5-S091, P5-S063,
  P5-S068; what a late or repeated call can overwrite (CLEANED over any status; a late EXPIRED or TRIGGERED over
  CLEANED; `touch` on any status; the placer's leg update on a non-ACTIVE row): P5-S092 (a) to (d); cross-path guards:
  P5-S095. The innings side is P6's and the smart-target state side is P3's; P5 code reaches neither.
- L1-032  A03 U-28 — UNKNOWN: whether modules imported by `t2_cnc_gtt_realtest.py` open the live database
  Original owner (AUDIT Owner text): A19 (A11 for the placer).
  Classification: UNKNOWN / NOT ESTABLISHED
  Status: UNKNOWN / NOT ESTABLISHED (no treatment)  |  Treatment: OPEN
  A11 receiving-side question [P5]: UNKNOWN at A03: at the A19 boundary, which store use of CncGttPlacer would scripts/t2_cnc_gtt_realtest.py exercise (static reading only; the script is not run)? The UNKNOWN stays unless A11 code establishes it.
  P5 answer: the script constructs one CncGttPlacer with a store and calls `hydrate_from_store` and `place_for_fill`
  (scripts/t2_cnc_gtt_realtest.py L583-592, L377, L492): P5-S114; through those calls the placer uses only the store
  object it is given, `get_active_gtt_states`, `insert_gtt_state` and `update_gtt_state_legs`, and orders/cnc_gtt.py
  imports no store or database module and opens no connection (CG L19-28): P5-S115; HISTORICAL framing: P5-S116. Which
  database the script's store opens is not established from A11's side: the UNKNOWN stays (A19, A03).
- L1-034  A04 OA-17 — Broker answers taken unchecked: `str()` of the order id, `place_gtt`'s "trigger_id" fallback and `get_gtts`' `list(res or [])` hide a missing answer from the callers' ow…
  Original owner (AUDIT Owner text): A04 (the conversions); A10, A11 (the callers' checks).
  Classification: ISSUE; FACT; INTERPRETATION
  Status: AGREED  |  Treatment: A04 treatment group TG10 (AGREED, 13-Nov-2026)
  A11 receiving-side question [P5]: How do CncGttPlacer and CncGttMonitor handle a 'None' or missing GTT id and an empty get_gtts answer, against the monitor's own no-data rule?
  P5 answer: placer: place_gtt returns the string "None" for a dict answer without "trigger_id", and modify_gtt
  returns the id it was given (P5-S025); the placer checks neither form nor truthiness and caches the raw string
  (P5-S025, P5-S026); a non-numeric id cannot be stored in the INTEGER PRIMARY KEY, the failed insert is swallowed,
  and the cache entry and OP's `exits_verified = 1` remain without a row (P5-S029, P5-S028, P5-S040); FEE builds
  "gtt:<id>" order ids from it (P5-S033). Monitor: `or []` on all three reads; the Y4 no-data rule (CGM L24-26,
  L435-436) is implemented for exceptions only, and an empty answer is used as data (P5-S046); an element without an
  id is skipped (P5-S047); what an empty answer does through the ladder (P5-S060); adoption skips non-dicts and a None
  id, and an empty list adopts nothing (P5-S078). The conversions themselves stay A04's.
- L1-036  A04 OA-24 — `place_gtt` accepts a `tag` and uses it nowhere, so the callers' tags are dropped and a GTT placed under an unknown outcome carries no caller-chosen identifier
  Original owner (AUDIT Owner text): A04 (the parameter); A11 (the GTT placer and monitor).
  Classification: ISSUE; FACT; INTERPRETATION
  Status: AGREED  |  Treatment: A04 treatment group TG13 (AGREED, 13-Nov-2026)
  A11 receiving-side question [P5]: When place_gtt raises or its outcome is unknown, does CncGttPlacer retry or re-place, and how could a duplicate GTT be told apart without a tag?
  P5 answer: place_for_fill has no try and no retry; an exception from place_gtt or modify_gtt leaves neither the
  cache nor a row written (P5-S027); `tag` reaches place_gtt, which does not use it (P5-S025, P5-S032). Re-placement
  happens only at the callers: on the fill path an exception classified as an LTP-validation error goes to the exit
  retry, which calls place_for_fill again and, with no cache entry, places a new GTT (P5-S036, P5-S037, P5-S039,
  P5-S024); any other exception leads to the emergency exit and the hard kill (P5-S036, P5-S039); `_recreate` does not
  retry and latches the old row (P5-S073). Telling a duplicate apart: no caller-chosen identifier reaches the broker
  (P5-S025); the only binding of a broker GTT without a row to a trade is adoption by symbol (P5-S078, P5-S081), which
  refuses when the trade already has an ACTIVE row (CGM L224-231, with a once-per-id warning, P5-S082); the sweep
  leaves a GTT without any row at the broker with a forensic log only (P5-S083). INTERPRETATION: a GTT that the broker
  accepted under a call that raised to the placer is therefore either adopted or left standing; whether a raise can
  follow a broker acceptance is A04's and the broker's (UNKNOWN / NOT ESTABLISHED).
- L1-037  A04 OA-25 — No validation in the GTT, cancel and modify actions, and no tick snapping in the GTT actions, although FIX-181 calls the snap the net for "ALL placements"
  Original owner (AUDIT Owner text): A04.
  Classification: ISSUE; FACT; INTERPRETATION
  Status: AGREED  |  Treatment: A04 treatment group TG13 (AGREED, 13-Nov-2026)
  A11 receiving-side question [P5]: Which rounding and trigger-distance checks does CncGttPlacer apply to the GTT legs before place_gtt (_validate_trigger_distance, _safe_tick)?
  P5 answer: tick from `_safe_tick` (CG L229-234), positive at the committed wiring (P5-S017); triggers rounded to the
  nearest tick (CG L115-116; P5-S018); limits from calc_gtt_limit_price, rounded down for SELL and up for BUY (CG
  L117-118; P5-S019); no positivity check, no limit-against-trigger check and no re-check after rounding (P5-S020);
  the mandatory fresh LTP (CG L120, L236-248; P5-S021); `_validate_trigger_distance`: the straddle test and the 0.25%
  distance against the fresh LTP (CG L121, L250-262; P5-S022), long-only in effect (P5-S023). The adapter's GTT
  actions themselves stay A04's.
- L1-039  A04 RD-08 — UNKNOWN: the order of the broker's order-history and trades lists, on which "the last element is the latest" rests
  Original owner (AUDIT Owner text): A04 (part RD); part MO, A11 and A12 for the callers' reading.
  Classification: UNKNOWN / NOT ESTABLISHED
  Status: UNKNOWN / NOT ESTABLISHED (no treatment)  |  Treatment: OPEN
  A11 receiving-side question [P5]: UNKNOWN at A04: where does the CNC GTT monitor rely on the order of the broker's trades or order-history lists ('the last element is the latest')? The broker-side UNKNOWN stays.
  P5 answer: the monitor relies on the order of the broker's trades list in one place: `_resolve_exit_price` walks
  `reversed(get_trades())` and takes the first match (CGM L696-701; P5-S065); P5 code reads no order history (P5-S065,
  search stated there); what the choice rests on: P5-S066. Other list-order reliances in P5 code: a repeated GTT id
  keeps the last element (P5-S047), and one GTT's triggers and orders are paired by position (P5-S079). The
  broker-side UNKNOWN stays.
- L1-040  A04 RD-12 — `get_quote`: an absent price becomes 0.0 while absent optional fields become `None`, and some callers read the 0.0 as a price; a requested symbol missing from the answer…
  Original owner (AUDIT Owner text): A04 (part RD, the convention); A11 (smart-target manager), A12 (G5b) and A07 (screener) for the callers' handling (boundary; part CS maps the callers).
  Classification: ISSUE; FACT; INTERPRETATION
  Status: AGREED  |  Treatment: A04 treatment group TG15 (AGREED, 13-Nov-2026)
  A11 receiving-side question [P3, P5]: How do the smart-target manager's start-up check (_startup_ltp_check) and the CNC GTT monitor treat a 0.0 price from get_quote?
  P5 answer (the added side, the CNC GTT monitor): `_resolve_exit_price` takes the quote's `last_price` only when it
  is truthy and > 0; a 0.0, None or absent price, or a symbol missing from the answer, falls through to the entry
  price (CGM L704-712; P5-S065); with no matching trade this makes the gross P&L zero (P5-S066). The placer treats a
  0.0 or missing LTP as no LTP and raises BrokerError (CG L244-248; P5-S021). The smart-target side
  (`_startup_ltp_check`) is P3's.
- L1-041  A04 RD-16 — UNKNOWN: holdings rows with a negative total, a non-CNC product or a repeated symbol are passed through as they come
  Original owner (AUDIT Owner text): A04 (part RD); A11 for the GTT monitor's use.
  Classification: UNKNOWN / NOT ESTABLISHED
  Status: UNKNOWN / NOT ESTABLISHED (no treatment)  |  Treatment: OPEN
  A11 receiving-side question [P5]: UNKNOWN at A04: how does the CNC GTT monitor sum and filter holdings rows (product, sign, repeated symbol)? The broker-side UNKNOWN stays.
  P5 answer: holdings rows are summed whatever their product or sign, and a repeated symbol is summed; positions count
  only when their upper-cased product is "CNC", and a negative one adds 0 (CGM L453-482; P5-S048); a negative holdings
  total lowers `held` (P5-S049) and then reaches the fall-through (P5-S058) or, when the GTT is triggered, the
  re-protect with that value (P5-S053, P5-S072). The broker-side UNKNOWN stays.
- L1-042  A04 RD-22 — `get_holdings`: translation and the carried-holdings design
  Original owner (AUDIT Owner text): A04; A11 (caller)
  Classification: MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)
  Status: n/a (MATCH)  |  Treatment: n/a (MATCH)
  A11 receiving-side question [P5]: How does the CNC GTT monitor combine get_holdings (carried T+1 holdings) with same-day positions in its reconcile?
  P5 answer: `held` is the sum of all holdings rows (A04's qty = quantity + t1_quantity) and of the same-day CNC
  positions' max(0, qty) (CGM L453-482; P5-S048); whether the broker reports the same shares in both on the day after
  a buy is UNKNOWN / NOT ESTABLISHED, and the comment at CGM L466-481 is intent text (P5-S049); `held` drives the
  mismatch rung and the recreated quantity (P5-S055, P5-S075).
- L1-046  A04 CS-12 — `get_gtts` hands the SDK's own GTT payload to the CNC GTT monitor, which parses the broker's schema itself
  Original owner (AUDIT Owner text): A04 (the GTT reads' untranslated return) and A11 (the monitor's parsing); boundary.
  Classification: ISSUE; FACT; INTERPRETATION
  Status: AGREED  |  Treatment: A04 treatment group TG17 (AGREED, 13-Nov-2026)
  A11 receiving-side question [P5]: Which fields of the broker's GTT payload does CncGttMonitor parse itself, and what does it do with an unexpected shape?
  P5 answer: fields parsed by CGM itself: `id` (CGM L449), `status` (CGM L185, L326, L499), and for adoption
  `condition.tradingsymbol`, `condition.trigger_values`, and each order's `price`, `quantity` and `transaction_type`
  (CGM L261-273): P5-S047, P5-S050, P5-S059, P5-S079. Unexpected shapes: an element without an id is skipped
  (P5-S047); a non-dict entry or a missing status reads as status "" in the ladder and in the sweep (P5-S050, P5-S059,
  P5-S083) and is skipped by adoption (P5-S078); an unreadable payload gives None and a once-per-id warning instead of
  an adoption (P5-S079, P5-S082). The ladder compares none of the leg prices or quantities of a listed GTT with the
  row (P5-S050, P5-S051).
- L1-050  A04 PR-01 — The resolver is declared the single source of product codes, but two A04 order paths act on the literal "CNC": the delivery lock compares it and every OCO-GTT sends it (…
  Original owner (AUDIT Owner text): A04 (the adapter's lock and GTT default); A02 (the keys, K-06); A11 (`orders/cnc_gtt.py`, which passes no product).
  Classification: ISSUE; FACT; INTERPRETATION; HISTORICAL
  Status: AGREED  |  Treatment: A04 treatment group TG24 (AGREED, 13-Nov-2026)
  A11 receiving-side question [P5]: Which product does each GTT action from orders/cnc_gtt.py carry (none passed, so the adapter's literal 'CNC'), and is it consistent with the trade's product?
  P5 answer: orders/cnc_gtt.py passes no product, so both GTT actions carry the adapter's default "CNC"
  (broker/zerodha_adapter.py L713, L768) on both legs (P5-S024, P5-S025); the GTT close passes the literal "CNC" to
  the cost calculator and maps it to the DELIVERY bucket for the release (P5-S067). Consistency: P5 code never
  compares the GTT's product with the trade's ENTRY orders row; adoption reads that row's product only to keep CNC or
  NRML trades (P5-S080); the committed product map's DELIVERY code is "CNC" (SYS L157-160), so at the committed
  configuration they agree (P5-S024).
- L1-051  A04 PR-13 — A symbol's broker position is derived by at least four rules: the helper sums every row, end of day keeps the last intraday row's absolute quantity, the reconciler keeps…
  Original owner (AUDIT Owner text): A04 (the helper's docstring and its role); A13 (`_is_position_flat`, unused; the sweep); A12 (end of day's map; the reconciler's snapshot; the two reconcile scripts' maps); A11 (the CNC GTT monitor).
  Classification: ISSUE; FACT; INTERPRETATION
  Status: AGREED  |  Treatment: A04 treatment group TG25 (AGREED, 13-Nov-2026)
  A11 receiving-side question [P5]: How does the CNC GTT monitor derive a symbol's broker position (sum of rows, product filter, upper-casing at cnc_gtt_monitor.py L296, L461)?
  P5 answer: the monitor sums every holdings row and every CNC position row (negative positions clipped to 0) per
  symbol; only the product is upper-cased (CGM L461), symbols are used as the broker gives them (P5-S048); `held` is
  the account's quantity, not the trade's (P5-S049); the open delivery trades are indexed by the exact symbol, with
  `.upper()` applied to the product only (CGM L296; P5-S080).
- L1-052  A04 CG-06 — One calculator, three sources for its `product`: the normal exit path derives it from the order protocol (never "CNC"; an unknown protocol defaults to "MIS"), the reconc…
  Original owner (AUDIT Owner text): A10 (the normal path's derivation and default); A12 (the reconciler's pass-through); A11 (the GTT literal); A04 side: one calculator with three input contracts.
  Classification: ISSUE; FACT; INTERPRETATION
  Status: AGREED  |  Treatment: A04 treatment group TG26 (AGREED, 13-Nov-2026)
  A11 receiving-side question [P5, P4]: Which product does the GTT close pass to the cost calculator (literal 'CNC'), how is its exit price resolved, and what product does the exit-fill path in order_placer.py derive (protocol map with a 'MIS' default; D-49 item)?
  P5 answer (the GTT side): the GTT close passes the literal product "CNC" (CGM L577; P5-S067); its exit price comes
  from the day's broker trades, else the LTP, else the entry price, with no label of the source (P5-S065, P5-S066).
  The exit-fill path's derivation in order_placer.py is P4's (P4-S095, confirmed at the P4 check); P5 code does not
  reach it.
- L1-055  A04 CG-15 — UNKNOWN: in Live every stored charge is an estimate from configured rates (on CHECK1, CHECK4 and GTT closes sometimes on an estimated exit price), never a broker-reporte…
  Original owner (AUDIT Owner text): A04 (the estimate); A09 and A13 (its use in capital and the daily-loss limit); A12 and A11 (the exit-price resolution and its label).
  Classification: UNKNOWN / NOT ESTABLISHED; HISTORICAL; OPEN QUESTION
  Status: UNKNOWN / NOT ESTABLISHED (no treatment)  |  Treatment: OPEN
  A11 receiving-side question [P5]: UNKNOWN at A04: where does the GTT close take its exit price (a fill or an estimate) and how is the estimated charge stored? The UNKNOWN stays.
  P5 answer: the exit price is a broker fill price when a matching trade is in the day's list, else the LTP, else the
  entry price, and which one was used is neither stored nor logged (P5-S065, P5-S066); the charges are the estimate of
  `round_trip_costs_or_zero` with product "CNC", 0.0 when the calculator fails (P5-S067), stored as `charges`, with
  `gross_pnl = pnl + charges` and the pass time as exit_time (P5-S067, P5-S068). The UNKNOWN stays (A04).
- L1-084  A09 PD-05 — `marketable_limit_price`'s "Raises" omits the negative-buffer error, and its result is not checked: a SELL at an LTP of about one tick, like a GTT SELL leg at a trigger…
  Original owner (AUDIT Owner text): A09 (the helpers); A10, A11 and A12 (the callers' handling of the result; handoff); A04 (the adapter's refusal of a price of 0 or less, interface).
  Classification: ISSUE (minor, latent). FACT; HISTORICAL; INTERPRETATION. ISSUE parts: the "Raises" omits the negative-buffer error (wording) (…) (AUDIT line 970)
  Status: OPEN QUESTION  |  Treatment: A09 batch 2, group PD-A, T3: treatment OPEN (Open Issues Register A09-37)
  A11 receiving-side question [P5, P2]: How do the GTT placer (_safe_tick; a 0.0 SELL leg, cnc_gtt.py L114-118, L229-234) and the emergency exit (marketable_limit_price at OP L3905; D-49 item) handle a non-positive or invalid helper result?
  P5 answer (the GTT placer side): `_safe_tick` never yields a non-positive tick (P5-S017); calc_gtt_limit_price's
  result is not checked: a SELL leg whose `trigger * (1 - offset)` is below one tick becomes 0.0 and is sent as the
  leg price (INTERPRETATION), and a non-positive trigger makes the helper raise ValueError before any broker call
  (P5-S019, P5-S020); on the fill path that ValueError leads to the emergency exit and the hard kill (P5-S027,
  P5-S034, P5-S037). Whether the broker refuses a 0.0 leg is UNKNOWN / NOT ESTABLISHED (A04). The emergency-exit side
  (marketable_limit_price at OP L3905) is P2's.
- L1-088  A09 PD-29 — A01 C36d's A09 side: the adapter's private `_resolve_tick` as the GTT placer's tick function, and the risk engine's private `_max_open`
  Original owner (AUDIT Owner text): MATCH (A09 side): the private tick function hands the helpers a positive tick, so their contracts hold on this route; the coupling itself is A01's (C36d: ISSUE (minor; a design coupling); group I, AGREED; unchanged); the risk eng…
  Classification: MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)
  Status: n/a (MATCH)  |  Treatment: n/a (MATCH)
  A11 receiving-side question [P5]: How does CncGttPlacer use the tick function it is given (the adapter's private _resolve_tick, main.py L3034), and what is its fallback?
  P5 answer: main.py passes `tick_fn=broker_adapter._resolve_tick` (main.py L3034; P5-S001); the placer calls it
  through `_safe_tick`, keeps a positive result and falls back to `DEFAULT_TICK` (0.05) on a non-positive result or
  any exception (CG L229-234; orders/price_math.py L27); at the committed wiring the tick used is `_resolve_tick`'s
  own value (P5-S017). A19's script passes the same private function (P5-S114).
- L1-089  A09 FL-09 — `release_used` frees the committed margin of the caller's bucket and quantity, with no check against the commit, no exactly-once guard of its own and no validation of it…
  Original owner (AUDIT Owner text): A09 (`release_used`, `_committed_release_margin`); A03 (the store method; Q-18 unchanged); A10 (the placer's 0.0 default and its exit quantity), A11 (the GTT gate; Q-06 unchanged) and A12 (CHECK1, CHECK4), handed off; part LR (th…
  Classification: ISSUE, with MATCH parts and latent parts. FACT; HISTORICAL; INTERPRETATION. ISSUE parts: (viii) a conflict between sources that the code resolves one…
  Status: OPEN QUESTION  |  Treatment: A09 batch 5, group FL-D, T3: treatment OPEN (Open Issues Register A09-54)
  A11 receiving-side question [P5, P4]: Which entry price and quantity do the GTT close (its entry_price > 0 test, cnc_gtt_monitor.py L567) and the exit-fill path (the 0.0 default, OP L2323; D-49 item) use for P&L and release, and what happens with a 0.0 or missing entry price?
  P5 answer (the GTT close side): entry price `trades.entry_actual_price` (0.0 when NULL or with no row) and quantity
  `trades.qty_filled` (the row's qty only when no trade row exists) (CGM L560-561; P5-S064); only `if entry_price > 0
  and qty > 0` (CGM L567) are the costs, the release and the financials run; otherwise P&L stays 0.0, nothing is
  released, and the trade is still CLOSED, published with realized_pnl 0.0 and alerted as "Capital released."
  (P5-S067, P5-S069, P5-S070); the release is guarded once per trade only by the close gate (P5-S063, P5-S071). The
  exit-fill path (the 0.0 default at OP L2323) is P4's.

### 12.2 M1 records (ledger section 7)
- R-19  A02 K-42 [table L2309; not in AFR] MATCH (AUDIT table; not in AFR)
  `delivery_enabled` (L155; 1)
  Owner text: A04, A09, A11
  A11 side: `delivery_enabled` reaches the placer as a constructor argument (main.py L3031 -> CG L76) and is read
  nowhere in orders/cnc_gtt.py (P5-S003); its committed value and the readers that gate a DELIVERY trade (A04's,
  A06's) are listed in P5-S010 and P5-S102. The record keeps its classification.
- R-27  A03 H-47 [table L1075; not in AFR] MATCH (AUDIT table; not in AFR)
  Status CHECKs of three newer tables
  Owner text: A11, A08, A18; A03
  A11 side: the gtt_state CHECK admits ACTIVE, TRIGGERED, CANCELLED, EXPIRED, REJECTED and CLEANED (core/schema.sql
  L1229-1231); A11 code writes ACTIVE, TRIGGERED, EXPIRED and CLEANED, and no CANCELLED or REJECTED (P5-S090, P5-S059,
  P5-S094). The other tables of the record are outside P5. The record keeps its classification.
- R-31  A03 Q-33 [table L2260; not in AFR] MATCH (AUDIT table; not in AFR)
  GTT row insert and reads
  Owner text: A11; A03
  A11 side: inserts at CG L210-221 (place_for_fill's persist) and CGM L234-240 (adoption) (P5-S028, P5-S078, P5-S090);
  reads: `get_active_gtt_states` at CGM L128 and CG L174 (P5-S044, P5-S097), `get_active_gtt_for_trade` at CGM L224
  and L683 (P5-S078, P5-S077), `get_gtt_state_by_id` at CGM L190 and L339 (P5-S078, P5-S083). The record keeps its
  classification.
- R-32  A03 Q-34 [table L2261; not in AFR] MATCH (AUDIT table; not in AFR)
  GTT close gate
  Owner text: A11; A03
  A11 side: `mark_trade_closed_gtt` at CGM L552, its `status IN ('OPEN', 'PARTIAL')` predicate and the "dup" branch
  (P5-S063, P5-S091); the commit order around it (P5-S071). The record keeps its classification.
- R-33  A03 Q-35 [table L2262; not in AFR] MATCH (AUDIT table; not in AFR)
  GTT close financials
  Owner text: A11; A03
  A11 side: `record_gtt_close_financials` at CGM L591-593, run only when `entry_price > 0 and qty > 0` and inside the
  release's try, its predicate and its exit_time (P5-S067, P5-S068, P5-S091). The record keeps its classification.
- R-37  A04 RD-29 [table L2881; not in AFR] MATCH (AUDIT table; not in AFR)
  `get_trades`: translation of the day's fills
  Owner text: A04 (A11, A12 callers)
  A11 side: the one caller in P5 code is `_resolve_exit_price` (CGM L696-701), which matches on symbol, side, a
  positive quantity and a positive average price and ignores the order id (P5-S065, P5-S066). The record keeps its
  classification.
- R-41  A04 CG-23 [table L4963; not in AFR] MATCH (AUDIT table; not in AFR)
  The backstop wiring of `round_trip_costs_or_zero` (E4) and the GTT close's "CNC"
  Owner text: A04 (the wrapper); A12, A11 (the calls)
  A11 side: `round_trip_costs_or_zero(..., product="CNC", ...)` at CGM L572-580 with the shared calculator (main.py
  L3120) (P5-S067); P4 adds the exit-fill side. The record keeps its classification.
- R-49  A09 PD-19 [table L1156; not in AFR] MATCH (AUDIT table; not in AFR)
  `calc_sl_price`, `calc_tgt_price` and `calc_gtt_limit_price`: formulas and contracts (components of STUDY section 3.1)
  Owner text: MATCH: the formulas and the GTT helper's contract are coded as their docstrings state (the GTT helper's "Raises" is complete, unlike PD-04's and PD-05's). Owner A09; A10 and A11 (the callers, interface). The copies of t…
  A11 side: CG calls `calc_gtt_limit_price` twice (CG L117-118) with the rounded triggers and the configured offsets,
  and uses its results unchecked (P5-S019, P5-S020); its ValueError leaves place_for_fill (P5-S027). `calc_tgt_price`
  feeds the placer's target from the fill path (OP L2872-2879; P5-S018); `calc_sl_price` is not called by P5 code
  (`grep calc_sl_price`, CG and CGM). P1 and P2 cite the carve-out calls. The record keeps its classification.
- R-50  A09 XC-10 [table L3807; not in AFR] MATCH (AUDIT table; not in AFR)
  The three delivery switches `force_intraday_only` (SYSCFG L142, false), `trade_type` (L149, BOTH) and `delivery_enabled` (L155, true) at A09's side (…
  Owner text: MATCH (A09 side of K-40 to K-42): the switches gate strategies and the broker boundary, as their comments state, and A09 code does not read them; K-05's ISSUE (the readers' predicates and defaults) has no A09 reader amo…
  A11 side: P5 code reads none of `force_intraday_only`, `trade_type` and `delivery_enabled` as a gate; the placer
  stores `delivery_enabled` and never reads it (P5-S003, P5-S010, P5-S102). The record keeps its classification.
- R-10  A04 RD-05 [record L2670; AFR L796] ISSUE; FACT; INTERPRETATION | AGREED
  `get_positions` turns a `None` or unexpected response, and five other list reads a `None` one, into `[]`, the same value as "no positions" or "no ord…
  Owner text: A04 (part RD); A11, A12, A13 and part PR for the consumers' decisions (boundary).
  A11 side (P5's added side; P4 first): the monitor turns each read's empty or None answer into a list with `or []`
  and uses it as data (CGM L437-440; P5-S046); what an empty positions or holdings answer does through the ladder:
  P5-S060; the CNC positions filter: P5-S048. The record keeps its topic, ID, owner, classification and status.

### 12.3 M2 pointer (plan annex 3)
- A04 CL-10 (main.py L3034 passes the adapter's private `_resolve_tick` to the placer): pointer to P5-S001 (the wiring), P5-S017 (its use
  through `_safe_tick` and the fallback) and P5-S114 (A19's script passes the same function); no extra fieldwork.


## 13. UNKNOWNs (H34) and points for the AUDIT
STATUS: DONE

Statements P5-S117 and P5-S118. Nothing here is classified (no ISSUE, no MATCH): 13.1 lists what static reading cannot
establish for P5's code; 13.2 indexes points for the AUDIT, each resting on the statements it names, whose labels stand
unchanged. No proposal and no recommendation is made.

### 13.1 What static evidence cannot establish (H34)
- P5-S117 UNKNOWN / NOT ESTABLISHED (H34): static reading at the baseline cannot establish, for this code:
  (a) the production values of the keys of section 9 and of the selection gates, and so whether a DELIVERY trade ever
  reached the GTT route in production (SYS L155, L204-205; P5-S010 to P5-S013, P5-S102);
  (b) whether the broker or the SDK ever answered get_gtts, get_holdings or get_positions with an empty or None body
  while GTTs or positions existed (broker/zerodha_adapter.py L945, L993, L1277; CGM L437-440; P5-S046, P5-S060; A04
  RD-05 and OA-17 stay A04's);
  (c) the broker's answer to a GTT leg priced 0.0 or to a non-positive quantity, and whether place_gtt can answer a
  dict without "trigger_id" (broker/zerodha_adapter.py L693-700, L750; P5-S020, P5-S025, P5-S112);
  (d) which rejection texts and codes the broker returns for place_gtt and modify_gtt, and so which refusals go to the
  exit retry rather than to the emergency exit (OP L3345-3357; P5-S037);
  (e) whether a place_gtt call can raise after the broker accepted the GTT, leaving a GTT that no row records
  (broker/zerodha_adapter.py L739-750; P5-S027; L1-036);
  (f) the order of the broker's trades list, on which the exit price's choice rests, and the correspondence of a GTT's
  `trigger_values` with its `orders` by position (CGM L696-701, L268-269; P5-S066, P5-S079; L1-039 stays UNKNOWN);
  (g) whether the broker reports the same shares both in holdings (`t1_quantity`) and in the net positions, and whether
  a holdings row can carry a negative total (CGM L453-482; P5-S049; L1-041 stays UNKNOWN);
  (h) which GTT statuses other than "active" and "triggered" the broker sends in practice (CGM L499-501; P5-S059);
  (i) whether the interleavings of section 10 occurred, and so whether two ACTIVE rows for one trade, an overwritten
  gtt_state status or a stale leg update ever existed (P5-S031, P5-S092, P5-S095; L1-016 stays UNKNOWN);
  (j) whether a process stop ever fell inside a finalization or a recreate, and how many CLOSED "GTT_EXIT" trades lack
  financials or a capital release (CGM L552-612, L631-650; P5-S071, P5-S074, P5-S100);
  (k) which exit price source (a fill, the LTP or the entry price) each recorded GTT close used, since none is stored
  (CGM L692-712; P5-S065; L1-055 stays UNKNOWN);
  (l) how long the broker calls and the store writes of P5 code held the order-monitor, live-feed and reconciler
  threads (P5-S107);
  (m) whether scripts/t2_cnc_gtt_realtest.py was ever run and which database its store opened (P5-S115, P5-S116;
  L1-032 stays UNKNOWN, A19 and A03).

### 13.2 Points for the AUDIT (listed, not classified)
- P5-S118 FACT (index of points for the AUDIT; each point restates the statements named and adds nothing):
  AP-01 the placer stores `delivery_enabled` and never reads it, while CG L9-12 and L111-112 describe a gate (CG L76)
  -> P5-S003;
  AP-02 the TGT leg's limit offset is the intraday stop-limit offset `capital.sl_limit_offset_pct` (main.py L3030)
  -> P5-S001, P5-S019;
  AP-03 no positivity or limit-against-trigger check follows calc_gtt_limit_price, so a SELL leg can be sent at 0.0;
  a non-positive trigger raises ValueError, not the BrokerError the docstring names (CG L109-121) -> P5-S020;
  AP-04 the straddle test requires sl < LTP < tgt whatever the exit side, so no GTT is placed for a short position
  (CG L253) -> P5-S022, P5-S023;
  AP-05 the placer's own refusals and the helper's ValueError are not classified as LTP-validation errors and lead, on
  the fill path and in the exit retry, to the emergency exit and the hard kill (OP L3345-3357; CG L247-262)
  -> P5-S036, P5-S037, P5-S039;
  AP-06 the CO_PLUS_TGT exit path has no `is_gtt` test (OP L3222-3326), not reached at the committed wiring -> P5-S038;
  AP-07 place_gtt's returned id is not checked; a non-numeric id cannot be persisted, the persist failure is logged
  only, and `exits_verified = 1` is written regardless (CG L134-149, L222-227; broker/zerodha_adapter.py L750;
  OP L2546-2552) -> P5-S025, P5-S026, P5-S028, P5-S029, P5-S040;
  AP-08 the leg update matches on gtt_id only although the docstring says "the existing ACTIVE row" (CG L194-206;
  core/state_store.py L2345-2368) -> P5-S028, P5-S092;
  AP-09 the placer's lock covers the cache only; no lock is shared by the fill path, the exit retry, the monitor and
  the adoption prepass (CG L120-149; CGM L224, L234) -> P5-S031, P5-S095, P5-S106;
  AP-10 OP's `_finalize_cnc_gtt` drops a failure of the verification write with no log, and its docstring's "lands in
  Phase 2" is intent text (OP L2536-2552) -> P5-S040, P5-S041;
  AP-11 the TGT-only retry route has no DELIVERY gate although FEE's comment calls its gate the single one for all
  call sites (FEE L146-150, L213-236; P2-M02) -> P5-S035, P5-S042;
  AP-12 empty broker answers are used as data although the docstrings state the Y4 no-data rule (CGM L24-26,
  L435-440) -> P5-S046, P5-S060;
  AP-13 `held` is the account's quantity of the symbol, not the trade's, and it drives the mismatch rung, the
  re-protect and the recreated quantity (CGM L453-482) -> P5-S048, P5-S049, P5-S075, P5-S086;
  AP-14 every broker GTT status other than "active" and "triggered" is treated as a missing GTT: a recreate with the
  old row marked EXPIRED, or a finalization as "GTT_EXIT" (CGM L500-541, L631) -> P5-S059;
  AP-15 the ladder compares neither the broker GTT's triggers, leg prices or leg quantities nor the trade's status
  with the row (CGM L486-541) -> P5-S050, P5-S051, P5-S101;
  AP-16 an external close with a resting GTT is finalised with exit_reason "GTT_EXIT", after a delete whose outcome is
  not checked (CGM L519-528) -> P5-S056, P5-S062;
  AP-17 the exit price is the last same-symbol, same-side fill of the day's list, else the LTP, else the entry price,
  with no source label and with broker errors swallowed unlogged; the exit time is the pass time (CGM L692-712;
  core/state_store.py L2439-2468) -> P5-S065, P5-S066, P5-S068;
  AP-18 P&L and release use `trades.qty_filled`, not the GTT's or the fired quantity, and a re-protect books and
  releases nothing for a part that filled (CGM L561, L615-621) -> P5-S064, P5-S072;
  AP-19 the close commits the CLOSED gate first and the release, the financials, the publication and the CLEANED
  write afterwards, each separately; no A11 path completes a trade left after the gate; the "Capital released."
  alert is sent whatever happened; with a 0.0 entry price nothing is released and P&L is 0.0 (CGM L552-612)
  -> P5-S063, P5-S067, P5-S069, P5-S070, P5-S071;
  AP-20 the GTT route writes neither closure axis (core/state_store.py L2432-2433, L2461-2464) -> P5-S091;
  AP-21 `_recreate` retires the old row before placing; on failure the `needs_review` latch lands on the retired row,
  and the trade leaves the monitor and the reconciler's delivery exclusion with only a CRITICAL alert
  (CGM L631-650) -> P5-S073, P5-S074;
  AP-22 the pre-open drain re-places with the queued quantity and re-reads neither the GTT list nor the holding
  (CGM L675-689) -> P5-S077;
  AP-23 no code clears `needs_review`, while the store's and CGM's texts describe a clear (core/state_store.py L2405;
  CGM L493-494) -> P5-S093, P5-S052;
  AP-24 a quantity mismatch deletes the broker GTT, latches the row and leaves it ACTIVE, so the position has no broker
  GTT and stays excluded from the reconciler's checks (CGM L652-666) -> P5-S086;
  AP-25 no gtt_state UPDATE carries a from-state predicate (core/state_store.py L2345-2421) -> P5-S090, P5-S092;
  AP-26 adoption binds a broker GTT to a trade by symbol only, writes no cache entry and stamps `last_verified_at`
  without a holding comparison (CGM L159-253; core/state_store.py L2329-2330) -> P5-S078, P5-S081;
  AP-27 the M2 soft kill with its CRITICAL alert, and the cap alerts at 45 and 50, repeat on every pass with no latch
  (CGM L134-147, L329-334, L720-728) -> P5-S061, P5-S083, P5-S087;
  AP-28 an exception inside a monitor pass abandons the remaining rows and the sweep, with an ERROR log at the
  reconciler and no alert (CGM L128-150; ORC L438-439, L688-689) -> P5-S045, P5-S110;
  AP-29 the hot cache keeps an entry for a trade closed by any route other than the monitor's GTT exit (CG L91-96;
  CGM L606, L632) -> P5-S030;
  AP-30 intent texts that differ from the code: CG L9-12 and L111-112 (a delivery gate), CG L109-110 (BrokerError
  only), CG L194-195 ("ACTIVE row"), OP L2536-2537 ("Phase 2"), CGM L286-287 (at most one open trade per symbol),
  FEE L146-150 (the single gate), core/state_store.py L2405 and CGM L493-494 (a clear of the latch) -> P5-S003,
  P5-S020, P5-S028, P5-S041, P5-S080, P5-S035, P5-S093.

## 14. Boundary pointers met and scope questions
STATUS: DONE

Statements P5-S119 to P5-S123. Pointers only: nothing on the far side of a boundary is studied here, and the scope
questions do not widen the study (BRIEF_COMMON section 3).

### 14.1 Boundary pointers met: other topics
- P5-S119 FACT (other topics met by P5's code, recorded only as the call, its arguments, the contract or value
  consumed and the predicate):
  (a) A01 (main.py wiring): the placer's construction and hydration (main.py L3027-3039), the engine (L3040-3045), the
  market-hours predicate and the monitor (L3107-3121), the reconciler with the monitor (L3124-3139), `mode_label`
  (L2645) and the reconciler's start (L3961) -> P5-S001, P5-S004, P5-S005, P5-S098;
  (b) A02 (keys, defaults, committed values; production UNKNOWN): SYS L155, L157-160, L204-205, L469;
  core/config_loader.py L346, L350, L357-372, L1008, L2037 -> P5-S010, P5-S102;
  (c) A03 (store methods and DDL): core/state_store.py L1432-1466 and L2314-2468; core/schema.sql L1219-1244
  -> P5-S028, P5-S029, P5-S044, P5-S054, P5-S063, P5-S068, P5-S077, P5-S080, P5-S090, P5-S091, P5-S093;
  (d) A04 (the adapter and its helpers): place_gtt and modify_gtt (broker/zerodha_adapter.py L702-801), get_gtts
  (L932-945), delete_gtt (L947-965), get_holdings (L967-1002), get_positions (L1221-1288), `_resolve_tick`
  (L1383-1407), get_quote (L1730-1806), get_trades (L1828-1862); the rate limiter (broker/rate_limiter.py L177-246);
  `round_trip_costs_or_zero` (broker/cost_calculator.py L303-353); the product resolver
  (broker/product_resolver.py) -> P5-S017, P5-S021, P5-S024, P5-S025, P5-S046 to P5-S048, P5-S065, P5-S067, P5-S085;
  (e) A06 (selection of a DELIVERY trade): signals/signal_processor.py L959-963, L1446-1452; strategies/loader.py
  L134-149; strategies/control.py L76-116 -> P5-S009 to P5-S011;
  (f) A09 (helpers at their call sites): orders/price_math.py L27, L30-57, L220-252; `release_used`
  (capital/fund_manager.py L1204-1260); calc_tgt_price upstream (FH-36, cited) -> P5-S017 to P5-S020, P5-S067;
  (g) A10 (files of A10's scope, examined as A11's hand-back): FEE L121-236 (FH-08), OP L2530-2552 (FH-34) and the
  three placement callers (OP L2896-2953, L3190-3326, L3491-3654) -> section 3;
  (h) A12 (the reconciler): the start-up and in-hours calls (ORC L428-451, L633-707), the delivery exclusion (ORC
  L860-883, L975-981), the advisory `_check_cnc_overnight_positions` (ORC L743) and CHECK1's closure axes (ORC L1340)
  -> P5-S007, P5-S008, P5-S042, P5-S074, P5-S091, P5-S098, P5-S100;
  (i) A13 (kill switch): `soft_kill` (capital/kill_switch.py L563-584) at CGM L722-726, and the hard kill reached
  through OP (FH-26) -> P5-S087, P5-S036;
  (j) A14 (notifier): `send` at CGM L746-750 -> P5-S088;
  (k) A15 (dashboard): the read-only query of `needs_review` (ops_dashboard/backend/readers/db_reader.py L972)
  -> P5-S093;
  (l) A19 (scripts): scripts/t2_cnc_gtt_realtest.py L377, L492, L583-592 and scripts/backfill_closure_source_w8.py
  L246 -> P5-S114 to P5-S116, P5-S091.

### 14.2 Pointers inside A11 (P1 to P4, P6, P7) and the leads named in BRIEF_P5
- P5-S120 FACT (pointers inside A11; each lead was proved again from the code where used):
  (a) P1: the fill path's call of FEE and its hand-back (P1-S060), OP's routing of `is_gtt` (P1-S038), the
  verification row (P1-S102), the thread of the fill path (P1-S023) and the configuration row of `delivery_enabled`
  (P1-S115) -> P5-S014, P5-S032, P5-S036, P5-S040, P5-S042, P5-S105;
  (b) P2: the exit retry and its call of `_finalize_cnc_gtt` (P2-S109, OP L3650-3654), its thread (P2-S094), the
  emergency exit (FH-29), the hard kill (FH-26), the TGT-only route without a DELIVERY gate (P2-M02) and SQ-1; P2
  answers the emergency-exit side of L1-084 -> P5-S035, P5-S037, P5-S039, P5-S105, P5-S121;
  (c) P3: the smart-target side of L1-040 and L1-025; the smart target is registered only for "CO_PLUS_TGT"
  (OP L2204-2205) -> P5-S042;
  (d) P4: the exit-fill path and `close_trade` (FH-30, FH-33), which a GTT trade does not reach; P4 answers first
  L1-052, L1-089, R-41 and R-10 (P4-S095, P4-S184) -> P5-S042, P5-S062, P5-S070;
  (e) P6: the PositionClosed subscribers of the GTT close (orders/shadow_tracker.py L194; orders/slippage_recorder.py
  L114) and the innings side of L1-025 -> P5-S069;
  (f) P7: the races between the paths (P5-S031, P5-S092, P5-S095, section 10), the restart cases (P5-S100) and the
  code-defined states (P5-S094).

### 14.3 Scope questions
- P5-S121 OPEN QUESTION (SQ-1, P5's side): the GTT route writes no SL orders row (P5-S041), so for a GTT-protected
  DELIVERY trade the exit retry's diversion to the TGT retry (OP L3532-3542) is never taken (P5-S039); the TGT-only
  route itself (FEE L213-236) has no DELIVERY gate (P2-M02), and FEE's comment calls the DELIVERY gate the single one
  for all call sites (FEE L146-150; P5-S035). Is this P5 side enough for SQ-1, or is a DELIVERY trade that holds an
  SL orders row by another route (one P5 code does not see) to be followed further by P2 or P7?
- P5-S122 OPEN QUESTION (SQ-2, the CO_PLUS_TGT exit path with a GTT result): `_place_co_tgt_exit` has no `is_gtt`
  test and would record a GTT as a TGT orders row "gtt:<id>" (OP L3222-3326); it needs a DELIVERY trade with protocol
  CO_PLUS_TGT, which the committed wiring does not produce (OP L961; P5-S012, P5-S038). Is the recording as FACT and
  INTERPRETATION with condition (c) failed sufficient, or should the plan place a check (A06, A10) of whether any
  documented option can set that protocol for a DELIVERY strategy?
- P5-S123 OPEN QUESTION (SQ-3, B8's gaps that P5 code does not find): a DELIVERY trade waiting in OP's in-memory
  exit-retry queue when the process stops, and a trade whose GTT was placed but whose row was not persisted, are found
  by no P5 code (P5-S100 (b), (e)); the reconciler's advisory `_check_cnc_overnight_positions` (ORC L743) and its
  delivery exclusion (ORC L860-883) are A12's. Is whether A12's code finds such a position to be examined at A12 at
  the handoff, or consolidated by P7 inside A11?
