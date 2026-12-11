EDITS = [
# S054 row 1
("| event `avg_fill_price`; SL and TGT from the fill-map entry (OP L2872-2880); LIM's placeability gate",
 "| event `avg_fill_price`; SL from the fill-map entry; TGT recomputed from both with the entry's R:R (OP L2872-2879); LIM's placeability gate", 1),
# S055 row 1
("| 1 | trades.status terminal | OP close from an exit-leg fill event (OM L661); CGM from the broker GTT list and holdings (SS L2433); A12 CHECK1 from broker positions (SS L1818); A12 stuck-EXITING revert (SS L1528); KS (A13's) |",
 "| 1 | trades.status terminal | OP close from an exit-leg fill event (OM L643-661); CGM from the broker GTT list and holdings (SS L2432-2433); A12 CHECK1 from broker positions (SS L1813-1818). Writers of the same column that write no terminal status: A12 stuck-EXITING revert (OPEN, SS L1524-1528); KS (A13's; EXITING only, KS L1535-1543); OP (OP L3823) and SEM (SEM L354, unreached), EXITING with no from-state predicate |", 1),
# S055 row 4
("SEM L396-402 (no predicate; unreached) | none between OM and the others |",
 "SEM L396-402 (no predicate; unreached); A13's local CANCELLED after the kill-switch cancel (KS L1649-1654, non-terminal predicate) | none between OM and the others |", 1),
# S055 row 5
("A12 recovery adoption (SS L1534-1581) | CHECK4's CAS",
 "A12 recovery adoption (SS L1534-1581); A12 recovery under kill (SS L1599-1608, in the method at SS L1583-1614) | CHECK4's CAS", 1),
# S055 row 6
("| 6 | gtt_state status | CG at placement (CG L203-217); CGM from the broker list (CGM L555, L605, L631);",
 "| 6 | gtt_state status | CG at placement (CG L203-217); CGM's adoption insert, which creates an ACTIVE row (CGM L233-245; SS L2314-2338, default 'ACTIVE' L2327); CGM from the broker list (CGM L555, L605, L631);", 1),
# S055 row 8
("A12 CHECK1 (ORC L1366) | the close CAS decides which runs (P7-S022) |",
 "A12 CHECK1 (ORC L1366); A12 CHECK4's partial release for the closed portion (ORC L2470; docstring L2358-2365) | the close CAS decides which of the closing releases runs (P7-S022); CHECK4's partial release is guarded by CHECK4's `qty_filled` CAS (ORC L2412-2418), not by the close CAS |", 1),
# S056
("the emergency exit's EOD leg (put at OP L3976-3984 with the entry's\n  `order_protocol`) or a rehydrated row (FH-37).",
 "the emergency exit's EOD leg (put at OP L3976-3984 with the entry's\n  `order_protocol`), the TGT retry's day TGT (after A12's flag, ORC L4461, `retry_tgt_for_trade` places it through LIM;\n  FEE's TGT-only path has no DELIVERY gate, FEE L213-236; the leg is put in the fill map with\n  `order_protocol=\"LIMIT_TRIPLE\"`, OP L2786-2794; P7-S024 row 7) or a rehydrated row (FH-37)."),
# S060
("while G5b first trusts the broker's open orders (ORC L3435-3442);",
 "while G5b runs only when the table shows no SL row (ORC L1001-1003), re-checks the table for a non-terminal SL\n  row (ORC L3200-3210) and consults the broker's open orders only after that (ORC L3238 -> L3435-3442);", 1),
("corrected by CGM only in hours and on its cadence (ORC L669-689), and not for a trade without an ACTIVE row",
 "corrected by CGM in hours on its cadence (ORC L669-689, which returns when out of hours, L676-681) and at\n  start-up through `reconcile()` (ORC L435-439; `in_hours` from CGM's own predicate, CGM L108-112; out of hours that\n  pass queues the recreate instead of placing it, CGM L531-535), and not for a trade without an ACTIVE row", 1),
# S061
("The exit-fill close and the TGT retry read `trades.entry_actual_price`\n  (OP L2323, L2705);",
 "The exit-fill close, the TGT retry and CGM's GTT close (for P&L) read\n  `trades.entry_actual_price` (OP L2323, L2706; CGM L558-560, used at L567-593);"),
# S063
("P7-S056 fails condition (c) unless a DELIVERY trade's emergency exit\n  ran (it needs a GTT refusal on the fill path, map: P5-S037), and condition (b) for the capital consequence is A09's;\n  no statement",
 "For P7-S056 (A01_AUDIT section 1.6), condition (c) is\n  conditional rather than failing, with `delivery_enabled: true` committed (SYS L155): the case arises after a DELIVERY\n  trade's emergency exit (it needs a GTT refusal on the fill path, map: P5-S037), when A12's recovery adoption flags a\n  DELIVERY trade (ORC L4461) and the TGT retry places a day TGT with protocol LIMIT_TRIPLE (OP L2786-2794; FEE L213-236\n  has no DELIVERY gate; P7-S056), or from a rehydrated row (OP L803-832); conditions (b) and (d) for the capital\n  consequence are A09's (pointer), so the label is withheld; no statement"),
# S064 row 4
("| FACT; its other readers are A01's and A09's (main.py L2695-2698, L3458-3464; map: P5-M01) |",
 "| FACT; its other readers are A01's and A09's (main.py L2695-2698, L3458-3464; map: P5-M01), A04's master delivery lock (main.py L2406 passes it to the broker adapter; comment main.py L2405) and main.py's boot alert (main.py L3190-3215) |", 1),
]
