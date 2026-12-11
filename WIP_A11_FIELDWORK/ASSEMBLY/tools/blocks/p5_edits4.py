EDITS = [
('''only the reconciler's CHECK1 call (ORC L1340; A12's) and A19's scripts/backfill_closure_source_w8.py L246.''','''only the reconciler's CHECK1 call (ORC L1340; A12's) and A12's scripts/backfill_closure_source_w8.py L246.''', 1),
('''which the poll loop calls after `reconcile_once` returns
  (ORC L666-667) and start-up calls before the first `reconcile_once` (ORC L435-442);''','''which the poll loop calls after `reconcile_once` returns
  (ORC L666-667) and start-up calls after the first `reconcile_once()`, which is main.py L3880 on the main thread, and
  before the second (ORC L435-442; P5-S007, P5-M04);'''),
('''(`git grep exits_verify_detail`, non-test files: the write at OM L284, a docstring at OP L4228, the migration notes
  core/migrations.py L72, L129 and one reader outside A11, reports/daily_trade_review.py L490; P1-S102).''','''(`git grep exits_verify_detail`, non-test files: the column's DDL at core/schema.sql L239, the write at OM L284, a
  docstring at OP L4228, the migration notes core/migrations.py L72, L129 and one reader outside A11,
  reports/daily_trade_review.py L490, A15's; document matches in docs/*.md; P1-S102).'''),
('''main.py hydrates the cache (main.py L3039) before it constructs the
  OrderPlacer (main.py L3061-3087), so no fill path of this process can call place_for_fill before hydration; it then
  starts the reconciler at main.py L3961, whose `start()` runs `_check_cnc_overnight_positions()` (ORC L428, L743-;
  A12's advisory check), the monitor's start-up pass (ORC L435-439), the first `reconcile_once()` with the adoption
  prepass at its top (ORC L442, L833) and then the poll thread (ORC L446-451). INTERPRETATION: at start-up the monitor's
  ladder runs before the adoption prepass, so a GTT adopted by that first prepass is first checked by the ladder at
  the next monitor pass (the first in-hours poll, P5-S007).''','''main.py hydrates the cache (main.py L3039) before it constructs the
  OrderPlacer (main.py L3061-3087), so no fill path of this process can call place_for_fill before hydration. Before
  `order_reconciler.start()`, main.py runs a synchronous `order_reconciler.reconcile_once()` on the main thread
  (main.py L3880; the monitor is wired into the reconciler at main.py L3109-3121, L3136), so the FIRST adoption prepass
  runs there (ORC L646 -> L833); main.py L3894-3899 then aborts start-up (return 1) if a kill switch is active. It then
  starts the reconciler at main.py L3961, whose `start()` runs `_check_cnc_overnight_positions()` (ORC L428, L743-;
  A12's advisory check), the monitor's start-up pass (ORC L435-439), the second `reconcile_once()` with the adoption
  prepass at its top (ORC L442, L833) and then the poll thread (ORC L446-451). INTERPRETATION: a GTT adopted by the
  main.py L3880 prepass IS checked by the ladder at the start-up monitor pass (ORC L437); only a GTT first adopted by
  the ORC L442 prepass (or a later one) waits for the next monitor pass (the first in-hours poll, P5-S007). main.py
  L3960 starts the order monitor (the fill path's thread) and main.py L3947 connects the live feed before
  `order_reconciler.start()` (main.py L3961), so the start-up monitor pass on the main thread can overlap a fill-path
  placement or an exit retry (P5-M04).'''),
]
