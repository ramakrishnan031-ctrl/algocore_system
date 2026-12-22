# A13 evidence: halt, resume, restart and recovery

**Status:** DRAFT — evidence for the A13 STUDY, first version; not yet checked by the two independent helpers (D-65) and not yet reviewed by ChatGPT.
**Date:** 2026-12-22
**Revision history:** First version, 2026-12-22: written by Claude from static reading of the fixed baseline after the A13 opening gate (D-65; the A13 STUDY, section 1.4).
**Purpose and scope:** The facts, with file and line references, of what a stored kill does to a start, how an operator or a program clears it, what a normal stop, a crash, a forced end and a partial start leave behind, what a new process restores and from where, the restart contract with the service manager and the token watcher, and who can raise, keep, escalate, acknowledge and clear a kill. Statement IDs RR-S001 onward. The kill switch's own code is in the KW file, the triggers and breakers in the TB file.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf3`), read on 22-Dec-2026 from the local read-only clone with grep, sed, awk and read-only `git` commands; every repository-wide search excluded `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json` (D-07), none of which was opened. Nothing in the clone was written, run, imported, tested or installed, and no broker, scanner, webhook or other endpoint was contacted.
**Related documents:** the A13 STUDY (`A13_STUDY_2026-12-22.md`); the other A13 evidence files; the Decision Register, D-07, D-21 and D-65; the Master System Investigation Index, entry A13; the approved A01 to A12 records (cited by ID).

## 0. Conventions

- File abbreviations as in the KW and TB files, section 0, and in addition: TW `deploy/token_watcher.sh`; UNIT `deploy/systemd/trading-system.service`; LP `scripts/liveness_probe.py`; HS `scripts/healthcheck_server.py`; PFS `scripts/preflight/checks/state.py`; PFA `scripts/preflight/autofix.py`; DR `reports/daily_report.py`. "L" is a line of the file named; all lines are at `970aabf3`.
- Labels as in the KW file, section 0.
- **Boundary:** the start and stop orchestration of `main.py` is A01's and stays there; A13 studies the steps that read, clear or obey a kill (section 9). `token_watcher.sh` is A04's file; only its restart contract is described here, and no credential file or content was looked at.

## 1. Exit codes and the guards before the kill is read (Q12, Q22)

- RR-S001 FACT: MAIN's own list of exit codes (MAIN L11-20) and the kill-related returns: 4 when a kill is found active by the first detection and `--resume` was not given (MAIN L2283-2290); 3 when a start check fails, "halt_requires_resume" included (SU L1564-1565; MAIN L2484 onward); 1 when a kill is active after the start reconciliation (MAIN L3894-3899) or the instance lock is held (MAIN L2184-2186); 0 for a normal stop (MAIN L4278), a non-trading day (MAIN L2150) and a start outside the window (MAIN L2176).
- RR-S002 FACT: the holiday guard (MAIN L2098-2152) and the start-window guard, 08:00 to before 18:15 (MAIN L2000-2001, L2154-2176), come before the database is opened. On such a start no kill is read or cleared. `--status`, `--dry-run`, `--interactive`, `--resume` and an environment switch bypass the window guard, not the holiday guard (MAIN L2157-2160).
- RR-S003 FACT: one process at a time: the start takes a lock held by the operating system and refuses when it cannot (MAIN L2183-2186; `utils/instance_lock.py` L129-160). The clear script takes no such lock (CKS L48-86).

## 2. What an active kill does to a start (Q3, Q12, Q14, Q18)

- RR-S010 FACT: HALT is a start decision, not a third kill state: the detection of the start scenario returns HALT for a HARD_KILL of any date and for a SOFT_KILL whose date is not before today or cannot be read (SU L242-286, L385-397). In a running process a kill blocks entries; it does not stop the process (MAIN L4249 waits only for the shutdown event).
- RR-S011 FACT: order at a start: open the store, build the kill switch from the stored row, start the time authority, `clear_stale_state` (any kill dated before today), `auto_clear_scheduled_kill` (a scheduled SOFT_KILL when no trade is open), then the detection (MAIN L2233-2268). So the detection sees only what the two clears left.
- RR-S012 FACT: consequence for an older kill: a kill of an earlier day, HARD_KILL included and whatever its cause, is cleared by the next start in the window without an operator and without a look at positions (KW-S064). The comment beside the call gives the reason "if the trigger was legitimate, startup reconciliation will re-trigger it within seconds" (MAIN L2257-2259).
- RR-S013 FACT: a kill without a readable time is not cleared by date (KW-S064) and the detection treats it as current (SU L391-397), so every start ends in HALT until an operator clears it. The exception is a scheduled SOFT_KILL without open trades (KW-S065).
- RR-S014 FACT: consequence for a scheduled kill of today (15:15 or end of day): the next start of the same day clears it when the local count of open trades is 0; with an open trade, a carried delivery trade included, it stays and the start ends in HALT (KW-S065; SU L263-286).
- RR-S015 FACT: with `--resume` the start calls `resume` for either kind and goes on (MAIN L2291-2292). There is no question about cause, positions, broker state or an unfinished flatten, and no second confirmation for a HARD_KILL. Without an active kill the flag changes nothing in the kill, but it still bypasses the window guard (RR-S002) and leaves the evening self-exit unarmed (MAIN L4129-4161). A01 records the help text (B-05).
- RR-S016 FACT: when no session row exists the detection returns COLD before it reads the kill and reports the kill as "INACTIVE" (SU L216-228). The start then writes the session row (MAIN L2308-2314), and the second detection inside the start checks finds the kill and blocks: exit 3 instead of 4 (MAIN L2451; SU L1560-1565). `--resume` has no effect on that start, because the first scenario was COLD (MAIN L2271-2292). A01 records the exit code (C7b).
- RR-S017 FACT: `--status` and `--dry-run` pass through the same two clears and the detection (MAIN L2260-2268, before L2299 and L2476), so they can clear a stored kill. With a kill still active and without `--resume`, `--status` ends with exit 4 before it prints anything (MAIN L2283-2302). A01 (C5) and A03 (N-08) record the writes.
- RR-S018 FACT: checks that must pass before trading starts are the general start checks: files, secrets, no HALT, clock, instruments, strategies, library version, disk, database rights (SU L1548-1660), the capital consistency (MAIN L2822-2825) and the wiring checks. None of them asks whether the cause of a kill that was just cleared is gone.
- RR-S019 FACT: after the end-of-day recovery check and the first reconciliation the start asks once more and ends with exit 1 when any kill is active (MAIN L3866-3899). The later synchronous steps, the delivery check, the trigger check and a second reconciliation inside `order_reconciler.start()` (ORC L423-455), are not followed by another question; a kill raised there leaves the process running with entries blocked. A01 records it (C41).
- RR-S020 INTERPRETATION (from RR-S010 and RR-S019): a kill raised by the start itself has two outcomes. Before the check: the process ends with 1, the service manager starts it again after 10 seconds, and that start ends with 4 (HALT). After the check: the process stays up and blocks entries.
- RR-S021 FACT: when the kill of RR-S019 is a HARD_KILL, its flatten worker is already running; the start closes only its own database connection and returns without waiting for the worker (MAIN L3894-3899; SS L251-264). The worker is a non-daemon thread (KW-S041), so the process ends only when it has finished, but the instance lock is released before that (MAIN L2187-2190; A01 B-28).
- RR-S022 INTERPRETATION (from RR-S010 and MAIN L2283-2290): while the service is in HALT nothing of the trading process runs: no order monitor, no reconciler, no end-of-day routine and no flatten. Positions open at that time depend on the orders resting at the broker, on the broker's own square-off and on the operator.

- RR-S023 FACT: a start can raise a HARD_KILL before the reconciliation: the replay of the open trades ends in a capital check that raises HARD_KILL and then an exception (FM L1887-1888), and the start returns 3 (MAIN L2814-2825). The adapter is wired by then (MAIN L2653), so the flatten worker has started and the process ends only after it (KW-S040, KW-S041). The next start of that day ends in HALT; the start of a later day clears the kill (RR-S012).
- RR-S024 FACT: a start that ends early leaves the session row of the day and the automatic clears behind, but no `STARTUP` and no `SHUTDOWN` row (MAIN L2260-2265, L2308-2314, L4168-4173). The next start of that day is then classed CRASH unless a stop marker of the day exists or the end-of-day run is complete (SU L309-382).

## 3. What is stored and what is lost (Q4, Q17, Q18)

| State | Where it lives | Normal stop | Crash or forced end | New process |
|---|---|---|---|---|
| kill state, reason, actor, time | `kill_switch_state`, one row | stays | stays (written before the memory changes, KW-S010) | read first; then the clears of RR-S011 |
| entry-side API-failure count | memory (KW-S072) | lost | lost | 0 |
| order monitor's two counts, "monitor stopped" | memory (TB-S022 to TB-S024) | lost | lost | 0, polling again |
| reconciler's authentication count | memory (TB-S026) | lost | lost | 0 |
| capital-drift event count | memory (TB-S050) | lost | lost | 0 |
| clock-skew samples | memory (TB-S040) | lost | lost | empty |
| token "already reported" mark | memory (TB-S042) | lost | lost | not set |
| "force close done today" | memory (TB-S030) | lost | lost | not set: fires again after 15:15 |
| strategy pause | memory (TB-S080) | lost | lost | set again only before 12:00 |
| flatten state and retry list | memory (KW-S040, KW-S056) | up to 15 s to finish, then lost | lost | empty |
| trades marked EXITING, orders marked CANCELLED | `trades`, `orders` | stay | stay | read by the reconciler and others (A12) |
| day limits of the risk engine (TB-S081) | computed from the `trades` rows and the capital figures at each decision (A09) | stay | stay | read again; end with the day |
| end-of-day run | `eod_squareoff_log` (A12) | stays | stays, `IN_PROGRESS` | recovery run (EOD L1736-1800) |
| session date, start and stop markers | `session`, `system_events` | SHUTDOWN row | no SHUTDOWN row | scenario |

- RR-S030 FACT: a new process starts every breaker counter empty; no code stores one (table; the only kill-related write is KW-S010 and the auto-clear row, KW-S066).
- RR-S031 FACT: the flatten is not taken up again. The retry list is in memory only (KS L2017-2047), a start with the HARD_KILL of the same day ends in HALT before the broker is connected (RR-S010), and after a clear the kill is `INACTIVE`, so no code path starts the flatten for the trades left over. They are ordinary open trades again for the reconciler and the end-of-day routine, or stay EXITING when they were marked so (KW-S053; A12 EJ-10).
- RR-S032 FACT: order in which a start restores: kill row, session, configuration hash, then capital from the open trades (MAIN L2815), the end-of-day record (MAIN L3866), the first reconciliation with the broker (L3880), the stale-order sweep (L3891), the kill question (L3894), the order monitor's list (L3952), the order placer's list (L3955), the monitor and the reconciler with its second pass (L3960-3961), and last the signal pipeline. The kill comes first and entries last; the parts themselves are A01's, A09's, A10's and A12's.
- RR-S033 FACT: a stop marker of today makes the scenario WARM even when a later start of the same day crashed, because the search takes any SHUTDOWN row of the day (SS L2482-2500; SU L309-329). The scenario after HALT has been excluded only changes log lines, one event row and one check (MAIN L2271-2282; SU L1587-1597); it does not change the treatment of a kill.

## 4. Stopping (Q17, Q21)

- RR-S040 FACT: a stop sets the shutdown event first and then waits up to 15 seconds for a running flatten; when it is not finished a CRITICAL line says that positions may remain open, and the stop goes on (MAIN L1628-1656, L1075). Nothing is stored about the unfinished flatten; no message is sent on this route.
- RR-S041 FACT: setting the event first means that broker calls which have to wait for the rate limiter are refused during those 15 seconds (KW-S058). The comment at the wait says the order was chosen so that the flatten can finish (MAIN L1632-1642). A01 records the order of the two steps (C17).
- RR-S042 FACT: the service manager allows 30 seconds and then ends the process by force (UNIT L25; MAIN L1066-1074, comment). The flatten thread is not a daemon, so without that limit the process would wait for it.
- RR-S043 FACT: the evening self-exit asks whether a flatten is running and stays up while it is, also when the question fails (MAIN L1272-1277, L4144). It does not ask whether a kill is active.
- RR-S044 FACT: a HARD_KILL can be raised by the stop itself: the order monitor counts refused polls during a stop as API failures (A04 RL-03; TB-S022). The kill is then stored, and the next start of that day ends in HALT.
- RR-S045 FACT: during the first 15 seconds of a stop the rename of the token file is not reached, and in no case is its condition true (TB-S014).

## 5. The operator's routes (Q13, Q15, Q23)

- RR-S050 FACT: `resume.sh`: stop the service, reset its failed state, load the environment file, run the clear script with the first argument passed on, and start the service only when that script returned 0 (RSH L24-38). Results of the stop and of the reset are ignored (`|| true`, RSH L25-26); the result of the start is only shown (RSH L38-40).
- RR-S051 FACT: it uses the same control path as the start: the clear script builds the same `KillSwitch` class on the same row and calls the same `resume` with the actor "operator" (CKS L55-77; MAIN L2291). It does not use `main.py --resume` and gives the reason that this would compete for the instance lock (RSH L5-8; CKS L5-9).
- RR-S052 FACT: differences between the two operator routes:

| | `main.py --resume` | `resume.sh` and the clear script |
|---|---|---|
| HARD_KILL | cleared like a SOFT_KILL | refused without `--force` (CKS L65-68) |
| process afterwards | the trading process itself, in the terminal, outside the service manager | the service, under the service manager |
| holiday and window guards | holiday only | both, at the start that follows |
| evening self-exit | not armed (MAIN L4129-4133) | armed |
| automatic clears first | yes, both | no; the start afterwards runs them |
| missing database | the store creates one (A03) | refused, 1 (CKS L51-53) |
| stored reason afterwards | "--resume flag" | "cleared via scripts/clear_kill_switch.py (was …)" |

- RR-S053 FACT: neither route shows or asks about open positions, the cause, the token, an unfinished flatten or the time of day; the clear script prints the stored state and reason (CKS L61-83). The only wording is "confirm the root cause is handled" on a refused HARD_KILL (CKS L65-68) and "fix the root cause FIRST" in the header of RSH (L13-14).
- RR-S054 FACT: "already INACTIVE" and a dry run also return 0 (CKS L61-63, L70-72), so `resume.sh --dry-run` clears nothing and still restarts the service.
- RR-S055 FACT: when the stop fails and the old process still runs, the clear changes the row but not the running process, whose state is in memory (KW-S007, KW-S063), and the start of a running service does nothing.
- RR-S056 FACT: a former tool that wrote the row directly has been retired: `check_vm_state.py` now refuses and points to `resume.sh` (`scripts/check_vm_state.py` L5-38).
- RR-S057 FACT: there is no "acknowledge" step, no four-eyes step and no waiting time anywhere in the kill code (KW-S060, KW-S061; RR-S050 to RR-S053).

## 6. The service manager and the token watcher (Q22)

- RR-S060 FACT: the unit file restarts the process 10 seconds after a failure, except after exit 3, 4 and 5, and sets no limit on the number of restarts (UNIT L33-35). It sends the interrupt signal for a stop (UNIT L24). It starts `main.py` in live mode without `--resume`.
- RR-S061 FACT: the watcher's contract with the kill switch: exit 4 today: no restart, one message per day, slow polling; exit 4 of an earlier day: one start when the token is of today and the hour is 8 to 15, in the expectation that the start clears the old kill (TW L8-11, L145-156). Exit 3 has the same two branches (TW L157-167).
- RR-S062 FACT: any other failure code is treated as a crash, at most 3 watcher starts an hour, counted in a file of the watcher's own state folder (TW L105-112, L168-178; A04 TT-15, TT-17). Exit 1 after RR-S019 falls here, but the service manager's own restart comes first (10 seconds) and turns it into exit 4.
- RR-S063 FACT: an inactive service is started by the watcher unless it ended with 0 today (TW L181-188). A process that ran through the day with an active kill ends with 0 in the evening, so the next morning's start is the ordinary daily start, and the automatic clear removes the kill (RR-S012).
- RR-S064 INTERPRETATION (from RR-S012, RR-S061 and RR-S063): the HALT that needs an operator exists only for a restart on the day of the kill. Without an operator the longest life of any kill with a readable time is until the next start on a later trading day.
- RR-S065 FACT: the watcher's message tells the operator to run `main.py --resume` (TW L149), while RSH's header says to use RSH instead (RSH L5-8). A04 records it (TT-19). The watcher's window ends at 16:00 and `main.py`'s at 18:15 (TW L47-51; A01 B-19).
- RR-S066 UNKNOWN: whether the watcher can start the service in the seconds between `resume.sh`'s reset and its clear, when the last exit was not 0 (TW L181-187; A04 TT-14). It depends on the properties the service manager reports after a reset, which the baseline does not show. If it did, that start would end in HALT again, or run beside the clear.

## 7. Missing, damaged, old or contradictory state (Q10, Q19)

- RR-S070 FACT: the row cannot be read: KS logs an ERROR and starts `INACTIVE`; the detection reads the kill through KS and so sees the same (KW-S014; SU L237-240). No row and an unknown state word also give `INACTIVE`.
- RR-S071 FACT: the time cannot be read: the kill stays until an operator clears it (RR-S013).
- RR-S072 FACT: the clock of the machine is wrong: "before today" is judged with the local date (MAIN L2255-2260; KS L330-337). A kill dated later than today stays; a machine date that is ahead clears a kill of the real day. The start checks of the clock run after the clears (MAIN L2451; SU L1567-1575).
- RR-S073 FACT: the database file is missing: the trading start creates a new one without a kill (the row is absent, KW-S014), the clear script refuses.
- RR-S074 FACT: a failure while writing one of the automatic clears is not caught at the call (MAIN L2260-2265; KW-S010), so the start ends with exit 1 or 2 through the entry point (MAIN L4285-4293).
- RR-S075 FACT: the local count of open trades cannot be read: it counts as 1, so the scheduled kill stays (KW-S065).
- RR-S076 INTERPRETATION (from RR-S070 to RR-S075): most doubtful inputs keep the kill (unreadable time, unreadable count, failed write); the doubtful stored state itself gives "no kill".

## 8. Can recovery clear, resume or block wrongly? (Q14, Q20, Q21, Q25)

- RR-S080 FACT: routes by which a kill ends although its cause may still exist: the start on a later day (RR-S012); the scheduled clear with no open trade (RR-S014); `resume` by any route, which asks nothing about the cause (KW-S061); a read error at a start (RR-S070).
- RR-S081 FACT: which causes come back by themselves after a clear depends on the trigger's own code: the daily loss at the next release of a closed trade of that day (TB-S032), the clock after 3 samples (TB-S040), a missing stop at the next reconciliation (TB-S061), the token at the next check (TB-S042), the 15:15 kill at once after a restart past the time (TB-S030). A kill for a failed commit, a failed write of an entry or an unprotected fill (TB-S051 to TB-S053) is an event in the past and does not come back.
- RR-S082 FACT: the daily-loss kill of today can be cleared on the same day only by an operator (RR-S011, KW-S065: its reason is not a scheduled one). After that, entries pass the kill checks until the next release of a closed trade reads the day's net result from the database again (TB-S032); the pre-trade gate of the risk engine tests the same percentage (A09).
- RR-S083 FACT: a kill can block for good only through an unreadable time (RR-S013) or a date in the future; every other kill ends at the next trading day's start. The entry-side counter trips again at the next counted failure when the process that cleared the kill is the same (KW-S073).
- RR-S084 FACT: repeating a clear changes nothing: `resume` on `INACTIVE` raises an error before any write (KS L769-772), and the automatic clears return False (KS L331-332, L377-378). The clear script asks first and returns 0 (CKS L61-63).
- RR-S085 FACT: repeating a HARD_KILL is safe for the state, but starts a new flatten when the last one is complete (KW-S040); that flatten reads the broker again, so a flat position gives no order (KW-S050), while an exit order that still rests unfilled from the first flatten is not looked for (KW-S049, KW-S053).
- RR-S086 FACT: two causes, one cleared: the state is one row, so clearing it clears both; the second cause blocks again only by its own new trigger (KW-S068, RR-S081).

## 9. Who may do what (Q23, Q24)

| Action | Who can do it in code | What limits it | What is recorded |
|---|---|---|---|
| raise SOFT_KILL | 13 wired places in the process and the evening script (TB-S001) | nothing; any name is taken | the first reason and actor; the rest only in the log |
| raise HARD_KILL | 6 places in the process (TB-S001) | nothing | the reason and actor; overwrites a SOFT_KILL's |
| keep a kill | nobody can prolong it | — | — |
| escalate soft to hard | the same 6 places | — | the former kill only in the event and the log |
| acknowledge | does not exist (RR-S057) | — | — |
| clear, automatic | the start (two routes, one of them for any kill of an earlier day); the end-of-day routine | date; scheduled reason and no open trade; "I raised one in this run" | `system_events` for the first two; nothing for the third |
| clear, operator | anyone who can run the commands on the machine | `--force` for a HARD_KILL on one of the two routes | the new reason in the row; the old one inside the new text on the script's route only |

- RR-S090 FACT: `resumed_by` is a free text checked only for being present (KS L766-768); both operator routes write the fixed word "operator" (MAIN L2291; CKS L76). No person is recorded.
- RR-S091 INTERPRETATION (from the table): ownership of a kill is a naming convention. No component is prevented from clearing another's kill; only the end-of-day routine tries to clear just its own, and it does so by remembering that it raised one, not by comparing the stored actor (KW-S062).

## 10. What shows a kill, a failure or a recovery (Q26)

- RR-S095 FACT: stored traces: the one row; `KILL_AUTO_CLEARED`, `SHUTDOWN`, `CRASH_DETECTED`, `STARTUP` rows in `system_events` (KS L471; MAIN L1807-1810, L2277-2282, L4168-4173). Two types that the schema and the writer's text name, `KILL_SWITCH` and `RECOVERY`, are written by no code (SCH L445-451; SS L2502-2515; A03 Q-03). No table keeps the history of kills raised or of an operator's clears.
- RR-S096 FACT: a start that ends in HALT writes a CRITICAL log line and sends no message itself (MAIN L2283-2290); the message comes from the watcher, once a day (RR-S061). A start that ends with 1 because of a kill is the same: a log line only (MAIN L3894-3899).
- RR-S097 FACT: readers of the stored row: `/health` and the metrics of the health server (HS L49-62, L230-234), the morning check (PFS L45-81; an earlier-day kill is a warning, a kill of today or without a date a failure), the liveness check, which stays silent while any kill is active under the name "OPERATOR_HALT" (LP L138-190), the evening script (SM L489, L593, L708-744), the morning brief and the dashboard (`scripts/gemini_premarket_brief.py` L124-128; `ops_dashboard/backend/readers/db_reader.py` L137, L3353-3360). `/health` of the webhook server asks the running object (WHR L395).
- RR-S098 FACT: the readers do not all treat an unreadable row alike: the metrics keep their default `INACTIVE` (HS L150, L229-234), the morning brief and the liveness check answer "UNKNOWN", which does not silence the latter (`scripts/gemini_premarket_brief.py` L124-137; LP L138-157), and the morning check gives a warning (PFS L69-70).
- RR-S099 FACT: the liveness check calls every active kill "parked by operator" although every wired place that raises one is automatic (LP L184-187; TB-S001, TB-S002), and it stays silent also when the process died after a kill.
- RR-S100 FACT: the list of permitted automatic repairs of the morning check holds "kill_switch_prior_day_clear" (PFA L34-43), but no code carries out an action of that name (search of the tracked production files).
- RR-S101 HISTORICAL: a comment in the dashboard code says that on 18-Aug-2026 the production table held 74 STARTUP, 72 SHUTDOWN and 40 KILL_AUTO_CLEARED rows (`ops_dashboard/backend/services/live_activity.py` L1015-1018). This is a legacy claim; no database is in the baseline to check it.

## 11. The exact fragments read in files of other topics

MAIN L11-20, L184-191, L2098-2190, L2233-2314, L2451-2500, L2815-2825, L3866-3964, L4129-4161, L4166-4173, L4249-4293 (A01: the order of steps; A13: the steps that read, clear or obey a kill and the exit code that results); MAIN L1060-1075, L1230-1326, L1599-1680, L1807-1830 (A01 and A12: the stop; A13: the wait for the flatten). SU L192-397, L1017-1064, L1508-1692 (A01: the checks; A13: the HALT decision). TW in full for its contract (A04). UNIT L22-35 (A17). SS L251-264, L506-543, L2482-2523 and SCH L445-451, L565-572 (A03). ORC L423-455 (A12). EOD L1736-1800 (A12). The readers of RR-S097 (A14, A15).

## 12. UNKNOWN / NOT ESTABLISHED

- RR-U01: whether the unit file and the watcher in the repository are what was installed (A01 B-40).
- RR-U02: whether any start ended in HALT, with exit 1 after a kill, or after a forced end during a flatten; no log or database is in the baseline.
- RR-U03: RR-S066.
- RR-U04: whether an operator ever cleared a HARD_KILL, and by which route.

## 13. Points for the AUDIT (no classification)

- RR-P01: a HARD_KILL of an earlier day is cleared without an operator, against texts that say it always needs one (RR-S012, RR-S064); the reason given in the comment holds only for some causes (RR-S081).
- RR-P02: `--resume` clears a HARD_KILL without the `--force` of the other route (RR-S052).
- RR-P03: no check of cause, positions or flatten before a clear (RR-S015, RR-S018, RR-S053).
- RR-P04: the start without a session row (RR-S016).
- RR-P05: `--status` clears and then shows nothing in a HALT (RR-S017).
- RR-P06: the flatten is not taken up again and leaves no stored trace (RR-S031, RR-S040).
- RR-P07: positions during a HALT (RR-S022).
- RR-P08: `resume.sh` with a failed stop and with `--dry-run` (RR-S054, RR-S055).
- RR-P09: the two operator texts for the same step (RR-S065).
- RR-P10: the trace of kills raised and cleared; the silent routes; the silent liveness check (RR-S095 to RR-S099).
- RR-P11: "no kill" as the answer to an unreadable stored state (RR-S070, RR-S076).
- RR-P12: a kill raised after the last kill question of a start (RR-S019).
