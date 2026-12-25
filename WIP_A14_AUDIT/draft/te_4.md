What remains of an alert, and for how long (FACT, by the declarations and the code; SR-S007, SR-S022, SW-S036; that the jobs ran is not established, SR-U02). No declared backup copies any of these traces (SR-S003). The findings on them belong to earlier topics and stay with them:

| Trace | What removes it | Who looks at it | Held by |
|---|---|---|---|
| a waiting file, `.flag` | nothing but the watcher: "never *.flag" (IS-234; test IS-337) | the watcher; the canary above 20 files, pre-flight above 50, the system manager from the first; the dashboard, as "Critical sentinel flag present" (IS-235) | A03 E-26 (MATCH); WT-03, WT-08 |
| `.delivered` | the declared job at 02:05, after seven days | nobody | A03 E-26 (MATCH); WT-06 |
| `.failed` with `.reason` | nothing | nobody | A03 E-12 (UNKNOWN: how long they were meant to stay); WT-03 |
| the failed-alerts log | the 30-day rule, once nothing was added for 30 days; the disk monitor when the disk is nearly full | the dashboard, its last 50 lines | A03 E-06; SV-33 |
| the lines `alert_send` and `F_NOTIFY` in the trading program's log | only the newest seven of these files stay; the disk monitor | the dashboard's log pages; two programs of A15 (TE-05) | A03 E-45 (MATCH), A03 G-20; TE-01, DV-07 |
| the watcher's own log, by its text "one file per day" (IS-157, IS-253) | the same rule; one file for each start of the watcher, with a line for each pass (SW-S061) | the dashboard's log viewer | A03 G-04, A03 Z-08 |
| the marker of the mail way | the watcher | the canary, the deployment test; not the officer's report, although two texts say so (IS-156, IS-229) | A03 G-03, A16 CW-01 |

After a few weeks only the channel and the mailbox can say what was sent, and both lie outside the repository (SR-S005). No source asks for more than that by name, except for the table below; a mail is called the lasting record (WT-06).

The table `telegram_alerts`, a coverage observation without a result: by the schema it "Tracks every Telegram alert attempt for audit + startup retry of CRITICAL" (IS-233); a later text says that it "is vestigial — the notifier never writes it" (IS-288). The conflict is IC-16. At the baseline no program outside the tests writes a row, and no start sends a CRITICAL alert again (SR-S010 to SR-S013). A03 H-14 holds this, with A14 as the owner of the missing writer and an agreed treatment; it is not counted again. That the dashboard then shows "No Telegram alerts today.", and that its Alerts page names neither `.failed` files nor the marker (SR-S020), belongs to A15.

