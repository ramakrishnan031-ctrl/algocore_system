EDITS = [
('''LIM.TgtOnlyResult LIM
L113-133 (FH-11, P2 side);''','''LIM.TgtOnlyResult LIM
L112-128 (FH-11, P2 side; ledger Revision 3's range; draft wording "LIM L113-133", corrected at check: P2 CHECK A,
P2-S064; Round 2 record, section 6);'''),
('''- P2-S064 [FACT] (FH-11, P2 side) TgtOnlyResult (LIM L113-133) is''','''- P2-S064 [FACT] (FH-11, P2 side) TgtOnlyResult (LIM L112-128: decorator L112, class L113, last field L126-128) is''', 1),
('''When they differ (for example one side falls back to 0.05 and the
  other has the instrument's own tick), the nearest snap can move the price back toward the LTP by up to half of the
  adapter's tick. Whether the two tick sources differed for any symbol at runtime is UNKNOWN / NOT ESTABLISHED.''','''On the committed wiring OP and the adapter hold the same InstrumentCache object (main.py L2441, set on the single
  adapter at L2522 and on OP at L3088; the adapter is built once at L2383; no non-test caller of InstrumentCache.reload)
  and fall back alike for a None, 0 or negative tick (OP L4026-4034; ZA L1383-1407), so one side on 0.05 and the other
  on the instrument's tick cannot arise. The two ticks differ only for a NaN tick_size, which OP replaces with 0.05 (OP
  L4032) and the adapter keeps (ZA L1397, `tick <= 0` is False for NaN; Python float semantics), the A05 IN-03 class
  (ledger item L1-062, P3's); then the nearest snap can move the price back toward the LTP by up to half of the
  adapter's tick. Whether a NaN tick ever loaded is UNKNOWN / NOT ESTABLISHED.'''),
('''      only (P2-S116, P2-S117); errors in the mapping loop, from retry_tgt_for_trade at OP L3541 or from resolve at L3664
      escape to the feed (P2-S097, P2-S102, P2-S111, P2-S187).''','''      only (P2-S116, P2-S117); errors in the mapping loop, from retry_tgt_for_trade at OP L3541 or from resolve at L3664
      escape to the feed (P2-S097, P2-S102, P2-S111, P2-S187); the exit retry's store reads, get_trade_for_tgt_retry
      (OP L3523) and get_sl_order_for_trade (OP L3536), are outside any try, and an exception there also escapes to the
      feed (data/live_feed.py L605-618) after the entry was deleted from the map (OP L3485), with no attempt, no
      emergency exit and no hard kill (P2-M01).'''),
('''clamp_exit_into_band accepts "BUY" or "SELL" as direction (price_math L321), and LIM uses''','''clamp_exit_into_band accepts "BUY" or "SELL" as direction (price_math L326, applied through
  _is_long(direction) at L333), and LIM uses''', 1),
('''  12. An SL-only result in the exit retry reaches insert_orders_atomic with price None, raises TypeError, and the''','''  12. An SL-only result in the exit retry reaches insert_orders_atomic with price None, raises TypeError
      (INTERPRETATION, P2-S114), and the'''),
('''  18. A failed positions read gives an unlogged fallback, and an empty or malformed payload reads as flat (position_helpers
      L43-45, L62-68; ZA L1276-1277; P2-S140, P2-S141).''','''  18. A failed positions read gives an unlogged fallback; only a non-dict payload, a missing or empty "net" list and
      rows lacking a quantity or the matching tradingsymbol read as flat, and other malformed payloads raise at ZA
      L1277-1288 and give the fallback (position_helpers L43-45, L62-68; P2-S140, P2-S141).'''),
('''      (FEE's DELIVERY gate L150-175, _finalize_cnc_gtt;''','''      (FEE's DELIVERY gate L151-177 with its comment L146-150, _finalize_cnc_gtt;'''),
]
