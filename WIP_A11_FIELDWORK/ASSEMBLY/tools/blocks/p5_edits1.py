EDITS = [
('''after
  `_check_cnc_overnight_positions()` (ORC L428) and before the first `reconcile_once()` (ORC L442) and the poll
  thread's start (ORC L446-451);''','''after
  `_check_cnc_overnight_positions()` (ORC L428) and before the second `reconcile_once()` (ORC L442) and the poll
  thread's start (ORC L446-451); the first `reconcile_once()` runs synchronously on the main thread at main.py L3880
  (comment main.py L3868-3879 "BUILD 1 INVARIANT"; flag L3881, asserted L3967-3971), before `order_reconciler.start()`
  (main.py L3961), so the adoption prepass (ORC L646 -> `_reconcile` -> L833) first runs there, before the monitor's
  start-up pass (ORC L437); the non-test callers of `reconcile_once` are main.py L3880, ORC L442 and ORC L666 only
  (P5-M04);'''),
('''`trade_type: BOTH` (SYS L149; code default "INTRADAY", core/config_loader.py L2044)
  is read into the signal processor (main.py L3620).''','''`trade_type: BOTH` (SYS L149; code default "INTRADAY", core/config_loader.py L2044)
  is read into the signal processor (main.py L3620). Further readers (P5-M01): `delivery_enabled` at main.py L2695-2698
  (`_ph3_delivery_active`, the capital bucket split; with `conditional_allocation_enabled: false`, SYS L199, the fixed
  0.70/0.30 split, SYS L197-198, is returned by `resolve_bucket_allocation`, capital/fund_manager.py L138-139, and
  passed to FundManager, main.py L2702-2723; A09's) and at main.py L3458-3464 (when it `is True`, the config auditor's
  A5 BLOCK stops start-up with exit 3 if every will-trade strategy is DELIVERY and conditional allocation is off,
  core/config_auditor.py L266-296; A01/A02's); `force_intraday_only` also at main.py L2697, L2701, L3169-3172, L3191;
  `trade_type` also at main.py L2610, L2698, L2700, L3168, L3193 (boot summary, bucket split, delivery_lock log).
  INTERPRETATION: at the committed configuration the A5 BLOCK does not fire, because twelve enabled INTRADAY strategies
  will trade, so start-up is not stopped.'''),
('''Intent sources state that delivery has traded (main.py L3105-3106; CGM L26-28; config/expected_managers.yaml
  L323, L331): HISTORICAL intent text only;''','''(The A5 start-up block of P5-S010 does not fire at the committed strategies.) Intent sources: CGM L27 says
  "delivery has traded", as do core/config_loader.py L756-757 and core/config_auditor.py L253; main.py L3105-3106 says
  the old "delivery_enabled=false" note is stale; config/expected_managers.yaml L323, L331 say `delivery_enabled` is
  true from the 04-Aug flip and ">0 is normal" (the flip itself: L324, L332): HISTORICAL intent text only;'''),
]
