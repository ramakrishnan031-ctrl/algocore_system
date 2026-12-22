E=[
("**Status:** DRAFT — evidence for the A13 STUDY, first version; not yet checked by the two independent helpers (D-65) and not yet reviewed by ChatGPT.",
 "**Status:** DRAFT — evidence for the A13 STUDY, Revision 1: checked by the two independent helpers (D-65), each finding re-verified by Claude; not yet reviewed by ChatGPT."),
("DR `reports/daily_report.py`. \"L\"",
 "DR `reports/daily_report.py`; MSQ `orders/mis_autosquareoff.py`. \"L\""),
# S003
("refuses when it cannot (MAIN L2183-2186; `utils/instance_lock.py` L129-160).",
 "refuses when it cannot (MAIN L2183-2186; `utils/instance_lock.py` L129-202: an exclusive file lock and a bound local port)."),
# S013 ok; S015
# S017
("(MAIN L2283-2302). A01 (C5) and A03 (N-08) record the writes.",
 "(MAIN L2283-2302); that needs a session row, without one it prints the kill and returns 0 (RR-S016). With `--resume` added, both clear an active kill of any kind and then end without trading (MAIN L2291, before L2299 and L2476). A01 (B-05, C5) and A03 (N-08) record the writes."),
# S018
("None of them asks whether the cause of a kill that was just cleared is gone.",
 "None of them asks whether the cause of a kill that was just cleared is gone; the clock, the token and the capital sum are tested for their own sake."),
# S020
("- RR-S020 INTERPRETATION (from RR-S010 and RR-S019): a kill raised by the start itself has two outcomes. Before the check: the process ends with 1, the service manager starts it again after 10 seconds, and that start ends with 4 (HALT). After the check: the process stays up and blocks entries.",
 "- RR-S020 INTERPRETATION (from RR-S010, RR-S019 and RR-S023): a kill raised by the start itself has three outcomes. In the capital replay: exit 3, not restarted that day. At the kill question: exit 1; the service manager starts the process again 10 seconds after it has really ended (for a HARD_KILL only when the flatten worker is done, RR-S021), and that start ends with 4 (HALT). After the question: the process stays up and blocks entries. An exception to the second: when the end-of-day recovery run of the start fails before its own clear, its scheduled kill stays; with no open trade the next start clears it (RR-S014), finds the run still IN_PROGRESS and repeats it, again and again (EOD L356-364, L380-387, L1777-1816)."),
# S021
("but the instance lock is released before that (MAIN L2187-2190; A01 B-28).",
 "but the instance lock is released before that (MAIN L2187-2190; A01 B-28). The thread of the MIS auto-square-off also runs already (MAIN L3380). A start after 15:03 or 15:06 runs its pass at once, because the \"done\" marks are in memory, and a pass cancels stop and target, waits up to 5 seconds for the confirmation and then sends the exit (MSQ L106, L310, L336-385, L824-878); when the start ends with 1 this daemon thread is cut off, also between the cancel and the exit (A01 C13)."),
# S022
("on the broker's own square-off and on the operator.\n",
 "on the broker's own square-off and on the operator. An entry order that a crash or a forced end left at the broker can still fill during a HALT; that position has no stop until a start gets past the HALT.\n"),
# S024
("- RR-S024 FACT: a start that ends early leaves the session row of the day and the automatic clears behind, but no `STARTUP` and no `SHUTDOWN` row (MAIN L2260-2265, L2308-2314, L4168-4173). The next start of that day is then classed CRASH unless a stop marker of the day exists or the end-of-day run is complete (SU L309-382).",
 "- RR-S024 FACT: a start that ends after its session row is written (MAIN L2308-2314) and before its `STARTUP` row (MAIN L4168-4173) leaves the session row but no `STARTUP` and no `SHUTDOWN` row; the next start of that day is then classed CRASH unless a stop marker of the day exists or the end-of-day run is complete (SU L309-382). A start that ends in HALT or earlier leaves no session row. The clears written before stay in both cases, the automatic ones and the operator's by `--resume` (MAIN L2260-2265, L2291)."),
# table section 3
("| flatten state and retry list | memory (KW-S040, KW-S056) | up to 15 s to finish, then lost | lost | empty |",
 "| flatten state and retry list | memory (KW-S040, KW-S056) | 15 s are waited for; the worker can run on to the forced end after 30 s; then lost | lost | empty |"),
("| trades marked EXITING, orders marked CANCELLED | `trades`, `orders` | stay | stay | read by the reconciler and others (A12) |",
 "| trades marked EXITING, orders marked CANCELLED | `trades`, `orders` | stay | stay | taken up by the reconciler (KW-S089) |\n| entry order not filled yet | the broker; `orders` | cancelled near the end of the stop, unless the call is refused (MAIN L1764-1772; OM L530-588) | stays at the broker | back on the order monitor's list when the start gets past the kill question (MAIN L3952) |\n| timed-out entries that wait for recovery | memory of the order placer (OP L658) | lost | lost | empty; read by nothing at the committed wiring (RR-S034) |\n| \"pass done\" marks of the MIS auto-square-off | memory (MSQ L310) | lost | lost | not set: a start after 15:03 or 15:06 runs the pass at once |"),
("| day limits of the risk engine (TB-S081) | computed from the `trades` rows and the capital figures at each decision (A09) | stay | stay | read again; end with the day |",
 "| day limits of the risk engine (TB-S081) | computed from the `trades` rows and the capital figures at each decision (A09) | stay | stay | read again; streak and number of trades until the end of the day, the day's loss until the next completed end-of-day or daily-loss square-off, which sets it to 0 |"),
("| end-of-day run | `eod_squareoff_log` (A12) | stays | stays, `IN_PROGRESS` | recovery run (EOD L1736-1800) |",
 "| end-of-day run | `eod_squareoff_log` (A12) | stays | stays, `IN_PROGRESS` when the end fell inside the run | when the start gets past the detection: COMPLETE: no second run that day (also after a daily-loss square-off); IN_PROGRESS: recovery run; no row: recovery run from the square-off time to the close, after the close an alert only (EOD L1736-1887) |"),
# S031
("They are ordinary open trades again for the reconciler and the end-of-day routine, or stay EXITING when they were marked so (KW-S053; A12 EJ-10).",
 "They are ordinary open trades again for the reconciler and the end-of-day routine. A trade left EXITING is taken up by the reconciler after 30 minutes (KW-S089; A12 EQ-26)."),
# S032
("then capital from the open trades (MAIN L2815), the end-of-day record",
 "then capital from the open trades (MAIN L2815), the delivery triggers from `gtt_state` (MAIN L3037-3039), the end-of-day record"),
# S033 + S034
("it does not change the treatment of a kill.\n",
 "it does not change the treatment of a kill.\n- RR-S034 FACT: entries that were in flight are not resolved by any wired code: a trade that a crash left PENDING without an order row, or that a time-out left UNKNOWN_IN_FLIGHT, keeps that status, in the session and at a start, because the recovery is not wired (KW-S024; OP L1433-1465; SS L1080-1111; A10 AX-01, A12 AR-23); at a start the order monitor only writes a WARNING for the first kind (OM L340-384).\n"),
# S040
("- RR-S040 FACT: a stop sets the shutdown event first",
 "- RR-S040 FACT: once the signal handlers are installed (MAIN L3958), a stop sets the shutdown event first"),
("Nothing is stored about the unfinished flatten; no message is sent on this route.",
 "Nothing is stored about the unfinished flatten; no message is sent on this route. A stop before that line, during the start, runs no shutdown routine: it waits for no flatten, logs nothing about it and leaves no `SHUTDOWN` row (MAIN L4285-4293; A01 C14)."),
# S043
("It does not ask whether a kill is active.",
 "It does not ask whether a kill is active. Its position count covers OPEN, PARTIAL and PENDING_FILL only (SS L639-707), so after a finished flatten a trade that is still EXITING with an unfilled exit order does not keep the process up."),
# S044
("The kill is then stored, and the next start of that day ends in HALT.",
 "The kill is then stored, and the next start of that day ends in HALT. It comes after the wait of RR-S040, so its flatten worker is not awaited and not reported by the stop; it goes on under refused broker calls until it ends or the 30 seconds of RR-S042 are over (MAIN L1643-1656, L1773-1776; RL L235-244)."),
# S045
("- RR-S045 FACT: during the first 15 seconds of a stop the rename of the token file is not reached, and in no case is its condition true (TB-S014).",
 "- RR-S045 FACT: while a stop waits for a running flatten the rename of the token file is not reached; without a flatten it is reached at once (KS L1282-1285); in no case is its condition true (TB-S014)."),
# S050
("Results of the stop and of the reset are ignored (`|| true`, RSH L25-26); the result of the start is only shown (RSH L38-40).",
 "The stop comes before the look at the kill: it ends a flatten that was still running (RR-S040), and a refused or failed clear leaves the service stopped (RSH L32-35). Results of the stop and of the reset are ignored (`|| true`, RSH L25-26). The state of the service 3 seconds after the start command is printed and the script ends with 0 whatever it is (RSH L38-41), so it does not show whether the start got past its checks and the last kill question."),
# S051
("the clear script builds the same `KillSwitch` class on the same row and calls",
 "the clear script builds the same `KillSwitch` class on the same row (the same file when the start runs in the project folder, as the unit does) and calls"),
# S052 table
("| holiday and window guards | holiday only | both, at the start that follows |",
 "| mode of the process that follows | paper, unless `--mode live` is given (MAIN L184-187) | live (UNIT L18-19) |\n| holiday and window guards | holiday only | both, at the start that follows; a refused start ends with 0 and then holds the watcher for the rest of the day (RR-S063; A04 TT-13): the kill is cleared and nothing runs |"),
("| stored reason afterwards | \"--resume flag\" | \"cleared via scripts/clear_kill_switch.py (was …)\" |\n",
 "| stored reason afterwards | \"--resume flag\" | \"cleared via scripts/clear_kill_switch.py (was …)\", the former state, not the former reason |\n\nThe clear script run alone, which its own last line and some legacy runbooks also describe (CKS L79; IV-S033), stops and starts nothing; the cells on the process, the guards and the self-exit then depend on a start that the operator gives.\n"),
# S053
("the clear script prints the stored state and reason (CKS L61-83). The only wording is \"confirm the root cause is handled\" on a refused HARD_KILL (CKS L65-68) and \"fix the root cause FIRST\" in the header of RSH (L13-14).",
 "the clear script prints state and reason when it refuses, when nothing is active and in a dry run, on a clear the state only (CKS L61-79). The wording \"confirm\" or \"fix the root cause\" stands in the script's help and refusal text (CKS L14, L65-68), in the header of RSH (L13-14) and in the watcher's message (TW L149); nothing checks it."),
# S054
("- RR-S054 FACT: \"already INACTIVE\" and a dry run also return 0 (CKS L61-63, L70-72), so `resume.sh --dry-run` clears nothing and still restarts the service.",
 "- RR-S054 FACT: \"already INACTIVE\" and a dry run on a SOFT_KILL also return 0 (CKS L61-63, L70-72), so `resume.sh --dry-run` then clears nothing and still restarts the service. On a HARD_KILL the dry run is refused with 1 (CKS L65-68) and the service stays stopped."),
# S055
("and the start of a running service does nothing.",
 "and the start of a running service does nothing. The same holds when the clear script is run alone beside a running service, which it does not check: the row, `/health` and the metrics of the health server then show no kill, the process goes on refusing entries, and the next start finds none."),
# S056
("- RR-S056 FACT: a former tool that wrote the row directly has been retired: `check_vm_state.py` now refuses and points to `resume.sh` (`scripts/check_vm_state.py` L5-38).",
 "- RR-S056 FACT: a former option that wrote the row directly has been removed: `check_vm_state.py` refuses `--reset` with exit 2 and points to `resume.sh` and the clear script (`scripts/check_vm_state.py` L4-41); the script itself still prints the stored state (its L62-70, L179)."),
("(KW-S060, KW-S061; RR-S050 to RR-S053).\n",
 "(KW-S060, KW-S061; RR-S050 to RR-S053).\n- RR-S058 FACT: an operator's plain stop of the service halts the system without a kill: entries, exit management and the 15:17 run end, a running flatten gets up to 15 seconds, nothing is stored about a halt, the exit code is 0 (MAIN L4249-4278), and no part starts the service again that day (UNIT L33; TW L181-184); the next start trades without a question. The liveness check reports such a stop like a silent death (LP L38-46). INTERPRETATION (documented behaviour of the service manager; A04 TT-14): after a stop that ended by force, or when a look of the watcher falls into the stop, the watcher can start the service again (TW L168-172, L181-187). Legacy texts call this stop the only halt an operator has (HISTORICAL, IV-S036).\n"),
# S060
("It starts `main.py` in live mode without `--resume`.",
 "It starts `main.py` in live mode without `--resume`. The unit is enabled for the start of the machine (UNIT L48-49); such a start has none of the watcher's conditions (A04 TT-25)."),
# S061
("one message per day, slow polling;",
 "one message per day (a new one after the service has been seen running in between, TW L102-103, L140-141), slow polling;"),
("Exit 3 has the same two branches (TW L157-167).",
 "Exit 3 has the same two branches (TW L157-167). The branch follows the last exit and not the stored kill, so a clear by the script alone brings no start that day (TW L145-150)."),
# S062
("counted in a file of the watcher's own state folder (TW L105-112, L168-178; A04 TT-15, TT-17). Exit 1 after RR-S019 falls here, but the service manager's own restart comes first (10 seconds) and turns it into exit 4.",
 "only with a token of today and between 8 and 16 o'clock, counted in a file of the watcher's own state folder in the machine's temporary folder (TW L25-30, L105-112, L168-178; A04 TT-15, TT-17); otherwise one message a day, which names the backoff limit in every case (TW L174-175). INTERPRETATION (documented behaviour of the service manager): with the unit file as it stands the service manager restarts exits 1, 2, 6 and 9 itself every 10 seconds and the watcher sees such a unit as activating, so this limited branch is left for exit 5 and for a stop that ended by force (A01 C4). Exit 1 after RR-S019 is therefore restarted by the service manager and becomes exit 4 (RR-S020)."),
# S063
("- RR-S063 FACT: an inactive service is started by the watcher unless it ended with 0 today (TW L181-188).",
 "- RR-S063 FACT: an inactive service is started by the watcher, with a token of today and between 8 and 16 o'clock, unless it ended with 0 today (TW L181-188)."),
("so the next morning's start is the ordinary daily start, and the automatic clear removes the kill (RR-S012).",
 "so the next morning's start is the ordinary daily start, and the automatic clear removes the kill (RR-S012). The process stays up when the self-exit is not armed (RR-S015) and while a position that needs the service is open, a flatten runs or the count fails (MAIN L1230-1326, L4129-4133); then no start comes, the watcher sees an active service (TW L140-142), and the kill of the day before goes on refusing entries on the next day (HISTORICAL for one such case: MAIN L1080-1086)."),
# S064
("Without an operator the longest life of any kill with a readable time is until the next start on a later trading day.",
 "Without an operator any kill with a readable time lasts until the first start on a later trading day; a process that is not restarted keeps it (RR-S063)."),
# S065
("A04 records it (TT-19).",
 "A04 records it (TT-19). The message does not name `--mode`, without which the process that follows is a paper one (RR-S052)."),
# S066
("- RR-S066 UNKNOWN: whether the watcher can start the service in the seconds between `resume.sh`'s reset and its clear, when the last exit was not 0",
 "- RR-S066 UNKNOWN: whether the watcher can start the service after `resume.sh`'s reset, in the seconds before the clear or, after a refused or failed clear, at any later poll in its window, when the last exit was not 0"),
("or run beside the clear.\n",
 "or run beside the clear.\n- RR-S067 FACT: while a `.tmp` file lies beside the token file the watcher skips every poll without a line: no start, no HALT message (TW L128-131; A03 E-47, A04 TT-18).\n- RR-S068 FACT: no layer restarts a process that runs but no longer works: UNIT has no watchdog setting, the watcher leaves an active unit alone (TW L140-142) and the liveness check reads the state of the unit only (LP L182-183; A01 C25). Only the health server shows whether three poll threads are alive (MAIN L4060-4071), and a thread that hangs counts as alive.\n"),
# S071
("- RR-S071 FACT: the time cannot be read: the kill stays until an operator clears it (RR-S013).",
 "- RR-S071 FACT: the time cannot be read: the kill stays until an operator clears it, except a scheduled SOFT_KILL without an open trade (RR-S013)."),
# S072
("\"before today\" is judged with the local date (MAIN L2255-2260; KS L330-337). A kill dated later than today stays;",
 "\"before today\" is judged with the IST date of the machine's clock (MAIN L2255-2260; TA L94-99; KS L330-337), while the holiday guard uses the machine's local date (MAIN L2100). A kill dated later than today stays, except a scheduled one without an open trade;"),
("so the scheduled kill stays (KW-S065).\n",
 "so the scheduled kill stays (KW-S065).\n- RR-S077 FACT: the store cannot be opened (a damaged file, a schema newer than the code, or a migration refused in market hours): the start ends with 1 or 2 before a kill is read or cleared and is repeated every 10 seconds (MAIN L2233-2237, L4285-4293; SS L326-355, L398-427; UNIT L33-35); the clear script fails too and `resume.sh` leaves the service stopped (CKS L55; RSH L32-35). The kill row stays as it was.\n- RR-S078 FACT: two procedures of the recovery guide replace the stored kill, and no text of the guide says so: a restore of the database from the 01:00 copy brings back the kill row of the copy, and a new empty database holds no kill (`docs/disaster_recovery.md` L13-73, L83-108; `config/cron_registry.yaml` L22-36). A kill raised since the copy, a HARD_KILL included, is then gone without a clear, a record or `--force`.\n"),
# S081
("- RR-S081 FACT: which causes come back by themselves after a clear depends on the trigger's own code: the daily loss at the next release of a closed trade of that day (TB-S032),",
 "- RR-S081 FACT: which causes come back by themselves after a clear depends on the trigger's own code. Examples: the daily loss only when the losses booked after the square-off's reset reach the limit again (TB-S032), a small capital difference at the next event, because its count stays (TB-S050), a broken capital sum at once in the start's own replay (RR-S023),"),
("is an event in the past and does not come back.",
 "is an event in the past and does not come back by itself; but the evening script stores a new SOFT_KILL \"HARD_KILL fired today\" when a HARD_KILL of the day was cleared and no kill is active at 18:45 (SM L592-599, L950-961)."),
# S082
("After that, entries pass the kill checks until the next release of a closed trade reads the day's net result from the database again (TB-S032); the pre-trade gate of the risk engine tests the same percentage (A09).",
 "The square-off inside the daily-loss sequence sets the day's realised sum to 0 before the kill is raised (EOD L529-534; FM L1687-1716), so after a clear neither this check nor the pre-trade gate of the risk engine sees the old loss; both count from 0 again. A complete daily-loss square-off also takes the place of the 15:17 run of that day (EOD L238-288, L1763-1775; A12 EQ-07), so positions opened after the clear are not squared off by it."),
# S083
("- RR-S083 FACT: a kill can block for good only through an unreadable time (RR-S013) or a date in the future; every other kill ends at the next trading day's start.",
 "- RR-S083 FACT: a kill can block for good only through an unreadable time (RR-S013); a date in the future blocks until the first start after that date; any other kill ends at the first start on a later trading day (RR-S064)."),
# S085
("so a flat position gives no order (KW-S050),",
 "so a flat position gives no order (if the read fails, the local side and quantity are used, KW-S050),"),
# S086
("- RR-S086 FACT: two causes, one cleared: the state is one row, so clearing it clears both; the second cause blocks again only by its own new trigger (KW-S068, RR-S081).",
 "- RR-S086 FACT: two causes, one cleared: the state is one row, so clearing it clears both; the cause that was not stored, or was overwritten by a HARD_KILL, blocks again only by its own new trigger (KW-S068, RR-S081).\n- RR-S087 FACT: the daily-loss kill is stored after its own square-off, which can last minutes (MAIN L794-815; EOD L363-392, L529-544; CFG L363, L365). A process that ends inside that sequence (a crash, a forced end, or a stop, which does not wait for it) leaves no daily-loss kill, but the square-off's own scheduled SOFT_KILL and a run IN_PROGRESS. With no open trade the next start of the same day clears that kill by itself (RR-S014), repeats the run, which sets the day's sum to 0, and accepts entries again, although the message \"halting new trades\" had been sent. With an open trade the start is a HALT whose stored reason does not name the loss."),
# table 9
("| — | the former kill only in the event and the log |", "| — | the former state only, in the event and the log |"),
("| `system_events` for the first two; nothing for the third |", "| the new text in the row for all three; for the first two it names the former kill, and a `system_events` row is added; for the third an event and one INFO line, not the former reason |"),
("| the new reason in the row; the old one inside the new text on the script's route only |", "| the new reason in the row; the former state inside the text of the script's route only; the former reason on no route (KW-S067) |"),
# S095
("No table keeps the history of kills raised or of an operator's clears.",
 "No table keeps the history of kills raised or of an operator's clears; the evening script therefore counts the lines \"HARD_KILL ACTIVATED\" and \"SOFT_KILL ACTIVATED\" of the day's log file (SM L195-211, L592, L618). A clear by the clear script leaves the least: its `resume` publishes on its own bus without a subscriber, and the script sets up no log file (CKS L49, L57), so the row and the text on the terminal are all."),
# S096
("the message comes from the watcher, once a day (RR-S061).",
 "the message comes from the watcher, at most once a day, as a Telegram message of level WARNING without a second way; the mark is set before the sending, so a failed message is not repeated (TW L73-100; A04 TT-42, TT-43). A HALT that lasts until 09:14 is also reported by the second pre-flight run (RR-S097)."),
("is the same: a log line only (MAIN L3894-3899).",
 "is the same: a log line only (MAIN L3894-3899). One that ends with 3 because of a kill (RR-S016, RR-S023) is reported by the watcher as failed start checks, without the word kill (TW L157-161)."),
# S097
("the evening script (SM L489, L593, L708-744), the morning brief",
 "the evening script (SM L489, L593, L708-744), the state check script (`scripts/check_vm_state.py` L62-70, L179), the morning brief"),
("`/health` of the webhook server asks the running object (WHR L395).",
 "`/health` of the webhook server asks the running object (WHR L395). The second pre-flight run, at 09:14, asks the health server, which answers 503 while a kill is stored or the row cannot be read; its critical check names the failing part and is always sent (`scripts/preflight/checks/__init__.py` L43-55; `scripts/preflight/checks/engine.py` L47-60; `scripts/preflight/deliver.py` L65; HS L49-62, L91-95, L120-130). Two readers of the log lines hand them to an AI service with kill switch events named in the request: the watchman in market hours, which sends a message when the answer holds such a word, and the review at 16:20 (`scripts/gemini_watchman.py` L45-74, L236-259; `scripts/gemini_log_review.py` L40-70)."),
# S098
("the metrics keep their default `INACTIVE` (HS L150, L229-234),",
 "the metrics keep their default `INACTIVE`, also when an earlier query of the same block fails (HS L150, L229-234), `/health` answers \"not ok\" (HS L49-62),"),
# S099
("and it stays silent also when the process died after a kill.",
 "and it stays silent also when the process died after a kill. It reads the state only, not the date (LP L149): as the 15:15 kill normally stays in the row until the next start (RR-S063), a service that never comes up on the next trading day is also counted as parked and gives no alarm."),
# S101
("held 74 STARTUP, 72 SHUTDOWN and 40 KILL_AUTO_CLEARED rows",
 "held only 74 STARTUP, 72 SHUTDOWN, 40 KILL_AUTO_CLEARED and 28 CONFIG_DIFF rows"),
("no database is in the baseline to check it.\n",
 "no database is in the baseline to check it.\n- RR-S102 FACT: no code evaluates a cleared kill. The evening script does not read the `KILL_AUTO_CLEARED` rows (SM L465-478); the daily report counts them, and only them, under \"Kill Switch Events\" and takes them out of its critical count as routine (DR L254-272, L574-582), so it shows clears and no raised kill; the dashboard shows them as healthy (`ops_dashboard/backend/services/system_health.py` L658-665). The stored field \"classification\" is used by nothing. HISTORICAL: the docstring calls the evening report's analysis of what was cleared the safety net of the automatic clear (KS L318-324).\n"),
# section 11
("The readers of RR-S097 (A14, A15).",
 "MAIN L2653, L2814, L3357-3380, L4060-4082 and FM L1887-1888 (A01, A09), MSQ L106, L306-385, L401-414, L822-878 (A12), `utils/instance_lock.py` L129-202 (A01), `scripts/check_vm_state.py` (A15). The readers of RR-S097 and RR-S102 (A06, A15, A20)."),
# U
("- RR-U02: whether any start ended in HALT, with exit 1 after a kill, or after a forced end during a flatten; no log or database is in the baseline.",
 "- RR-U02: whether any start ended in HALT, with exit 1 after a kill, or after a forced end during a flatten; no log or database is in the baseline. Legacy records claim single cases (HISTORICAL, IV-S036)."),
("- RR-U04: whether an operator ever cleared a HARD_KILL, and by which route.",
 "- RR-U04: whether an operator ever cleared a HARD_KILL, and by which route; legacy records claim cases (HISTORICAL, IV-S036)."),
# P
("- RR-P06: the flatten is not taken up again and leaves no stored trace (RR-S031, RR-S040).",
 "- RR-P06: the flatten is not taken up again, leaves no note that it was unfinished, and is not awaited on two routes (RR-S031, RR-S040, RR-S044)."),
("- RR-P07: positions during a HALT (RR-S022).", "- RR-P07: positions and unfilled entries during a HALT (RR-S022, RR-S034)."),
("- RR-P08: `resume.sh` with a failed stop and with `--dry-run` (RR-S054, RR-S055).",
 "- RR-P08: `resume.sh`: the stop before the look at the kill, a refused clear, `--dry-run`, a failed stop, a start outside the window (RR-S050, RR-S052, RR-S054, RR-S055)."),
("- RR-P09: the two operator texts for the same step (RR-S065).", "- RR-P09: the two operator texts for the same step, one of which leads to a paper process (RR-S052, RR-S065)."),
("the silent routes; the silent liveness check (RR-S095 to RR-S099).", "the silent routes; the silent liveness check; the missing analysis of cleared kills (RR-S095 to RR-S099, RR-S102)."),
("- RR-P12: a kill raised after the last kill question of a start (RR-S019).",
 "- RR-P12: a kill raised after the last kill question of a start (RR-S019).\n- RR-P13: the daily-loss halt that is lost when its sequence is cut off, and the loss figure that its own square-off sets to 0 (RR-S082, RR-S087).\n- RR-P14: the operator's plain stop as the only halt of the running system (RR-S058).\n- RR-P15: a restore of the database replaces the kill (RR-S078)."),
]
