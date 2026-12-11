EDITS = [
('''  and `intent=fill_entry.intent` (OP L2897-2908). The two later entrances''','''  and `intent=fill_entry.intent` (OP L2897-2908). The call is conditional: `_place_limit_triple_exits` returns with a
  WARNING and no placement when `qty_filled <= 0` (OP L2863-2868), and `calc_tgt_price` / `_resolve_fill_rr` (OP
  L2872-2879) run before the try at OP L2896, so an exception there leaves `_place_limit_triple_exits` without
  reaching FEE or OP's except (FH-36, cited only; P1's; P5-M02). The two later entrances'''),
('''Thread: the fill path's thread (the order monitor's poll thread or the
  event-bus handler that delivers OrderFilled; P1's; P7 consolidates).''','''Thread: the fill path's thread (the order monitor's poll thread or the
  event-bus handler that delivers OrderFilled; the Live publisher of OrderFilled is the order monitor,
  broker/order_monitor.py L999-1000, thread L508-511; P1's; P7 consolidates).'''),
('''  non-positive; it never returns a non-positive value (broker/zerodha_adapter.py L1383-1407). INTERPRETATION: on this
  wiring `_safe_tick`'s own fallbacks are reached only if `_resolve_tick` raises outside its own try (its
  unguarded steps are the comparison `tick <= 0`, a set operation and a log call, broker/zerodha_adapter.py
  L1397-1406; the comparison would raise TypeError only for a non-numeric tick from the instrument cache), so the
  tick used is `_resolve_tick`'s value.''','''  non-positive; it never returns a non-positive value (broker/zerodha_adapter.py L1383-1407). INTERPRETATION (float,
  NaN and Decimal semantics): the cache's tick is `float(raw["tick_size"])` validated only by `<= 0`
  (core/instrument_cache.py L147, L171), so a NaN (or infinite) tick passes both that check and
  broker/zerodha_adapter.py L1397; for a NaN tick `_resolve_tick` returns NaN, `_safe_tick`'s `t > 0` test (CG L232)
  is False, and the placer uses DEFAULT_TICK without any raise; an infinite tick passes `_safe_tick` and then makes
  round_to_tick raise decimal.InvalidOperation at CG L115 (0 x Infinity) before any broker call, which reaches OP's
  `except Exception` like the P5-S027 cases. The TypeError route is unreachable from the cache (always float).
  Otherwise the tick used is `_resolve_tick`'s value. Whether the instruments file ever carries such a value is
  UNKNOWN / NOT ESTABLISHED (A04's).'''),
('''(d) any exception from the logging call (CG L151). `_safe_tick` and `_persist_state` swallow their own
  exceptions (CG L233-234, L222-227). Cases (a) and (b) occur before any broker write;''','''(d) any exception from the logging call (CG L151); (e) decimal.InvalidOperation (an ArithmeticError, not a
  BrokerError) from `round_to_tick` at CG L115-116 for a None, non-numeric or infinite price (`Decimal(str(price))`,
  `quantize`; orders/price_math.py L48-56; a NaN price does not raise there); (f) from `int(qty)` at CG L127,
  TypeError for a None, ValueError for a NaN and OverflowError (not ValueError) for an infinite quantity. The
  exception classes in (e) and (f) are INTERPRETATION (Decimal and int semantics; P5-S112 has the infinite-price
  case); every one reaches OP's `except Exception` (OP L2909, L3202, L3587) or `_recreate`'s (CGM L645) and is
  classified "not LTP" (OP L3345-3359). `_safe_tick` and `_persist_state` swallow their own exceptions (CG L233-234,
  L222-227). Cases (a), (b), (e) and (f) occur before any broker write;'''),
('''the other matches are the definition (FEE L121) and comments or docstrings (OP L117, L490, L2852,
  L3149).''','''the other matches are the definition (FEE L121), comments or docstrings (OP L117, L490, L2852,
  L2948, L3149), an error-message string and a log event name (FEE L185, L190), and document matches (PATHS.md L358,
  docs/SYSTEM_MAP.md L1143, L1391 and other docs/*.md files); none is a call.'''),
]
