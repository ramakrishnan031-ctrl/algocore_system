E=[
("**Status:** DRAFT — evidence for the A13 STUDY, first version; not yet checked by the two independent helpers (D-65) and not yet reviewed by ChatGPT.",
 "**Status:** DRAFT — evidence for the A13 STUDY, Revision 1: checked by the two independent helpers (D-65), each finding re-verified by Claude; not yet reviewed by ChatGPT."),
("after the A13 opening gate (D-65; the A13 STUDY, section 1.4).\n",
 "after the A13 opening gate (D-65; the A13 STUDY, section 1.4). Revision 1, 2026-12-22: corrected and completed after the check by the two helpers; new statements KW-S083, KW-S088 and KW-S089 (the A13 STUDY, section 1.5).\n"),
("SM `scripts/system_manager.py`. \"L\"",
 "SM `scripts/system_manager.py`; FM `capital/fund_manager.py`; HS `scripts/healthcheck_server.py`; MIG `core/migrations.py`; FEE `orders/full_entry_engine.py`; OMGR `orders/order_manager.py`; FXT `core/effect_telemetry.py`. \"L\""),
# S005 none; S006
("on `kill_switch_state`); `scripts/check_vm_state.py` L5",
 "on `kill_switch_state`), apart from the schema migration, which rebuilds the table of a database older than version 25 and copies its row unchanged (MIG L116, L254-330); `scripts/check_vm_state.py` L5"),
# S007
("The trading process never reads the row again after its own construction (KS L313 is the only call of `_load_state_from_store`), so a change made by another process while it runs is not seen by it.",
 "The kill switch object never reads the row again after its construction (KS L313 is the only call of `_load_state_from_store`), so no decision of the trading process sees a change that another process makes while it runs. One other part of that process does read the row: its health server (MAIN L4074-4082), at each request for `/health` and for the metrics (HS L49-62, L229-234); after such a change it shows the stored state, not the one in force."),
# S015
("(KW-S064) and stays until an operator clears it (RR-S013).",
 "(KW-S064) and stays until an operator clears it (RR-S013); the exception is a scheduled SOFT_KILL when no trade is counted as open (KW-S065)."),
# S021
("- KW-S021 FACT: entry checks, in the order a signal meets them: the webhook answers 403 for an intraday scanner (WHR L566-568); the signal processor rejects at pre-flight (SP L906-907) and again before placement (SP L1389) and on its other routes (SP L2038, L2206, L2397, L2519); the risk engine rejects with check 1, `KILL_SWITCH` (RE L366-369, L516-519); the order placer checks before it places (OP L1050-1058) and again just before each submit attempt (OP L1335-1343).",
 "- KW-S021 FACT: entry checks, in the order a signal meets them: the webhook answers 403 for an intraday scanner (WHR L566-568); the signal processor rejects at pre-flight (SP L906-907); the risk engine rejects with check 1, `KILL_SWITCH` (RE L366-369, L516-519; called at SP L1315); the signal processor asks again just before the placement (SP L1389); the order placer checks before it places (OP L1050-1058) and again just before each submit attempt (OP L1335-1343). The two other routes of the signal processor have the same checks in the same order (SP L2038, L2145, L2206; L2397, L2481, L2519); at the committed settings they have no source (TB-S020)."),
# S024
("- KW-S024 FACT: `is_active(\"exit\")` has two production callers, both in the reconciler (ORC L2030, L4220). Both use the answer to choose to flatten a recovered or in-flight entry under a HARD_KILL (TB-S064), not to stop an exit; an error in the question is taken as \"no HARD_KILL\" (ORC L2031-2032, L4221-4222).",
 "- KW-S024 FACT: `is_active(\"exit\")` stands in two production places, both in the reconciler; both use the answer to close an entry under a HARD_KILL, not to stop an exit, and take an error in the question as \"no HARD_KILL\" (ORC L2031-2032, L4221-4222). Check 2 (ORC L2030) runs (TB-S064). The other (ORC L4220) is in the recovery of timed-out and crashed entries, which never runs at the committed wiring, because main.py builds the reconciler without the order placer (ORC L301, L321, L844-845; MAIN L3124-3139; A04 CS-08, A10 AX-01, A12 AR-23)."),
# S025
("- KW-S025 FACT: the code that places exits asks no kill question before it places or changes an order: the MIS auto-square-off, the end-of-day exits, the order placer's emergency exit, the exit-order protocols, the reconciler's emergency close, the breach monitor, the structure exit, the smart target and the break-even manager",
 "- KW-S025 FACT: apart from KW-S023, the code that places exits asks no kill question before it places or changes an order: the MIS auto-square-off, the end-of-day exits, the order placer's emergency exit, the exit-order protocols, the reconciler's emergency close and its recovery stop (ORC L3159-3404), the breach monitor and the break-even manager (built by no production code, A11 SB-03, SB-04), the structure exit (off, CFG L634) and the smart target (gets no new trade, A11 SB-02)"),
# S027
("neither blocks an exit order; what HARD_KILL adds is the flatten (section 5) and the flatten choice in the reconciler's recovery. The class text says HARD_KILL means \"block ALL orders\" (KS L6-7, L694), and",
 "neither blocks an exit order, apart from the missing targets of KW-S023; what HARD_KILL adds is the flatten (section 5) and the closing of an in-flight entry by check 2 of the reconciler (TB-S064). The module text and the text of `hard_kill` say HARD_KILL means \"block ALL orders\" (KS L6-7, L694), and"),
# S040
("after `COMPLETE` a further `hard_kill` starts a new one (KS L1188-1198).",
 "after `COMPLETE` a further `hard_kill` starts a new one (KS L1188-1198). The running worker does not read the trades or the positions again (KS L2022-2140), so a position that arises meanwhile gets no exit from it; three texts say otherwise (KS L715-717, L1173-1176, L1181-1186)."),
# S042
("(MAIN L2243-2251), so before the adapter is wired (MAIN L2653) a HARD_KILL changes the state and flattens nothing (KS L1118-1119).",
 "(MAIN L2243-2251), so before the adapter is wired (MAIN L2653) a HARD_KILL would change the state and flatten nothing (KS L1118-1119). At the committed wiring this case does not arise: every part that can raise a HARD_KILL is built later (MAIN L2718, L2998, L3061, L3853; A04 CS-14)."),
# S043
("(KS L93, L1697-1705), with the product of the entry order.",
 "(KS L93, L1697-1705), with the product of the first ENTRY or CO order row, read without an order (KS L1699-1701)."),
# S044-45
("- KW-S044 FACT: a trade with a filled quantity of 0 is skipped and its symbol is marked as handled (KS L1734-1739), so the later sweep also leaves that symbol alone (KS L1921). The entry order resting at the broker is not cancelled: the flatten cancels only orders whose leg is SL or TGT (KS L1606-1611), and the bracket of a cover order (KS L1807).",
 "- KW-S044 FACT: a selected trade with a filled quantity of 0 is skipped and its symbol is marked as handled, so the later sweep also leaves that symbol alone (KS L1734-1739, L1921). This concerns only a trade between the creation of its row as PENDING_FILL (OMGR L236) and the write of PENDING before the broker call (OP L1064-1071), or one whose write of PENDING failed. The trade of an entry that works at the broker is PENDING: the flatten does not select it, does not mark its symbol and does not cancel its entry order, because it cancels only orders whose leg is SL or TGT (KS L1606-1611) and the bracket of a stored cover order (KS L1807)."),
("- KW-S045 INTERPRETATION (from KW-S044): an entry that is still open at the broker when the HARD_KILL comes can fill afterwards; the flatten under way does not look at that symbol again.",
 "- KW-S045 INTERPRETATION (from KW-S040, KW-S044 and KW-S055): an entry that works at the broker when the HARD_KILL comes can still fill. If it fills before the sweep reads the positions, the sweep closes it; if later, the flatten does not see it. While the kill is active, check 2 of the reconciler closes such a position in each cycle as long as its trade is PENDING or PENDING_FILL (TB-S064); once the fill is recorded, the trade is OPEN with a stop and a target, and the kill no longer closes it."),
# S046
("is spared with a CRITICAL line, in both passes (KS L1748-1760, L1928-1937).",
 "is spared with a CRITICAL line, in both passes (KS L1748-1760, L1928-1937). When the same symbol also has an intraday trade, the net figure sent for that trade includes the delivery quantity (KW-S050, KW-S051)."),
# S047
("- KW-S047 FACT: a cover-order trade is closed by cancelling its bracket, never by a reverse order; without a bracket or an order ID it is refused with an alert and reported as failed (KS L1772-1837). In the broker sweep a cover order is always refused with an alert (KS L1938-1968). A failed bracket cancel is retried as a cancel (KS L2058-2079).",
 "- KW-S047 FACT: a trade whose stored product is `CO` is closed by cancelling its bracket; without a bracket or an order ID it is refused with an alert and reported as failed (KS L1772-1837). A cancel that the adapter reports as sent marks the trade EXITING without a read-back (KS L1813-1819, L2063-2069); a failed one is retried as a cancel (KS L2058-2079). In the broker sweep a cover order is always refused with an alert (KS L1938-1968), also when the first pass has just cancelled its bracket and the broker still lists the position, which the summary then counts as UNEXITED (KS L1239-1244). No entry of the order placer is stored with that product: it stores the product of the intent, MIS or CNC, and puts \"co\" into the column `variety` (OP L4657-4673; A04 PR-09), so a cover-order entry of this system would get a reverse order or be spared as delivery; at the committed wiring no entry uses the cover-order protocol (OP L961; MAIN L3061-3087; A10 AS-01)."),
# S048
("NRML maps to DELIVERY, an unknown or missing product to INTRADAY (KS L1852, L1984; CON L5-10).",
 "NRML maps to DELIVERY, an unknown or missing product to INTRADAY (KS L1852, L1984; CON L5-10). For NRML the adapter then sends CNC under the committed configuration, not NRML (ZA L578-602; CFG L142, L155, L157-162; A01 M-30); the log line names the INTRADAY fallback in every case (KS L1402-1408)."),
# S049
("- KW-S049 FACT: for the other trades the flatten cancels the resting SL and TGT orders found in the local `orders` table (KS L1598-1668). `cancel_order` does not raise on a refusal but returns `success=False` (ZA L1027-1029); KS does not read that result (KS L1634) and then writes `CANCELLED` on the local row unless the row is already final (KS L1649-1654).",
 "- KW-S049 FACT: for every trade it does not spare, stored cover orders included (KS L1805, L1858), the flatten first cancels the resting SL and TGT orders found in the local `orders` table (KS L1598-1668). `cancel_order` does not raise on a refusal of the broker but returns `success=False` (ZA L1058-1074); KS does not read that result (KS L1634), counts the order in the line \"cancelled N resting exit order(s)\" and writes `CANCELLED` on the local row unless the row is already final (KS L1649-1668). The rows are read once per trade: a stop or target without a row, or placed afterwards, stays at the broker. When the rows cannot be read, nothing is cancelled and the exit is sent all the same, with a WARNING (KS L1612-1617)."),
# S050
("- KW-S050 FACT: side and quantity come from the broker's current net quantity of the symbol, summed over all its rows and products (PH L27-45, L61-68; KS L1866-1868).",
 "- KW-S050 FACT: in the first pass and in every retry, side and quantity come from the broker's current net quantity of the symbol, summed over all its rows and products (PH L27-45, L61-68; KS L1866-1868, L2094-2096); the sweep uses the quantity and the product of each broker row (KS L1920, L1977-1984)."),
# S052
("the configured buffer (0.01, MAIN L2250), or a MARKET order without a price band when no last price can be read (KS L1366-1383, L1879-1890).",
 "the configured buffer (0.01, CFG L206, MAIN L2250), or a MARKET order without a price band when no last price can be read (KS L1366-1383, L1879-1890). That MARKET order carries no market protection (KS L1882-1890; ZA L639-654); A04 OA-16 and A12 EQ-08 and AR-16 record the broker's published rule against such orders, and whether one was refused is UNKNOWN."),
# S053
("so a LIMIT order that stays unfilled is not retried by it. The final log line \"all N attempted position(s) flat\" is written on the same basis (KS L1246-1249).",
 "so a LIMIT order that stays unfilled is not retried by it. The final log line \"all N attempted position(s) flat\" is written on the same basis (KS L1246-1249); N counts every selected trade except delivery and every row of the sweep, also a trade skipped for a filled quantity of 0 and one found flat without an order (KS L1717, L1734-1739, L1750, L1869-1875, L1976). INTERPRETATION: because the cancel of stop and target comes first, then the read of the position, then the exit (KS L1858, L1866-1868, L1882), a position whose exit fails, stays unfilled or was not sent has neither stop nor target until the reconciler acts (KW-S089)."),
# S054
("The consequences for the end-of-day code and the reconciler are recorded by A12 (EJ-10).",
 "The consequences for the end-of-day code and the reconciler are recorded by A12 (EQ-26, AR-07, AR-26, AR-30). At the broker the orders carry only the fixed tags `ks_hard_kill_exit` and `ks_hard_kill_sweep`, cut to 16 characters, and no trade ID (KS L1889, L2001, L2116; ZA L628-637)."),
# S055
("whose symbol was not handled in the first pass is closed, whatever the local records say (KS L1916-2011). It therefore also reaches the position of a trade that is already EXITING.",
 "whose symbol was not handled is closed, one row per symbol (KS L1921, L1975), delivery (KW-S046) and cover orders (KW-S047) apart, whatever the local records say (KS L1916-2011). It therefore also reaches the position of a trade that is already EXITING. It cancels no resting order and writes no trade status."),
# S056
("at most one in five minutes for the same trade (KS L2025-2040, L1478-1519).",
 "at most one in five minutes for the same trade (KS L2025-2040, L1478-1519); failed exits of the sweep share the key \"sweep\", so only the first of them is alerted (KS L1491-1495, L2009-2011). The retries use the same client; after a refused token they fail for as long as the broker refuses it, because the process never gets a new one (A04 AU-11)."),
# S058
("What follows depends on the call that is refused: a refused order goes to the retry list (KS L1903-1909, L2132-2138); a refused position read gives the local side and quantity (PH L62-63), and a refused price read gives a MARKET order without a price band (KS L1366-1383, L1879-1890).",
 "What follows depends on the call that is refused: a refused order or bracket cancel goes to the retry list (KS L1806-1829, L1903-1909, L2132-2138); a refused cancel of a resting stop or target is only logged (KS L1635-1640); a refused position read gives the local side and quantity (PH L62-63), in the sweep it ends the sweep (KS L2012-2013); a refused price read gives a MARKET order without a price band (KS L1366-1383, L1879-1890)."),
# S059 -> add S088,S089 after
("because the operator's routes stop or precede the process.\n",
 "because the operator's routes stop or precede the process.\n"
 "- KW-S088 INTERPRETATION (from KW-S050, KW-S053, KW-S055 and KW-S056): the flatten never looks for a closing order that is still open, so two can stand side by side: (a) the sweep sends an order for the full broker quantity beside a working exit of the order placer, of a square-off or of the reconciler, because it looks at the position only; on three of the 13 protection routes the placer has just sent its own emergency exit and marked the trade EXITING before the kill (OP L2940-2944, L3622-3626, L3643-3647); (b) a retry after a time-out reads the quantity again but not whether the first order is live; (c) two selected trades of one symbol would each send the whole net figure, a pair that the risk engine's duplicate check normally prevents (RE L788-794). A11 (RQ-13, RQ-14) and A12 (EQ-26, AR-26) hand this point to A13.\n"
 "- KW-S089 FACT: what the reconciler does with the trades the flatten leaves behind, without asking for a kill. (a) A trade still EXITING after 30 minutes (CFG L474) whose position is held goes back to OPEN with a WARNING message; one that is flat is closed as CLOSED_MANUAL and its capital released (ORC L1500-1608; SS L1510-1532). The running flatten does not take the reopened trade up again (KS L2022-2140), although the method's text names \"an active kill switch's own flatten loop\" (ORC L1514-1516). (b) A trade whose exit failed stays OPEN with its stop row marked CANCELLED; in a next 15-second cycle the reconciler places a new stop at the trade's first stop level, or a MARKET order when the price is already beyond it (ORC L999-1005, L3159-3404), if the entry filled more than 10 seconds ago (ORC L174), no live stop is in the broker's list of open orders (a list that cannot be read counts as none), the position is in the broker's list and a quote is there. INTERPRETATION: a retry of the flatten does not cancel that new stop, so exit and stop can work side by side and the later fill can open a reverse position (A12 AR-17, AR-18).\n"),
# S062
("it does not check that the kill it now clears is still its own. A12 records the effect (EM-S047, EQ-02).",
 "it does not check that the kill it now clears is still its own. A12 records the effect (EM-S047, EQ-02). The mark for \"raised by me\" is one field: it is set without a look at what the call did, and an overlapping second run resets it, after which the first run does not clear its kill (EOD L381-392, L537; A12 EQ-06)."),
# S065
("delivery trades included; an error counts as 1 (KS L431-441).",
 "delivery trades included; an error counts as 1 (KS L431-441). Trades in PENDING, UNKNOWN_IN_FLIGHT or EXITING are not counted."),
# S066
("(KS L343-358, L410-424, L443-478);",
 "(KS L343-358, L410-424, L443-478); the new reason repeats the former state, reason and actor, so the row still names the ended kill until the next change (KS L344-347, L411-414);"),
# S068
("- KW-S068 INTERPRETATION (from KW-S030, KW-S036 and KW-S061): when a second cause arises while a kill is active, clearing the first clears both, because the second was never stored; the second blocks again only if its own trigger fires again after the clear.",
 "- KW-S068 INTERPRETATION (from KW-S030, KW-S032, KW-S036 and KW-S061): when a second cause arises while a kill is active, clearing the kill clears both, because only one is stored: the first, or, when a HARD_KILL came over a SOFT_KILL, the second. The cause that was not stored, or was overwritten, blocks again only if its own trigger fires again after the clear."),
# S070
("a call without an exception (KS L842-861).",
 "a call without an exception (KS L842-861). `BrokerTimeoutError` is the broker library's NetworkException or Python's own time-out (ZA L307-311, L325-329); a time-out or lost connection of the HTTP library arrives as a plain `BrokerError` and is not counted (ZA L335-339; A04 OA-01)."),
# S080
("A kill raised before that subscription reaches no subscriber.",
 "An event reaches it only when it is raised in the trading process after that subscription; of the clears, only the end-of-day one is, because `--resume` acts earlier (MAIN L2291) and the two scripts use their own bus."),
# S082
("the code of KW-S031 and KW-S060 does both. A superseded note of 22-Jul-2026 covers the flatten texts (KS L44-54, L59-60), not these two lines.",
 "the code of KW-S031 and KW-S060 does both. A note of 22-Jul-2026 marks the older flatten texts as superseded (KS L44-54, L59-60), not these two lines. KS8 promises the event \"on every state change including resume()\" (KS L29-31); the two automatic clears change the state without it (KW-S066). A comment says that emergency kills \"require manual --resume\" (KS L119-121), against the clear by date (KW-S064).\n"
 "- KW-S083 FACT: each stored raise adds 1 to an in-memory counter `kill_switch` of the effect telemetry (KS L271, L972-976); the counts are written to the log at a clean stop only (MAIN L1665; FXT L219). The list of expected counters, `config/expected_managers.yaml`, calls this one \"expected-active\", because the 15:15 trip gives at least one per trading day (its L31-37)."),
# S085
("Inside the lock KS calls only the store and the logger, so",
 "Inside the lock KS calls only the store, the logger and an in-memory counter, so"),
# S086
("The daily-loss callback runs while the fund manager's lock is held (TB-S033);",
 "The daily-loss callback runs while the fund manager's lock is held (TB-S033); so does the HARD_KILL of a broken capital sum raised in `reserve`, when the signal processor holds the same lock around the call (TB-S051);"),
# U01
("Legacy documents make claims about past kills (HISTORICAL; the inventory, section 5).",
 "Legacy records make claims about past kills, some with counts and dates, which do not all agree (HISTORICAL; the inventory, IV-S036)."),
# P
("- KW-P03: a second cause is not stored and is cleared with the first (KW-S030, KW-S036, KW-S068).",
 "- KW-P03: only one of two causes is stored, and both are cleared together (KW-S030, KW-S032, KW-S036, KW-S068)."),
("- KW-P07: the flatten's selection: zero-filled entries, the unread cancel result, the empty position list, no follow-up to the fill, no second sweep, \"fetch_failed\" without retry (KW-S043 to KW-S045, KW-S049 to KW-S056).",
 "- KW-P07: the flatten's selection and order of steps: the working entry that is neither selected nor cancelled, the unread cancel result, stop and target gone before the exit is sure, the empty position list, no follow-up to the fill, no second sweep, \"fetch_failed\" without retry, two closing orders side by side, and what the reconciler does afterwards (KW-S043 to KW-S045, KW-S049 to KW-S056, KW-S088, KW-S089)."),
("- KW-P10: the module texts that no longer describe the code (KW-S042, KW-S082).",
 "- KW-P10: the module texts that do not describe the code: KW-S040 (new positions, and the WARNING \"re-running cancellation\", KS L738-742), KW-S042, KW-S082."),
]
