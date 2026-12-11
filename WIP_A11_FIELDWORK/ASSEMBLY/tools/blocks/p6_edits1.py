EDITS = [
# S042
("(L280-283; core/state_store.py L576-585)", "(L280-283; core/state_store.py L576-586)", 1),
# S048
("conversions (L292-316), `_parse_ts` cannot raise, the timestamp subtraction",
 "conversions (L292-316), an exception of another class than `ValueError` and `TypeError` from `_parse_ts` (it catches\n  only those, L880; for example an `OverflowError` from `astimezone`, L877, Python semantics), the timestamp subtraction", 1),
# S051
("- P6-S051 [FACT] (L1-057)", "- P6-S051 [FACT; INTERPRETATION] (L1-057)", 1),
("caller (git grep of `set_mode(` in non-test code: data/live_feed.py L191, L206, L209, L353 only).",
 "caller (git grep of `set_mode(` in non-test code: data/live_feed.py L191, L206, L209, L353; it also matches\n  core/effect_telemetry.py L123 and main.py L2585, a different function, `effect_telemetry.set_mode`).", 1),
("So, in Live, the tracker's bid\n  and ask are 0.0 and",
 "So, in Live, the tracker's bid\n  and ask are 0.0 (INTERPRETATION, resting on A05 LF-12; the code facts above are FACT) and"),
# S053
("for inning 3 it is the tick LTP or\n  EOD price at which inning 2 closed (P6-S056).",
 "for inning 3 it is always the tick LTP\n  at which inning 2 closed, never an EOD price, because a cascade needs reason \"SL\" or \"TGT\" (ST L605) and the EOD path\n  closes with \"EOD\" (ST L449) (P6-S056)."),
# S078
("  publish at L513-524 inside `try:` with `except Exception: log_exception(...)` (L525-526); it runs after the",
 "  publish at L514-525 inside `try:` (L513) with `except Exception: log_exception(...)` (L526-527); it runs after the", 1),
# S087
("Apart from these, the four names occur in non-test code only in\n  the store's own methods (core/state_store.py) and in the migration runner's rebuild lists (core/migrations.py L118\n  `innings`, L126 `order_execution_log`), which rebuild a table's definition; no other module",
 "Apart from these, the four names occur in non-test code in the\n  store's own methods (core/state_store.py), in the migration runner's rebuild lists (core/migrations.py L118\n  `innings`, L126 `order_execution_log`), which rebuild a table's definition, and in comments, docstrings and display\n  strings that read nothing (for example main.py L3091, config/system_config.yaml L710, core/config_loader.py L2027,\n  core/schema.sql L205, ops_dashboard/backend/api/analytics.py L4; the check lists the others); no other module"),
# S093
("KNOWN DEFECT test (A01_AUDIT section 1.6): (a) holds (the\n  close mechanism: update and pop under the lock, ST L560-580);",
 "KNOWN DEFECT test (A01_AUDIT section 1.6): (a) fails: the\n  code implements no mechanism for a second close of an inning already closed (no still-active test before the UPDATE,\n  no predicate in core/state_store.py L2850-2866, the pop result at ST L580 unused); the lock and pop (ST L560-580) only\n  keep one close's write and removal together, and this is a requirement the path omits (A01 AUDIT section 1.6;\n  precedent A01 C10e);"),
# S102
("A window remains only if that recovery fire raises before its step 6 (then no event; cascades\n  stay possible until the close).",
 "If that recovery fire raises before its step 6, the start-up itself ends: the no-row recovery fire\n  (orders/eod_squareoff.py L1887) has no try, `_fire`'s steps 2 to 4 (L380-432) are not wrapped, and `post_wire_init`\n  (L182-189) runs at main.py L3866 in `_main_locked`, whose caller has only try/finally (main.py L2187-2192); no tracker\n  runs in that process (Python semantics; what the process then does is A01's)."),
# S104
("The start-up reconcile can publish `PositionClosed` on the main thread before the order\n  monitor starts (P6-S011, P6-S076, P6-S077), so a restart",
 "The start-up reconcile can publish `PositionClosed` on the main thread (P6-S011, P6-S076,\n  P6-S077): only the reconciler's synchronous `reconcile_once()` (main.py L3880) runs before the order monitor starts;\n  the CNC GTT monitor's start-up reconcile runs inside `order_reconciler.start()` (orders/order_reconciler.py L435-439),\n  which main.py calls at L3961, just after `order_monitor.start()` (L3960), still on the main thread. So a restart"),
# S122
("so in the committed code this can occur\n  only while the process exits with daemon threads still running; then",
 "so in the committed code this can occur\n  while the process exits with daemon threads still running, and also when a submit made before a worker has been\n  started cannot start the worker thread (`Thread.start` raises `RuntimeError`; Python semantics); then"),
# S123
("(orders/eod_squareoff.py L525-526). (3)", "(orders/eod_squareoff.py L526-527). (3)", 1),
# S139
("  AP-28 events queued in the recorder's executors are lost at a stop, and nothing",
 "  AP-28 events queued in the recorder's executors may be lost at a stop (P6-S103), and nothing", 1),
# S142
("BRIEF_P6 name no owner for reports/ or for that script, so they are recorded here as pointers with no owner.",
 "BRIEF_P6 name no owner for reports/ or for that script; the Master System Investigation Index gives reports/ to A15\n  (Paths, index L183) and scripts/backup_restore_drill.py to A03 (Appendix A, L290), so they are recorded here as\n  pointers to A15 (reports/daily_report.py, reports/daily_trade_review.py) and to A03 (scripts/backup_restore_drill.py).", 1),
]
