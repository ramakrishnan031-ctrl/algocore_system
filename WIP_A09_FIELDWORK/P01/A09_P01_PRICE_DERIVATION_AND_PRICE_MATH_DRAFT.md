# A09 P01 — Price derivation and price math — DRAFT

Helper working file under the D-44 working method; not a project record. Part P01 of Phase 1 topic A09 (entry price,
R:R, sizing, risk and capital allocation).

| Field | Entry |
|---|---|
| Part and role | P01 (price derivation and price math); DRAFT helper. The checker writes `A09_P01_CHECK.md`; Claude assembles and checks. |
| Legacy baseline | trading-system-prod-snapshot at `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (D-21); local read-only clone; nothing run, imported, tested or installed; no endpoint contacted. |
| Governing | D-44 (P1, P2, P4, P5 and the working method); Master System Investigation Index, entry A09; the approved A01 to A08 records, cited by ID. |
| Started | 01-Dec-2026 12:22 IST |

## 0. Conventions

- Labels: FACT; INTERPRETATION; UNKNOWN / NOT ESTABLISHED; HISTORICAL (what a legacy comment, docstring or record
  says; its truth is not assumed); OPEN QUESTION. No finding is classified in this part (no ISSUE, MATCH or KNOWN
  DEFECT); section 11 lists points for the AUDIT.
- Evidence: repository-relative path and line numbers at the baseline (Lx or Lx-Ly). "grep" means `git grep -n` over
  non-test files with the mandatory exclusions of the common brief.
- "Re-computation" means an independent re-implementation of the code as read, run as a throw-away script outside the
  legacy clone (working material, not kept, D-17). It is INTERPRETATION, never runtime evidence.
- Values: committed value (the text of a configuration file at the baseline); code default (a constructor, loader or
  schema default); code-effective value (what the code would use with the committed files); production-effective
  value: UNKNOWN / NOT ESTABLISHED throughout this part.
- Owners (index): A01 `main.py`, `core/exceptions.py`, `core/market_windows.py`; A02 `config/`,
  `core/config_loader.py`, `strategies/schema.py`; A03 `core/schema.sql`; A04 `broker/`; A06
  `signals/signal_processor.py` (orchestration; D-44 P1 gives A09 the decision content studied here); A07 `screening/`;
  A08 the retest band and buffer values; A10 `orders/order_placer.py`, `orders/order_protocol_limit.py`; A11
  `orders/breakeven_manager.py`, `orders/cnc_gtt.py`, `orders/shadow_tracker.py`, `orders/sl_breach_monitor.py`,
  `orders/structure_exit_manager.py`, `orders/smart_tgt_manager.py`; A12 `orders/eod_squareoff.py`,
  `orders/order_reconciler.py`; A13 `capital/kill_switch.py`; A18 `allocation/`, `v3_chain/`; A19
  `scripts/t2_cnc_gtt_realtest.py`.
- Boundaries kept (D-44): callers' sequencing stays with their topic (P5); A06 keeps orchestration, statuses, exception
  routing and which branch calls `release()`; A07 keeps the pre-fill circuit rule (P4); A04 keeps the quote retrieval;
  A08 keeps the meaning and production of the band and buffer (A08-29 is not answered); earlier topics' IDs, owners,
  classifications, treatments and statuses are unchanged; A06-09 stays OPEN (P2). No V2 design, no recommendation.

## 1. `orders/price_math.py`: every function and constant

### 1.1 The module

- **P01-S001** | FACT | The file has 377 lines. It imports only `__future__.annotations`, `dataclasses.dataclass` and,
  from `decimal`, `ROUND_CEILING`, `ROUND_FLOOR`, `ROUND_HALF_UP` and `Decimal`; it performs no I/O, reads no
  configuration, logs nothing and imports no project module. Evidence: `orders/price_math.py` L17-20 (whole file
  L1-377).
- **P01-S002** | FACT | Contents: constants `DEFAULT_TICK` (L27), `EMERGENCY_EXIT_BUFFER_PCT` (L124),
  `DEFAULT_SL_LIMIT_OFFSET_PCT` (L159), `DEFAULT_CIRCUIT_MARGIN_PCT` (L256); functions `round_to_tick` (L30-57),
  `tier_slippage_tolerance_rs` (L60-76), `_is_long` (L79-81), `calc_sl_price` (L84-97), `calc_tgt_price` (L100-116),
  `marketable_limit_price` (L127-153), `calc_sl_limit_price` (L162-217), `calc_gtt_limit_price` (L220-252),
  `clamp_exit_into_band` (L284-377); class `ClampResult` (L259-281). Evidence: the lines named.
- **P01-S003** | HISTORICAL | The module docstring calls the file the "Single source of truth for SL and target price
  calculations", centralising the FIXED_PCT and RISK_REWARD formulas used by `order_placer._compute_tgt()` and
  `shadow_tracker._derive_sl_tgt_from_strategy()` "so future tweaks update exactly one place (FIX-004)"; it states the
  convention direction "LONG"/"SHORT", side "BUY"/"SELL", "BUY is mapped to LONG, SELL to SHORT". Evidence: L1-15.
  Whether the single-source claim holds across the code: P01-S128.

### 1.2 `DEFAULT_TICK`

- **P01-S004** | FACT | `DEFAULT_TICK = 0.05` (L27). HISTORICAL: the comment L23-26 says most equities trade in 0.05
  increments, a handful of instruments use 0.01, 0.10, 0.50, 1.0 or 5.0, and "Always prefer the instrument's real tick
  from InstrumentCache; this is only the fallback when a caller has no cache wired (recovery paths, tests)".
  Evidence: L23-27.
- **P01-S005** | FACT | `DEFAULT_TICK` is the default tick argument of `round_to_tick` (L30), `marketable_limit_price`
  (L131), `calc_sl_limit_price` (L166), `calc_gtt_limit_price` (L224) and `clamp_exit_into_band` (L292). Evidence: the
  lines named.
- **P01-S006** | FACT, INTERPRETATION | FACT: on live order paths some callers use 0.05 without consulting an instrument
  tick: `orders/eod_squareoff.py` L1542-1544 and `orders/order_reconciler.py` L2323-2325 pass `DEFAULT_TICK`
  explicitly to `marketable_limit_price`; `orders/order_protocol_limit.py` L375-379 (`calc_sl_limit_price`), L324-327,
  L346-349 and L560-563 (`clamp_exit_into_band`) and `orders/order_reconciler.py` L3297 and L3314
  (`calc_sl_limit_price`) pass no tick, so the default 0.05 applies. INTERPRETATION: the comment's "only the fallback
  when a caller has no cache wired (recovery paths, tests)" (L23-26) describes a narrower use than these calls; the
  calls are the callers' (A10, A12), and the adapter re-snaps every submitted price with the instrument tick
  (P01-S120). Related records, unchanged: A04 CS-10 and CG-12; A05 XC-04.

### 1.3 `round_to_tick`

- **P01-S007** | FACT | Signature `round_to_tick(price: float, tick: float = DEFAULT_TICK, mode: str = "nearest") ->
  float`. A tick of 0 or less returns `round(price, 2)`. Evidence: L30, L46-47.
- **P01-S008** | HISTORICAL | The docstring says the `tick <= 0` branch is "defensive; a 0/neg tick is a config error
  caught at InstrumentCache load" (L43-44). A04 CG-12 records that the instrument cache rejects a non-positive tick at
  load (`core/instrument_cache.py` L171-177) and that every tick source returns a positive value (A04's record,
  unchanged). Evidence: L43-44; A04 AUDIT, CG-12.
- **P01-S009** | FACT | Otherwise the price and the tick are converted with `Decimal(str(...))`; mode "up" selects
  `ROUND_CEILING`, mode "down" selects `ROUND_FLOOR`, and every other value selects `ROUND_HALF_UP`; the result is
  `(price / tick).quantize(Decimal("1"), rounding) * tick`, returned as a float. Evidence: L48-57.
- **P01-S010** | FACT, INTERPRETATION | FACT: the mode is compared exactly and case-sensitively and is not validated: any
  text other than "up" or "down" (for example "UP", "Down" or a misspelling) rounds to nearest. Evidence: L50-55.
  INTERPRETATION (re-computation): `round_to_tick(100.01, 0.05, "UP")` gives 100.0, while mode "up" gives 100.05.
- **P01-S011** | FACT, INTERPRETATION | FACT: the price is not validated (sign or finiteness) and the docstring names no
  exception. Evidence: L30-57. INTERPRETATION (re-computation, Python `decimal` semantics): a NaN price returns NaN;
  an infinite price raises `decimal.InvalidOperation` from `quantize` (not a `ValueError`); the directional modes round
  towards plus or minus infinity, not towards or away from zero.
- **P01-S012** | INTERPRETATION | Re-computation: a price exactly half a tick between two multiples rounds up under
  "nearest" (100.025 gives 100.05), because the decision is taken on the decimal text of the float (`str(price)`),
  not on its binary value. Evidence: L48, L55-56.
- **P01-S013** | HISTORICAL | The docstring says the function "mirrors slippage_engine's FIX-014 approach so SL/TGT
  prices and slippage rounding stay byte-identical" (L34-36). A04 CG-12 (owner A04, with A09 for this file) records
  the two Decimal rounding families (`broker/slippage_engine.py` helpers and this function): identical for positive
  ticks, different for a zero or negative tick and an unknown mode, with no difference reachable at the baseline
  (A04's record, unchanged). Evidence: L34-36; A04 AUDIT, CG-12.
- **P01-S014** | FACT | Return contract: a float; no exception is raised by the function's own code. Callers: inside
  this file `marketable_limit_price` (L150, L152), `calc_sl_limit_price` (L210, L213), `calc_gtt_limit_price` (L249,
  L251) and `clamp_exit_into_band` (L343-345, L349-351); outside it `orders/breakeven_manager.py` L280,
  `orders/cnc_gtt.py` L115-116 and `orders/structure_exit_manager.py` L529, each with mode "nearest". Evidence: the
  lines named; grep.

### 1.4 `tier_slippage_tolerance_rs`

- **P01-S015** | FACT | Signature `tier_slippage_tolerance_rs(price, tiers: list[tuple[float, float]], default_rs) ->
  float`. It walks the tiers sorted ascending by their first element (`max_price`) and returns the `max_slip` of the
  first tier with `price < max_price`; if none matches, or `tiers` is empty, it returns `default_rs`. Evidence:
  L60-64, L73-76.
- **P01-S016** | HISTORICAL, INTERPRETATION | HISTORICAL: the docstring says the result is the maximum acceptable entry
  slippage in rupees for a trigger price, that the lower bound is exclusive ("exactly 100.00 falls into the 100-200
  band, not the <100 band") and that `default_rs` applies at or above the top band (L65-71). INTERPRETATION
  (re-computation): price 100 with tiers (100, 1) and (200, 2) returns 2, as the docstring says.
- **P01-S017** | FACT, INTERPRETATION | FACT: no input is validated (no check of the tier values, of their order or
  sign, or of the price). INTERPRETATION: a NaN price matches no tier and returns `default_rs`; a tier entry that is not
  a pair raises on unpacking. Evidence: L73-76.
- **P01-S018** | FACT | One non-test caller: `orders/order_placer.py` L356, inside `_compute_slippage_tolerance` (L325),
  in its "flat_tiers" mode; that function caps the result with `cfg.hard_max_slippage_rs` (L362). Owner A10.
  Evidence: grep; `orders/order_placer.py` L325, L355-362.

### 1.5 `_is_long`

- **P01-S019** | FACT, INTERPRETATION | FACT: `_is_long(direction_or_side)` returns
  `direction_or_side.upper() in ("LONG", "BUY")`, without stripping spaces. INTERPRETATION: `None` raises
  `AttributeError`; every other text (for example "SHORT", "SELL", "", " long") returns False, so the callers take the
  short or sell branch for any unrecognised text. FACT: it is used inside this file by `calc_sl_price` (L95),
  `calc_tgt_price` (L114) and `clamp_exit_into_band` (L333); no non-test file imports it. `screening/hard_gate.py`
  L236-237 has its own `_is_long`, which strips spaces (A07's; A07 HG-06 point (e)). Evidence: L79-81; grep.

### 1.6 `calc_sl_price`

- **P01-S020** | FACT | FIXED_PCT stop: a long direction gives `entry_price * (1.0 - sl_pct)`, any other gives
  `entry_price * (1.0 + sl_pct)`; `sl_pct` is a decimal fraction (docstring "entry * (1 - sl_pct)"); there is no
  validation, no rounding and no minimum or maximum stop distance. Evidence: L84-97.
- **P01-S021** | FACT | One non-test caller: `orders/shadow_tracker.py` L830 (`_derive_sl_tgt_from_strategy`, A11).
  The signal processor's `_derive_prices` does not call it; it writes the same formula inline (P01-S058). Evidence:
  grep; `signals/signal_processor.py` L1836-1839.

### 1.7 `calc_tgt_price`

- **P01-S022** | FACT, INTERPRETATION | FACT: RISK_REWARD target: `risk = abs(entry_price - sl_price)`; a long direction
  gives `entry_price + risk * rr_ratio`, any other gives `entry_price - risk * rr_ratio`; no validation (for example of
  `rr_ratio <= 0`), no rounding and no minimum-distance guard. Evidence: L100-116. INTERPRETATION: because of `abs()`,
  for a positive ratio the target lies on the profit side of `entry_price` whichever side of it the stop lies.
- **P01-S023** | FACT | Non-test callers: `orders/order_placer.py` L2715 (`retry_tgt_for_trade`), L2872
  (`_place_limit_triple_exits`), L3166 (`_place_co_tgt_exit`), L3565 (`_retry_limit_triple_exits`, local import at
  L3564) and L4389 (`_compute_tgt`), owner A10; `orders/shadow_tracker.py` L330 (`_on_position_closed`) and L855
  (`_derive_sl_tgt_from_strategy`), owner A11. The signal processor's `_derive_target` does not call it; it writes the
  same formula inline (P01-S074). Evidence: grep; the enclosing definitions `orders/order_placer.py` L2660, L2825,
  L3128, L3491, L4387; `orders/shadow_tracker.py` L269, L813.

### 1.8 `EMERGENCY_EXIT_BUFFER_PCT` and `marketable_limit_price`

- **P01-S024** | FACT, HISTORICAL | FACT: `EMERGENCY_EXIT_BUFFER_PCT = 0.01` (L124). HISTORICAL: the comment (FIX-181)
  says emergency exits ("SL-placement failure, HARD_KILL, SL-breach with no broker SL") must fill; a LIMIT priced 1%
  through the touch "crosses the spread and fills like a market while capping the worst-case price"; "Overridable via
  capital.emergency_exit_buffer_pct". Evidence: L119-124.
- **P01-S025** | FACT | `marketable_limit_price(exit_side, ltp, buffer_pct=EMERGENCY_EXIT_BUFFER_PCT,
  tick_size=DEFAULT_TICK)`: the side is upper-cased (`None` becomes ""); `ltp <= 0` raises `ValueError`; `buffer_pct <
  0` raises `ValueError`; side "SELL" returns `round_to_tick(ltp * (1 - buffer_pct), tick_size, mode="down")`; side
  "BUY" returns `round_to_tick(ltp * (1 + buffer_pct), tick_size, mode="up")`; any other side raises `ValueError`. The
  checks run in the order LTP, buffer, side. Evidence: L127-153.
- **P01-S026** | FACT, INTERPRETATION | FACT: there is no upper bound on `buffer_pct` and no check of the result; the
  docstring's "Raises" lists the side and LTP cases but not the negative buffer that L147-148 also refuses. Evidence:
  L141-153. INTERPRETATION: for a SELL a buffer of 1 or more gives a price of 0 or less without an error; where the
  configured value is used, the loader caps it at 0 to below 0.10 (`core/config_loader.py` L374-380, A02's).
  Re-computation: a NaN LTP passes the `ltp <= 0` test and returns NaN; an infinite LTP raises
  `decimal.InvalidOperation`.
- **P01-S027** | FACT | Non-test callers: `orders/eod_squareoff.py` L1542-1544 (`_place_marketable_limit_exit`,
  L1516; constant buffer and `DEFAULT_TICK`; A12); `orders/order_placer.py` L3904-3906 (`_emergency_market_exit`,
  L3860; the constructor's buffer and `_tick_for(symbol)`; A10); `orders/order_reconciler.py` L2323-2325
  (`_flatten_broker_position`, L2243; constant buffer and `DEFAULT_TICK`; A12); `orders/sl_breach_monitor.py`
  L214-216 (`_fire_emergency_exit`, L161; the constructor's buffer and `_tick_for`; A11);
  `orders/structure_exit_manager.py` L438 (`_flatten_one`, L412; constant buffer and `_tick_for`; A11);
  `scripts/t2_cnc_gtt_realtest.py` L265 and L275 (constant buffer and the adapter's `_resolve_tick`; A19). Each caller
  uses MARKET when it has no positive LTP (the callers' code; interface). Evidence: grep and the lines named.
- **P01-S028** | FACT, INTERPRETATION | FACT: `capital/kill_switch.py` (A13) does not import this module; its
  `_marketable_exit_params` computes `ltp * (1.0 - buf)` for an exact "SELL" and `ltp * (1.0 + buf)` otherwise, without
  rounding, and its docstring says the adapter snaps the price. Evidence: `capital/kill_switch.py` L1366-1383; grep.
  INTERPRETATION: the HARD_KILL exit that the comment L120 names does not use `marketable_limit_price`; a second copy of
  the formula exists in A13's file (owner A13; interface).

### 1.9 `DEFAULT_SL_LIMIT_OFFSET_PCT` and `calc_sl_limit_price`

- **P01-S029** | FACT, HISTORICAL | FACT: `DEFAULT_SL_LIMIT_OFFSET_PCT = 0.005` (L159). HISTORICAL: the comment says it
  "Mirrors config capital.sl_limit_offset_pct" and is kept "so the pure helper has a sane fallback when a caller has no
  config wired (tests, recovery paths)". Evidence: L156-159.
- **P01-S030** | FACT | `calc_sl_limit_price(exit_side, trigger_price, offset_pct=DEFAULT_SL_LIMIT_OFFSET_PCT,
  tick_size=DEFAULT_TICK)`: the side is upper-cased; `trigger_price <= 0` raises `ValueError`; `offset_pct < 0` raises
  `ValueError`; "SELL" returns `round_to_tick(trigger * (1 - offset), tick, mode="down")`; "BUY" returns
  `round_to_tick(trigger * (1 + offset), tick, mode="up")`; any other side raises `ValueError`. The trigger itself is
  not rounded by this function. Evidence: L162-217.
- **P01-S031** | HISTORICAL | The docstring: "P0 (2026-06-15): Zerodha rejects SL-M orders via the API, so every SL leg
  is now placed as SL (stop-limit)"; the limit is offset past the trigger so a triggered stop fills like a market
  order; "P0 (2026-06-16, GICRE incident): the limit is now snapped to tick"; the result is "Always > 0 for a positive
  trigger". Evidence: L168-199.
- **P01-S032** | INTERPRETATION | Re-computation: the "Always > 0 for a positive trigger" statement does not hold for a
  SELL stop whose trigger is below about one tick: with offset 0.005 and tick 0.05, triggers 0.05 and 0.04 give 0.0,
  and 0.10 gives 0.05. The function also has no upper bound on `offset_pct` (an offset of 1 or more gives 0 or less for
  a SELL); the configured value is capped at 0 to below 0.10 by the loader (`core/config_loader.py` L357-363, A02's).
  Evidence: L201-213.
- **P01-S033** | FACT | Non-test callers: `orders/breakeven_manager.py` L281-283 (`_advance_sl`, L254; trigger rounded to
  nearest at L280; instrument tick; A11); `orders/order_protocol_limit.py` L375-379 (`place_exits`, L270; trigger =
  the stop after the clamp; the constructor's offset; no tick argument; A10); `orders/order_reconciler.py` L3297 and
  L3314 (`_g5b_crash_recovery_sl`, L3159; the constant offset; no tick argument; A12);
  `orders/structure_exit_manager.py` L565-567 (`_trail_sl`, L514; stop rounded to nearest at L529; instrument tick;
  A11). FACT: no non-test file constructs `BreakevenManager` (grep), and its own comment says "main.py never constructs
  a BreakevenManager" (L394-396); reachability is A11's. Evidence: grep and the lines named.

### 1.10 `calc_gtt_limit_price`

- **P01-S034** | FACT, HISTORICAL | FACT: `calc_gtt_limit_price(exit_side, trigger_price, offset_pct,
  tick_size=DEFAULT_TICK)` has no default offset; it refuses `trigger_price <= 0`, `offset_pct < 0` and a side other
  than "BUY" or "SELL" with `ValueError`, and uses the same directional, tick-snapped formula as
  `calc_sl_limit_price`. Evidence: L220-252. HISTORICAL: the docstring (SLICE2.5-P1) says it is a dedicated helper "so
  the GTT path never inherits the intraday 0.5% SL offset": a deep protective limit (for example 3%) for the GTT stop
  leg and a small offset for the target leg, supplied by the caller (`gtt_sl_limit_offset_pct` for the stop,
  `sl_limit_offset_pct` for the target). Evidence: L226-241.
- **P01-S035** | FACT | One non-test caller: `orders/cnc_gtt.py` L117-118 (`place_for_fill`, L98), after rounding both
  triggers to nearest with `_safe_tick` (L114-116; `_safe_tick` L229-234 and the default `tick_fn` L79 fall back to
  `DEFAULT_TICK`); `main.py` L3027-3036 passes `gtt_sl_limit_offset_pct`, reuses `sl_limit_offset_pct` for the target
  leg and passes the adapter's private `_resolve_tick` as `tick_fn` (A01's wiring; A01 C36d; A04 OA-36). Owner A11.
  Evidence: grep and the lines named.

### 1.11 `DEFAULT_CIRCUIT_MARGIN_PCT`

- **P01-S036** | FACT | `DEFAULT_CIRCUIT_MARGIN_PCT = 0.02` (L256; comment L255 "FIX-190 (Bug D): default safety
  margin inside the circuit band (2%)"); it is the default `margin_pct` of `clamp_exit_into_band` (L293). No
  configuration key exists for it: grep finds no "circuit_margin" in `core/config_loader.py` or
  `config/system_config.yaml`. Evidence: L255-256, L293; grep.
- **P01-S037** | FACT | Importers: `screening/hard_gate.py` L29, used at L85 in `circuit_proximity_reason` (A07's
  pre-fill rule, D-44 P4); `screening/secondary_screener.py` L24, with a comment calling it the single source of the
  circuit-band margin (L21-23) and no other reference to it in that file. Evidence: grep;
  `screening/secondary_screener.py` L21-24.
- **P01-S038** | FACT | The pre-fill rule computes `upper * (1.0 - margin)` and `lower * (1.0 + margin)` without tick
  rounding (`screening/hard_gate.py` L85-87), while `clamp_exit_into_band` snaps the two band edges to the tick
  (L343-351). Interface fact only: A07 owns the pre-fill decision and the price it tests (D-44 P4; A07 HG-26, HG-28,
  RP-09, RP-16 unchanged). Evidence: the lines named.

### 1.12 `ClampResult`

- **P01-S039** | FACT, HISTORICAL, INTERPRETATION | FACT: a frozen dataclass with `price: float`, `was_clamped: bool`,
  `placeable: bool` and `reason: str = "ok"`. Evidence: L259-281. HISTORICAL: "Frozen on purpose: ``placeable`` cannot
  be silently ignored — every caller must branch on it (a wrong-side exit is never sent to the broker)" (L264-265).
  INTERPRETATION: freezing prevents the fields from being changed after creation; it does not make a caller read
  `placeable`. FACT: the three non-test call sites each branch on it (`orders/order_protocol_limit.py` L328, L352,
  L564).
- **P01-S040** | HISTORICAL | The attribute notes: `price` is "the clamped, tick-snapped price (meaningful when
  placeable)"; `was_clamped` is "True if the band actually moved the input price"; `placeable` is True "iff ``price``
  is inside the band AND on the correct side of the entry fill"; a wrong-side TGT "would be instantly marketable", a
  wrong-side SL "would instant-stop-out", and "The caller MUST NOT place such an order". Evidence: L267-276.

### 1.13 `clamp_exit_into_band`

- **P01-S041** | FACT | Signature `clamp_exit_into_band(price, *, leg, direction, entry_fill, upper_circuit,
  lower_circuit, tick=DEFAULT_TICK, margin_pct=DEFAULT_CIRCUIT_MARGIN_PCT) -> ClampResult`; every argument after
  `price` is keyword-only. Evidence: L284-294.
- **P01-S042** | FACT, INTERPRETATION | FACT: the leg is upper-cased and must be "TGT" or "SL", else `ValueError`
  (L330-332, before any price test); the direction goes through `_is_long` (L333); a price of 0 or less returns
  `ClampResult(price, was_clamped=False, placeable=False, reason="non-positive price")` (L335-339). INTERPRETATION: a
  non-text direction raises `AttributeError` inside `_is_long`; any text other than LONG or BUY takes the SHORT
  polarity.
- **P01-S043** | FACT | Band step: when `upper_circuit` is truthy and positive, `upper_safe =
  round_to_tick(upper_circuit * (1 - margin_pct), tick, mode="down")` and a price above it is lowered to it
  (L341-347); then, when `lower_circuit` is truthy and positive, `lower_safe = round_to_tick(lower_circuit * (1 +
  margin_pct), tick, mode="up")` and a price below it is raised to it (L348-353). The upper edge is applied first.
  Evidence: L341-353.
- **P01-S044** | INTERPRETATION | Re-computation: when the band is so narrow that `lower_safe` exceeds `upper_safe`, a
  price above `upper_safe` is lowered to it and then raised to `lower_safe`, so the result lies above `upper *
  (1 - margin)`. Example: upper 102, lower 98, margin 0.02, tick 0.05 give `upper_safe` 99.95 and `lower_safe` 100.0;
  a LONG TGT of 105 with fill 99 returns price 100.0, `was_clamped` True, `placeable` True. The docstring's band
  "[lower*(1+margin), upper*(1-margin)]" (L306-307) is empty in that case, and nothing in the function tests it.
  Related: A07 HG-28 (in a band of ratio at most 1.0408 the pre-fill rule refuses every entry; A07's record).
  Evidence: L341-353.
- **P01-S045** | FACT, INTERPRETATION | FACT: an unclamped price is returned as received (`clamped = price`, L341);
  only the two band edges are snapped (L343-351). INTERPRETATION: the attribute note "the clamped, tick-snapped price"
  (L268) holds only when the band moved the price. Evidence: L341-353.
- **P01-S046** | FACT, INTERPRETATION | FACT: `was_clamped = abs(clamped - price) > (tick / 2.0)` (L354).
  INTERPRETATION (re-computation): a clamp that moves the price by half a tick or less reports `was_clamped` False
  although the returned price differs from the input (99.97 against upper 102 returns 99.95 with `was_clamped`
  False), which is narrower than the note "True if the band actually moved the input price" (L269). Evidence: L354.
- **P01-S047** | FACT | Polarity, only when `entry_fill` is truthy and positive (L356-358): a TGT is wrong-side for a
  LONG when the clamped price is at or below the fill and for a SHORT when at or above it; an SL is wrong-side for a
  LONG when at or above the fill and for a SHORT when at or below it (L359-364). Equality counts as wrong-side. A
  wrong-side result returns `placeable=False` with a reason naming the leg, the clamped price, the fill, the direction
  and "no in-band price on the profit/protective side" (L365-373); otherwise `placeable=True`, reason "ok" (L375-377).
  Evidence: L356-377.
- **P01-S048** | FACT, INTERPRETATION | FACT: the polarity test sits outside the two band tests, so it runs whether or
  not band data exist (L341-358). INTERPRETATION (re-computation): with no band data and a positive fill, a wrong-side
  price returns `placeable=False` (a LONG SL of 101 against a fill of 100), while the docstring says that with missing
  band data "price passes through unchanged, ``placeable=True``" (L317-318). FACT: the A10 call sites call the function
  only when `upper_c or lower_c` is truthy (`orders/order_protocol_limit.py` L323, L559), so they do not reach that
  case. Evidence: the lines named.
- **P01-S049** | FACT, INTERPRETATION | FACT: a missing or non-positive `entry_fill` skips the polarity test and returns
  `placeable=True`, as the docstring says (L318-319, L356-358). INTERPRETATION (re-computation): a NaN price passes the
  `price <= 0` test (L335), is not clamped and is returned `placeable=True`; a NaN fill skips the polarity test.
- **P01-S050** | FACT, INTERPRETATION | FACT: `tick` and `margin_pct` are not validated, and the function performs no
  I/O ("PURE: no quote I/O — the caller fetches the band", L322). Evidence: L284-377. INTERPRETATION: an infinite
  circuit value would raise `decimal.InvalidOperation` inside `round_to_tick`; a negative margin would place the safe
  edges outside the circuit band.
- **P01-S051** | FACT | Non-test callers: only `orders/order_protocol_limit.py` (A10): `place_exits` SL leg L324-327 and
  TGT leg L346-349, and `place_tgt_only` L560-563, each with `direction=entry_side`, `entry_fill`, the band from
  `self._circuit_limits(symbol)` (L319, L557) and the default tick and margin. A10 owns the post-fill use and the
  caller sequence (D-44 P4). Evidence: grep and the lines named.

### 1.14 Non-test callers (interface only; D-44 P5)

| File and lines | What it uses | Owner |
|---|---|---|
| `broker/zerodha_adapter.py` L121, L1383-1407 | imports `DEFAULT_TICK`; `_resolve_tick` returns it as the fallback tick | A04 |
| `orders/breakeven_manager.py` L37-42, L80, L104-112, L280-283 | `DEFAULT_SL_LIMIT_OFFSET_PCT`, `DEFAULT_TICK`, `calc_sl_limit_price`, `round_to_tick` | A11 |
| `orders/cnc_gtt.py` L28, L79, L115-118, L229-234 | `DEFAULT_TICK`, `calc_gtt_limit_price`, `round_to_tick` | A11 |
| `orders/eod_squareoff.py` L64-68, L1542-1544 | `DEFAULT_TICK`, `EMERGENCY_EXIT_BUFFER_PCT`, `marketable_limit_price` | A12 |
| `orders/order_placer.py` L240-246, L356, L593, L2715, L2872, L3166, L3564-3565, L3904-3906, L4026-4034, L4389 | `DEFAULT_TICK`, `EMERGENCY_EXIT_BUFFER_PCT`, `calc_tgt_price`, `marketable_limit_price`, `tier_slippage_tolerance_rs` | A10 |
| `orders/order_protocol_limit.py` L62-66, L157, L324-327, L346-349, L375-379, L560-563 | `DEFAULT_SL_LIMIT_OFFSET_PCT`, `calc_sl_limit_price`, `clamp_exit_into_band` | A10 |
| `orders/order_reconciler.py` L89-95, L2323-2325, L3297, L3314 | `DEFAULT_SL_LIMIT_OFFSET_PCT`, `DEFAULT_TICK`, `EMERGENCY_EXIT_BUFFER_PCT`, `calc_sl_limit_price`, `marketable_limit_price` | A12 |
| `orders/shadow_tracker.py` L57, L330-335, L830, L855 | `calc_sl_price`, `calc_tgt_price` | A11 |
| `orders/sl_breach_monitor.py` L32-36, L51, L72-80, L214-216 | `DEFAULT_TICK`, `EMERGENCY_EXIT_BUFFER_PCT`, `marketable_limit_price` | A11 |
| `orders/structure_exit_manager.py` L59-66, L106, L111, L438, L529, L565-567, L647-656 | `DEFAULT_SL_LIMIT_OFFSET_PCT`, `DEFAULT_TICK`, `EMERGENCY_EXIT_BUFFER_PCT`, `calc_sl_limit_price`, `marketable_limit_price`, `round_to_tick` | A11 |
| `screening/hard_gate.py` L29, L85 | `DEFAULT_CIRCUIT_MARGIN_PCT` | A07 |
| `screening/secondary_screener.py` L21-24 | `DEFAULT_CIRCUIT_MARGIN_PCT` (imported; no other reference in the file) | A07 |
| `scripts/t2_cnc_gtt_realtest.py` L265, L274-275 | `marketable_limit_price`, `EMERGENCY_EXIT_BUFFER_PCT` (local import) | A19 |

- **P01-S052** | FACT | The table above lists every non-test importer of `orders/price_math.py` at the baseline;
  `core/exceptions.py` L184 only names `clamp_exit_into_band` in a docstring and is not a caller. No file in
  `capital/` or `signals/` imports the module, so the A09-side derivation in `signals/signal_processor.py` uses its own
  inline formulas. Evidence: grep for `price_math`, the function and constant names, and `from orders.price_math
  import` over non-test `*.py` files.
- **P01-S053** | FACT | `orders/sl_breach_monitor.py`'s class `SlBreachMonitor` (L39) has no non-test constructor
  (grep), so its call at L214-216 depends on a construction that the baseline's non-test code does not make;
  reachability is A11's. Evidence: grep for `SlBreachMonitor`.

<!-- DRAFT-END -->
