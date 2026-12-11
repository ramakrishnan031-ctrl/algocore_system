EDITS = [
# S009 row 1
("| order-monitor (OrderFilled published at MON L999-1000); main at shutdown only through route (c) events (map: P1-M01) | yes |",
 "| order-monitor only (MON L508-511, L777, L999-1012): OP L2370 is reached only from `_on_order_filled` (OP L1786), and in a Live process OrderFilled is published only by MON `_handle_complete` (MON L999-1012), called only from `_process_order` (MON L777) on the poll thread; the shutdown route (c) on main publishes OrderStatusChanged for ENTRY legs (MON L551, L564) and leads to a first placement (OP L2071-2072), never to a close | yes |", 1),
# S010
("the entry-side final status (OP L4448), all\n  through OM `update_trade_status` (OM L709-716, no predicate). Search:",
 "the entry-side final status (OP L4448), all\n  through OM `update_trade_status` (OM L709-716, no predicate), and OPEN through OM `record_entry_fill`, which writes\n  `status = 'OPEN'` with no from-state predicate (OM L409-421; callers OP L1867 (route (b)), L2057 (route (c)) and L2139\n  (route (a)), A10's entry-fill handling; the search finds OM L412). Search:"),
# S012 row 5
("| sl_trail_count | OP L2496-2504 (copied from smart_tgt_state) |",
 "| sl_trail_count | OP L2494-2502 (SELECT L2494-2497, UPDATE L2499-2502; copied from smart_tgt_state) |", 1),
# S013
("INTERPRETATION: on a CLOSED trade the flag\n  stays 1 with no reader in the trading process apart from the report and pre-flight counts (scripts/preflight/checks/\n  state.py L146-152 counts every row with the flag, whatever the status).",
 "INTERPRETATION: on a CLOSED trade the flag\n  stays 1 with no decision reader: SS `get_trade_for_tgt_retry` L1718 selects `needs_tgt_retry` for OP\n  `retry_tgt_for_trade`, which never uses it (OP L2679-2724), and reports/daily_trade_review.py L491 and the pre-flight\n  count read it (scripts/preflight/checks/state.py L146-152 counts every row with the flag, whatever the status)."),
("readers are A15's\n  reports/daily_trade_review.py L489-491 and SS `get_trade_for_tgt_retry` L1718).",
 "the only non-test\n  readers are A15's reports/daily_trade_review.py L489 and L550)."),
# S014 row 3
("| INSERT EOD row (emergency exit) | OM `insert_order` (OM L289-337, 'PENDING' L323) from OP L3965 |",
 "| INSERT EOD row (emergency exit) | OM `insert_order` (OM L289-337, 'PENDING' L324) from OP L3965 |", 1),
# S015
("A12 ORC L507, L1775 and SS L1125 (called by A12), A12 orders/eod_squareoff.py L902, L997",
 "A12 ORC L507, L1775, A12's inserts of exit-leg rows through OM `insert_order` (G5b's SL row,\n  ORC L3339; CHECK9's 'EOD' MARKET row, ORC L3095), A12 orders/eod_squareoff.py L902, L997", 1),
("(outside the trading process). Search: git grep\n  (D-07) of \"UPDATE orders\", \"INTO orders\" and \"update_order_status(\" in non-test *.py.\n",
 "(outside the trading process). SS L1125 (`cancel_stale_paper_orders`, called under `if is_paper:` at\n  main.py L3948-3949) is paper-only and is not traced (Document 08, section 2). Search: git grep (D-07) of \"UPDATE\n  orders\", \"INTO orders\", \"update_order_status(\", \"insert_order(\" and \"insert_orders_atomic(\" in non-test *.py.\n"),
("  (corrected at check: P7 CHECK A, P7-S015)\n", "  (corrected at check: P7 CHECK A, P7-S015)\n  (corrected at E4: Round 8 record, section 5, P-5)\n"),
]
