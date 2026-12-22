E=[
("**Status:** DRAFT — evidence for the A13 STUDY, first version; not yet checked by the two independent helpers (D-65) and not yet reviewed by ChatGPT.",
 "**Status:** DRAFT — evidence for the A13 STUDY, Revision 1: checked by the two independent helpers (D-65), each finding re-verified by Claude; not yet reviewed by ChatGPT."),
("CL `core/config_loader.py`. \"L\"",
 "CL `core/config_loader.py`; OPL `orders/order_protocol_limit.py`; PS `capital/position_sizer.py`; ET `signals/entry_throttle.py`; EG `screening/entry_gate.py`; GTT `orders/cnc_gtt.py`; CTL `strategies/control.py`; MBL `core/mis_blocklist.py`; SCR `screening/secondary_screener.py`; INV `capital/invariant.py`. \"L\""),
# table rows
("| feed gap, reconnects used up, no ticks | TB-S044 |", "| feed gap; reconnects used up in market hours; no ticks after a first one | TB-S044 |"),
("| an order the broker no longer knows, or a refused time-out cancel | TB-S036 |", "| an order the broker no longer shows, or a refused cancel of an entry | TB-S036 |"),
("| a position without its stop at the broker | TB-S061 |", "| a recorded stop that is no longer open at the broker | TB-S061 |"),
("| two active broker triggers for one trade | TB-S061 |", "| two or more triggers recorded locally as ACTIVE for one trade | TB-S061 |"),
("| capital difference of Rs 1,000 or more, or three smaller ones | TB-S050 |", "| capital difference of Rs 1,000 to below 2,500, or three of Rs 250 to below 1,000 | TB-S050 |"),
("| violations in the evening check | TB-S063 |", "| one of six checks of the evening script fails | TB-S063 |"),
("| three failed order polls in a row | TB-S022 |", "| three failed order polls, or three authentication failures, in a row | TB-S022, TB-S024 |"),
("| protection could not be placed or recorded after a fill | TB-S053 |", "| a stop could not be placed, or a placed leg not recorded or watched, after a fill | TB-S053 |"),
("| the capital sums do not agree | TB-S051 |", "| the capital sums do not agree by more than Rs 1, or a part is below minus Rs 1 | TB-S051 |"),
# S002
("The dashboard code forwards pause, resume and stop requests to a control service that has no server in the baseline (`ops_dashboard/backend/api/operations.py` L46-87;",
 "The dashboard code forwards five requests (pause and resume of entries, full stop, a strategy on or off, a change of limits) to a control service that has no server in the baseline (`ops_dashboard/backend/api/operations.py` L46-87;"),
("search for `/control/`).\n",
 "search for `/control/`). Legacy texts call a SOFT_KILL set by the operator while the service is stopped \"the documented way\" to park the system and claim one on 16-Jul-2026 (LP L42-46; HISTORICAL, IV-S036); no script of the baseline offers it.\n"),
# S012
("the five callback factories send their own message besides the kill switch's alert:",
 "the five callback factories send their own message, for a SOFT_KILL besides the kill switch's alert:"),
("A notifier failure is logged and does not stop the callback.",
 "In the critical-failure, force-close and orphan callbacks the message is not reached when the unguarded kill call raises. A notifier failure is logged and does not stop the callback."),
# S020
("sizing, risk, reservation and placement of an entry. Exits, the reconciler, the order monitor and the scripts do not feed it.",
 "sizing, risk, reservation and placement of an entry. Exits, the reconciler, the order monitor and the scripts do not feed it. INTERPRETATION: only the seven lines around the placement (SP L1479, L1491, L1535, L2277, L2285, L2572, L2580) can receive a counted type, because the risk engine and the fund manager make no broker call and the sizer catches its only one (PS L389-423); the last four stand on the gate and retest routes, which have no source at the committed settings (CFG L529; EG L122-124; A09 FL-07)."),
# S021
("so one signal can add up to four counts.",
 "so one signal can add up to three counts at the committed values: the third raises the kill, and the next run of the signal is refused (SP L906; A07 RP-01)."),
# S022
("The callback raises HARD_KILL (MAIN L736-739; wiring L3006, L3008).",
 "The callback raises HARD_KILL (MAIN L736-739; wiring L3006, L3008). Also counted are the limiter's own refusal after a wait of 30 seconds, when no broker call was made, and, during a stop, its aborts (RL L204-244; A04 RL-02, RL-03). The stop takes effect after the current pass: every further failed order in it calls the callback again (OM L618-630; A04 MO-07 (c))."),
# S025
("after either breaker the 15:15 check stops too, because it runs in the same loop, and the fills of later exits, those of the flatten included, are no longer polled by the monitor in that process.",
 "after either breaker everything that the monitor does ends in that process: the recording of entry fills and so the placing of the first stop and target, the cancels of entries at the time-out, at a partial fill and after a price move, the polling of resting stops and targets, and the 15:15 check (OM L602-630, L910-940, L999-1012, L1074-1207; A04 MO-07). A working entry, which the flatten does not cancel (KW-S044), can then fill without a record, a stop or a target; only check 2 of the reconciler is left (KW-S045). The flatten's own exits are never on the monitor's list (KW-S054)."),
# S026
("The kill call is not wrapped; an exception ends in the cycle's own handler (ORC L652-654).",
 "The kill call is not wrapped; an exception ends in the cycle's own handler (ORC L652-654). Only a cycle that reaches its end updates the count (ORC L1067); one ended by another error of the position read (ORC L849-856) neither adds nor sets back."),
# S027
("\"soft_kill -- handled in code, not here\" (BL L5, L25-29). A04 records it (RL-01, RL-02).",
 "\"soft_kill -- handled in code, not here\" (BL L5, L25-29). Without any count, however, one 429, time-out or client-side refusal can raise a kill at once: on the placement of a stop after a fill a HARD_KILL (OPL L381-408; OP L2909-2944), and, as a refused cancel of an entry (a refusal of the limiter apart), an orphan SOFT_KILL (TB-S036). A04 records it (RL-01, RL-02)."),
# S028
("- TB-S028 INTERPRETATION (from TB-S020 to TB-S027): one broker outage meets three separate counters with different answers: entry time-outs give SOFT_KILL after three in the whole process life; failed order polls give HARD_KILL after three in a row; three authentication failures give SOFT_KILL from the reconciler and HARD_KILL from the order monitor, whichever comes first. The counters do not know of each other.",
 "- TB-S028 INTERPRETATION (from TB-S020 to TB-S027 and TB-S042): one broker outage meets four separate counters in three components, and the token check, which counts nothing; none knows of the others. Entry errors of the two counted classes give SOFT_KILL after three in the whole process life; failed order polls of every class but time-out and authentication give HARD_KILL after three without a successful poll between them; authentication failures give HARD_KILL from the order monitor after three polls, SOFT_KILL from the reconciler after three cycles and SOFT_KILL from the token check at its first refusal. With an order on the watch list the order monitor comes first and the kill is hard; without one it is soft (A04 AU-10)."),
# S030
("and a restart after 15:15 fires it again (A04 MO-17).",
 "and a restart after 15:15 fires it again (A04 MO-17). A refused or failed cancel only writes a CRITICAL line: the entry stays on the watch list and can still fill, this step does not try it again that day, and the callback follows all the same (OM L843-861)."),
# S031
("It stays active after the session; it is cleared at the next start (RR-S012, RR-S014).",
 "It stays active after the session; it is cleared at the first start of a later day, and at a start of the same day when no OPEN, PARTIAL or PENDING_FILL trade exists in the local records (RR-S012, RR-S014; KW-S065)."),
# S032
("- TB-S032 FACT: daily loss: after each release of a closed trade the fund manager reads the day's realised net P&L from the database and, when it is at or below minus the limit (`daily_loss_limit_pct` times the current total), calls the callback (FM L1337-1361). There is no \"already fired\" mark: every later release on that day with the figure still below the limit calls it again.",
 "- TB-S032 FACT: daily loss: after each release of used capital (a closed trade, or a part closed outside the system, ORC L2470), when the capital check of that release has passed and the total is above 0, the fund manager reads the day's realised net P&L from the database and, when it is at or below minus the limit (3 % of the current total, `daily_loss_limit_pct`, CFG L316), calls the callback (FM L1330-1361). There is no \"already fired\" mark. But the callback's own square-off books a counter-entry that sets the day's figure to 0 (EOD L529-534; FM L1687-1716; A09 FL-10, A12 EQ-07). So it is called again on that day only when the losses booked afterwards reach the limit, or at every release when that reset did not happen."),
# S034
("so between the two there is a short time without a kill.",
 "so between the two there is a short time without a kill. In that time the releasing thread still holds the capital lock (FM L1345-1361), so only a signal that was already reserved can pass (SP L1307-1344). A complete square-off started here takes the place of the one of 15:17 (EOD L269-288; A12 EQ-07). What a stop of the process inside this sequence leaves is RR-S087."),
# S036
("- TB-S036 FACT: orphan: three empty order histories in a row for one order, confirmed by a second read, or a refused cancel at the fill time-out, call the orphan callback (OM L705-757, L1107-1126). It raises SOFT_KILL.",
 "- TB-S036 FACT: orphan: five places call the orphan callback, which raises SOFT_KILL: three empty order histories in a row (fixed in code, OM L709) and then a list of the broker's open orders that does not hold the order (OM L746-757) or cannot be read (OM L720-733, \"fail-safe\"); a refused cancel of an entry's rest at its first partial fill (OM L911-939) or after 5 minutes of a partial fill (OM L943-977; CFG L739), both only on the broker status PARTIAL (UNKNOWN whether the broker sends it, A04 MO-02); a refused cancel at the fill time-out of an entry, 60 seconds (OM L1107-1126; CFG L194)."),
# S041
("- TB-S041 FACT: a probe that cannot read the broker's time skips the cycle (CSP L111-131), so a lasting failure of the source never leads to a kill.",
 "- TB-S041 FACT: a probe whose call fails skips the cycle (CSP L111-131), and an answer without a time header is replaced by the local clock, so it counts as a sample without skew (ZA L1725-1728); a lasting failure of the source therefore never leads to a kill."),
# S044
("- TB-S044 FACT: the live feed calls the critical-failure callback on a gap of more than 10 minutes at a reconnect (LF L416-424), when the reconnects are used up (LF L472-480) and when no tick has come for the configured time while connected (LF L740-782); each raises SOFT_KILL \"live_feed: …\" (MAIN L669-671).",
 "- TB-S044 FACT: the live feed calls the critical-failure callback on a gap of more than 10 minutes at a reconnect, at any hour (LF L416-424); when the reconnects are used up inside market hours, outside them a WARNING only (LF L442-480); and when, after a first tick, none has come for 30 seconds (the feed's own default, LF L49; no setting) while connected and inside the entry window, once per episode (LF L735-782). Each raises SOFT_KILL \"live_feed: …\" (MAIN L669-671). Ticks come only after a token has been subscribed, and the only caller of that is the placer's exit retry (OP L3397-3404; LF L173-197; A05 LF-17), so without such a retry the no-tick route cannot act."),
# S045
("(MAIN L2927-2938) and no later line sets one, so these three only log.",
 "(MAIN L2927-2938) and no later line sets one: the queue route only logs, the consumer route logs after one restart of the thread has failed (LF L638-667), and the used-up-reconnect route writes nothing of its own."),
# S050
("and acts only on three fund-manager sources (DH L66-70); other sources are logged at INFO (DH L149-162).",
 "and acts only on three sources (DH L66-70): two published by the fund manager's one balance synchronisation, at 09:15 of a trading day (FM L1487-1517; MAIN L973-1039), and one by the reconciler's check 7, one event for each reservation whose amount differs (ORC L4048-4053). Other sources are logged at INFO (DH L149-162)."),
("One sample is enough for the soft and the hard tier. A failing kill is caught (DH L238-260).",
 "That count is not set back by the kill it raises, so after a clear in the same process the next such event raises it again (A09 LR-14). One sample is enough for the soft and the hard tier: a broker margin answer without the field `net` is read as Rs 0, so at 09:15 the difference is then the whole cash (ZA L1518-1524; A09 LR-02), and a change of the broker's cash between the start and 09:15, a deposit too, counts as well (A09 LR-03). A failing kill is caught (DH L238-260)."),
# S051
("both after the capital lock is released (FM L987-993, L2476-2481) and both with the kill call caught.",
 "both after the method's own hold of the capital lock ends (FM L987-993, L2476-2481) and both with the kill call caught; when the caller holds `portfolio_lock`, the same lock, as the signal processor does around `reserve` (SP L1307-1344), the lock is still held (FM L354, L427-443)."),
("The second route's `on_critical_failure` is not wired (MAIN L2718-2736).",
 "The sums are \"broken\" when available, reserved and used together differ from the total by more than Rs 1.0, or when one part of a bucket is below minus Rs 1.0 (FM L157, L2427-2465; INV L154-205); the test runs after every change of the figures (FM L616, L677, L760, L873, L978, L1162, L1331, L1523, L1879), and the change is not taken back, so each later change calls `hard_kill` again. A commit that fails because of a broken sum calls both routes; the reason of row 22 stays in the row (FM L994-995, L1024-1028; KS L738-753). After a failed commit the fill handler goes on: it records the fill and places stop and target while the flatten runs (OP L2116-2171; A10 AL-15, A11 FP-36). The second route's `on_critical_failure` is not wired (MAIN L2718-2736)."),
# S053
("It never raises; without a kill switch it logs CRITICAL (OP L3795-3815).",
 "It never raises; without a kill switch it logs CRITICAL (OP L3795-3815). The four cover-order sites are not reached at the committed wiring (KW-S047). On the first placement of the three legs a target alone that cannot be placed raises no kill (OP L2554-2577, L2955-2975); on the exit-retry path it does, because the row without an order ID makes the insert of both rows fail (OP L3664-3703; A11 RQ-11). A leg refused by the last-price check is queued and tried again at the next ticks; the third refused retry gives the emergency exit and the kill, and an entry of that queue older than 180 seconds is dropped without a kill (OP L450, L469, L2909-2919, L3491-3530, L3590-3626). A stop that the day's price band would put on the wrong side of the fill is not sent; the emergency exit and the kill follow at once (OPL L323-345; A11 FP-27)."),
# S054
("- TB-S054 FACT: on three of these routes an emergency market exit runs first (OP L2940-2944, L3622-3626, L3643-3647);",
 "- TB-S054 FACT: on three of the 13 routes the placer sends an emergency exit first: a LIMIT order 1 % through the last price, a MARKET order when no price can be read, and none when the broker shows the position flat (OP L2940-2944, L3622-3626, L3643-3647, L3886-3910);"),
("The cover-order target failure raises the kill without that exit (OP L3202-3220).",
 "On four routes the placed legs are cancelled first (OP L2608-2611, L3038-3042, L3267-3268, L3698-3702); then the flatten is the only close. For a delivery trade the failed protection is its one broker trigger (FEE L146-177; GTT L236-262), and the flatten of the kill that follows spares exactly this position (KW-S046); INTERPRETATION: if the emergency exit failed or stays unfilled, nothing of the kill closes it."),
# S055
("- TB-S055 INTERPRETATION (from TB-S050 to TB-S054): the seven capital and protection causes of rows 10, 12 and 19 to 23 store",
 "- TB-S055 INTERPRETATION (from TB-S050 to TB-S054 and TB-S061): the eight capital and protection causes of rows 10 to 12 and 19 to 23 store"),
# S060
("When it is raised, the scheduled 15:15 kill is normally already active (15:17 against 15:15, CFG L740; the end-of-day time is A12's), so it then neither raises nor clears.",
 "When it starts at its scheduled time (15:17; A12's) and the 15:15 kill is active, it neither raises nor clears one."),
# S061
("- TB-S061 FACT: reconciler and trigger monitor: a position whose stop is missing at the broker gets an emergency close and then a SOFT_KILL, with the call caught (ORC L2915-2926; repeated each cycle while the state lasts, as a no-op); two active broker triggers for one trade raise SOFT_KILL, also caught (CGM L134-142, L720-728).",
 "- TB-S061 FACT: reconciler and trigger monitor: an OPEN or PARTIAL trade whose recorded stop is no longer in the broker's list of open orders, delivery with an active trigger and trades with a completed exit order apart, is looked at a second time (the stop's history, the position). When that shows neither a filled stop nor a flat position (a failed read shows neither), it gets an emergency close (skipped when one is pending, when an earlier one ended as final or unknown, or when the position cannot be read), then a SOFT_KILL with the call caught, and a CRITICAL message; all of it is repeated each cycle while the state lasts (ORC L978-1005, L2802-2942, L2963-3065). A trade without any recorded stop gets a new stop instead and raises no kill (KW-S089). More than one trigger recorded locally as ACTIVE for one trade (table `gtt_state`) raises SOFT_KILL, also caught, and sends a CRITICAL message on every pass whose broker read succeeded (CGM L122-142, L720-728)."),
# S062
("but its only caller passes `kill_switch=None` (RPL L366).",
 "but its only caller passes `kill_switch=None` (RPL L366). The stored note then says \"SOFT_KILL triggered.\" although none was raised (RPL L230-235, L287-296), and no schedule of the baseline starts the script (A12 EJ-01)."),
# S063
("in its own process (SM L950-964, L1335). When a kill is already active it returns True and stores nothing (SM L956-958).",
 "in its own process, at 18:45 from Monday to Friday, when one of six checks fails: positions at a time, trades, day loss or position value over the limit, the database integrity check, a HARD_KILL active or logged that day (SM L236, L250, L267, L283, L443, L598, L950-964); not with `--no-soft-kill` or `--dry-run` (SM L1334-1335). When a kill is already active, on an ordinary day the one of 15:15, it stores nothing (SM L956-958), although the report says \"SOFT_KILL triggered for tomorrow\" (SM L900-901)."),
# S064
("- TB-S064 FACT: under a HARD_KILL the reconciler flattens a recovered or in-flight entry instead of adopting it, spares delivery and refuses cover orders (ORC L2008-2223, L4428-4432, L4482-4526). The kill choice is A13's interface; the recovery is A10's and A12's.",
 "- TB-S064 FACT: under a HARD_KILL check 2 of the reconciler closes a broker position whose only local record is a PENDING or PENDING_FILL trade, instead of leaving it to the order monitor; it spares delivery and refuses cover orders (ORC L926-946, L2008-2223). It decides anew in every 15-second cycle that still sees the position, without a memory, a row or a cancel of the order before (A12 AR-26); a position whose trade is FAILED, CANCELLED or UNKNOWN_IN_FLIGHT is not reached (A12 AR-28). The same choice in the recovery of timed-out entries is not reached at the committed wiring (KW-S024) and has no product test (ORC L4428-4432, L4482-4526). The kill choice is A13's interface; the recovery is A10's and A12's."),
# S070
("- TB-S070 FACT: a SOFT_KILL always tries an alert from the kill switch (KW-S031). A HARD_KILL has none of its own (KW-S034): the operator's message comes from the caller for row 18 only (MAIN L744-749); for rows 19 to 23 the code around the call writes CRITICAL log lines and sends no message that names the HARD_KILL (OP L1539-1561, L3795-3815; FM L1010-1040, L2493-2508; DH L208-260).",
 "- TB-S070 FACT: a SOFT_KILL that changes the state tries an alert when a notifier is wired (KW-S031); the evening script's object has none (SM L955). A HARD_KILL has none of its own (KW-S034): the operator's message comes from the caller for row 18 only (MAIN L744-749). For row 19 the placer sends a WARNING \"ORDER REJECTED\" for the symbol \"unknown\" and writes no CRITICAL line of its own, although the entry is at the broker (OP L1539-1561, L4422-4437). For rows 20 to 23 the code around the call writes CRITICAL log lines (row 20 at each call site, for example OP L2923-2938, L3028-3037; FM L1010-1040, L2493-2508; DH L208-260) and sends no message that names the HARD_KILL."),
# S071
("the signal worker in row 7; and",
 "in row 7 the pipeline's own handler, which marks the signal PLACEMENT_FAILED and releases the reservation (SP L1233-1246; A06 EV-04); and"),
("(OM L871-875, L1125-1126), and it runs before the order is removed from the watch list on the first route.",
 "(OM L871-875, L1125-1126); the exception ends in the monitor's per-order handler (OM L623-630), and on the empty-history route the order then stays on the watch list, so the callback runs again in the next pass."),
# S080
("tested before 12:00 only (SG L49-87; CFG L732-736).",
 "tested before 12:00 only (SG L49-87; CFG L732-736). The loss is gross and counts closed trades only (SG L94-101); a strategy without a losing day in those 10 days is never paused (SG L74-75, L125-126)."),
# S081
("- TB-S081 FACT: the risk engine holds three day limits that refuse entries",
 "- TB-S081 FACT: three of the risk engine's limits are day limits that refuse entries"),
("the day's loss before a trade (RE L684-731) and the day's number of trades",
 "the day's loss before a trade (3 % of the current total; for a delivery entry its own key, also 3 %, CFG L316-317; RE L328, L684-731) and the day's number of trades"),
("Their figures are read at each decision and end with the day;",
 "Their figures are read at each decision and end with the day; the day's loss is set to 0 earlier by any end-of-day or daily-loss square-off that completes (TB-S032);"),
# S082
("- TB-S082 FACT: other failure counters found by the search only log or alert and raise no kill: the smart target's failed changes per trade (3, CFG L646; its callback is not wired, MAIN L2973-2988), the break-even manager's per trade (a WARNING each time the retries are used up, `orders/breakeven_manager.py` L348-376), the target-retry",
 "- TB-S082 FACT: other failure counters found by the search raise no kill. Two act on an entry: check 6 of the reconciler marks it FAILED and releases its capital when its order is missing from the broker's open orders in three cycles in a row (ORC L2597-2708; A12 AR-14), and the entry gate gives up a waiting signal after three failed quotes in a row (EG L435-455; without a source at the committed settings). The others only log or alert: the smart target's failed changes per trade (3, CFG L646; its callback is not wired, MAIN L2973-2988), the break-even manager's per trade (`orders/breakeven_manager.py` L348-376; built by no production code, A11 SB-03), the target-retry"),
("They are A11's and A05's.\n",
 "They are A11's and A05's.\n"
 "- TB-S083 FACT: the other limits that stop entries without touching the kill switch, as pointers to their owners (A02, A06, A07, A09, A10). Counts and limits: open positions (5) and open delivery positions (3), delivery entries a day (5) (CFG L271, L283-284; RE L543-618, L652-658); positions per strategy (2 by default; SP L744-779) and one trade per symbol, direction and book a day (CFG L302; SP L802-864); the entry throttle, in memory: 20 seconds between entries, 3 in 60 seconds, 300 seconds per symbol (CFG L350-353; ET L37-115); the webhook's limit per address (WHR L495-504; CFG L340-342) and its answer 503 from 80 % of the 300 places of the signal queue (WHR L570-578; CFG L124-126); a signal dropped as QUEUE_FULL (SP L415-461). Times: the entry window 10:00 to 15:00 and each strategy's own (CFG L28, L47; WHR L582-583; SP L911, L977) and the placer's last moment 15:15 (CFG L48; OP L1076-1097). Settings that act as a stop, read at the start: `force_intraday_only`, which the code calls the \"emergency breaker\" (false; CFG L142; CTL L11-21, L90-97), the master `trade_type`, the delivery lock and each strategy's switch (CFG L149, L155; SP L959-972). Built but stopping nothing at the committed settings: the sector cap (observe; RE L733-763), the portfolio allocator (shadow; CFG L565) and the learned blocklist for symbols that the broker refuses as MIS (shadow; CFG L181-182; MBL L38-114; SCR L142-165).\n"),
# section 10 rows
("| daily loss | percentage of the total | `risk.daily_loss_limit_pct` (A09) | — | TB-S032 |",
 "| daily loss | 3 % of the current total | `risk.daily_loss_limit_pct` (CFG L316); for the delivery gate `risk.delivery_daily_loss_limit_pct` (CFG L317) | — | TB-S032, TB-S081 |"),
("| feed gap | 600 s | — | LF L417 | TB-S044 |",
 "| feed gap | 600 s | — | LF L417 | TB-S044 |\n| feed without ticks | 30 s | — | LF L49 | TB-S044 |\n| empty order histories | 3 | — | OM L709 | TB-S036 |\n| time-outs whose refused cancel raises a kill | 60 s; 5 min | `order_monitor.fill_timeout_sec` (CFG L194); `circuit_breaker.partial_fill_timeout_minutes` (CFG L739) | — | TB-S036 |\n| refused exit retries | 3; dropped at 180 s | — | OP L469, L450 | TB-S053 |\n| capital sums | Rs 1.0 | — | FM L157 | TB-S051 |"),
("| losing streak, trades a day | 4; 10 | `risk.max_consecutive_losses`, `risk.max_daily_trades` (CFG L315, L272) | — | TB-S081 |\n",
 "| losing streak, trades a day | 4; 10 | `risk.max_consecutive_losses`, `risk.max_daily_trades` (CFG L315, L272) | — | TB-S081 |\n\nA script run by hand, `scripts/revert_temp_config.py`, can rewrite four of these settings (the losing streak, the daily loss, the capital tolerance and the drift steps; A02 F-20 to F-24, decided there).\n"),
# section 11
("OM L632-757, L794-875, L1100-1126 (A04:", "OM L618-757, L794-977, L1100-1126 (A04:"),
("ORC L717-736, L2008-2223, L2915-2926, L4218-4222, L4428-4526 (A12, A10:", "ORC L717-736, L926-1005, L2008-2223, L2802-3065, L4218-4222, L4428-4526 (A12, A10:"),
("SG and RE L645-731 (A09).", "SG and RE L525-796 (A09)."),
# P
("lock, repeated calls, the time without a kill, the \"all positions\" text (TB-S032 to TB-S035).",
 "lock, the day's figure set to 0 by the callback's own square-off, the time without a kill, the \"all positions\" text (TB-S032 to TB-S035)."),
("- TB-P07: no message for five of the six HARD_KILL causes (TB-S070).", "- TB-P07: no message that names the kill for five of the six HARD_KILL causes (TB-S070)."),
("- TB-P10: no operator control that raises a kill (TB-S002).", "- TB-P10: no operator control that raises a kill, against legacy texts that describe one (TB-S002)."),
("three kinds of stop beside the kill switch, each with its own memory, trace and end (TB-S080, TB-S081).",
 "the stops beside the kill switch, each with its own memory, trace and end (TB-S080 to TB-S083).\n- TB-P14: one single refused call can raise a kill at once, while other errors need three (TB-S027, TB-S036, TB-S053)."),
]
