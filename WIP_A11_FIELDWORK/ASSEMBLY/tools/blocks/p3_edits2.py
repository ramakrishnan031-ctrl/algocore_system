EDITS = [
('''< trigger + (steps + 1) x step, so a LONG trail puts the SL in (best - step x entry, best]: at most one step below the
  highest high since registration, and equal to it when d is an exact step multiple (at d = trigger the SL is the
  trigger level the candle's high touched); SHORT symmetrically within one step above the lowest low.''','''< trigger + (steps + 1) x step in real arithmetic; the code computes in binary floats and truncates with `int()` (STM
  L508, L518), so at an exact step multiple the step count can come out one short (Python float semantics: entry
  100.0, best 100.8 gives distance_pct 0.007999999999999972 and steps 0, so the LONG target is 100.5, not 100.8). A
  LONG trail therefore puts the SL in [best - step x entry, best]: at most one step below the highest high since
  registration, and not always equal to it when d is an exact step multiple (at d = trigger the SL is the trigger
  level the candle's high touched); SHORT symmetrically within one step above the lowest low.'''),
('''(right after
  registration or recovery with a NULL best_price, or after a reconnect recompute that found no candles, P3-S045), and
  then the previous close can drive a trail.''','''(right after
  registration or recovery with a NULL best_price), and then the previous close can drive a trail; a reconnect
  recompute finds no candles only for a token with no history (data/candle_store.py L211-217), and synthetic candles
  are made only for tokens with history (L281-287), so after such a recompute the next candle for that token is a
  real one (P3-S045).'''),
('''return
  silently if the rounded LONG value is <= current_sl or the rounded value for another direction is >= current_sl
  (L571-574).''','''return
  silently if the rounded LONG value is <= current_sl or, for `direction == "SHORT"` (L573), the rounded value is
  >= current_sl (L571-574); a direction other than "LONG" or "SHORT" is rounded up (L756-757; rounding treats every
  non-LONG value as SHORT, L754-757) and passes neither L571 nor L573, so no advance test applies to it after rounding
  (`_compute_target_sl` treats it as SHORT, L525-528).'''),
('''Synthetic candles in the history carry the previous close as high and low and add no new extreme; the gap minutes
  are not in the history at all (the store discards partial candles at `mark_reconnect`, data/candle_store.py
  L219-227, and backfills nothing; A05's).''','''Synthetic candles in the history carry the previous close as high and low and add no new extreme; the gap minutes
  are in the history as synthetic flat candles for every mapped token with history: the timer thread closes candles
  whatever the feed does (data/candle_store.py L233-251, L281-287, L331-359; the H-9 guard at L288-307 only logs a
  WARNING), and main.py L3946 maps the whole instrument cache; what the history lacks is the gap's real prices (the
  store discards partial candles at `mark_reconnect`, data/candle_store.py L219-227, and backfills nothing; A05's).'''),
]
