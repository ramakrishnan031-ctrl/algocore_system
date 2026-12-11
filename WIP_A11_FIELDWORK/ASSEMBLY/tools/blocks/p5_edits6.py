EDITS = [
('''  AP-01 the placer stores `delivery_enabled` and never reads it, while CG L9-12 and L111-112 describe a gate (CG L76)
  -> P5-S003;''','''  AP-01 the placer stores `delivery_enabled` and never reads it (CG L76); its texts tied to the flip, CG L72 and
  L111-112, describe a telemetry alarm before the flip, not a gate in the placer, and CG L9-12 is the "Phase 1 scope"
  text -> P5-S003;'''),
('''without a holding comparison (CGM L159-253; core/state_store.py L2329-2330) -> P5-S078, P5-S081;''','''without a holding comparison (CGM L159-253; core/state_store.py L2338-2342) -> P5-S078, P5-S081;''', 1),
('''  AP-30 intent texts that differ from the code: CG L9-12 and L111-112 (a delivery gate), CG L109-110''','''  AP-30 intent texts that differ from the code: CG L72 and L111-112 (a telemetry alarm before the flip; CG L9-12 is
  the "Phase 1 scope" text), CG L109-110'''),
('''the GTT route writes no SL orders row (P5-S041), so for a GTT-protected
  DELIVERY trade the exit retry's diversion to the TGT retry (OP L3532-3542) is never taken (P5-S039);''','''the GTT route writes no SL orders row (P5-S041), but the exit retry's
  diversion to the TGT retry (OP L3536-3542) is taken whenever another writer has put an SL orders row for the
  DELIVERY trade: A12's G5b recovery SL is such a writer (ORC L3159; `insert_order` with leg "SL", ORC L3339-3342;
  called at ORC L1003 and L3583), a trade waiting in the retry queue has no ACTIVE gtt_state row and so is not in the
  delivery exclusion (ORC L865-870, L978-981), and OP L3532-3533's own comment names "a G5b recovery SL placed while
  this retry waited for a tick"; whether G5b fires for such a trade is conditional and A12's (P5-S039);'''),
('''a DELIVERY trade waiting in OP's in-memory
  exit-retry queue when the process stops, and a trade whose GTT was placed but whose row was not persisted, are found
  by no P5 code (P5-S100 (b), (e)); the reconciler's advisory `_check_cnc_overnight_positions` (ORC L743) and its
  delivery exclusion (ORC L860-883) are A12's.''','''a DELIVERY trade waiting in OP's in-memory
  exit-retry queue when the process stops is found by no P5 code (P5-S100 (e)). A trade whose GTT was placed but
  whose row was not persisted is met by P5 code: the adoption prepass reads the broker's GTT list and binds a row-less
  GTT when exactly one OPEN/PARTIAL DELIVERY trade of the symbol has no ACTIVE row (CGM L159-253; P5-S078; P5-S100
  (b)); when it cannot bind (no candidate, several candidates, or an unreadable payload) it sends a WARNING alert once
  per GTT id per process (CGM L196-221, L304-311); the orphan sweep also logs every row-less active GTT on each pass
  (CGM L339-346, "unknown_gtt_left_alone", log only). The reconciler's advisory `_check_cnc_overnight_positions` (ORC
  L743) reads positions only (ORC L756) and skips symbols of OPEN/PARTIAL trades (ORC L768, L775, L793), so it would
  not flag either case while the trade is OPEN (INTERPRETATION; A12's); its delivery exclusion (ORC L860-883) is
  A12's.'''),
]
