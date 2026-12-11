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
  quantity with the cached or stored ones (CG L123-138). (L1-050, section 12)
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
