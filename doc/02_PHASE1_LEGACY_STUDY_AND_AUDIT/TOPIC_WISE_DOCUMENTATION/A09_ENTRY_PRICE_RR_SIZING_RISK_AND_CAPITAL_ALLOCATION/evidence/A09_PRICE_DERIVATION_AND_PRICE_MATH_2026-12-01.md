# A09 evidence: price derivation and price math (part P01)

**Status:** DRAFT — evidence for the A09 STUDY (Document 04, section 4; Document 07, section 5; D-25); checked by the assembly checker and independently by Claude, 01-Dec-2026; reviewed with the STUDY by ChatGPT, step-5 review passed on 2026-12-01 (Document 04, section 4, step 5); not approved by Rama
**Date:** 2026-12-01
**Revision history:** First version, 2026-12-01: assembled from part P01 of the A09 fieldwork (D-44, working method). The part was written by one read-only helper and checked statement by statement against the baseline by a second read-only helper; where the check corrects or adds, the check governs. 146 statements are carried as written; 11 are carried with the check's correction applied, each marked "(corrected at check)" (P01-S012, S014, S017, S018, S027, S087, S092, S100, S103, S120, S122); the check's 9 omissions are added as P01-S158 to P01-S166, each marked "(added at check)" with the check's omission number; no statement was dropped (the check found none NOT SUPPORTED). Pointers to the added statements are entered in the section 11.2 table (points 5, 12 and 15). The helpers' working notes (the header table and the draft status) are not carried. Assembled by a read-only assembly helper on Rama's decision of 01-Dec-2026; to be checked by a second helper and then independently by Claude. Checked by a second helper (A09_ASSEMBLY_CHECK, not kept, D-17) and corrected by Claude in the independent check, 01-Dec-2026 18:42 (IST): P01-S110's last sentence is reworded to the neutral form that the part's check proposed (A02 T-07's own INTERPRETATION set beside this A09-side reading, unchanged and not confirmed; D-44 P2), wording only, its label unchanged; P01-S156's evidence names the A04 AUDIT's row for A04's own statement P02-S321 (an A04 ID, not an A09 statement); the section 12 preface no longer names a section of the check file. The file holds 166 statements; none is added. Revision 1, 01-Dec-2026 19:38 (IST), after ChatGPT's STUDY review: P01-S160 corrected (the NaN stop raises `ValueError` in the sizer, L457; `_derive_target` not reached; PLACEMENT_FAILED); nothing else changed.
**Purpose and scope:** Part P01 of the A09 STUDY fieldwork. (1) `orders/price_math.py` in full: every constant and function (tick rounding, the tier slippage tolerance, the stop and target helpers, the marketable, SL and GTT limit prices, the shared circuit margin and `clamp_exit_into_band`, D-44 P4), with the non-test callers at the interface only (D-44 P5). (2) The A09 decision content inside A06's `signals/signal_processor.py` (D-44 P1): the entry and stop derivation `_derive_prices`, the target derivation `_derive_target`, the price basis of the live-quote re-anchor (A04 keeps the quote retrieval), the retest pricing (A09's use of A08's band and buffer; A08 keeps their meaning and production; A08-29 is not answered), and the entry, stop and target on each admission path. (3) The code effects behind A02's T-07, T-12 and A02-03, recorded as A09-side code facts, not as a confirmation (D-44 P2; A06-09 stays OPEN); tick rounding on A09's side and the two target formulas; the configuration keys read; the A09 side of the inherited items; the UNKNOWNs; and the points the AUDIT may examine. It records what the code does at the baseline; it classifies nothing (no MATCH or ISSUE) and contains no design for the new system.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (D-21; Source Inventory, SRC-10), read on 01-Dec-2026 from the local read-only clone with Read, grep, `git grep` and sed; every repository-wide search excluded `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json`, none of which was opened. Nothing in the clone was written, run, imported, tested or installed, and no broker, scanner, webhook or other endpoint was contacted. Worked numbers are re-computations by reading and arithmetic outside the clone: INTERPRETATION, never runtime evidence. Project records: the algocore_system repository, branch `main`, commit `a4a2c12`, read only (the Decision Register, D-44; the Master System Investigation Index, entry A09; the approved A01 to A08 records, cited by ID).
**Related documents:** the A09 STUDY (`A09_STUDY_2026-12-01.md`); the Decision Register, D-21, D-25, D-41 and D-44; the Master System Investigation Index, entry A09; the Topic Completion Register, entry A09; Documents 04, 07 and 08; the approved A01 to A08 RECONCILED TOPIC RECORDS and AUDITs (cited by ID); the other A09 evidence files (listed in the STUDY, section 17.2).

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

- **P01-S004** | FACT, HISTORICAL | `DEFAULT_TICK = 0.05` (L27). HISTORICAL: the comment L23-26 says most equities trade in 0.05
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
- **P01-S012** | INTERPRETATION | (corrected at check) Re-computation: a price whose decimal text lies exactly half a
  tick between two multiples rounds up under "nearest": 100.025 gives 100.05 (`Decimal("100.025") / Decimal("0.05")` =
  2000.5, ROUND_HALF_UP gives 2001). The decision is taken on the decimal text of the float (`str(price)`, L48), not on
  its binary value. 100.025 does not show the difference (its binary value, 100.0250000000000056843..., lies above the
  midpoint, so rounding on the binary value would also give 100.05); 100.175 does: its binary value is
  100.1749999999999971578..., and through `str()` it gives 100.2 (2003.5 rounded half up to 2004), where half-up
  rounding on the binary value would give 100.15. Evidence: L48, L55-56.
- **P01-S013** | HISTORICAL | The docstring says the function "mirrors slippage_engine's FIX-014 approach so SL/TGT
  prices and slippage rounding stay byte-identical" (L34-36). A04 CG-12 (owner A04, with A09 for this file) records
  the two Decimal rounding families (`broker/slippage_engine.py` helpers and this function): identical for positive
  ticks, different for a zero or negative tick and an unknown mode, with no difference reachable at the baseline
  (A04's record, unchanged). Evidence: L34-36; A04 AUDIT, CG-12.
- **P01-S014** | FACT | (corrected at check) Return contract: a float. The function contains no `raise` statement
  (L30-57), but its own calls can raise: `quantize` at L56 raises `decimal.InvalidOperation` for an infinite price
  (P01-S011), and the comparison at L46 raises `TypeError` for a `None` tick. Callers: inside this file
  `marketable_limit_price` (L150, L152), `calc_sl_limit_price` (L210, L213), `calc_gtt_limit_price` (L249, L251) and
  `clamp_exit_into_band` (L343-345, L349-351); outside it `orders/breakeven_manager.py` L280, `orders/cnc_gtt.py`
  L115-116 and `orders/structure_exit_manager.py` L529, each with mode "nearest". Evidence: the lines named; grep.

### 1.4 `tier_slippage_tolerance_rs`

- **P01-S015** | FACT | Signature `tier_slippage_tolerance_rs(price, tiers: list[tuple[float, float]], default_rs) ->
  float`. It walks the tiers sorted ascending by their first element (`max_price`) and returns the `max_slip` of the
  first tier with `price < max_price`; if none matches, or `tiers` is empty, it returns `default_rs`. Evidence:
  L60-64, L73-76.
- **P01-S016** | HISTORICAL, INTERPRETATION | HISTORICAL: the docstring says the result is the maximum acceptable entry
  slippage in rupees for a trigger price, that the lower bound is exclusive ("exactly 100.00 falls into the 100-200
  band, not the <100 band") and that `default_rs` applies at or above the top band (L65-71). INTERPRETATION
  (re-computation): price 100 with tiers (100, 1) and (200, 2) returns 2, as the docstring says.
- **P01-S017** | FACT, INTERPRETATION | (corrected at check) FACT: no input is validated (no check of the tier values,
  of their order or sign, or of the price) (L73-76). INTERPRETATION: a NaN price matches no tier and returns
  `default_rs` (every `nan < x` is false). A tier entry that is not subscriptable, or an empty tuple, raises in the sort
  key at L73 (`t[0]`: `TypeError` or `IndexError`) before any unpacking; only a sequence of a length other than 2 raises
  (`ValueError`) on the unpacking at L73. Evidence: L73-76.
- **P01-S018** | FACT | (corrected at check) One non-test caller: `orders/order_placer.py` L356, inside
  `_compute_slippage_tolerance` (L325), in its "flat_tiers" branch (L355-356); that function caps the result with
  `cfg.hard_max_slippage_rs` (`return min(tol, cfg.hard_max_slippage_rs), sl_dist`, L361). Owner A10. Evidence: grep;
  `orders/order_placer.py` L325, L355-361.

### 1.5 `_is_long`

- **P01-S019** | FACT, INTERPRETATION | FACT: `_is_long(direction_or_side)` returns
  `direction_or_side.upper() in ("LONG", "BUY")`, without stripping spaces. INTERPRETATION: `None` raises
  `AttributeError`; every other text (for example "SHORT", "SELL", "", " long") returns False, so the callers take the
  short or sell branch for any unrecognised text. FACT: it is used inside this file by `calc_sl_price` (L95),
  `calc_tgt_price` (L114) and `clamp_exit_into_band` (L333); no non-test file imports it. `screening/hard_gate.py`
  L236-237 has its own `_is_long`, which strips spaces (A07's; A07 HG-06 point (e)). Evidence: L79-81; grep.

### 1.6 `calc_sl_price`

- **P01-S020** | FACT, INTERPRETATION | FIXED_PCT stop: a long direction gives `entry_price * (1.0 - sl_pct)`, any other gives
  `entry_price * (1.0 + sl_pct)`; `sl_pct` is a decimal fraction (docstring "entry * (1 - sl_pct)"); there is no
  validation, no rounding and no minimum or maximum stop distance. Evidence: L84-97. INTERPRETATION: an `sl_pct` of 0
  returns a stop equal to the entry, and a negative one puts a LONG's stop above the entry.
- **P01-S021** | FACT | One non-test caller: `orders/shadow_tracker.py` L830 (`_derive_sl_tgt_from_strategy`, A11).
  The signal processor's `_derive_prices` does not call it; it writes the same formula inline (P01-S058). Evidence:
  grep; `signals/signal_processor.py` L1836-1839.

### 1.7 `calc_tgt_price`

- **P01-S022** | FACT, INTERPRETATION | FACT: RISK_REWARD target: `risk = abs(entry_price - sl_price)`; a long direction
  gives `entry_price + risk * rr_ratio`, any other gives `entry_price - risk * rr_ratio`; no validation (for example of
  `rr_ratio <= 0`), no rounding and no minimum-distance guard. Evidence: L100-116. INTERPRETATION: because of `abs()`,
  for a positive ratio the target lies on the profit side of `entry_price` whichever side of it the stop lies; a stop
  equal to the entry, or a ratio of 0, returns a target equal to the entry; a negative ratio puts the target on the
  loss side.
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
- **P01-S027** | FACT | (corrected at check) Non-test callers: `orders/eod_squareoff.py` L1542-1544
  (`_place_marketable_limit_exit`, L1516; constant buffer and `DEFAULT_TICK`; A12); `orders/order_placer.py` L3904-3906
  (`_emergency_market_exit`, L3860; the constructor's buffer `self._emergency_exit_buffer_pct` and `_tick_for(symbol)`,
  L3902; A10); `orders/order_reconciler.py` L2323-2325 (`_flatten_broker_position`, L2243; constant buffer and
  `DEFAULT_TICK`; A12); `orders/sl_breach_monitor.py` L214-216 (`_fire_emergency_exit`, L161; the constructor's buffer
  and `_tick_for`; A11); `orders/structure_exit_manager.py` L438 (`_flatten_one`, L412; constant buffer and `_tick_for`;
  A11); `scripts/t2_cnc_gtt_realtest.py` L265 and L274-275 (constant buffer and the adapter's `_resolve_tick`; A19).
  Five callers use MARKET with price 0.0 when they have no positive LTP: `orders/eod_squareoff.py` L1546-1548,
  `orders/order_placer.py` L3908-3910, `orders/order_reconciler.py` L2327-2329, `orders/sl_breach_monitor.py`
  L218-220 and `orders/structure_exit_manager.py` L440-442. The A19 script has no MARKET fallback: it raises
  `RuntimeError` ("NO MARKET fallback") on a quote failure or a non-positive LTP (L266-273; docstring L41-42 and
  L263-264). (The callers' code; interface.) Evidence: grep and the lines named.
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
  A11). FACT: no non-test file constructs `BreakevenManager` (grep; the only other match, L65, is the class docstring's
  usage example), and its own comment says "main.py never constructs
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

## 2. `_derive_prices` (`signals/signal_processor.py` L1748-1899; A09 decision content in A06's file, D-44 P1)

- **P01-S054** | FACT | Location: the section header "Price derivation (SPW4)" L1740-1742; the gap-window class
  constants L1744-1746; the function L1748-1895; the next section header "Target price derivation (SPW5)" L1897-1899
  (so D-44's range L1748-1899 is the function plus that header). Signature `_derive_prices(self, trigger_price: float,
  strategy, now_time: Optional[object] = None) -> Tuple[float, float]`. The inputs are the trigger price, the strategy
  object and an optional time of day; none of them is an A07 output (A07 RP-18 records the same from A07's side).
  Evidence: L1740-1753.
- **P01-S055** | HISTORICAL, FACT | HISTORICAL: the docstring: MARKET entry = trigger; LIMIT LONG `trigger * (1 -
  entry_offset_pct)`, SHORT `trigger * (1 + entry_offset_pct)`; SL FIXED_PCT LONG `entry * (1 - sl_pct)`, SHORT `entry
  * (1 + sl_pct)`; "ATR: falls back to FIXED_PCT with WARNING"; "If sl_distance_pct < sl_min_pct: adjust sl + WARNING"
  and the same for `sl_max_pct`; FIX-130 (Item 4): within 09:15-09:30 "widen SL by sl_gap_buffer_pct after bounds
  enforcement" (L1754-1774). The module header lists "SP8 -- sl_price via FIXED_PCT; ATR = WARNING + fallback" (L21)
  and "SPW4 -- _derive_prices(): entry offset + SL + bounds enforcement" (L32). FACT: the docstring does not mention the
  HALT mode (L1803-1807), the ZERO_SL reject (L1825-1835) or the two INVALID_DERIVED_PRICE rejects (L1786-1798,
  L1840-1846).
- **P01-S056** | FACT | Direction: `direction = strategy.direction` (L1775); every branch tests `direction == "LONG"`
  exactly, and any other value takes the SHORT formulas (L1781-1784, L1836-1839, L1858-1861, L1868-1871, L1885-1888).
  The strategy schema admits only "LONG" and "SHORT" (`strategies/schema.py` L24, L143-150). Evidence: the lines
  named.
- **P01-S057** | FACT, HISTORICAL, INTERPRETATION | FACT: entry: `entry_price = trigger_price` (L1778); only when
  `strategy.entry_method == "LIMIT"` is `offset = float(strategy.entry_offset_pct)` applied, LONG `trigger_price * (1.0
  - offset)`, otherwise `trigger_price * (1.0 + offset)` (L1779-1784); MARKET, and any other text, keeps the trigger.
  The offset is a decimal fraction; the schema requires 0 <= `entry_offset_pct` < 1 and `entry_method` MARKET or LIMIT
  (`strategies/schema.py` L81-82, L188-195, L244-249). FACT: a derived entry of 0 or less raises
  `_PipelineReject("INVALID_DERIVED_PRICE", ...)`, whose reason gives the entry to 4 decimals, the trigger, the offset
  and the method and ends "Check strategy.entry_offset_pct < 1.0." (L1786-1798); HISTORICAL: the comment (M-4) says an
  invalid derived input "is a rejection, not a placement failure" and "Emits REJECTED_INVALID_DERIVED_PRICE rather than
  PLACEMENT_FAILED" (L1787-1788). INTERPRETATION: a LONG LIMIT entry sits below the trigger and a SHORT one above it, by
  the offset (A07 RP-09 records that the pre-fill rule tests the trigger); with a schema-valid offset the reject is
  reachable only for a trigger of 0 or less, which the receiver refuses (A06 WA-07) and the re-anchor excludes (L1092);
  a NaN entry passes the test because `nan <= 0` is false.
- **P01-S058** | FACT, HISTORICAL | FACT: FIXED_PCT stop: `sl_pct = float(strategy.sl_pct)` (L1814); `sl_pct <= 0.0`
  raises `_PipelineReject("ZERO_SL", ...)`, whose reason names `sl_pct`, the strategy and the direction and says
  "Likely cause: sl_method=ATR with sl_pct=0.0 fell back to FIXED_PCT and has no usable SL distance. Set a positive
  sl_pct fallback in the strategy YAML." (L1825-1835); otherwise LONG `entry_price * (1.0 - sl_pct)`, SHORT
  `entry_price * (1.0 + sl_pct)` (L1836-1839), the formula of `calc_sl_price` written inline. HISTORICAL: the comment
  (E.1, 2026-04-25) says the schema validates `sl_pct > 0` only for FIXED_PCT, ATR strategies declare 0.0, and without
  the reject the bounds step "would silently widen sl_distance to sl_min_pct, masking the missing ATR input"
  (L1815-1824).
- **P01-S059** | FACT | ATR stop: `sl_method = strategy.sl_method` (L1801); for "ATR", `self._atr_fallback_mode ==
  "HALT"` raises `_PipelineReject("REJECTED_NO_ATR_DATA", "sl_method=ATR not implemented and atr_fallback_mode=HALT")`
  (L1802-1807); otherwise a WARNING "sl_method=ATR not yet implemented; falling back to FIXED_PCT" is logged and the
  FIXED_PCT branch runs (L1808-1811). Any value of `_atr_fallback_mode` other than exactly "HALT" acts as WARN (L1803).
  No ATR value or ATR multiplier is read: grep finds no `atr_multiplier` in the file. Evidence: L1801-1811; grep.
- **P01-S060** | FACT, INTERPRETATION | FACT: any other `sl_method` raises `_PipelineReject("INVALID_DERIVED_PRICE",
  "Unknown sl_method: ...")`; the comment (M-4) calls it a configuration error, not a broker failure (L1840-1846).
  INTERPRETATION: unreachable for a schema-valid strategy, whose `sl_method` is FIXED_PCT or ATR
  (`strategies/schema.py` L35, L197-204).
- **P01-S061** | FACT | Bounds: `sl_distance = abs(entry_price - sl_price)` and `sl_distance_pct = sl_distance /
  entry_price if entry_price != 0 else 0.0` (L1849-1850); below `strategy.sl_min_pct` a WARNING (both values to 4
  decimals, and the direction) is logged and the stop becomes `entry_price - entry_price * sl_min_pct` for a LONG or
  `entry_price + ...` otherwise (L1852-1861); above `strategy.sl_max_pct` the same with `sl_max_pct` (L1862-1871). The
  bounds are fractions of the entry and are read without `float()`. The schema requires each bound in (0, 1), the
  minimum at most the maximum and, for FIXED_PCT only, `sl_min_pct <= sl_pct <= sl_max_pct` (`strategies/schema.py`
  L88-89, L215-220, L308-319). Evidence: the lines named.
- **P01-S062** | INTERPRETATION | For a schema-valid FIXED_PCT strategy the bounds act only (a) through float rounding at
  an exact edge, or (b) for an ATR strategy that falls back with a positive `sl_pct` outside the bounds (the cross-field
  rule covers FIXED_PCT only). Re-computation: LONG trigger 100, offset 0.001, `sl_pct` 0.01 gives a distance ratio of
  0.009999999999999952, SHORT 0.010000000000000049; so a LONG whose `sl_pct` equals `sl_min_pct`, or a SHORT whose
  `sl_pct` equals `sl_max_pct`, could take the adjust branch and log its WARNING with a practically unchanged stop. No
  committed file has an `sl_pct` equal to a bound (section 9). Evidence: L1849-1871.
- **P01-S063** | FACT | Gap buffer: `gap_buffer = float(getattr(strategy, "sl_gap_buffer_pct", 0.0))` (L1877); it
  acts only when `gap_buffer > 0.0`, `now_time is not None` and `_GAP_WINDOW_START <= now_time <= _GAP_WINDOW_END`
  (L1878-1882; 09:15 and 09:30, L1745-1746); then `factor = gap_buffer / 100.0` (L1883) and the stop becomes `sl_price *
  (1.0 - factor)` for a LONG or `sl_price * (1.0 + factor)` otherwise (L1885-1888), with an INFO log of the strategy,
  direction, buffer and the stop before and after (L1889-1893). Evidence: L1873-1893.
- **P01-S064** | FACT, INTERPRETATION | FACT: the buffer is applied after the bounds and the result is not checked against
  `sl_max_pct` again; the comment says it is applied "AFTER bounds enforcement so the base SL is already within
  sl_min/sl_max before widening" (L1873-1876; order L1848-1893). INTERPRETATION (re-computation): LONG trigger 250.35,
  offset 0.001, `sl_pct` 0.012, buffer 0.3 inside the window: entry 250.09965, stop 246.3571588374, distance ratio
  0.014964, against 0.012 outside the window; a strategy whose `sl_pct` equals `sl_max_pct` would end above
  `sl_max_pct` by about the buffer.
- **P01-S065** | INTERPRETATION | The buffer multiplies the stop price, not the stop distance (L1886, L1888): the added
  distance is `factor` times the bounded stop price (about `factor` times the entry), not `factor` times the stop
  distance.
- **P01-S066** | FACT | The window constants are class attributes built with `__import__("datetime").time(9, 15)` and
  `(9, 30)` (L1744-1746); they are fixed in the code, not configuration. The test is inclusive at both ends (`<=`,
  L1881) and takes a bare time of day with no date or zone. `_process_one` passes `now.time()` from `now = now_ist()`
  taken once at L910 (L1029, L1099); `now_ist` is A01's time authority (interface). Evidence: the lines named.
- **P01-S067** | FACT | The function returns `(entry_price, sl_price)` (L1895) as unrounded floats; no rounding call
  exists anywhere in `signals/signal_processor.py` (grep for `round(`, `round_to_tick` and `quantize`: none).
  Evidence: L1895; grep.
- **P01-S068** | FACT, INTERPRETATION | FACT: the function raises only `_PipelineReject`, with check
  "INVALID_DERIVED_PRICE" (L1789-1790, L1843-1844), "REJECTED_NO_ATR_DATA" (L1804-1805) or "ZERO_SL" (L1826-1827). The
  handlers write `f"REJECTED_{rej.check}"` (`_process_one` L1201; the same form at L1662 and L2598), giving
  REJECTED_INVALID_DERIVED_PRICE, REJECTED_REJECTED_NO_ATR_DATA and REJECTED_ZERO_SL; status writing and exception
  routing are A06's (D-44 P1), and A06 EV-07 records the double prefix. INTERPRETATION: a non-numeric strategy field
  would make `float()` raise `ValueError` or `TypeError` (L1780, L1814, L1877), which `_process_one` routes to its
  generic handler (L1233-1246, A06's); the schema types these fields as floats.
- **P01-S069** | FACT, HISTORICAL | FACT: the only callers are `_process_one` at L1028-1030 (the trigger, with
  `now_time=now.time()`) and L1098-1100 (the live LTP, same `now_time`); grep finds no other non-test caller;
  `continue_from_gate`, `continue_from_retest`, `admit_prepared` and `_build_v3_signal` do not call it. HISTORICAL: two
  comments elsewhere name it: `screening/entry_gate.py` L66 ("derived entry from _derive_prices", A07's) and
  `orders/shadow_tracker.py` L821 ("Mirrors signal_processor._derive_prices and _derive_target logic", A11's).
  Evidence: grep.
- **P01-S070** | INTERPRETATION | Non-finite trigger (A06 WA-07: "nan" and "inf" pass the receiver's price check):
  re-computation of the code as read: a NaN trigger gives a NaN entry that passes the `<= 0` test, no bounds comparison
  is true, and the function returns (NaN, NaN); an infinite trigger gives an infinite entry and stop, a NaN distance
  ratio, no bounds adjustment, and returns (inf, inf). Whether an earlier stage stops such a price is A07's to A10's
  (WA-07). Evidence: L1778-1895.
- **P01-S071** | FACT | Rejects and adjustments of `_derive_prices`:

| Check or event | Condition | Lines | Result |
|---|---|---|---|
| INVALID_DERIVED_PRICE | derived entry <= 0 | L1786-1798 | reject; status REJECTED_INVALID_DERIVED_PRICE |
| REJECTED_NO_ATR_DATA | `sl_method` ATR and `atr_fallback_mode` exactly "HALT" | L1802-1807 | reject; status REJECTED_REJECTED_NO_ATR_DATA |
| ATR fallback | `sl_method` ATR, any other mode | L1808-1811 | WARNING; FIXED_PCT |
| ZERO_SL | FIXED_PCT branch (direct or by fallback) with `sl_pct` <= 0 | L1825-1835 | reject; status REJECTED_ZERO_SL |
| INVALID_DERIVED_PRICE | `sl_method` neither FIXED_PCT nor ATR | L1840-1846 | reject; status REJECTED_INVALID_DERIVED_PRICE |
| `sl_min_pct` bound | distance ratio < `sl_min_pct` | L1852-1861 | WARNING; stop moved to the bound |
| `sl_max_pct` bound | distance ratio > `sl_max_pct` | L1862-1871 | WARNING; stop moved to the bound |
| gap buffer | buffer > 0, time given, 09:15 <= time <= 09:30 | L1877-1893 | INFO; stop widened by buffer/100 of its price |

## 3. `_derive_target` (`signals/signal_processor.py` L1901-1953)

- **P01-S072** | FACT, HISTORICAL | FACT: signature `_derive_target(self, entry: float, sl: float, strategy) -> float`
  (L1901); besides its arguments it reads only `self._atr_fallback_mode` and `self._tgt_min_pct`, set at construction
  (L224-225). HISTORICAL: the docstring: FIXED_PCT LONG `entry * (1 + tgt_pct)`, SHORT `entry * (1 - tgt_pct)`;
  "RISK_REWARD: sl_distance * ratio from entry"; "ATR: falls back to FIXED_PCT with WARNING" (L1902-1909); the module
  header lists "SPW5 -- _derive_target(): FIXED_PCT / RISK_REWARD / ATR fallback" and "SPW6 -- order_placer.place()
  receives tgt_price" (L33-34). FACT: the docstring does not mention the HALT mode, the unknown-method reject or the
  BL-16 guard. Evidence: the lines named.
- **P01-S073** | FACT | `direction = strategy.direction` and `tgt_method = strategy.tgt_method` (L1910-1911). For
  "ATR", `self._atr_fallback_mode == "HALT"` raises `_PipelineReject("REJECTED_NO_ATR_DATA", "tgt_method=ATR not
  implemented and atr_fallback_mode=HALT")` (L1913-1918); otherwise a WARNING "tgt_method=ATR not yet implemented;
  falling back to FIXED_PCT" is logged and the FIXED_PCT branch runs (L1919-1922). The formulas test `direction ==
  "LONG"` exactly; any other value takes the SHORT formula (L1926, L1933). Evidence: L1910-1936.
- **P01-S074** | FACT | FIXED_PCT: `tgt_pct = float(strategy.tgt_pct)`; LONG `entry * (1.0 + tgt_pct)`, otherwise
  `entry * (1.0 - tgt_pct)` (L1924-1929). RISK_REWARD: `sl_distance = abs(entry - sl)`, `ratio =
  float(strategy.tgt_risk_reward)`; LONG `entry + sl_distance * ratio`, otherwise `entry - sl_distance * ratio`
  (L1930-1936), the formula of `calc_tgt_price` (`orders/price_math.py` L113-116) written inline. `tgt_pct` is a
  decimal fraction and the ratio a plain multiple. The schema: `tgt_method` FIXED_PCT, RISK_REWARD or ATR
  (`strategies/schema.py` L36, L206-213); `tgt_pct` default 0.0, required above 0 only for FIXED_PCT, with no upper
  bound (L94, L322-326); `tgt_risk_reward` default 2.0, required above 0 (L95, L229-234). Evidence: the lines named.
- **P01-S075** | FACT, INTERPRETATION | FACT: any other method raises `_PipelineReject("UNKNOWN_TGT_METHOD", "Unknown
  tgt_method: ...")` (L1937-1941). INTERPRETATION: unreachable for a schema-valid strategy (`strategies/schema.py`
  L206-213).
- **P01-S076** | FACT, HISTORICAL | FACT: the BL-16 guard: `if entry > 0 and abs(tgt_price - entry) / entry <
  self._tgt_min_pct` raises `_PipelineReject("TGT_DISTANCE_TOO_SMALL", ...)`, whose reason gives the distance and the
  minimum to 5 decimals, the method, the entry and the target (L1945-1951). `self._tgt_min_pct = float(tgt_min_pct)`
  (L225), constructor default 0.003 (L178). The comparison is strict, so a distance exactly equal to the minimum passes.
  HISTORICAL: the comment: "guard against degenerate target (e.g. FIXED_PCT with tgt_pct=0.0 or RISK_REWARD with zero
  sl_distance) that would make tgt == entry" (L1943-1944). Evidence: the lines named.
- **P01-S077** | INTERPRETATION | The guard tests the size of the target distance only, not its side (L1945). For
  FIXED_PCT the schema keeps `tgt_pct` above 0, and for RISK_REWARD `abs()` and a positive ratio keep the target on the
  profit side; but an ATR strategy that falls back to FIXED_PCT with a negative `tgt_pct` (no field validator on
  `tgt_pct`; the cross-field rule covers FIXED_PCT only) would give a target on the loss side that passes the guard
  when its distance reaches `tgt_min_pct`, and a FIXED_PCT SHORT with `tgt_pct` of 1 or more would give a target of 0
  or less that passes (no upper bound on `tgt_pct`). At the committed files every strategy is RISK_REWARD with
  `tgt_pct` 0.0 (section 9), so these cases are latent. Evidence: L1924-1951; `strategies/schema.py` L94, L322-326.
- **P01-S078** | FACT | The function returns `tgt_price` (L1953) as an unrounded float. It raises only `_PipelineReject`,
  with check "REJECTED_NO_ATR_DATA" (L1915-1916), "UNKNOWN_TGT_METHOD" (L1938-1939) or "TGT_DISTANCE_TOO_SMALL"
  (L1946-1947); the handlers write REJECTED_REJECTED_NO_ATR_DATA, REJECTED_UNKNOWN_TGT_METHOD and
  REJECTED_TGT_DISTANCE_TOO_SMALL (L1201, L1662, L2598; A06's). Evidence: the lines named.
- **P01-S079** | INTERPRETATION | Re-computation of the code as read: for a NaN entry `entry > 0` is false, the guard is
  skipped and a NaN target is returned; for an infinite entry and stop the RISK_REWARD target is NaN (infinity minus
  infinity), the guard's comparison is false, and NaN is returned. Evidence: L1930-1953.
- **P01-S080** | FACT, INTERPRETATION | FACT: callers: `_admit_and_place` L1368, after the per-strategy cap, the
  direction rule, the risk approval and the reservation inside the portfolio lock (L1307-1344) and after the
  no-order-placer return (L1351-1363), before the alert (L1371-1380) and the placement (L1446-1460);
  `continue_from_retest` L2467, after sizing (L2454-2465) and before the in-flight increment (L2469-2472) and the
  reservation (L2474-2501); `_build_v3_signal` L1588, inside `try/except Exception`, which turns any exception into a
  `None` target (L1587-1590). `continue_from_gate` does not call it; it reads the stored target (L2097).
  INTERPRETATION: on the FCFS and enforce paths a target reject arises after a reservation exists, and the reject
  handlers release it (`_process_one` L1213-1217, with the reservation id synced at L1188-1191; `admit_prepared`
  L1673-1677), a routing that is A06's (D-44 P1); on the retest path the same reject arises before any reservation;
  on FCFS without an order placer no target is derived, because L1351-1363 return before L1368. Evidence: the lines
  named.
- **P01-S081** | HISTORICAL, INTERPRETATION | HISTORICAL: the retest docstring promises "a STRUCTURE SL below the
  reclaimed zone + an R:R-preserving TGT" (L2380-2381). INTERPRETATION: `_derive_target` receives the entry estimate
  and the structure stop (L2467), so a RISK_REWARD target is measured from the structure stop; for a FIXED_PCT strategy
  the retest target would be `entry_est * (1 + tgt_pct)` for a LONG, independent of the structure stop, so "R:R
  preserving" holds only for RISK_REWARD strategies (all committed files are RISK_REWARD, section 9). Evidence:
  L2380-2381, L2467, L1924-1936.
- **P01-S082** | FACT, HISTORICAL, INTERPRETATION | FACT: `_build_v3_signal` (L1578-1603) derives `live_tgt` with
  `_derive_target(entry_price, sl_price, strategy_obj)` on the entry and stop it is given (L1588) and passes
  `entry_price`, `live_sl_price`, `live_tgt_price` and `trigger_price` to `V3Signal` (L1594-1596). HISTORICAL: its
  docstring says it "Computes the LIVE target with the SAME derivation the admit path uses (a pure O(1) call — no
  divergence)" (L1584-1585). INTERPRETATION: on FCFS the V3 copy is derived at L1138 (after sizing) and the admitted
  target at L1368, from the same entry and stop, so they agree unless one derivation raises; on enforce the V3 copy is
  derived when the candidate is prepared and the admitted target when the worker admits it, from the same payload
  values. The V3 chain is A18's (interface only). Evidence: the lines named.

## 4. The live-quote re-anchor (`signals/signal_processor.py` L1081-1106; price basis only, A04 keeps `get_quote`)

- **P01-S083** | FACT | The block sits in `_process_one` after `_derive_prices` on the trigger (L1028-1030), the side
  mapping (L1034-1035) and the retest diverter (L1042-1056), and before sizing (L1111-1121). It runs only when `not
  strategy_obj.pullback_wait_enabled and self._quote_fn is not None` (L1082). `quote_fn` is a constructor argument
  (L190, stored at L234) that `main.py` L3616 sets to `broker_adapter.get_quote` (A01's wiring; A04's quote).
  Evidence: the lines named.
- **P01-S084** | FACT, HISTORICAL | FACT: `quotes = self._quote_fn([symbol])`, `q = quotes.get(symbol) if quotes else
  None`, `live_ltp = float(q.last_price) if q is not None else None`; any exception is caught and logged as a WARNING
  ("FIX-067 momentum fresh quote fetch error ..."), leaving `live_ltp` at `None` (L1083-1091). The retrieval and its
  contract are A04's (D-44 P1). HISTORICAL: the comment (D1) says `get_quote` takes a list and returns a dict of frozen
  `Quote` objects keyed by bare symbol, and that the earlier `_quote_fn(symbol)` call "was inert" and "silently fell
  back to stale in BOTH modes" (L1066-1070). Evidence: the lines named.
- **P01-S085** | FACT | When `live_ltp and live_ltp > 0`: an INFO log gives the stale and live prices and their
  difference to 2 decimals and says "re-anchoring entry/SL/TGT/sizing/reservation" (L1093-1097); then `entry_price,
  sl_price = self._derive_prices(live_ltp, strategy_obj, now_time=now.time())` (L1098-1100) and `_reanchored = True`
  (L1101). Otherwise a WARNING "FIX-067 momentum fresh quote unavailable for ... using stale webhook price" is logged and
  the trigger-derived entry and stop stay (L1102-1106). `_reanchored` is evidence only (comment L1078-1080; the field
  `_AdmitCtx.reanchored`, L117-120; copied at L1180). Evidence: the lines named.
- **P01-S086** | INTERPRETATION | The re-derivation applies every `_derive_prices` rule (offset, stop method, bounds, gap
  buffer) to the live price instead of the trigger. Its gap-window test uses the same `now` (taken at L910) as the
  first derivation, so the buffer decision is the same in both. Any reject that the second call could raise would
  already have been raised by the first for the same strategy, except INVALID_DERIVED_PRICE, which a positive live
  price and a schema-valid offset cannot reach. Evidence: L910, L1028-1030, L1098-1100, L1748-1895.
- **P01-S087** | FACT, HISTORICAL | (corrected at check) FACT: `trigger_price` is not changed: it still goes to the
  placer as `signal_trigger_price` (L1457), to the evidence record (L1435) and to the V3 build (L1141, used at L1596).
  For the allocator, the trigger is held only in the enforce payload (`AdmitPayload.trigger_price`, built at
  L1634-1638 when `with_payload=True`, L1154-1158); on shadow (L1164-1168, `with_payload=False`) `_build_candidate`
  receives the trigger but returns a `ScoredCandidate` with no price field (L1639-1644; `allocation/models.py`
  L45-55, `payload` None), and only `triggered_at` is used, as `triggered_epoch` (L1628-1631). HISTORICAL: the comment
  says the trigger "is preserved for FIX-128's slippage guard, which now sizes its tolerance off the fresh SL"
  (L1075-1077; the guard is A10's). Evidence: the lines named.
- **P01-S088** | FACT | The block has no bound on the difference between the live price and the trigger, no quote-age
  or timestamp test, and no repeat of any screening, hard-gate or circuit test (L1081-1106). Interface: A07 RP-09
  records that the circuit-proximity check is not repeated on the re-anchor quote, and Rama's statement of 24-Nov-2026
  (RS-25) that it was meant to be repeated on the fresh price (A07's record, unchanged). Evidence: L1081-1106; A07
  AUDIT, RP-09.
- **P01-S089** | INTERPRETATION | Re-computation of the test at L1092: a NaN live price is truthy but not above 0, so the
  stale basis is kept with the "unavailable" WARNING; an infinite live price passes and is re-derived (result as in
  P01-S070); a live price of 0 or less keeps the stale basis. Evidence: L1092-1106.
- **P01-S090** | FACT, HISTORICAL | FACT: the retest diverter receives the trigger-derived entry and stop
  (`entry_price=entry_price, sl_price=sl_price`, L1045-1046) before the re-anchor, and a diverted candidate returns at
  L1056 without reaching it. HISTORICAL: the comment says the diverter's "routing zone-check keeps its trigger-derived
  basis — unchanged" (L1071-1072). The diverter is A08's (interface). Evidence: L1042-1056, L1071-1072.
- **P01-S091** | FACT, HISTORICAL, INTERPRETATION | FACT: strategies with `pullback_wait_enabled` true skip the re-anchor
  (L1082). HISTORICAL: the comment: "Pullback strategies skip this (EntryGate already waits for current price)"
  (L1074-1075). FACT: no non-test code calls `EntryGate.add()` (grep finds only the docstring example
  `screening/entry_gate.py` L103), and the processor's own comment says "nothing calls EntryGate.add(), so only
  gate_state rows rehydrated at boot can reach it" (L2236-2238). INTERPRETATION: a passed signal of a pullback strategy
  is admitted through FCFS on the trigger-derived basis, with neither the gate's wait nor the re-anchor, as A07 EG-01
  records (A07's record, unchanged). Evidence: the lines named; grep.
- **P01-S092** | FACT, HISTORICAL, INTERPRETATION | (corrected at check) FACT: on FCFS the possibly re-anchored entry
  and stop go to the sizer (L1112-1121), the V3 build (L1138-1141), the enforce allocator candidate (L1154-1158) and
  `_admit_and_place` (L1182-1187), which uses them for the reservation (L1328-1331), the target (L1368), the alert
  (L1371-1380), the evidence record (L1436-1441), the placer (L1446-1460) and the S&R observer (L1550-1561). On shadow
  (L1164-1168) the entry and stop are passed to `_build_candidate`, but the returned candidate holds neither (no
  payload, L1632-1638; fields L1639-1644; `allocation/models.py` L45-55); it holds `margin_required` from the sizing
  (L1643), which was computed on them. HISTORICAL: the comment: "RE-ANCHOR the ENTIRE placement basis onto it — entry +
  SL here, and (downstream, because they all derive from these) target, sizing.qty, and reserved capital — so sized
  risk == actual risk and reserved capital == order value" (L1061-1065). INTERPRETATION: the code passes the same values
  to each consumer, as the comment says; whether sized risk equals the actual risk depends on the fill price (A10's).
  Evidence: the lines named.
- **P01-S093** | FACT | Committed values only: 10 of the 16 committed strategy files have `pullback_wait_enabled: false`
  (gap_fade_long, gap_fade_short, gap_go_long, gap_go_short, pb01_breakout_retest, positional_momentum_long,
  positional_sector_rotation, positional_swing_long, range_breakout_long, range_breakout_short), and of these
  pb01_breakout_retest has `enabled: false`; they take the re-anchor when a quote function is wired, the other six
  skip it. Production values: UNKNOWN / NOT ESTABLISHED. Evidence: `config/strategies/*.yaml` (lines in section 9).

## 5. Retest pricing (`signals/signal_processor.py` L2436-2467 and `_retest_entry_estimate` L2642-2661)

A09's use of A08's band and `retest_sl_buffer_pct` only; A08 keeps their meaning and production (D-41 P1); A08-29 is
not answered.

- **P01-S094** | FACT, HISTORICAL | HISTORICAL: the comment: "Structure SL on the far side of the confirmed zone; entry
  est = LTP. LONG : SL below band_low, break (reclaim) level = band_high. SHORT: SL above band_high, break (rejection)
  level = band_low." (L2432-2434). FACT: `is_long = parked.direction in ("LONG", "BUY")` (L2435; both words accepted,
  unlike the exact `== "LONG"` of `_derive_prices`); side "BUY" or "SELL" (L2436); LONG `structure_sl =
  parked.zone_band_low * (1.0 - self._retest_sl_buffer_pct / 100.0)` and `break_level = parked.zone_band_high`
  (L2437-2439); SHORT `structure_sl = parked.zone_band_high * (1.0 + self._retest_sl_buffer_pct / 100.0)` and
  `break_level = parked.zone_band_low` (L2440-2442); `entry_est = self._retest_entry_estimate(symbol, break_level)`
  (L2443); `tier = parked.tier` (L2444). The band values come from the parked candidate (A08's values). Evidence:
  L2432-2444.
- **P01-S095** | FACT | Unit and source of the buffer: it is divided by 100 (L2438, L2441), so it is used as a percent
  number (0.2 means 0.2 %), unlike the strategy fields, which are decimal fractions. Constructor default 0.2 (L188,
  comment "structure SL = band_low − this% (continue_from_retest)"), stored as a float without validation (L232);
  `main.py` L3610 passes `_sr_cfg.sl_buffer_pct` (A01's wiring), committed value 0.2 (`config/system_config.yaml`
  L540, comment "structure SL beyond the broken level by this % (LONG below band_low / SHORT above band_high)"). A08
  RT-32 records the band, the buffer and the MARKET type reaching this function (MATCH on A08's side, unchanged).
  Evidence: the lines named; A08 AUDIT, RT-32.
- **P01-S096** | FACT, HISTORICAL | FACT: a LONG is rejected when `entry_est <= structure_sl` and a SHORT when
  `entry_est >= structure_sl`, with `_PipelineReject("RETEST_BAD_STRUCTURE", "entry estimate ... vs structure SL ...
  (direction=...)")`, both prices to 2 decimals (L2447-2452); the handler writes REJECTED_RETEST_BAD_STRUCTURE (L2598;
  A06's). HISTORICAL: the comment: "Entry must sit on the profitable side of the structure SL." (L2446). Evidence:
  L2446-2452, L2598.
- **P01-S097** | FACT, INTERPRETATION | FACT: this path does not call `_derive_prices` (P01-S069) and reads neither
  `entry_method` nor `entry_offset_pct`; so no entry offset, no ZERO_SL test, no `sl_min_pct` or `sl_max_pct` bound, no
  gap buffer and no stop ATR rule applies (L2432-2467). INTERPRETATION: the stop distance is set by the band edge, the
  buffer and the live price alone; no minimum or maximum stop distance from the strategy applies (the sizer's own
  checks are part P02's). Evidence: L2432-2467; grep.
- **P01-S098** | FACT | Values on this path: the sizer receives `(entry_est, structure_sl)` (L2454-2459); the target is
  `_derive_target(entry_est, structure_sl, strategy_obj)` (L2467), before the in-flight increment (L2469-2472) and the
  reservation; the reservation price is `entry_est` (L2491-2493); the alert gets `entry_est`, `structure_sl` and the
  target (L2514-2517); the evidence record gets them as `entry_price_final`, `sl_price` and `tgt_price` (L2547-2548);
  the placer gets `entry_price=entry_est`, `sl_price=structure_sl`, `tgt_price`, `signal_trigger_price=
  parked.trigger_price`, `tgt_risk_reward` and `entry_order_type="MARKET"` (L2553-2562); the S&R observer gets the same
  three prices (L2588-2592). Evidence: the lines named.
- **P01-S099** | FACT, HISTORICAL | FACT: `_retest_entry_estimate(symbol, fallback)`: when a quote function is wired,
  `quotes = self._quote_fn([symbol])`, `q = quotes.get(symbol) if quotes else None`, `ltp = float(q.last_price) if q is
  not None else None`, and `if ltp and ltp > 0` it returns `float(ltp)` (L2644-2654); an exception is logged as a
  WARNING "retest entry estimate quote failed ..." (L2655-2656); otherwise it returns `float(fallback)` (L2657).
  HISTORICAL: the docstring: "Current LTP for MARKET-entry sizing/risk; fall back to the reclaim level." (L2643); the
  comment (D1) records that the earlier call "was inert (silently fell to the reclaim-level fallback, never the live
  LTP)" (L2646-2649). The lines L2659-2661 are the next section header. Evidence: L2642-2661.
- **P01-S100** | FACT, INTERPRETATION | (corrected at check) FACT: the fallback to the band edge is silent when the
  quote returns nothing; only an exception is logged (L2650-2657). INTERPRETATION: with the band edge as the estimate
  and the committed buffer of 0.2, a LONG passes the bad-structure test whenever `band_high > band_low * 0.998`, and a
  SHORT whenever `band_low < band_high * 1.002` (L2437-2452). These conditions hold for every band whose high is not
  below its low, and also for a band whose high lies up to 0.2 % below its low (for example low 100, high 99.9: LONG
  stop 99.8, estimate 99.9, passes); so, on the fallback, the reject cannot fire for any well-formed band with positive
  edges. Sizing, risk approval, reservation and target then use the band edge rather than a market price. Evidence:
  L2437-2452, L2650-2657.
- **P01-S101** | FACT, INTERPRETATION | FACT: the estimate is not the order price: the placer receives
  `entry_order_type="MARKET"` (L2561), the only non-test call that passes it; A08 RT-32 records that the limit-triple
  protocol then sends price 0.0 and type MARKET and that the CO protocol ignores the type (A10's; interface).
  INTERPRETATION: on this path the estimate drives sizing, risk approval, the reservation and the target, while the
  fill price is set by the market. Evidence: L2553-2562; A08 AUDIT, RT-32.
- **P01-S102** | FACT, HISTORICAL | HISTORICAL: the evidence comment says this path is "DORMANT today
  (wait_for_retest_enabled: false)" (L2539-2542), and the docstring says it is "Called from RetestMonitor's poll thread
  on CONFIRMED" (L2381-2382; the caller and sequencing are A08's and A06's). FACT: committed value
  `wait_for_retest_enabled: false` (`config/system_config.yaml` L529); production value: UNKNOWN / NOT ESTABLISHED.
  Evidence: the lines named.

## 6. Entry, stop and target on each admission path

Which values each path computes, re-computes or reads, and where they go. The paths' order, statuses, exception
routing and releases are A06's; the sizer is part P02's; the placer is A10's; the V3 build is A18's (interface only).

- **P01-S103** | FACT | (corrected at check: the shadow allocator row) The table below; every cell is a FACT at the lines
  given.

| Path | Entry | Stop | Target | Sizer receives | Reservation price | Alert receives | Placer (A10) receives | V3 build (A18) |
|---|---|---|---|---|---|---|---|---|
| FCFS: `_process_one` then `_admit_and_place` (allocator off, shadow, or enforce out of scope) | computed from the trigger by `_derive_prices` (L1028-1030); re-computed from the live price for strategies without pullback wait when a quote arrives (L1098-1100) | as entry (L1028-1030; L1098-1100) | computed by `_derive_target` from the possibly re-anchored entry and stop (L1368) | entry, stop, intent, tier, lot size (L1112-1121) | entry (L1328-1331) | entry, stop, target, quantity, direction, score (L1371-1380) | entry, stop, target, quantity, `signal_trigger_price`=trigger, `tgt_risk_reward`, sizing breakdown (L1446-1460) | entry, stop, own `_derive_target` result, trigger (L1138-1141, L1588-1596) |
| Shadow allocator copy (inside FCFS) | passed to `_build_candidate` but not held (L1164-1168) | passed to the builder but not held | not computed for the copy | not called again; only `margin_required` from the FCFS sizing is copied (L1643) | none (observe only) | none | none | as FCFS (the V3 hook L1136-1143 runs before the allocator hook) |
| Enforce: `_process_one` prepares, `admit_prepared` admits | computed and possibly re-anchored at prepare time, carried in the payload (L1154-1158, L1634-1638); not re-computed at admission (L1654-1660) | as entry | computed at admission by `_derive_target` from the payload values (L1368) | not called again: the prepare-time sizing is carried in the payload (L1112-1121, L1635) | payload entry (L1328-1331) | payload values (L1371-1380) | payload values; `signal_trigger_price`=payload trigger (L1446-1460) | built at prepare time, before the hand-off (L1136-1143, L1147-1160) |
| Gate: `continue_from_gate` | read from the stored entry (L2095) | read (L2096) | read (L2097) | stored entry and stop, the entry's tier (L2107-2117) | stored entry (L2158-2161) | stored values, score `None` (L2192-2201) | stored entry, stop, target, `release_ltp`, `signal_trigger_price`=stored trigger, `tgt_risk_reward` (L2251-2266) | none |
| Retest: `continue_from_retest` | live price, else the band edge (L2443, L2642-2657) | structure stop from the band and the buffer (L2437-2442) | `_derive_target(entry_est, structure_sl)` (L2467) | estimate and structure stop (L2454-2459) | estimate (L2491-2493) | estimate, structure stop, target, score `None` (L2514-2517) | estimate, structure stop, target, `signal_trigger_price`=parked trigger, `tgt_risk_reward`, `entry_order_type="MARKET"` (L2553-2562) | none |

  (corrected at check) The shadow row: the copy is the `ScoredCandidate` returned by `_build_candidate(...,
  with_payload=False)` (L1164-1168); it holds `signal_id`, `symbol`, `strategy_name`, `side`, `intent`, `score`, `tier`,
  `margin_required` (from the sizing, L1643), `sector` and `triggered_epoch`, and `payload` None; it holds no entry,
  stop or trigger and no sizing result (L1632-1644; `allocation/models.py` L45-55).

- **P01-S104** | FACT, INTERPRETATION, UNKNOWN / NOT ESTABLISHED | FACT: on enforce the candidate carries the entry, the
  stop, the sizing, the trigger and `now` from prepare time (`allocation/models.py` `AdmitPayload`, whose field comment
  says `now` is "now_ist() captured at PREPARE time"; built at L1634-1638), and `admit_prepared` passes them unchanged
  to `_admit_and_place` (L1654-1660). INTERPRETATION: the price basis and the quantity used at admission are those of
  prepare time; the target derived at admission equals the prepare-time value, since `_derive_target` reads only its
  arguments and two construction-time settings (P01-S072). UNKNOWN / NOT ESTABLISHED: how long a candidate waits
  between prepare and admission at runtime (A18's batch timing). Evidence: the lines named.
- **P01-S105** | FACT, HISTORICAL, INTERPRETATION | FACT: the gate path reads the three stored prices (L2095-2097) and
  calls neither `_derive_prices` nor `_derive_target`, so no offset, bound, ATR rule or `tgt_min_pct` guard is applied
  to them on this path; the stored rows are rehydrated from `gate_state` at boot (`screening/entry_gate.py` L209-216)
  and no code adds new ones (P01-S091). HISTORICAL: the `WatchEntry` field comment says "derived entry from
  _derive_prices" (`screening/entry_gate.py` L66). INTERPRETATION: whatever prices a rehydrated row holds are sized,
  reserved and placed as stored. A07 EG-24 (MATCH at the interface) records that the resume path re-derives no price
  (A07's record, unchanged); the stored prices are A07's interface (D-44 P1). Evidence: the lines named.
- **P01-S106** | FACT | `_build_v3_signal` is called only at L1138, inside `if self._v3_chain is not None` and a `try`
  that logs and ignores any error (L1136-1143); the constructor default is `v3_chain=None` (L196). So the V3 build sees
  only FCFS signals and enforce candidates at prepare time, never the gate or retest paths; its activation is A18's.
  Evidence: grep for `_build_v3_signal(`; L196, L1136-1143.
- **P01-S107** | FACT, INTERPRETATION | FACT: `_emit_signal_alert` computes display figures from the prices and
  quantity it receives: account risk `abs(entry - SL) * qty`, notional `entry * qty`, the stop distance in percent and
  the estimated target profit `abs(TGT - entry) * qty` (L522-528); it prints the entry with the fixed label "(LIMIT)"
  (L537). INTERPRETATION: the retest path's MARKET entry is also labelled "(LIMIT)". The alert content is A06's, and its
  delivery A14's (interface only). Evidence: L486-555.
- **P01-S108** | FACT | The P1_ACCEPT evidence record carries `trigger_price`, `entry_price_final`, `sl_price`,
  `tgt_price` and `reanchored` (L1427-1445, L2241-2250, L2543-2552); `reanchored` is True or False only on FCFS (copied
  at L1180) and `None` on enforce (default, L120), on the gate path (L2245) and on the retest path (L2547). The S&R
  observer receives the entry, stop and target after placement (L1550-1561, L2296-2307, L2588-2592). Both are
  observers (interface only). Evidence: the lines named.

## 7. The code effects behind A02's T-07, T-12 and A02-03 (D-44 P2)

Recorded as A09-side code facts beside A02's readings, not as a confirmation of them. A06-09 (who confirms A02's
effect readings) stays OPEN; T-07, T-12 and A02-03 keep their IDs, owners, classifications and treatments.

### 7.1 T-07 (the `*_pct` unit convention; `sl_gap_buffer_pct`)

- **P01-S109** | FACT | On FCFS one instant, `now = now_ist()` (L910), feeds the global window test
  `self._mw.is_entry_allowed(now)` (L911), the per-strategy window test (L977) and, as `now.time()`, the gap-window
  test of both derivations (L1029, L1099). `is_entry_allowed` returns `entry_start <= t < entry_end` on a trading day
  (`core/market_windows.py` L143-150), with `entry_start` built from `trading_hours.entry_start` (`main.py`
  L2320-2322); `is_entry_allowed_for_strategy` also requires the strategy's `entry_start_time` to `entry_end_time`
  window (`core/market_windows.py` L152-175). So the buffer can act only at an instant inside both windows and between
  09:15 and 09:30 inclusive. (A01's functions; interface.) Evidence: the lines named.
- **P01-S110** | INTERPRETATION | Committed values: `trading_hours.entry_start: "10:00"` (`config/system_config.yaml`
  L28) and every strategy's `entry_start_time` "09:25" (A02 T-11). No instant is both at or after 10:00 and at or
  before 09:30, so at the committed values the buffer cannot act on FCFS; production values: UNKNOWN / NOT
  ESTABLISHED. A02 T-07's own INTERPRETATION, unchanged, says that "at the baseline file values it may never act"; this statement is an A09-side code reading only, not a confirmation of T-07 (D-44 P2). Evidence: P01-S109; `config/system_config.yaml` L28.
- **P01-S111** | FACT, INTERPRETATION | FACT: the field is used as a percent number (`/ 100.0`, L1883), multiplied onto
  the stop price (L1885-1888), applied after the bounds and not bounded again (P01-S063 to P01-S065). Committed
  `sl_gap_buffer_pct: 0.3` in gap_fade_long (L26), gap_fade_short (L25), gap_go_long (L26) and gap_go_short (L26); the
  other 12 files omit it and the schema default 0.0 applies (`strategies/schema.py` L90); no schema validator covers
  the field (the field validators L143-296 do not name it). INTERPRETATION: at 0.3 the code applies 0.3 %, as the
  files' own comments say (A02 T-07); a value written as a decimal fraction (0.003) would apply 0.003 % without an
  error; a negative value acts as 0 (`gap_buffer > 0.0` is false). Evidence: the lines named.
- **P01-S112** | FACT | No other A09-side derivation applies the buffer: the gate path derives nothing (P01-S105), the
  retest path's structure stop does not use it (P01-S097), the V3 build reuses the derived stop (P01-S082), and the
  shadow tracker's own derivation (A11's) has no buffer step (`orders/shadow_tracker.py` L813-861). Evidence: the
  lines named.

### 7.2 T-12 (ATR methods accepted by the schema)

- **P01-S113** | FACT, INTERPRETATION | FACT: stop ATR: HALT rejects with REJECTED_NO_ATR_DATA (L1802-1807); any other
  mode falls back to FIXED_PCT (L1808-1811), after which `sl_pct <= 0` rejects with ZERO_SL (L1825-1835). Target ATR:
  HALT rejects (L1913-1918); any other mode falls back to FIXED_PCT (L1919-1922), after which `tgt_pct` 0.0 makes the
  target equal the entry and the guard rejects with TGT_DISTANCE_TOO_SMALL (L1945-1951; committed `tgt_min_pct`
  0.003). The HALT reject's status is written "REJECTED_" plus "REJECTED_NO_ATR_DATA", that is
  REJECTED_REJECTED_NO_ATR_DATA (L1201, L1662, L2598). INTERPRETATION: the `signals.status` CHECK accepts any status
  matching `GLOB 'REJECTED*'` (`core/schema.sql` L60-66; A03's), so the CHECK does not refuse that write. A06 EV-07
  records the double prefix (A06's record, unchanged). Evidence: the lines named.
- **P01-S114** | FACT | `atr_fallback_mode`: the loader field is `Literal["WARN", "HALT"]` with default "WARN"
  (`core/config_loader.py` L568-572); `main.py` L3593 passes `sp_cfg.atr_fallback_mode`; the constructor default is
  "WARN" (L177) and the value is stored as given (L224); it is read at L1803 and L1914. Committed: the key is absent
  from `config/system_config.yaml` (grep: no match; the `signal_processor` block is L344-353), so the code-effective
  value with the committed file is the loader default "WARN"; production value: UNKNOWN / NOT ESTABLISHED. Evidence:
  the lines named; grep.
- **P01-S115** | FACT | `sl_atr_multiplier` and `tgt_atr_multiplier` are not read by the A09-side derivation (grep: no
  `atr_multiplier` in `signals/signal_processor.py`); schema defaults 1.5 and 2.5, each required above 0
  (`strategies/schema.py` L87, L96, L222-227); committed 2.0 and 3.0 in the three positional files (L23 and L30 of
  each). Evidence: grep; the lines named.
- **P01-S116** | INTERPRETATION | Code effect with WARN: an ATR-stop strategy with `sl_pct` 0.0 is always rejected
  ZERO_SL before any sizing or target; one with a positive `sl_pct` gets a bounded fixed-percentage stop; an
  ATR-target strategy with `tgt_pct` 0.0 is rejected TGT_DISTANCE_TOO_SMALL, on FCFS and enforce after the reservation
  (P01-S080) and on the retest path before it; in `_build_v3_signal` any such reject becomes a `None` target
  (L1587-1590). No committed file uses ATR (all FIXED_PCT and RISK_REWARD, section 9), so these routes are latent at
  the committed files. Evidence: P01-S058, P01-S059, P01-S073 to P01-S080.

### 7.3 A02-03 (S6's ATR methods for the three positional strategies; OPEN for Rama)

- **P01-S117** | FACT, INTERPRETATION | FACT: the three positional files commit `intent: "DELIVERY"`, `entry_method:
  "LIMIT"` with `entry_offset_pct: 0.002`, `sl_method: "FIXED_PCT"` with `sl_pct: 0.02` and bounds 0.005 to 0.08,
  `tgt_method: "RISK_REWARD"` with `tgt_risk_reward: 1.5` and `tgt_pct: 0.0`, `pullback_wait_enabled: false`, ATR
  multipliers 2.0 and 3.0, and no `sl_gap_buffer_pct` (section 9). INTERPRETATION (code effect at those values): a LONG
  entry is the trigger times 0.998, or the live price times 0.998 after the re-anchor; the stop is the entry times
  0.98 (2 % lies inside 0.5 % to 8 %, so no adjustment); the target is the entry plus 1.5 times 0.02 times the entry,
  that is the entry times 1.03; the ATR multipliers are unused; at the fill A10 recomputes the target with
  `calc_tgt_price` and ratio 1.5 (P01-S124). Whether ATR remains intended is A02-03's question, OPEN for Rama; this
  part records the code effect only, and A02-03's new-system input stays A02's record (A02 RECONCILED TOPIC RECORD,
  section 18.1). Evidence: `config/strategies/positional_momentum_long.yaml`, `positional_sector_rotation.yaml`,
  `positional_swing_long.yaml` L9-L36; `signals/signal_processor.py` L1778-1871, L1930-1936.

## 8. Tick rounding on A09's side, and the two target formulas

### 8.1 Tick rounding

- **P01-S118** | FACT, INTERPRETATION | FACT: the A09-side values are unrounded: `_derive_prices`, `_derive_target`,
  the re-anchor, the structure stop and the entry estimate contain no rounding (P01-S067; L2437-2443, L2642-2657).
  INTERPRETATION (re-computation): LONG trigger 100, offset 0.001, `sl_pct` 0.01, ratio 1.5 give entry 99.9, stop
  98.90100000000001 and target 101.3985 (SHORT: 100.1, 101.101 and 98.59849999999999); on a 0.05 tick this entry
  happens to be a multiple, the stop and the target are not. Evidence: the lines named.
- **P01-S119** | FACT | These unrounded values go to the sizer, the reservation, the alert (which formats them to 2
  decimals for display only, L537-539), the evidence record and the placer (section 6). Evidence: section 6.
- **P01-S120** | FACT | (corrected at check) Downstream rounding (interface): the placer's comment says entry, SL and
  TGT tick-snapping "moved to the SINGLE adapter chokepoint" and that `order_placer._round_to_tick` "is removed"
  (`orders/order_placer.py` L928-931, A10's). The adapter snaps every `place_order` (`broker/zerodha_adapter.py`
  L564-569, calling `_snap_order_to_tick` L1409-1463: for an "SL" order the limit rounds down for SELL and up for any
  other side, and the trigger to nearest; for any other order the price and the trigger round to nearest) and every
  `modify_order` that carries a symbol (L1105-1114, nearest), with the tick from `_resolve_tick` (L1383-1407; the
  `DEFAULT_TICK` fallback with one WARNING per symbol). Its rounding helpers are `broker/slippage_engine.py` L147-186
  (`_round_down_to_tick`, `_round_nearest_to_tick`, `_round_up_to_tick`, imported by the adapter at
  `broker/zerodha_adapter.py` L115-120), not `round_to_tick`. A04 records the chokepoint and the fallback (OA-36,
  OA-37) and the two rounding families (CG-12); A04's records, unchanged. Evidence: the lines named.
- **P01-S121** | FACT, INTERPRETATION | FACT: inside `orders/price_math.py`, `marketable_limit_price` rounds down for
  SELL and up for BUY; `calc_sl_limit_price` and `calc_gtt_limit_price` round their limits in the same directions;
  `clamp_exit_into_band` rounds only the band edges (upper down, lower up; P01-S045); `calc_sl_price`, `calc_tgt_price`
  and `tier_slippage_tolerance_rs` do not round. Callers that round a trigger to nearest before computing its limit:
  `orders/breakeven_manager.py` L280, `orders/structure_exit_manager.py` L529, `orders/cnc_gtt.py` L115-116; callers
  that compute the limit from an unrounded trigger and leave the trigger to the adapter: `orders/order_protocol_limit.py`
  L375-379 and `orders/order_reconciler.py` L3297, L3314. INTERPRETATION: in the second group the distance between the
  snapped trigger and the limit can differ slightly from the configured offset. Evidence: the lines named.
- **P01-S122** | INTERPRETATION | (corrected at check) On FCFS and enforce a LIMIT entry order is submitted at the
  derived entry and snapped to nearest by the adapter (P01-S120; `orders/order_protocol_limit.py` L210, L215-216;
  adapter L1448-1450), so the order price can differ from the entry used for sizing, the reservation and the target by
  up to half a tick. On the gate path the placer first moves the stored entry towards `release_ltp` (FIX-025:
  `min(entry + buffer, release_ltp)` for BUY, `max(entry - buffer, release_ltp)` for SELL, `orders/order_placer.py`
  L905-926; `release_ltp` is passed only at `signals/signal_processor.py` L2262, default `None` at
  `orders/order_placer.py` L884), so there the order price can differ from the reserved entry by more than half a tick
  (A10's code; interface). The retest entry is a MARKET order (P01-S101). Evidence: P01-S118, P01-S120.

### 8.2 The two target formulas

- **P01-S123** | FACT | Formula A, at signal time: `_derive_target`, with the method switch FIXED_PCT, RISK_REWARD or
  ATR fallback, the `tgt_min_pct` guard and a `_PipelineReject` on failure (P01-S072 to P01-S078). Its bases: the
  derived, possibly re-anchored entry and stop on FCFS and enforce (L1368); the entry estimate and the structure stop
  on the retest path (L2467); the V3 copy (L1588). The gate path uses a stored target instead (L2097). Evidence: the
  lines named.
- **P01-S124** | FACT, HISTORICAL, INTERPRETATION | FACT: Formula B, at fill time and on retries: `calc_tgt_price` in
  A10. At an entry fill: `calc_tgt_price(direction, entry_price=avg_fill_price, sl_price=fill_entry.sl_price,
  rr_ratio=self._resolve_fill_rr(fill_entry.tgt_risk_reward, ...))` (`orders/order_placer.py` L2872-2879 limit triple,
  L3166-3173 CO, L3565-3572 exit retry); in the TGT retry, with the trade row's `entry_actual_price`, `sl_initial` and
  `tgt_risk_reward_applied` (L2706-2722), falling back to `tgt_initial` (L2723-2724). The fill entry's `sl_price`,
  `tgt_price` and `tgt_risk_reward` are set from `place()`'s arguments (L1601-1606); the processor passes the
  strategy's `tgt_risk_reward` (L1459, L2265, L2560; `getattr` default `None`). `_resolve_fill_rr` returns that ratio
  when positive, else the constructor's `_rr_ratio` with a WARNING (L4153-4178); `rr_ratio` defaults to 2.0 (L571,
  L616). INTERPRETATION: `main.py` constructs `OrderPlacer` without an `rr_ratio` argument (L3061-3087), so the
  fallback is 2.0. HISTORICAL: "FIX-013: Recalculate TGT from actual fill price to preserve R:R. SL stays anchored to
  original strategy level." (L2870-2871; the CO variant L3164-3165). FACT: Formula B has no method switch and no
  minimum-distance guard (P01-S022). A10 owns these calls and their sequence (D-44 P5). Evidence: the lines named.
- **P01-S125** | FACT | `_compute_tgt` (`orders/order_placer.py` L4387-4389) is `calc_tgt_price(side, entry_price,
  sl_price, self._rr_ratio)`, used only when `place()` receives `tgt_price` `None` (L933-935); the processor passes a
  target on all three paths (L1456, L2261, L2558), the gate path's being the stored value (L2097), so `_compute_tgt` is
  not reached from them. Evidence: the lines named.
- **P01-S126** | INTERPRETATION | Differences between A and B: (a) for a FIXED_PCT strategy A gives `entry * (1 +
  tgt_pct)` (LONG) while B gives `fill + abs(fill - SL) * tgt_risk_reward`; every strategy carries a `tgt_risk_reward`
  (schema default 2.0, required above 0, `strategies/schema.py` L95, L229-234), so a FIXED_PCT strategy's fill-time
  target follows a ratio that its target method does not use; (b) for RISK_REWARD (all 16 committed files, ratio 1.5)
  both use the same formula and ratio on different bases, A on the derived entry and B on the actual fill with the
  same stop, so for a LONG with both above the stop B minus A equals (fill minus derived entry) times (1 + ratio), 2.5
  times the entry difference at 1.5; (c) the `tgt_min_pct` guard applies to A only; (d) for an ATR target under WARN, A
  uses the FIXED_PCT fallback while B uses RISK_REWARD. A10 logs the difference between its fill-time target and the
  signal-time target (`orders/order_placer.py` L2880-2881 and the INFO log that follows). Evidence: P01-S074, P01-S076,
  P01-S124.
- **P01-S127** | FACT, HISTORICAL, INTERPRETATION | FACT: the shadow tracker (A11) holds a third derivation,
  `_derive_sl_tgt_from_strategy` (`orders/shadow_tracker.py` L813-861): it maps ATR to FIXED_PCT without a HALT mode,
  has no ZERO_SL reject, no gap buffer and no `tgt_min_pct` guard, uses `sl = entry_price` for an unknown stop method
  and twice the stop distance for an unknown target method (L824-859). HISTORICAL: its docstring says it "Mirrors
  signal_processor._derive_prices and _derive_target logic" (L821-822). FACT: it runs only when the tracker holds
  `strategies` (L666-668; the inning-1 recalculation likewise, L327), and `main.py` L2946-2958 constructs the tracker
  without them (A02 T-14's A11 row records the same). INTERPRETATION: under the committed wiring this derivation and
  the tracker's `calc_tgt_price` call at L330 are not reached. A11's. Evidence: the lines named.
- **P01-S128** | FACT, INTERPRETATION | FACT: against the module docstring's "Single source of truth for SL and target
  price calculations" (P01-S003): the signal-time derivation writes its own FIXED_PCT stop and FIXED_PCT and
  RISK_REWARD targets inline (`signals/signal_processor.py` L1836-1839, L1924-1936); the shadow tracker writes its
  FIXED_PCT target inline (`orders/shadow_tracker.py` L848-853); the kill switch has its own marketable-exit formula
  (P01-S028). INTERPRETATION: the single-source claim holds for `calc_tgt_price`'s callers in A10 and A11 and for
  `calc_sl_price`'s single caller, not for the signal-time prices that size, reserve and place the trade. Evidence:
  the lines named.

## 9. Configuration keys read by this part

Committed values are the file text at the baseline; production values are UNKNOWN / NOT ESTABLISHED throughout.

### 9.1 Strategy fields (A02's schema `strategies/schema.py`; files `config/strategies/*.yaml`)

- **P01-S129** | FACT | The strategy fields read by the A09-side derivation:

| Field | Where read (`signals/signal_processor.py`) | Schema default | Schema validation | Committed values (16 files) |
|---|---|---|---|---|
| `direction` | L1775, L1910; FCFS side L1034-1035; gate L2098 (stored); retest L2435 (parked) | none (required, L58) | LONG or SHORT (L24, L143-150) | LONG 10, SHORT 6 |
| `entry_method` | L1779 | none (required, L81) | MARKET or LIMIT (L34, L188-195) | LIMIT 16 |
| `entry_offset_pct` | L1780 (`float()`) | 0.0 (L82) | 0 <= x < 1 (L244-249) | 0.001 in 13; 0.002 in the 3 positional |
| `sl_method` | L1801 | none (required, L85) | FIXED_PCT or ATR (L35, L197-204) | FIXED_PCT 16 |
| `sl_pct` | L1814 (`float()`) | 0.0 (L86) | for FIXED_PCT: above 0 and within the bounds (L303-312) | 0.008 in 2, 0.01 in 7, 0.012 in 2, 0.015 in 2, 0.02 in 3 |
| `sl_min_pct` | L1852, L1857 | 0.003 (L88) | 0 < x < 1 (L215-220); at most `sl_max_pct` (L315-319) | 0.003 in 13; 0.005 in 3 |
| `sl_max_pct` | L1862, L1867 | 0.05 (L89) | as `sl_min_pct` | 0.05 in 13; 0.08 in 3 |
| `sl_gap_buffer_pct` | L1877 (`getattr(..., 0.0)`, `float()`) | 0.0 (L90) | none | 0.3 in 4 (gap_fade and gap_go); omitted in 12 |
| `tgt_method` | L1911 | none (required, L93) | FIXED_PCT, RISK_REWARD or ATR (L36, L206-213) | RISK_REWARD 16 |
| `tgt_pct` | L1925 (`float()`) | 0.0 (L94) | above 0 only for FIXED_PCT (L322-326); no upper bound | 0.0 in 16 |
| `tgt_risk_reward` | L1932 (`float()`); passed to the placer L1459, L2265, L2560 (`getattr(..., None)`) | 2.0 (L95) | above 0 (L229-234) | 1.5 in 16 |
| `pullback_wait_enabled` | L1082 | none (required, L111) | boolean type | true in 6; false in 10 |
| `sl_atr_multiplier`, `tgt_atr_multiplier` | not read (grep) | 1.5 and 2.5 (L87, L96) | above 0 (L222-227) | 1.5 and 2.5 in 13; 2.0 and 3.0 in the 3 positional |
| `name` | L1830, L1890 (message text only) | none (required, L53) | none here | one per file |

- **P01-S130** | FACT | Committed values per file (lines from the `direction` line to the `pullback_wait_enabled` line):

| File | Lines | Direction | Enabled | Offset | `sl_pct` | Bounds | Gap buffer | Pullback wait |
|---|---|---|---|---|---|---|---|---|
| first_pullback_long | L8-L35 | LONG | true | 0.001 | 0.015 | 0.003-0.05 | omitted | true |
| first_pullback_short | L8-L35 | SHORT | true | 0.001 | 0.015 | 0.003-0.05 | omitted | true |
| gap_fade_long | L9-L37 | LONG | true | 0.001 | 0.01 | 0.003-0.05 | 0.3 (L26) | false |
| gap_fade_short | L8-L36 | SHORT | true | 0.001 | 0.01 | 0.003-0.05 | 0.3 (L25) | false |
| gap_go_long | L9-L37 | LONG | true | 0.001 | 0.012 | 0.003-0.05 | 0.3 (L26) | false |
| gap_go_short | L9-L37 | SHORT | true | 0.001 | 0.012 | 0.003-0.05 | 0.3 (L26) | false |
| open_high_breakdown_short | L9-L36 | SHORT | true | 0.001 | 0.01 | 0.003-0.05 | omitted | true |
| open_low_breakout_long | L8-L35 | LONG | true | 0.001 | 0.01 | 0.003-0.05 | omitted | true |
| pb01_breakout_retest | L28-L55 | LONG | false | 0.001 | 0.01 | 0.003-0.05 | omitted | false |
| positional_momentum_long | L9-L36 | LONG | true | 0.002 | 0.02 | 0.005-0.08 | omitted | false |
| positional_sector_rotation | L9-L36 | LONG | true | 0.002 | 0.02 | 0.005-0.08 | omitted | false |
| positional_swing_long | L9-L36 | LONG | true | 0.002 | 0.02 | 0.005-0.08 | omitted | false |
| range_breakout_long | L9-L36 | LONG | true | 0.001 | 0.01 | 0.003-0.05 | omitted | false |
| range_breakout_short | L8-L35 | SHORT | true | 0.001 | 0.01 | 0.003-0.05 | omitted | false |
| vwap_bounce_long | L8-L35 | LONG | true | 0.001 | 0.008 | 0.003-0.05 | omitted | true |
| vwap_rejection_short | L8-L35 | SHORT | true | 0.001 | 0.008 | 0.003-0.05 | omitted | true |

  Every file commits `entry_method: "LIMIT"`, `sl_method: "FIXED_PCT"`, `tgt_method: "RISK_REWARD"`, `tgt_pct: 0.0` and
  `tgt_risk_reward: 1.5`; the three positional files commit `intent: "DELIVERY"`, the others `"INTRADAY"`. Evidence:
  the files at the lines named.
- **P01-S131** | INTERPRETATION | At the committed files: every entry is a LIMIT offset of 0.1 % or 0.2 % from its
  basis; no strategy reaches an ATR branch; every `sl_pct` lies strictly inside its bounds, so the bounds do not act
  (P01-S062); `tgt_pct` is unused because every target is RISK_REWARD; the gap buffer is set in four files but cannot
  act at the committed entry windows (P01-S110). Evidence: P01-S129, P01-S130.

### 9.2 System keys and fixed values

- **P01-S132** | FACT | The system keys and fixed values used by this part:

| Key or value | Read at | Loader default and validation (`core/config_loader.py`) | Constructor default | Committed value (`config/system_config.yaml`) |
|---|---|---|---|---|
| `signal_processor.atr_fallback_mode` | `main.py` L3593; stored L224; read L1803, L1914 | "WARN"; `Literal["WARN", "HALT"]` (L568-572) | "WARN" (L177) | absent (block L344-353), so the loader default applies |
| `signal_processor.tgt_min_pct` | `main.py` L3594; stored L225; read L1945 | 0.003; 0 < x < 1 (L573-575, L609-614) | 0.003 (L178) | 0.003 (L348) |
| `sr_detector.sl_buffer_pct`, passed as `retest_sl_buffer_pct` | `main.py` L3610; stored L232; read L2438, L2441 | 0.2 (L1211, class `SRDetectorConfig` L1153) | 0.2 (L188) | 0.2 (L540) |
| `trading_hours.entry_start` (interface for T-07) | `main.py` L2321 into `MarketWindows` | (A01's and A02's) | 09:30 in `core/market_windows.py` L23, L52 | "10:00" (L28) |
| gap window 09:15 to 09:30 | L1745-1746, L1881 | none: fixed in the code | — | — |
| re-anchor switch | `pullback_wait_enabled` (L1082) and the `quote_fn` wiring (`main.py` L3616) | none | `quote_fn=None` (L190) | — |

- **P01-S133** | FACT | Naming: the loader class `SRDetectorConfig` also has a field `retest_sl_buffer_pct` (default 0.3,
  `core/config_loader.py` L1182; absent from `config/system_config.yaml`, grep), which feeds the V1 proposal
  (`sr_detector/zone_builder.py` L74, `sr_detector/flags.py` L42, L180, L185), while the processor's parameter of the
  same name receives `sl_buffer_pct` (`main.py` L3610). A08 RT-32 and A02 K-22 record this overlap and A08-AP-44 the
  three buffer keys; A08-29 (one shared stop buffer) stays OPEN and is not answered here (A08's and A02's records,
  unchanged). Evidence: the lines named; grep.

### 9.3 Keys and constants around `orders/price_math.py` (the helpers read no configuration; interface)

- **P01-S134** | FACT | Keys whose values reach the helpers through callers, and the constants used instead:

| Key | Loader default and validation | Committed | Wired into a helper's caller | Constant used instead |
|---|---|---|---|---|
| `capital.sl_limit_offset_pct` | 0.005; 0 <= x < 0.10 (L346, L357-363) | 0.005 (L204) | `main.py` L3021 (limit protocol), L3030 (GTT target leg), L3829-3830 (structure exit; `getattr` default 0.005) | `DEFAULT_SL_LIMIT_OFFSET_PCT` at `orders/order_reconciler.py` L3297, L3314; the default of `orders/breakeven_manager.py` L80 (class not constructed) |
| `capital.gtt_sl_limit_offset_pct` | 0.03; 0 < x < 0.20 (L350, L365-372) | 0.03 (L205) | `main.py` L3029 (GTT stop leg) | none |
| `capital.emergency_exit_buffer_pct` | 0.01; 0 <= x < 0.10 (L351, L374-380) | 0.01 (L206) | `main.py` L3084 (order placer); L2250 (kill switch, which uses its own formula, P01-S028) | `EMERGENCY_EXIT_BUFFER_PCT` at `orders/eod_squareoff.py` L1543, `orders/order_reconciler.py` L2324, `orders/structure_exit_manager.py` L438 and `scripts/t2_cnc_gtt_realtest.py` L275; the default of `orders/sl_breach_monitor.py` L51 (class not constructed) |

  Evidence: `core/config_loader.py`, `config/system_config.yaml` and `main.py` at the lines named.
- **P01-S135** | FACT | No configuration key exists for `DEFAULT_TICK`, `DEFAULT_CIRCUIT_MARGIN_PCT`, the gap window
  or the re-anchor (grep). `position_sizing.min_tick_size: 0.05` (`config/system_config.yaml` L229, block
  `position_sizing` L219) belongs to the sizer (part P02) and has a different purpose (A04 CG-12). Evidence: grep;
  `config/system_config.yaml` L219, L229.
- **P01-S136** | UNKNOWN / NOT ESTABLISHED | The production-effective values of every key in this section (strategy
  fields, `atr_fallback_mode`, `tgt_min_pct`, `sr_detector.sl_buffer_pct`, `trading_hours.entry_start` and the capital
  keys): no runtime configuration snapshot is examined in this part. Evidence: the committed and code values of
  P01-S129 to P01-S135 are file text only.

## 10. Inherited items (A09 side only)

Each item keeps its ID, owners, classification, treatment and status as its own record states them; this part records
A09-side facts only and reclassifies nothing.

| Inherited item | Its record, as written (unchanged) | A09-side statements |
|---|---|---|
| A01 C36d | ISSUE (minor; a design coupling); owner A01 wiring, with A04, A14 and A09 for the attributes | P01-S035, P01-S137 |
| A04 OA-36 | MATCH; owner A04 | P01-S004, P01-S005, P01-S120, P01-S138 |
| A04 CG-12 | ISSUE (minor); owners A04, A09 (`orders/price_math.py`), A10, A11, A12 | P01-S009 to P01-S014, P01-S120, P01-S121, P01-S139 |
| A05 XC-04 | ISSUE (minor), with a MATCH part; owners A05, A04, A06, A09 (`DEFAULT_TICK`), A10 to A13, A19 | P01-S004 to P01-S006, P01-S140 |
| A06 WA-07 | ISSUE, with MATCH parts; owners A06, A03, A07 to A10 (later use of the price), A05 | P01-S011, P01-S017, P01-S026, P01-S049, P01-S057, P01-S070, P01-S079, P01-S089, P01-S141 |
| A07 HG-06 | ISSUE (minor, latent), with MATCH parts; owner A07, with A02 and A18 | P01-S019, P01-S142 |
| A07 HG-07 | ISSUE (minor), with a MATCH part; owner A07, with A18 | P01-S074, P01-S124, P01-S143 |
| A07 HG-28 | MATCH; owner A07, with A09 for the margin | P01-S036, P01-S038, P01-S044, P01-S144 |
| A07 RP-09 | ISSUE (two ISSUE parts); owners A07; A09 (`_derive_prices`, the margin); A06 and A09 (the re-anchor); A10 | P01-S057, P01-S083 to P01-S093, P01-S145 |
| A07 RP-16 | MATCH; owners A07, A09 (the constant), A10 | P01-S036, P01-S037, P01-S051, P01-S146 |
| A07 RP-18 | MATCH; owners A07, A09 | P01-S054, P01-S147 |
| A07 EG-24 | MATCH at the interface; owners A06, A07, A09, A10 | P01-S103, P01-S105, P01-S148 |
| A08 RT-32 | MATCH (A08's side); owner A08, with A06, A09 and A10 at the interface | P01-S094 to P01-S102, P01-S133, P01-S149 |

- **P01-S137** | FACT, INTERPRETATION | A01 C36d: of the four private members it names, two touch this part's
  interface. `broker_adapter._resolve_tick`, passed by `main.py` L3034 as `tick_fn` to `CncGttPlacer`, supplies through
  `_safe_tick` (`orders/cnc_gtt.py` L229-234) the tick for `round_to_tick` and `calc_gtt_limit_price` (L114-118;
  P01-S035). `getattr(risk_engine, "_max_open", 5)` (`main.py` L3639) reads `capital/risk_engine.py` L194
  (`self._max_open = max_open_positions`); the risk engine is part P03's, so this part records only the pointer.
  INTERPRETATION: `_resolve_tick` always returns a positive tick (`broker/zerodha_adapter.py` L1391-1407; A04 OA-36),
  so the GTT legs' rounding never takes `round_to_tick`'s `tick <= 0` branch. Evidence: the lines named.
- **P01-S138** | FACT, INTERPRETATION | A04 OA-36: `DEFAULT_TICK` (0.05, `orders/price_math.py` L27) is the value that
  `_resolve_tick` returns as its fallback (`broker/zerodha_adapter.py` L121, L1397-1406), and the default tick of five
  helpers here (P01-S005). INTERPRETATION: the constant's comment and the adapter agree that it is a fallback, while
  some callers use it without a cache lookup (P01-S006). Evidence: the lines named.
- **P01-S139** | FACT | A04 CG-12: this part's side is `round_to_tick` (P01-S009 to P01-S014): the `tick <= 0`
  branch, the three modes with nearest as the catch-all, the Decimal arithmetic, and its callers inside this file and in
  `orders/breakeven_manager.py`, `orders/cnc_gtt.py` and `orders/structure_exit_manager.py`; and the 0.05 constant
  (P01-S004). The adapter's snap uses the slippage module's helpers, not `round_to_tick` (P01-S120). CG-12's
  interpretation that no difference between the two families is reachable at the baseline stays A04's. Evidence: the
  statements named.
- **P01-S140** | FACT | A05 XC-04: `DEFAULT_TICK` (L27) is the shared constant XC-04 assigns to A09; this part lists its
  importers (section 1.14) and the calls that use 0.05 without a lookup (P01-S006). Evidence: the statements named.
- **P01-S141** | INTERPRETATION | A06 WA-07: no A09-side function refuses a non-finite price: `_derive_prices` returns
  (NaN, NaN) or (inf, inf) (P01-S070); `_derive_target` returns NaN (P01-S079); the re-anchor keeps the stale basis for
  a NaN live price and re-derives an infinite one (P01-S089); `round_to_tick` returns NaN for NaN and raises
  `decimal.InvalidOperation` for infinity (P01-S011), and so does `marketable_limit_price` (P01-S026), while
  `calc_sl_limit_price` and `calc_gtt_limit_price`, whose `<= 0` checks a NaN also passes, reach `round_to_tick` in the
  same way (P01-S014);
  `tier_slippage_tolerance_rs` returns its default for NaN (P01-S017); `clamp_exit_into_band` returns a NaN price as
  placeable (P01-S049). Whether such a price reaches these functions depends on A07's screening and on A10 (WA-07: "How
  later stages treat such a price is A07's to A10's"). Evidence: the statements named.
- **P01-S142** | FACT | A07 HG-06: `gate_rr`'s stop, target and ratio are A07's shadow figures; the live stop and target
  come from `_derive_prices` and `_derive_target` (P01-S057 to P01-S076), which read no `gate_rr` output (grep: no
  `v3_sl`, `v3_tgt`, `v3_rr` or `gate_rr` in `signals/signal_processor.py`). On HG-06's point (e), two side parsers in
  `screening/hard_gate.py`: `orders/price_math.py` has a third, `_is_long`, which does not strip spaces (P01-S019), and
  the processor itself tests `== "LONG"` (P01-S056) or `in ("LONG", "BUY")` (P01-S094). Evidence: grep; the statements
  named.
- **P01-S143** | FACT | A07 HG-07: the A09-side derivation computes no R:R ratio from prices and stores none:
  `_derive_target` uses the strategy's `tgt_risk_reward` as an unrounded multiplier (L1932-1936); the processor passes
  that field to the placer as `tgt_risk_reward` (L1459, L2265, L2560), which A10 stores as `tgt_risk_reward_applied`
  (`orders/order_placer.py` L1014) and reuses at the fill (P01-S124); the alert prints prices to 2 decimals and no ratio
  (L537-542). Evidence: the lines named.
- **P01-S144** | FACT, INTERPRETATION | A07 HG-28: the 0.02 margin is `DEFAULT_CIRCUIT_MARGIN_PCT` (P01-S036), shared by
  the pre-fill rule and the clamp's default (P01-S037). INTERPRETATION: in a band of ratio at most 1.0408, where the
  pre-fill rule refuses every entry (A07's finding), the clamp's two safe edges cross and its result can lie above the
  upper safe edge (P01-S044); the two rules round the edges differently (P01-S038). Evidence: the statements named.
- **P01-S145** | FACT | A07 RP-09: the A09-side facts: a LIMIT entry is the trigger moved by the offset (P01-S057; the
  committed offsets are 0.001 and 0.002, P01-S130); for the ten strategies without pullback wait, entry and stop are
  re-derived from a second quote (P01-S083 to P01-S086, P01-S093) with no circuit or screening re-check, no deviation
  bound and no quote-age test (P01-S088); the six pullback strategies are placed on the trigger basis (P01-S091).
  Rama's RS-25 statement, RP-09's result and owners and the boundary point A07-SP-167 stay A07's. Evidence: the
  statements named.
- **P01-S146** | FACT | A07 RP-16: `DEFAULT_CIRCUIT_MARGIN_PCT` is the default margin of `clamp_exit_into_band`, whose
  only non-test caller, A10's limit protocol, passes no margin (P01-S051); the pre-fill rule reads the same constant
  (P01-S037). Evidence: the statements named.
- **P01-S147** | FACT | A07 RP-18: `_derive_prices` takes the trigger, the strategy and the time (P01-S054); the tier and
  the score that A07 hands over reach the sizer and the alert (L1112-1121, L1371-1380), not the price derivation.
  Evidence: the lines named.
- **P01-S148** | FACT | A07 EG-24: on the gate path the stored entry, stop and target (L2095-2097) are sized, reserved
  and placed without any A09-side re-derivation or guard (P01-S103, P01-S105). Evidence: the statements named.
- **P01-S149** | FACT | A08 RT-32: A09's use of A08's values: the structure stop from the band edge and the buffer, used
  as a percent; the band edge as the fallback of the entry estimate; the bad-structure reject; the target from the
  structure stop; and the MARKET entry type passed to the placer (P01-S094 to P01-S102); the processor's parameter name
  against the loader key of the same name (P01-S133). A08-29 is not answered. Evidence: the statements named.

## 11. UNKNOWNs and points for the AUDIT (no classification)

### 11.1 UNKNOWNs

- **P01-S150** | UNKNOWN / NOT ESTABLISHED | The production-effective values of every key and strategy field in section 9
  (P01-S136). Evidence: no runtime configuration snapshot was examined in this part.
- **P01-S151** | UNKNOWN / NOT ESTABLISHED | Whether any signal at runtime reached an ATR branch, a ZERO_SL,
  INVALID_DERIVED_PRICE, TGT_DISTANCE_TOO_SMALL or RETEST_BAD_STRUCTURE reject, a bounds adjustment or the gap buffer.
  Evidence: code only; no runtime log or database row was examined (the WARNING and INFO lines that would show them are
  L1808-1810, L1853-1856, L1863-1866, L1889-1893, L1919-1921).
- **P01-S152** | UNKNOWN / NOT ESTABLISHED | How often the re-anchor took the live price and how often it fell back to
  the stale basis, and the size of the differences between live and trigger prices (the INFO and WARNING lines
  L1093-1097, L1089-1091, L1103-1106 would show them). Evidence: code only.
- **P01-S153** | UNKNOWN / NOT ESTABLISHED | Whether the allocator ran in shadow or enforce mode in production, and the
  delay between prepare and admission on enforce (A18's). Evidence: P01-S104; no runtime evidence examined.
- **P01-S154** | UNKNOWN / NOT ESTABLISHED | Whether a non-finite price ever reached `_derive_prices` (A06 WA-07 leaves
  the arrival of such values not established). Evidence: A06 AUDIT, WA-07; P01-S070.
- **P01-S155** | UNKNOWN / NOT ESTABLISHED | Whether rehydrated `gate_state` rows existed at boot in production, and so
  whether the gate path ever placed stored prices (the processor's comment calls the path dormant, L2236-2238; A07's
  records). Evidence: L2236-2238; P01-S105.
- **P01-S156** | UNKNOWN / NOT ESTABLISHED | The instrument ticks met in production and how often the 0.05 fallback
  applied; A04 keeps the fallback's runtime frequency UNKNOWN, with a HISTORICAL claim that its warning "fired 8×" up to
  01-Aug-2026 (A04 OA-36). Evidence: A04 AUDIT, OA-36, and the A04 AUDIT's row for A04's own statement P02-S321 ("stays UNKNOWN", A04 AUDIT L2034).
- **P01-S157** | UNKNOWN / NOT ESTABLISHED | Whether the clamp's crossed-edge case (P01-S044) or its half-tick
  `was_clamped` case (P01-S046) ever occurred; the band data are A10's and A05's. Evidence: code only.

### 11.2 Points for the AUDIT

Pointers only: each names what the AUDIT may examine and the statements that hold the facts; no point is classified
here, and points in other topics' files are listed for their owners.

| Point | What the AUDIT may examine | Statements | Owner of the code |
|---|---|---|---|
| 1 | The module's "single source of truth" claim against the inline copies of the stop, target and marketable-exit formulas | P01-S003, P01-S021, P01-S023, P01-S028, P01-S127, P01-S128 | A09; A06 (file); A11; A13 |
| 2 | `DEFAULT_TICK`'s comment ("only the fallback ... recovery paths, tests") against its explicit and default use on live exit paths | P01-S004, P01-S006 | A09; A10, A12 (calls); related A04 CS-10, CG-12, A05 XC-04 |
| 3 | `round_to_tick`: the unvalidated, case-sensitive mode; non-finite inputs; no documented exception | P01-S010, P01-S011 | A09 |
| 4 | `calc_sl_limit_price`'s "Always > 0" against sub-tick triggers; no upper bound on the offset or the buffer inside the helpers | P01-S026, P01-S032 | A09 |
| 5 | `marketable_limit_price`'s docstring, which omits the negative-buffer error, and the unchecked result | P01-S026; P01-S158 (added at check) | A09 |
| 6 | `clamp_exit_into_band`: crossed edges in a narrow band; an unclamped price returned unsnapped against the "tick-snapped" note; the half-tick `was_clamped` threshold; the polarity test without band data against the fail-open sentence; a NaN price returned placeable; no validation of margin or tick | P01-S044 to P01-S050 | A09 (function); A10 (use, D-44 P4) |
| 7 | `ClampResult`'s "cannot be silently ignored" claim against what freezing does | P01-S039 | A09 |
| 8 | `_derive_prices`: the docstring omits three rejects; the gap buffer after the bounds and unbounded; the buffer on the price, not the distance; its percent unit; its inaction at the committed windows; the float edge at the bounds; the fixed window | P01-S055, P01-S062, P01-S064 to P01-S066, P01-S110, P01-S111 | A09 decision content (D-44 P1); A02 T-07 |
| 9 | `_derive_target`: the guard tests size, not side; `tgt_pct` has no upper bound; on FCFS and enforce a target reject arises after the reservation, on the retest path before it | P01-S077, P01-S080 | A09; the sequencing A06's |
| 10 | The two target formulas: the 2.0 ratio fallback, a FIXED_PCT strategy's fill-time ratio, the guard at signal time only, the ATR fallback mismatch | P01-S123 to P01-S126 | A09 (A); A10 (B) |
| 11 | The re-anchor: no deviation bound, no quote age, no re-check; the pullback strategies placed on the trigger basis; the diverter on the trigger basis | P01-S088, P01-S090, P01-S091 | A09 and A06; related A07 RP-09, EG-01 |
| 12 | Retest pricing: no strategy stop bounds; the silent band-edge fallback; the estimate against the MARKET fill; the buffer as a percent; the parameter name against the loader key | P01-S095, P01-S097, P01-S100, P01-S101, P01-S133; P01-S159, P01-S161, P01-S162, P01-S163 (added at check) | A09 use; A08 values (A08-29 not answered) |
| 13 | The gate path: stored prices sized, reserved and placed without A09-side checks | P01-S105, P01-S148 | A09 interface; A07 |
| 14 | Unrounded prices for sizing, reservation and target against the snapped order price | P01-S118 to P01-S122 | A09; A04 (snap); A10 |
| 15 | Non-finite inputs through every A09-side function | P01-S070, P01-S079, P01-S089, P01-S141; P01-S160 (added at check) | A09; related A06 WA-07 |
| 16 | The alert's fixed "(LIMIT)" label on the retest path's MARKET entry | P01-S107 | A06 (alert content); A14 |
| 17 | `screening/secondary_screener.py` imports the margin constant without another reference | P01-S037 | A07 |
| 18 | Helper calls inside classes that no non-test code constructs | P01-S033, P01-S053 | A11 |
| 19 | The double-prefixed status REJECTED_REJECTED_NO_ATR_DATA | P01-S068, P01-S113 | A06 (status write); related A06 EV-07 |
| 20 | The shadow tracker's third derivation, not reached under the committed wiring | P01-S127 | A11; related A02 T-14 |

## 12. Statements added at check

The checker's omissions (O-01 to O-09), each added as a new statement numbered after the last; the
check found them within BRIEF_P01's scope and not recorded by the draft. The pointers in the section 11.2 table name
them where they bear on a point.

- **P01-S158** | FACT, INTERPRETATION | (added at check, O-01) FACT: `marketable_limit_price` and `calc_gtt_limit_price` floor a SELL price to the tick (`orders/price_math.py`
  L149-150, L248-249) and return the result without an error. INTERPRETATION (arithmetic): both return 0.0 for a SELL at
  about one tick: an LTP of 0.05 at the default 1 % buffer gives 0.0495, floored to 0.0 (L149-150); a trigger of 0.05 at
  the committed 3 % GTT offset gives 0.0485, floored to 0.0 (L248-249). A positive SELL result needs an LTP of at least
  0.05 / 0.99 (about 0.0505) or a trigger of at least 0.05 / 0.97 (about 0.0515). P01-S032 records the zero result for
  `calc_sl_limit_price` and P01-S026 for a buffer of 1 or more. Evidence: L149-150, L248-249.
- **P01-S159** | FACT, INTERPRETATION | (added at check, O-02) FACT: the loader has no validator on `sr_detector.sl_buffer_pct`: `SRDetectorConfig` (`core/config_loader.py`
  L1153 onward) validates only `anchor_intraday_interval`, `require_confidence` and `timeframes` (L1225, L1236, L1243),
  and the processor converts the value with an unvalidated `float()` (`signals/signal_processor.py` L232). Committed
  value 0.2 (`config/system_config.yaml` L540). INTERPRETATION (code effect): a value of 100 or more gives a LONG
  structure stop at or below 0 (L2438), which the bad-structure test then passes (L2447); a negative value moves a LONG
  stop above `band_low`, into the band. (A02's loader, A08's value, A09's use.) Evidence: the lines named.
- **P01-S160** | FACT, INTERPRETATION | (added at check, O-03) Non-finite values on the retest path. INTERPRETATION (by reading): a NaN band edge gives a NaN structure stop;
  the bad-structure comparison at L2447 is then false, so no RETEST_BAD_STRUCTURE reject, and the NaN stop reaches
  the sizer (L2455-2456), where the NaN stop distance raises `ValueError` at `int(math.floor(...))`
  (`capital/position_sizer.py` L457; P02-S100); `_derive_target` (L2467) is therefore not reached on this route, and the
  retest path's outer handler records the signal PLACEMENT_FAILED (`signals/signal_processor.py` L2616-2628; P02-S183).
  (Corrected at ChatGPT's STUDY review, 01-Dec-2026: an earlier wording said the NaN stop also reached `_derive_target`.)
  FACT: `_retest_entry_estimate` keeps a NaN live price out (`ltp and ltp > 0`, L2653) and falls back to the band edge.
  P01-S141's summary of A06 WA-07 does not cover this path. Evidence: `signals/signal_processor.py` L2447, L2455-2456,
  L2467, L2616-2628, L2653; `capital/position_sizer.py` L457.
- **P01-S161** | FACT | (added at check, O-04) In `_retest_entry_estimate`, `return float(fallback)` (L2657) lies outside the `try` (L2644-2656): a non-numeric
  fallback raises out of the helper into `continue_from_retest`'s generic handler, which writes PLACEMENT_FAILED
  (L2616-2628; the routing is A06's). Evidence: `signals/signal_processor.py` L2644-2657, L2616-2628.
- **P01-S162** | FACT | (added at check, O-05) The live retest estimate has no quote-age test and no bound against the trigger or the band other than the
  bad-structure test (L2443-2452, L2642-2657): the retest counterpart of P01-S088. Evidence: `signals/signal_processor.py`
  L2443-2452, L2642-2657.
- **P01-S163** | FACT, INTERPRETATION | (added at check, O-06) FACT: on the retest path the stop side follows `parked.direction` (L2435, "LONG" or "BUY"), while the target
  side follows `strategy.direction` (L1910, exact "LONG"). The diverter parks with `direction=strategy_obj.direction`
  (L1045). INTERPRETATION: the two sides agree unless a parked candidate's direction differs from its strategy's (A08's
  production of the parked values). Evidence: `signals/signal_processor.py` L2435, L1910, L1045.
- **P01-S164** | INTERPRETATION | (added at check, O-07) By reading: the `else 0.0` branch of `sl_distance_pct` (L1850) cannot be reached after the reject of an entry at or
  below 0 (L1786). Evidence: `signals/signal_processor.py` L1786, L1850.
- **P01-S165** | FACT | (added at check, O-08) Other private side parsers outside A09's files (context for P01-S019 and P01-S142): `orders/slippage_recorder.py`
  L40-41 (A11; `(side or "").upper()`, no strip, `None` gives False), `sr_detector/retest_confirm.py` L50-51 (A08;
  strips), and the processor's side mapping L1035 and display mapping L532 (A06). Evidence: the lines named.
- **P01-S166** | FACT | (added at check, O-09) The strategy fields that bound T-07's effect, `entry_start_time` and `entry_end_time`, are not in P01-S129's table:
  committed "09:25" in all 16 strategy files, "15:00" in 15 and "11:00" in `pb01_breakout_retest` (L72-73); read by A01's
  `is_entry_allowed_for_strategy` (`core/market_windows.py` L169-175). P01-S110 cites A02 T-11 for them. Evidence:
  `config/strategies/*.yaml`; `core/market_windows.py` L169-175.
