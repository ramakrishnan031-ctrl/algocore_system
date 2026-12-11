EDITS = [
# S043
("- P7-S043 FACT (the KNOWN DEFECT test for section 4). For the reached rows, condition (b) is not established (each\n  duplicate needs a repeated event or an overlap whose occurrence is runtime), so no row carries KNOWN DEFECT\n  (provisional).\n",
 "- P7-S043 FACT (the KNOWN DEFECT test for section 4). No row carries KNOWN DEFECT (provisional) (A01_AUDIT section 1.6).\n  For the rows of P7-S034 with a mechanism (rows 1-3, 5-13), (a) holds, and (b) fails or is not established because the\n  outcome depends on a repeated event or an interleaving. SR's slippage row (P7-S034 row 4): (a) fails, because SR\n  implements no deduplication mechanism, and (c) is not established, because a repeated PositionClosed for one trade\n  is not shown to arise (the three closes are CAS-gated, P7-S034 row 3). `mark_needs_tgt_retry` (row 14): the reset is\n  certain on each call, so (b) holds, but (d) fails, because the outcome matches the method's documented intent\n  (\"Resets the retry counter\", SS L1640-1643).\n"),
# S044 row 4
("| the EXITING status written by OP `_mark_trade_exiting` (OP L3817-3829, after the emergency order, OP L3960) and by SEM",
 "| the EXITING status written by OP `_mark_trade_exiting` (OP L3817-3829, after the emergency order, OP L3960, or with no order when the broker is flat, OP L3889-3895) and by SEM", 1),
("or by this check, not earlier than 30 minutes after the mark (map: P4-S139, P4-S140) | FACT |",
 "or by this check, not earlier than 30 minutes after the mark (map: P4-S139, P4-S140); a trade marked EXITING with no order because the broker was flat is not finished by an exit fill, only by this check (P7-S029) | FACT |", 1),
# S044 row 6
("price from `trades.sl_initial` (ORC L3186); skips on an existing SL row",
 "price from `trades.sl_initial` (ORC L3186); returns without placing when `qty <= 0` or `sl_initial` is None or <= 0 (ORC L3191-3192); skips on an existing SL row", 1),
("a flat broker position (ORC L3247-3255) or no LTP (ORC L3281-3285); places (ORC L3328)",
 "a flat broker position (ORC L3247-3255) or no LTP (ORC L3281-3285); returns a failed action without placing when the quote call raises (ORC L3266-3279); proceeds when the existing-SL query itself raises (ORC L3211-3214); places (ORC L3328)", 1),
# S044 row 8
("after a naked confirmation (ORC L2860) a soft kill and, unless an EOD MARKET row is PENDING/SUBMITTED/OPEN (ORC L2884-2892), an emergency close (ORC L2915) |",
 "after a naked confirmation (ORC L2860), unless an EOD MARKET row is PENDING/SUBMITTED/OPEN (ORC L2884-2892) or the trade is in `_emergency_exit_blocked` (ORC L2899-2913), an emergency close (ORC L2915), then a soft kill (ORC L2917-2924) |", 1),
# S047
("No A11 path then places a TGT for that\n  trade: the trade continues SL-only until its SL fills, A12's square-off or CHECK1.",
 "No A11 path then places a TGT for that\n  trade, with one exception: the exit retry's TGT-only call (OP L3536-3541) needs no flag and places a TGT through\n  `retry_tgt_for_trade` when an exit-retry entry for the trade is still queued (no older than 180 s, OP L3510-3520) and\n  an SL row exists (e.g. G5b's re-placed SL). Otherwise the trade continues SL-only until its SL fills, A12's square-off\n  or CHECK1."),
# S050
("and ORC's checks 1 to 5, CHECK9, G5b and the duplicate-exit check work on `get_all_open_trades`\n  (OPEN/PARTIAL, SS L1432-1466).",
 "ORC's checks 1, 3, 4 and 5 use `local_trades` from `get_all_open_trades`\n  (OPEN/PARTIAL, SS L1432-1466; ORC L858, L881), and CHECK9, G5b and the duplicate-exit check use ORC L978-981; CHECK2\n  iterates the broker positions and reads EXITING trades by symbol only to skip them (ORC L926-937)."),
# S051
("none of them takes an A11 lock\n  except ORC's fallback read under OP's `_fill_map_lock` (ORC L3452-3455).",
 "the A11 locks taken on these threads\n  are OP's `_fill_map_lock` for ORC's fallback read (ORC L3452-3455), OP's `_timeout_recovery_lock` (OP L762, L770),\n  taken by `get_timeout_recovery_trades` and `remove_from_timeout_recovery`, which ORC's in-flight recovery calls (ORC\n  L4179, L4261), and, in the A11 code that ORC calls, CGM's `_lock` (CGM L669, L678) and CG's `_lock` (CG L88, L95,\n  L123, L140, via CGM's `forget` and recreate)."),
# S053
("no A11 statement\n  in this section is labelled KNOWN DEFECT (provisional): condition (b) is not established for P7-S046 to P7-S049\n  (each needs a runtime sequence), and A12's intent is not A11's to judge.",
 "no A11 statement\n  in this section is labelled KNOWN DEFECT (provisional) (A01_AUDIT section 1.6). P7-S046: (a) and (b) hold, because\n  whenever an A12-placed exit fills in the same process, OP returns at L1778-1780 by language semantics, with no\n  runtime sequence needed; (d) is not established: CHECK1 is documented to close a trade whose exit was not relayed (SS\n  L1798-1804), and OP L403-404 records that eod does not populate the fill map. P7-S047: (b) holds whenever CHECK4 runs\n  (it writes no flag, and TRM reads only flagged trades, SS L1695), except the narrow exit-retry case in P7-S047; (d)\n  is not established, because CHECK4's docstring (ORC L2355-2356) names only the SL re-placement. P7-S048 and P7-S049:\n  (b) is not established (a timing window or a G5b skip). A12's intent is A12's."),
]
