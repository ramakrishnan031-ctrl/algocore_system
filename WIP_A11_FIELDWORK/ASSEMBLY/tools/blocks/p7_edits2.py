EDITS = [
# S023
("skips on flat (OP L3886-3895) but reads no trade status (OP L3860-3947 holds\n  no store read before the order);",
 "skips on flat (OP L3886-3895) but reads no trade status (before the order\n  its only store read is of the trade's SL/TGT orders rows: `_cancel_trade_resting_exits`, called at OP L3879,\n  `fetch_all` at OP L3835-3840);"),
# S024 row 3
("| conditional: both need the trade flagged (OP L2620 or A12 ORC L4461) and an SL row (P2-M02; map: P2-S173) |",
 "| conditional: TRM needs the flag (OP L2620 or A12 ORC L4461); the exit retry needs a queued entry and an SL row (OP L3536) (P2-M02; map: P2-S173) |", 1),
# S024 row 7
("| conditional (a DELIVERY trade with a day-leg in the fill map exists only after an emergency exit, OP L3977) |",
 "| conditional (a day-leg of a DELIVERY trade enters the fill map after an emergency exit, OP L3977, through the TGT retry's put, OP L2786, after A12's flag ORC L4461, and through restart rehydration of every non-terminal SL/TGT/EOD row with no product test, OP L803-832, e.g. a G5b SL persisted at ORC L3339-3350) |", 1),
# S029
("the only cross-path\n  marker is the EXITING status, written after the emergency order (OP L3960) and not read by OP's other paths",
 "the only cross-path\n  marker is the EXITING status, written after the emergency order (OP L3960) and also, with no order placed, when\n  `determine_close_direction` reports the broker flat (OP L3894; it returns True, OP L3889-3895; such a trade can leave\n  EXITING only through A12's stuck-EXITING check, P7-S044 row 4), and not read by OP's other paths"),
# S035
("the tags passed are `trade_id` for the TGT retry (OP L2738), `EXIT_<trade_id>` for the emergency\n  exit (OP L3934),",
 "the tags passed are `trade_id` for the first placement (OP L2906), the exit retry (OP L3584) and the\n  TGT retry (OP L2738), `EXIT_<trade_id>` for the emergency exit (OP L3936),"),
# S037
("raises (ORC L493-496,", "raises (ORC L494-496,", 1),
("UNKNOWN_IN_FLIGHT trade, core/schema.sql\n  L157-160);", "UNKNOWN_IN_FLIGHT trade, core/schema.sql\n  L158-161);"),
# S038
("E20's \"concurrent callbacks\" in A11 are the order monitor's poll thread (exit fills), the live-feed consumer (exit\n  retry), the TRM thread, the reconciler's threads (CGM) and, at shutdown, the main thread (route (c)). The only\n  writes made atomic across them are the CAS closes (P7-S022 b, c).",
 "E20's \"concurrent callbacks\" in A11 are the order monitor's poll thread (exit fills), the live-feed consumer (exit\n  retry), the TRM thread, the reconciler's threads (CGM), SR's async handlers on the bus's per-type executor threads (SR\n  L113-114; EV L290-298, L354-365), which read the trades row and insert slippage rows while the trade's other paths\n  run, and the main thread: at shutdown (route (c)) and at start-up, where it runs CGM's start pass and adoption prepass\n  (ORC L435-442 via main.py L3961) after the order monitor has started (main.py L3960) with rehydrated exit legs\n  tracked (main.py L3952, L3955). The only writes made conditional on the current state across them are the CAS closes\n  (P7-S022 b, c); besides them, SQLite serialises every write transaction (SS L531), and the gtt_state PRIMARY KEY\n  (core/schema.sql L1220) keeps one row per gtt_id across the fill path and CGM."),
]
