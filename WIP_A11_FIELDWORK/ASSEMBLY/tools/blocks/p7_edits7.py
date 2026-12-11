EDITS = [
# S106 row 3
("in: the restore drill lists `smart_tgt_state` (scripts/backup_restore_drill.py L57, index L290) |",
 "in: the restore drill lists `smart_tgt_state` (scripts/backup_restore_drill.py L57) and ST's `innings` (L58) (index L290) |", 1),
# S106 row 14
("the ops dashboard's gtt_state reader (ops_dashboard/backend/readers/db_reader.py L966-975), and scripts/reconstruct_excursions.py,",
 "the ops dashboard's gtt_state reader (ops_dashboard/backend/readers/db_reader.py L966-975), SR's `trade_slippage_log` (written by SR L190) read by reports/daily_trade_review.py L379, L1442, L1797, L1863-1868 and db_reader.py L1482, L1729, L1791, SR's `order_execution_log` (SR L149) read by ops/control_tower/freshness.py L100-103, ST's `innings` (written only through ST L388, L517, L562) read by reports/daily_report.py L127 (`get_innings_for_date`) and db_reader.py L956, L1541, and scripts/reconstruct_excursions.py,", 1),
# S106 row 18
("builds a CncGttPlacer (L583) and calls", "imports CncGttPlacer (L583), builds it (L586) and calls", 1),
# S111
("SEM L75 (the same four) and L76 `('CANCELLED','FAILED','EXPIRED','COMPLETE')`, used at SEM L372\n  and L609;",
 "SEM L75 (`_SL_LIVE_EXCLUDE`, the same four) and L76 (`_RESTING_EXIT_EXCLUDE`,\n  `('CANCELLED','FAILED','EXPIRED','COMPLETE')`), never referenced (their only occurrences are their definitions), with\n  the same sets repeated as separate inline SQL literals at SEM L372 (L76's set) and L609 (L75's set);"),
# S112
("The A11 constructors take the adapter untyped (`Any`;\n  comments name the Zerodha adapter at BEM L74 and SEM L100), and main.py passes the one Zerodha adapter (main.py\n  L3028, L3111, and to STM through `quote_fn` at L2978).",
 "The A11 constructors take the adapter untyped (`Any`, or\n  no annotation for STM, STM L88; comments name the Zerodha adapter at BEM L74 and SEM L100), and main.py passes the one\n  Zerodha adapter (main.py L3028, L3111; to STM itself, `adapter=broker_adapter`, main.py L2974, which its `modify_order`\n  call at STM L596 uses, and through `quote_fn` at L2978; to SR at main.py L3098)."),
# S113 L1-085
("an infinite price raises InvalidOperation in Decimal rounding (routed to the emergency exit on the first placement, escaping the emergency exit itself) or flows into P&L and records.",
 "on the first placement an infinite price meets LIM's band gate when a circuit limit exists (a LONG SL is unplaceable; a SHORT SL is clamped to the upper edge when an upper limit is present) and otherwise raises InvalidOperation in Decimal rounding, both routed to the emergency exit; in the emergency exit itself InvalidOperation escapes; on the exit fill, with a positive entry value, `close_trade`'s ceiling refuses it (OM L588-611; OP L2379-2385); otherwise it flows into P&L and records (P7-S101 rows 1 and 4, P7-S102).", 1),
("  (corrected at check: P7 CHECK A, P7-S113)\n", "  (corrected at check: P7 CHECK A, P7-S113)\n  (corrected at E4: Round 8 record, section 5, P-1)\n"),
# S114 R-08
("A11 constructors type the adapter as `Any` with comments naming the Zerodha adapter (BEM L74, SEM L100); main.py passes the one Zerodha adapter (main.py L3028, L3111).",
 "A11 constructors type the adapter as `Any` with comments naming the Zerodha adapter (BEM L74, SEM L100); main.py passes the one Zerodha adapter (main.py L3028, L3111; STM also gets the adapter at main.py L2974 and SR at L3098).", 1),
# S114 R-06
("(BEM L409; SBM L147, L153, L266; SEM L75-76, L372, L609) differ from one another;",
 "(BEM L409; SBM L147, L153, L266; SEM L372, L609; the SEM L75-76 tuples are unused constants whose sets are repeated inline at L372 and L609) differ from one another;", 1),
# S118
("  5. Rate-limit errors during shutdown route a first placement to the emergency exit and the hard kill (P7-S092).\n",
 "  5. Rate-limit errors during shutdown route a first placement to the emergency exit and the hard kill when they come\n     from the SL leg, or as RateLimitAbortedError from either leg, which on the TGT leg also leaves a live SL with no\n     row (P7-M01); a BrokerRateLimitError on the TGT leg gives SL-only (LIM L475-490) (P7-S092).\n"),
("  11. CHECK4 leaves a partially closed trade SL-only (P7-S047); exits placed",
 "  11. CHECK4 leaves a partially closed trade SL-only (P7-S047), unless the exit retry's TGT-only call (OP L3536-3541)\n      places a TGT while an exit-retry entry is queued; exits placed"),
]
