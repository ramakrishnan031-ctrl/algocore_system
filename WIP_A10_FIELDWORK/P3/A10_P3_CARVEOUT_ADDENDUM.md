# A10 P3 — CARVE-OUT ADDENDUM: caller-side facts at the clamp_exit_into_band and fill-time calc_tgt_price calls

Written by Claude (lead), 09-Dec-2026, under Rama's boundary decision (ii) of 09-Dec-2026 (plan section 3a): D-44 P4 is
unchanged; A10 records only the inputs passed, the result returned, how the caller uses it (including whether `placeable`
is read), and the caller sequence and handoff, at the calls below. The implementation of `clamp_exit_into_band` and
`calc_tgt_price` is A09's (D-44 P4, P5); the rest of protective-leg placement, the protocols' internals and the retry
implementation are A11's (Q1 (b)) and are not described here. Baseline: trading-system-prod-snapshot `970aabf`. Static
reading only. Statements P3A-S001 onward; to be checked by the Round 4 P3 checker.

## 1. Where the calls sit and how they are reached

- P3A-S001 FACT: The fill-time calc_tgt_price calls are at order_placer.py L2872 (in `_place_limit_triple_exits`), L3166
  (in `_place_co_tgt_exit`), L3565 (in `_retry_limit_triple_exits`) and L2715 (in `retry_tgt_for_trade`); the
  clamp_exit_into_band calls are at order_protocol_limit.py L324 and L346 (in `LimitTripleProtocol.place_exits`) and L560
  (in `place_tgt_only`). No clamp_exit_into_band call exists in order_protocol_co.py (git grep, non-test files: only
  order_protocol_limit.py and price_math.py's definition).
- P3A-S002 FACT: The entry-fill handlers call `_place_limit_triple_exits` / `_place_co_tgt_exit` with
  `trade_id`, `fill_entry`, `qty_filled` and `avg_fill_price` (and a `reason`): from the partial-termination handler
  (order_placer.py L1882-1894, `avg_fill_price=avg_price`), from the status-change fallback (L2072-2084,
  `qty_filled=event.qty_filled`, `avg_fill_price=avg_price`) and from `_handle_entry_fill` (L2157-2169,
  `qty_filled=int(event.filled_qty)`, `avg_fill_price=float(event.avg_fill_price)`). Which of the two methods runs follows
  the trade's protocol (P3 sections 2-5). INTERPRETATION (from P1/P2): with the code-effective protocol "LIMIT_TRIPLE"
  (order_placer.py L572, L961), the CO path L3166 is not reached at the baseline.
- P3A-S003 FACT: Both methods return without calling calc_tgt_price when `qty_filled <= 0` (L2863-2868; L3157-3162).

## 2. calc_tgt_price at the first placement (L2872 LIMIT_TRIPLE; L3166 CO)

- P3A-S004 FACT (inputs): `direction=fill_entry.direction`, `entry_price=avg_fill_price` (the fill price passed by the
  handler), `sl_price=fill_entry.sl_price` (the stop carried on the fill-map entry from placement), and
  `rr_ratio=self._resolve_fill_rr(fill_entry.tgt_risk_reward, fill_entry.trade_id, fill_entry.symbol)` (L2872-2879;
  L3166-3173).
- P3A-S005 FACT (R:R input): `_resolve_fill_rr` (L4153-4178) returns the candidate ratio when it is positive, otherwise
  `self._rr_ratio` (the constructor's `rr_ratio`, default 2.0 at L571) and logs WARNING `order_placer.rr_fallback_to_default`.
- P3A-S006 FACT (result use): the returned value is held as `actual_tgt_price`; the caller computes
  `tgt_delta = actual_tgt_price - fill_entry.tgt_price` and logs INFO `order_placer.tgt_recalc_from_fill_price`
  (LIMIT) / `order_placer.co_tgt_recalc_from_fill_price` (CO) with the fill price, the placement-time target
  ("theoretical_tgt"), the new target and the delta (L2880-2893; L3174-3187).
- P3A-S007 FACT (handoff): `actual_tgt_price` is passed as `tgt_price` to `self._engine.place_deferred_exits` (L2903;
  L3197), with `sl_price=fill_entry.sl_price` and, on the LIMIT path, `entry_fill=avg_fill_price` (L2907); it is also
  passed as `intended_tgt` to `_verify_exits_placed` (L3123; L3325) — an A11 method, pointer only.
- P3A-S008 FACT (guards absent at the caller): neither L2872 nor L3166 is followed by a check that `actual_tgt_price` is
  positive, finite or on the profit side of the fill before it is handed on; the caller does not round it to the tick
  (no rounding call between L2872 and L2903, or between L3166 and L3197). Any later check or rounding is inside A11's
  protocol code or A04's adapter (not described here).
- P3A-S009 FACT (no write-back by A10 found): `actual_tgt_price` is used only at the lines listed in P3A-S006/S007
  (grep of order_placer.py: L2872, 2881, 2890, 2903, 3123, 3166, 3175, 3184, 3197, 3212, 3325, 3565, 3581, 3766); no
  statement in order_placer.py or order_manager.py writes it to the trades row; `trades.tgt_initial` is the
  placement-time target written by `create_trade` (L1005; P1/P2). Whether an A11 method records it is A11's to establish.

## 3. calc_tgt_price on the retry paths (L3565; L2715)

- P3A-S010 FACT (L3565, exit-retry re-placement): same inputs as P3A-S004, read from `params.fill_entry`,
  `params.qty_filled` and `params.avg_fill_price` (L3558-3572); the result is passed as `tgt_price` to
  `place_deferred_exits` with `entry_fill=avg_fill_price` (L3575-3586) and as `intended_tgt` to `_verify_exits_placed`
  (L3766). No positivity check or rounding at the caller between L3565 and L3581.
- P3A-S011 FACT (L2715, target retry `retry_tgt_for_trade`): inputs come from the trades row, not the fill map:
  `direction = trade["direction"] or "LONG"` (L2703), `entry_price = float(trade["entry_actual_price"] or 0.0)` (L2706),
  `sl_price = float(trade["sl_initial"] or 0.0)` (L2707), `rr_ratio=self._resolve_fill_rr(trade["tgt_risk_reward_applied"],
  ...)` (L2720-2721). The call is made only when `entry_price > 0 and sl_price > 0` (L2714).
- P3A-S012 FACT (L2715 result use): if the result is `<= 0` (or the call was skipped) the caller falls back to
  `trade["tgt_initial"]` (L2723-2724); if still `<= 0` it returns "skipped_unplaceable" (L2733-2734); otherwise it passes
  the value to `self._engine.place_deferred_tgt_only(..., tgt_price=tgt_price, entry_fill=entry_price)` (L2736-2740).
  The comment at L2726-2732 states that the wrong-side check now lives only in clamp_exit_into_band ("single chokepoint").

## 4. clamp_exit_into_band at the first placement (order_protocol_limit.py L324, L346)

- P3A-S013 FACT (precondition): `upper_c, lower_c = self._circuit_limits(symbol)` (L319); the clamps run only
  `if upper_c or lower_c` (L323). `_circuit_limits` (L252-268) returns `(None, None)` when the quote fails or is absent
  (exception logged at DEBUG), so with no band data neither clamp is called and the prices are used as received (the
  comment at L317-318: "gate fails open").
- P3A-S014 FACT (inputs, SL): `clamp_exit_into_band(sl_price, leg="SL", direction=entry_side, entry_fill=entry_fill,
  upper_circuit=upper_c, lower_circuit=lower_c)` (L324-327); `sl_price` is the value received from the caller
  (`fill_entry.sl_price`, P3A-S007); `entry_fill` defaults to 0.0 (L281), the comment saying "0.0 -> fail open, no
  polarity check" (L281-282).
- P3A-S015 FACT (result use, SL): `placeable` is read: when false the code logs CRITICAL
  `limit_triple.sl_unplaceable_wrong_side` and raises `SLUnplaceableError` (L328-345) before any leg is placed and before
  the TGT clamp; when true `sl_price = sl_res.price` and `sl_was_clamped = sl_res.was_clamped` (L350-351). `reason` is
  used in the log and the exception only.
- P3A-S016 FACT (inputs and result use, TGT): `clamp_exit_into_band(tgt_price, leg="TGT", ...)` with the same band and
  `entry_fill` (L346-349); `placeable` is read: `tgt_unplaceable = not tgt_res.placeable` (L352); only when placeable is
  `tgt_price` replaced by `tgt_res.price` and `tgt_was_clamped` set (L353-355); when unplaceable the received `tgt_price`
  is kept in the variable. WARNING `limit_triple.exit_price_clamped_to_band` is logged when either leg was clamped or the
  TGT is unplaceable (L356-368).
- P3A-S017 FACT (handoff of the flags): `sl_was_clamped` / `tgt_was_clamped` are returned in the result objects (the SL-only result
  carries `sl_clamped=sl_was_clamped` and `tgt_clamped=False`, L444-445; the full result both flags, L523-524), and `tgt_unplaceable` routes the method to its SL-only return (L452-465). What happens next (SL
  and TGT placement, the SL-only route to the target-retry manager, SLUnplaceableError handling in order_placer.py, which
  tests it at L3341) is A11's (pointer only).

## 5. clamp_exit_into_band on the target retry (order_protocol_limit.py L560)

- P3A-S018 FACT: in `place_tgt_only`, the same precondition applies (L557-559); the call is
  `clamp_exit_into_band(tgt_price, leg="TGT", direction=entry_side, entry_fill=entry_fill, ...)` (L560-563), with
  `entry_fill` from the caller (`entry_price` from the trades row, P3A-S012).
- P3A-S019 FACT: `placeable` is read: when false the method logs WARNING `limit_triple.tgt_retry_unplaceable_wrong_side`
  and returns `TgtOnlyResult(placed=False, clamped=True, unplaceable=True)` without placing (L564-575); when true
  `tgt_price = res.price` and `clamped = res.was_clamped` (L576-577). The retry scheduling that follows is A11's.

## 6. Sequence summary (caller side only)

- P3A-S020 FACT: Entry fill event -> A10 handler (P3 sections 2-4) -> `_place_limit_triple_exits` (A11 method) ->
  `qty_filled <= 0` early return, else calc_tgt_price from the fill price, the placement-time stop and the trade's R:R ->
  INFO log of the delta -> `place_deferred_exits` -> `LimitTripleProtocol.place_exits` (A11) -> circuit band fetch -> if a
  band exists: SL clamp (unplaceable: raise before placing anything) then TGT clamp (unplaceable: SL only) -> leg
  placement (A11). The retry paths repeat the target computation (L3565 from the fill map; L2715 from the trades row) and,
  for the target retry, the TGT clamp (L560).
- P3A-S021 UNKNOWN / NOT ESTABLISHED: how often the band was available, the clamps changed a price, or an unplaceable
  result occurred in production; no runtime evidence survives in the admitted sources.

## 7. Inherited items touched (A10 side only; records unchanged)
- A09 PD-06 and PD-07 (clamp result contract; whether callers read `placeable`): P3A-S013 to S019.
- A09 PD-10 (the target at the fill, "formula B", against the placement-time target): P3A-S004 to S012.
- A07 RP-09 (the circuit-proximity rule before and after the fill): P3A-S013 to S016 (post-fill side only; A07 keeps the
  pre-fill decision, D-44 P4).
