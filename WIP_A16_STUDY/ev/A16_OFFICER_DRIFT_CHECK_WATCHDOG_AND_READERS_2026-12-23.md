# A16 evidence: cron officer, report, drift check, watchdog and the other readers

**Status:** DRAFT — evidence for the A16 STUDY; first version, before the check by the two independent helpers (D-67) and before ChatGPT's review.
**Date:** 2026-12-23
**Revision history:** First version, 2026-12-23: written by Claude from static reading of the fixed baseline after the A16 opening commit was verified (D-67; the A16 STUDY, section 1.4).
**Purpose and scope:** The facts, with file and line references, of every program that reads the schedule or the signs a job leaves: what it reads, how it judges, what it writes, whom it tells and what it does when it fails itself. Statement IDs OF-S001 onward. Declarations are in the DG file, the signs themselves in the HB file.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf3`), read on 23-Dec-2026 from the local read-only clone with grep, sed and awk; every repository-wide search excluded `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json` (D-07), none of which was opened. Nothing in the clone was written, run, imported, tested or installed, and no broker, scanner, webhook or other endpoint was contacted.
**Related documents:** the A16 STUDY (`A16_STUDY_2026-12-23.md`); the other A16 evidence files; the Decision Register, D-07, D-21 and D-67; the Master System Investigation Index, entry A16.

## 0. Conventions

- Labels, prefixes and abbreviations as in the DG file (`A16_DECLARATIONS_GENERATION_AND_JOB_MAP_2026-12-23.md`), section 0. "Heartbeat" and "marker" as in the HB file.
- **Boundary (D-67, A1):** the officer, the renderer, the drift check and the watchdog are A16's. The control tower, the system manager and the dashboard are A15's, the pre-flight run A20's, the per-job alert and the alert files A14's: of them only the reading of A16's schedule and signs is described.

## 1. The cron officer: the runs (question 7)

- OF-S001 FACT: `cron_officer.py` has three modes: `--briefing` (scheduled 09:20 every day), `--eod-summary` (18:50 Monday to Friday) and `--check-change` (no schedule) (OFF L861-864; DG, section 6).
- OF-S002 FACT, start: it loads REG with the validating loader; when that fails it writes a log line, prints and ends with 1. When the database file is missing it prints and ends with 1. No message goes out and no heartbeat is written in either case (OFF L874-879, L902-908). An error while the database is opened is not caught.
- OF-S003 FACT, briefing: on a non-trading day it writes a SUCCESS heartbeat and ends (OFF L911-923). On a trading day it builds the report, delivers it and then writes SUCCESS (OFF L928-931). The signal "pre-flight is finished" is a placeholder that compares the clock; its result is not used (OFF L68-72, L925).
- OF-S004 FACT, evening run: it writes STARTED, builds the report, delivers it, and writes SUCCESS (OFF L934-945). It has no calendar check: on a weekday holiday it runs in full and reports the jobs that are due on every day. It writes no FAILED row in any case; after an exception STARTED stays as the last sign.
- OF-S005 FACT: the head of the file gives the times 04:55 and 18:30 (OFF L10-11).

## 2. The cron officer: how a job is judged

- OF-S010 FACT, inputs of a report: the jobs of REG that are due today by cadence and calendar (DG-S015); the latest heartbeat of each name since midnight (OFF L144-151); the marker files; the state file of the security watcher; in the morning also the result file of the pre-flight run and the strategy settings; in the evening also the live crontab (`crontab -l`), the latest earlier job list, a call to the Telegram service that sends no message, and a test file in the folder of the alert files (OFF L682-745).
- OF-S011 FACT, the judgement of one job (OFF L374-426):

| Detection | Sign found | Status |
|---|---|---|
| heartbeat | FAILED | FAILED |
| heartbeat | SKIPPED | SKIPPED |
| heartbeat | SUCCESS, PARTIAL, STARTED or any other word | COMPLETED |
| heartbeat | none, due time not reached, or at most 2 minutes past it | PENDING |
| heartbeat | none, later | MISSED |
| marker | of today with 0 | COMPLETED |
| marker | of today with another code | FAILED |
| marker | missing, old or unreadable | NO_SIGNAL; PENDING before the due time |
| `none` | not looked at | NOT_TRACKED |

- OF-S012 FACT: disabled jobs are not left out (OFF L690; DG-S015). `daily_report` therefore appears in every trading-day report; it has no `marker_name`, so it is PENDING in the briefing and "No signal" in the evening.
- OF-S013 FACT: the functional status and the message of a heartbeat are not used by this judgement, the message of a FAILED row apart. The functions that do read the functional status, the set of harmless values and the line about failed e-mail delivery (OFF L154-170, L203-205, L208-266) belong to `build_briefing` and `build_eod_summary` (OFF L107-137, L208-266), which only tests call. The live report is `build_report` (OFF L682-745, L928, L941). So a job with SUCCESS and functional FAILED, and a PARTIAL one, are shown as completed.
- OF-S014 FACT, severity: any FAILED or MISSED job, or a state file of the security watcher that is older than five minutes or missing, makes the report CRITICAL (OFF L75-86, L429-434). The registry's `critical` is not looked at. NO_SIGNAL, NOT_TRACKED and PENDING do not count. In the evening the roster check can raise it further (OF-S020); in the morning a pre-flight run that has not reported today makes it CRITICAL (OFF L732-733).
- OF-S015 INTERPRETATION (from HB-S062, OF-S011, OF-S014): at the baseline every briefing and every evening report is CRITICAL, because `evidence_backup` is always MISSED; the word then says nothing about the other jobs.
- OF-S016 FACT: the marker is looked up under the job's name (OFF L419), while the crontab writes it under `marker_name` (DG-S022). They differ for one job: for `db_retention_vacuum` the officer looks for a file that no line writes, so it is always "No signal"; the drift check takes `marker_name` (DRF L75). `liveness_probe` has no marker and is always "No signal" too.
- OF-S017 FACT: `db_retention` is due every day by its cadence, but has no line on Sundays; there is no report on a Sunday that could show it (OF-S018).
- OF-S018 FACT, the window: the report covers "since midnight today". It exists on trading days in the morning and on weekdays in the evening. Runs on Saturday and Sunday (backups, retention, canary, disk monitor, the Sunday clean-up of the database, the weekly review, a restore drill when the first is on a weekend) are in no report of the officer.
- OF-S019 FACT: a job whose signs are missing because the run is late shows as MISSED two minutes after its time; a run that ends after 18:50 is in no later report.

## 3. The cron officer: roster check, discovery and change log

- OF-S020 FACT, the evening's "ROSTER INTEGRITY" (OFF L620-679):

| Part | What it does | Effect |
|---|---|---|
| (a) | compares the live crontab with the registry through the drift check's function | a missing or unreadable line: CRITICAL; an unknown line: WARN; crontab empty or not readable: "UNKNOWN", without a change of severity |
| (b) | counts enabled jobs and prints "0/N deliverable contracts … pending" | none; the 0 is a fixed text |
| (c) | asks the Telegram service whether the bot exists and writes and deletes a test file in the alert folder | a failure: CRITICAL |
| (d) | looks for today's heartbeats of `cron_officer_eod` and `check_cron_drift` | missing: WARN; its own STARTED row counts |

- OF-S021 FACT: every part of the roster check catches its own errors and prints "UNKNOWN" (OFF L644-645, L662-663, L674-675, L723-725). An unknown part does not raise the severity or the number of issues.
- OF-S022 FACT, discovery: lines of the live crontab whose job is not in REG are added to the report as RAN_UNVERIFIED (OFF L563-585). The word is given from the crontab line alone; no sign of a run is looked for. Lines that cannot be read are left to the drift check.
- OF-S023 FACT, change log: the names of all jobs are written to `data_store/cron_audit/job_list_<date>.json` and compared with the latest earlier list; the report names added and removed jobs (OFF L437-458). Changes of time, command or flags are not seen by it. When the latest earlier list cannot be read, the step ends before today's list is written, so every later report meets the same file again; a dry run and a simulated date write a list like a real run (OFF L437-458, L707; A03 G-13). No retention for this folder was found.
- OF-S024 FACT: `_PENDING_REDESIGN_JOBS`, the list of jobs whose check is suspended, is empty since 29-Aug-2026; its comment warns that a name there is never checked (OFF L52-65).
- OF-S025 FACT, `--check-change`: compares by script name, not by job, and leaves shell jobs out (OFF L273-340). Jobs that share a script fall together, so only the last of them is compared. The disabled `daily_report` counts as "in registry, not in crontab" (OFF L315-320), so at the baseline this mode always reports a difference. It has no schedule (DG-S072).

## 4. Delivery and rendering

- OF-S026 FACT, routes (OFF L810-856): the evening report goes out as an e-mail (through an alert file that the alert watcher sends, A14) and by Telegram; the briefing by Telegram, and by e-mail too when it is CRITICAL or while Telegram is paused.
- OF-S027 FACT: delivery "never raises": a failed alert file or a failed Telegram call is a log line, and the SUCCESS heartbeat follows (OFF L786-807, L843-856, L930-931, L943-944). The heartbeat of the officer therefore means "report built and handed over", not "received".
- OF-S028 FACT, what the renderer shows (RND):

| Report | FAILED, MISSED | No signal, not tracked, unverified | Severity |
|---|---|---|---|
| evening, e-mail and plain text | listed by name | in the per-job table only (RND L300-349, L439-551) | shown |
| evening, Telegram | listed by name | neither counted nor listed (RND L201-241) | shown |
| briefing, every form | **neither counted nor listed** (RND L244-295, L352-385, L587-634) | neither | subject and text do not show it; Telegram adds "Full list → email" when CRITICAL (RND L187-189, L290-291) |

- OF-S029 FACT, consequence: a CRITICAL briefing gives no reason, with one exception: the line about the pre-flight run at its head shows a run that has not reported (RND L292-294, L380-384, L628). A state file of the security watcher that is old or missing is not named in it. The list of completed and of pending jobs is complete in the e-mail and shortened in Telegram (eight and five names), and a job that failed in the night is only visible as a gap between the total and the two counts.
- OF-S053 FACT, the briefing's table "will it trade today": the officer reads `trade_type` and `force_intraday_only` straight from the settings file, with INTRADAY and true as its own defaults, and gives them to A07's `scripts/strategy_status.py` (OFF L460-486). It does not read the third delivery switch, `delivery_enabled`, and it does not ask the running process. A02 K-05 and A07 SL-01 and SL-05 record the consequences.
- OF-S054 FACT, the folder of the alert files: the officer takes it from the configuration, with `data_store` when that fails (OFF L776-783); the watchdog writes to `data_store` always (WDG L67). With another configured folder the watchdog's alert would lie where the alert watcher does not look (A02 K-20).
- OF-S055 FACT, further lines of the evening report: the state of the security watcher, the mode of position sizing (`position_sizing.enabled`, read straight from the settings file, on when the key is missing) and the live rule of the output retention, which is asked from the job's own function so that report and job cannot differ (OFF L498-527, L707-716).
- OF-S038 FACT: the evening's completion figure divides completed jobs by all jobs that are not pending (RND L202, L301): skipped jobs, jobs without a signal and not tracked jobs lower it.
- OF-S039 FACT: the briefing states "EOD report ≈ 18:50 IST" as a fixed text (RND L287, L379, L626).
- OF-S048 FACT: the renderer reads no file, database or crontab; it prints what the officer passes to it.
- OF-S049 HISTORICAL: the layouts were approved by Rama on 20/21-Jun-2026 as a frozen record with three samples (`docs/approvals/cron_officer/20-Jun-2026/README.md`).

## 5. The drift check (question 7)

- OF-S030 FACT, pass 1, missing signs (DRF L57-80): expected are the monitored jobs that are due today at or before the time of the run (18:00). A job judged by heartbeat needs a row of any status in the last 24 hours; a job judged by marker needs a readable marker of today. FAILED rows and markers with another code than 0 count as present (DRF L69, L76-79).
- OF-S031 FACT, pass 2, content (DRF L103-129): the live crontab against the lines composed from REG, as sets. The committed CRON is not read.

| Case in the live crontab | Seen as |
|---|---|
| the line of an enabled job missing, or different in any character | "ABSENT from live", CRITICAL |
| a line that cannot be parsed | CRITICAL |
| a line of a job name that REG does not know | "RAN_UNVERIFIED", WARNING |
| a further line of a known job at another time | not seen, as long as the right line is there too |
| a line of the disabled `daily_report` | not seen: its name is in REG |
| the same line twice | not seen |
| a changed or missing `SHELL` line, comments, order | not seen |

- OF-S032 FACT, an unreadable crontab: the return code of `crontab -l` is not looked at. No text (no crontab, no permission, no program) means that pass 2 is left out (DRF L132-140, L195). If pass 1 finds nothing, the text is then "Cron integrity OK: live == registry" (DRF L168-169), although no comparison was made; the officer's roster line for the same case says "UNKNOWN" (OF-S020).
- OF-S033 FACT, whom it tells: Telegram only, WARNING or CRITICAL; a CRITICAL message through `send_alert` follows A14's rules for a further route (DRF L203-210). When the database or the registry cannot be read it prints to its log and ends with 1: no message, no heartbeat (DRF L182-189). The missing heartbeat is then what the officer's part (d) and the watchdog see.
- OF-S034 FACT, its own sign: a SUCCESS heartbeat after every completed check (DRF L216-221). REG excludes it from monitoring "by design" (REG L683-698), so the officer lists it as NOT_TRACKED and as an excluded job, and looks for its heartbeat in part (d).
- OF-S035 FACT, what the time of 18:00 leaves out: three monitored jobs start later, `forward_shadow_record` (18:15), `system_manager_eod` (18:45) and `cron_officer_eod` (18:50). They are never in the expected set, although the head of the file says that this pass "already watches the Officer" (DRF L7-9). The next day's window of 24 hours holds their rows, but on that day they are again not yet due.
- OF-S036 FACT: with `evidence_backup` monitored and without a heartbeat (HB-S062), pass 1 has at least one missing job on every trading day, so the run ends in WARNING and 1 even when all else is right.
- OF-S037 FACT: on a holiday or weekend the run is skipped, also when it is started by hand (HB-S008); no check of the live crontab takes place then, the evening officer's part (a) on a weekday holiday apart.

## 6. The watchdog (question 7)

- OF-S040 FACT: it is started by a systemd timer at 19:30 every day and stands outside cron by intent, "so it cannot fail the same way" (WDG L5-9; WTM L8-10). It shares with the jobs it watches: the database, the interpreter and its packages, the project folder and `.env` (WDG L19-29; WSV L14-15).
- OF-S041 FACT, its question: is there a heartbeat of any status today for `cron_officer_eod` and for `check_cron_drift` (WDG L32, L47-56). STARTED, SKIPPED and FAILED satisfy it. An officer that broke down after its STARTED row is therefore seen as having run.
- OF-S042 FACT: on Saturday and Sunday it ends with 0. A holiday on a weekday is not asked for; the SKIPPED row of the drift check and the officer's own run satisfy it on such a day (WDG L38-40; HB-S005).
- OF-S043 FACT: a missing sign leads to an alert file "CRITICAL", which the alert watcher sends (WDG L58-69; A14). It never sends anything itself.
- OF-S044 FACT, its own failures: when the database file is missing it writes a log line and ends with 1, without an alert file (WDG L42-45); an error while opening or reading the database is not caught; when the alert file cannot be written it logs that and still prints "CRITICAL sentinel written" (WDG L70-72). The text at its head says that 1 means "sentinel written" (WDG L11).
- OF-S045 FACT: the unit has no `OnFailure`, no time limit and no `EnvironmentFile` (WSV L7-15); nothing in the baseline watches the watchdog.
- OF-S046 INTERPRETATION (from WDG L36-49 and WTM L10): after a machine was off at 19:30, `Persistent=true` starts the run at the next start of the machine (systemd.timer(5), read 23-Dec-2026). The script then asks for signs of the new day. In the morning of a weekday that is a false alarm, and the day of the stop is never judged.
- OF-S047 FACT: no test of the baseline covers `cron_watchdog.py`.

## 7. Who watches whom

| Watched | By whom | What would be noticed | What would not |
|---|---|---|---|
| a monitored job, on a trading day | officer, drift check, control tower | no sign of today | a sign with a bad result (OF-S013, OF-S030) |
| a job that starts after 18:00 | officer (18:50) | the same; a job that ends after 18:50 is MISSED | — |
| a job without monitoring but with a marker | officer | an exit code other than 0 | a missing run (OF-S014) |
| a weekend run | nobody in A16 (OF-S018) | — | everything; the job's own message apart |
| the live crontab | drift check, officer's part (a) | a missing or changed line | OF-S031, OF-S032 |
| the drift check | officer's part (d), watchdog | no heartbeat | a wrong result |
| the officer's evening run | watchdog | no heartbeat at all | a break-down after STARTED; a report that did not arrive |
| the officer's briefing | the evening report (heartbeat, `monitored`) | no heartbeat | a briefing that did not arrive |
| the watchdog | nobody | — | everything |

- OF-S050 FACT: the table follows from the statements above; "nobody" means that no reader was found in the baseline.
- OF-S051 FACT: if cron itself does not run, no A16 job runs. What speaks then is the watchdog at 19:30 on a weekday, provided that its unit is installed (DG-U01), and the other topics' services.
- OF-S052 FACT, one common cause for all three watchers: the officer (OFF L903-906), the drift check (DRF L191) and the watchdog (WDG L46) each open the database through the store without catching an error at that place. While a newer schema waits for the next start of the trading process (HB-S015), all three end with an error before they judge anything; each attempt leaves the store's own CRITICAL alert file, which speaks of the schema and not of the missing reports. HISTORICAL: the project's record of 28-Jul-2026 lists the officer's evening report, `system_manager` and two retention jobs as stopped that way after the deployment of 27-Jul (`docs/decisions/ACTIONS_not_decisions.md` L246-265).

## 8. Other readers of the schedule and the signs

- OF-S060 FACT, control tower (`ops/control_tower/aggregator.py` L94-137; 17:05; A15): expects the monitored jobs due by its time; accepts a heartbeat of today or a marker file whose modification date is today, whatever code it holds; FAILED is a finding "HIGH", a missing sign "HIGH" for a critical job and "MEDIUM" for others. It is the only reader that uses `critical` for a missing job. It leaves itself out and names the drift check at 18:00 as its outside monitor.
- OF-S061 FACT, control tower, freshness (`ops/control_tower/freshness.py` L16-19, L82-85, L107-117): holds its own times 15:40, 15:50 and 16:00 for candles, reconstruction and end of day. It judges by the data rows of these steps, and reads one marker, that of `fetch_daily_candles`, by its modification time; it reads no heartbeat.
- OF-S062 FACT, system manager (`scripts/system_manager.py` L424-434; 18:45; A15): counts the jobs with a heartbeat of any status today and lists FAILED ones; it has no expected set, so a missing job is not noticed.
- OF-S063 FACT, dashboard (A15): the services page lists the enabled jobs of REG with their latest heartbeat of today; without one a monitored job shows "PENDING" all day, never "missed" (`ops_dashboard/backend/api/system.py` L31-52; `ops_dashboard/backend/readers/db_reader.py` L1204-1213); two further pages show heartbeat rows as events (`ops_dashboard/backend/services/system_logs.py` L194-212; `ops_dashboard/backend/services/live_activity.py`; `ops_dashboard/backend/readers/db_reader.py` L3725-3742).
- OF-S064 FACT, pre-flight run (A20): checks that REG loads and has jobs, and that the marker folder can be written; its text leaves the comparison with the crontab to the drift check (`scripts/preflight/checks/config_integrity.py` L185-204; `recovery.py` L65-84).
- OF-S065 FACT, one job reads one marker (HB-S036).
- OF-S066 FACT, `get_last_heartbeat_for_job` of the store is called by a test only (`core/state_store.py` L3342-3355).
- OF-S067 FACT, readers that look at one day by the text of the date: control tower, system manager and dashboard compare the first ten characters of `executed_at`; the officer and the watchdog compare from midnight; the drift check takes 24 hours. All use the time of the end of a run.
- OF-S068 FACT: when the latest row of a day is chosen by `MAX(executed_at)` in a grouped query, the status shown is the one of that row (control tower, dashboard; SQLite's rule for bare columns, sqlite.org/lang_select.html, read 23-Dec-2026).

The same outcome in the five readers:

| Outcome of a monitored heartbeat job | Officer 18:50 | Drift check 18:00 | Control tower 17:05 | System manager 18:45 | Dashboard |
|---|---|---|---|---|---|
| no sign | MISSED, CRITICAL | missing, WARNING | missing, HIGH or MEDIUM | not noticed | PENDING |
| FAILED | FAILED, CRITICAL | present | HIGH | listed, warning | FAILED |
| PARTIAL | COMPLETED | present | present | "ran" | PARTIAL |
| SUCCESS, functional FAILED | COMPLETED | present | present | "ran" | SUCCESS |
| SKIPPED | SKIPPED | present | present | "ran" | SKIPPED |
| STARTED only | COMPLETED | present | present | "ran" | STARTED |

- OF-S069 FACT: the table compares the code of the five readers; whether they ever differed on a live day is UNKNOWN (HB-U01).

## 9. Points for the AUDIT (no classification)

- OF-P01: the live report does not use the functional status, PARTIAL, or the e-mail warning, while texts say it does (OF-S013; HB-S018).
- OF-P02: the disabled `daily_report` in every report (OF-S012).
- OF-P03: severity without `critical`; a permanent CRITICAL through one job (OF-S014, OF-S015).
- OF-P04: the marker name of `db_retention_vacuum` (OF-S016).
- OF-P05: weekend runs without a reader (OF-S018).
- OF-P06: a CRITICAL briefing without its reason (OF-S028, OF-S029).
- OF-P07: SUCCESS after a failed delivery (OF-S027).
- OF-P08: the drift check: "OK" without a comparison; cases it does not see; the officer that it says it watches (OF-S031, OF-S032, OF-S035).
- OF-P09: the drift check's and the officer's own failure without a message (OF-S002, OF-S033).
- OF-P10: the watchdog: any status, missing database, catch-up run, no test (OF-S041, OF-S044, OF-S046, OF-S047).
- OF-P11: five readers with different judgements of one sign (section 8).
- OF-P12: `--check-change`: no schedule, comparison by script, always a difference (OF-S025).
- OF-P13: stale times in texts and fixed times in the renderer (OF-S005, OF-S039).
