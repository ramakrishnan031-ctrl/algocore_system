# A16 evidence: cron officer, report, drift check, watchdog and the other readers

**Status:** APPROVED — evidence for the A16 STUDY, Revision 1, approved by Rama on 2026-12-23 with the A16 topic package (Decision Register, D-69). Checked by the two independent helpers (D-67), each finding re-verified by Claude; passed by ChatGPT's step-5 review (23-Dec-2026).
**Date:** 2026-12-23
**Revision history:** First version, 2026-12-23: written by Claude from static reading of the fixed baseline after the A16 opening commit was verified (D-67; the A16 STUDY, section 1.4). Revision 1, 2026-12-23: corrected and completed after the read-only check by the two helpers and their comparison of every finding with the corrected text (the A16 STUDY, section 1.5). Approved by Rama on 2026-12-23 with the A16 topic package (Decision Register, D-69): status marked APPROVED; content unchanged.
**Purpose and scope:** The facts, with file and line references, of every program that reads the schedule or the signs a job leaves: what it reads, how it judges, what it writes, whom it tells and what it does when it fails itself. Statement IDs OF-S001 onward. Declarations are in the DG file, the signs themselves in the HB file.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf3`), read on 23-Dec-2026 from the local read-only clone with grep, sed and awk; every repository-wide search excluded `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json` (D-07), none of which was opened. Nothing in the clone was written, run, imported, tested or installed, and no broker, scanner, webhook or other endpoint was contacted.
**Related documents:** the A16 STUDY (`A16_STUDY_2026-12-23.md`); the other A16 evidence files; the Decision Register, D-07, D-21 and D-67; the Master System Investigation Index, entry A16.

## 0. Conventions

- Labels, prefixes and abbreviations as in the DG file (`A16_DECLARATIONS_GENERATION_AND_JOB_MAP_2026-12-23.md`), section 0. "Heartbeat" and "marker" as in the HB file.
- **Boundary (D-67, A1):** the officer, the renderer, the drift check and the watchdog are A16's. The control tower, the system manager and the dashboard are A15's, the pre-flight run A20's, the per-job alert and the alert files A14's: of them only the reading of A16's schedule and signs is described.

## 1. The cron officer: the runs (question 7)

- OF-S001 FACT: `cron_officer.py` has three modes: `--briefing` (scheduled 09:20 every day), `--eod-summary` (18:50 Monday to Friday) and `--check-change` (no schedule) (OFF L861-864; DG, section 6).
- OF-S006 FACT, its options (OFF L865-885): `--config-dir` and `--db-path` name another folder or database. `--dry-run` prints and sends nothing. `--force-dry-run` does the same and builds a briefing on a non-trading day too (OFF L885, L917). `--as-of-date` builds the report for another day: it works without a database file (OFF L902-908), counts the heartbeats from that day's midnight without an upper limit (OFF L144-151), takes the time not from the clock but, for the briefing, from the officer block (09:20) and, for the evening report, from the registry's computed report time, on a trading day 18:50 (DG-S019) (OFF L926-927, L939-940), and without `--dry-run` it sends the report and writes a heartbeat with the time of now. The drift check offers `--db-path`, `--config-dir`, `--dry-run` and `--crontab-file`, which compares a file instead of the live crontab and sends its message all the same (DRF L132-134, L173-180).
- OF-S002 FACT, start: it loads REG with the validating loader; when that fails it writes a log line, prints and ends with 1. When the database file is missing, and no date is simulated, it prints and ends with 1. No message goes out and no heartbeat is written in either case (OFF L874-879, L902-908). An error while the database is opened is not caught.
- OF-S003 FACT, briefing: on a non-trading day it writes a SUCCESS heartbeat and ends (OFF L911-923). On a trading day it builds the report, delivers it and then writes SUCCESS (OFF L928-931). The signal "pre-flight is finished" is a placeholder that compares the clock; its result is not used (OFF L68-72, L925). The setting `morning_briefing_time` of the officer block (REG L760: 09:20) is used only there and for a simulated date; the real time of the run is the crontab's (OFF L925-927).
- OF-S004 FACT, evening run: it writes STARTED, builds the report, delivers it, and writes SUCCESS (OFF L934-945). It has no calendar check: on a weekday holiday it runs in full and reports the jobs that are due on every day, and the monthly restore drill when that day is the first of the month (CRG L255-262; REG L742-753). It writes no FAILED row in any case; after an exception STARTED stays as the last sign.
- OF-S005 FACT: the head of the file gives the times 04:55 and 18:30 (OFF L10-11).

## 2. The cron officer: how a job is judged

- OF-S010 FACT, inputs of a report: the jobs of REG that are due today by cadence and calendar (DG-S015); the latest heartbeat of each name since midnight (OFF L144-151); the marker files; the state file of the security watcher; in the morning also the result file of the pre-flight run and the strategy settings; in every report the mode column of the newest row in `trades`, printed as "Mode", with "Live" when there is no row or an error (OFF L347-356, L737): it is the mode of the last trade, not the configured one; the accounts file, from which the account tag of every text is read, with "UNKNOWN" when that fails (OFF L44; `core/account_registry.py` L277-318, A01; the file itself was not opened, D-07); in the evening also the live crontab (`crontab -l`), the bytes of REG for a short SHA-256 (OFF L545-552, L677-678), the latest earlier job list, a call to the Telegram service that sends no message, and a test file in the folder of the alert files (OFF L682-745).
- OF-S011 FACT, the judgement of one job (OFF L374-426):

| Detection | Sign found | Status |
|---|---|---|
| heartbeat | FAILED | FAILED |
| heartbeat | SKIPPED | SKIPPED |
| heartbeat | SUCCESS, PARTIAL, STARTED or any other word | COMPLETED |
| heartbeat | none, due time not reached, or at most `miss_grace_minutes` past it (REG L766: 2; OFF L404-416, L691) | PENDING |
| heartbeat | none, later | MISSED |
| marker | of today with 0 | COMPLETED |
| marker | of today with another code | FAILED |
| marker | missing, old or unreadable | NO_SIGNAL; PENDING before the due time |
| `none`, and `log_marker` (allowed by the loader, set by no job, read by nobody, DG-S017) | not looked at | NOT_TRACKED |

- OF-S007 FACT, addition to the table: a job without a clock time in the registry has no due time and is never PENDING; at the baseline these are `disk_monitor`, `capture_metrics` and `liveness_probe` (CRG L115-124; OFF L404-416, L420-421). The grace holds for jobs judged by heartbeat only. A marker counts by the date in its text: an old or unreadable one is the same as none (OFF L359-371).

- OF-S012 FACT: disabled jobs are not left out (OFF L690; DG-S015). `daily_report` therefore appears in every trading-day report; it has no `marker_name`, so it is PENDING in the briefing and "No signal" in the evening.
- OF-S013 FACT: the functional status and the message of a heartbeat are not used by this judgement, the message of a FAILED row apart. The functions that do read the functional status, the set of harmless values and the line about failed e-mail delivery (OFF L154-170, L203-205, L208-266) belong to `build_eod_summary` (OFF L208-266). It and `build_briefing` (OFF L107-137), which reads no sign at all, are called by tests only. The live report is `build_report` (OFF L682-745, L928, L941). So a job with SUCCESS and functional FAILED, and a PARTIAL one, are shown as completed.
- OF-S014 FACT, severity: any FAILED or MISSED job, or a state file of the security watcher that is older than five minutes or missing, makes the report CRITICAL (OFF L75-86, L429-434). The registry's `critical` is not looked at. NO_SIGNAL, NOT_TRACKED and PENDING do not count. In the evening the roster check can raise it further (OF-S020); in the morning a pre-flight result that is missing, unreadable or of another day makes it CRITICAL (OFF L488-500, L732-733). A pre-flight run that reported a critical failure today does not raise the severity of the briefing; it shows only in the line at its head (RND L555-565; `scripts/preflight/sentinel.py` L32-35, L61-68).
- OF-S015 INTERPRETATION (from HB-S062, OF-S011, OF-S014): at the baseline every briefing and every evening report is CRITICAL, because `evidence_backup` is always MISSED; the word then says nothing about the other jobs.
- OF-S016 FACT: the marker is looked up under the job's name (OFF L419), while the crontab writes it under `marker_name` (DG-S022). They differ for one job: for `db_retention_vacuum` the officer looks for a file that no line writes, so it is always "No signal"; the drift check takes `marker_name` (DRF L75). `liveness_probe` has no marker and is always "No signal" too.
- OF-S017 FACT: `db_retention` is due every day by its cadence, but has no line on Sundays; there is no report on a Sunday that could show it (OF-S018).
- OF-S018 FACT, the window: the report covers "since midnight today". It exists on trading days in the morning and on weekdays in the evening. Runs on Saturday and Sunday (log clean-up, backups, retention, deletion of the token file and of delivered alert files, canary, disk monitor, the Sunday clean-up of the database, the weekly review, a restore drill when the first is on a weekend) are in no report of the officer.
- OF-S019 FACT: a job judged by heartbeat whose sign is missing because the run is late shows as MISSED from the third full minute after its time (OF-S011); a run that ends after 18:50 is in no later report.

## 3. The cron officer: roster check, discovery and change log

- OF-S020 FACT, the evening's "ROSTER INTEGRITY" (OFF L620-679):

| Part | What it does | Effect |
|---|---|---|
| head line | prints OK or DEGRADED with the number of parts that found an issue, and the short SHA-256 of REG | none of its own |
| (a) | compares the live crontab with the registry through the drift check's function | a missing or unreadable line: CRITICAL; an unknown line: WARN; crontab empty or not readable: "UNKNOWN", without a change of severity |
| (b) | counts the enabled jobs without `personal_tooling` and without `excluded_reason`, 45 at the baseline (OFF L647-652; REG L683-698), and prints "0/45 deliverable contracts" with the words "all jobs accounted for via monitored/excluded/personal" | none; the 0 and the words are fixed text; 11 enabled jobs are neither monitored, excluded nor personal |
| (c) | asks the Telegram service whether the bot exists and writes and deletes a test file in the alert folder | a failure: CRITICAL |
| (d) | looks for today's heartbeats of `cron_officer_eod` and `check_cron_drift` | missing: WARN; its own STARTED row counts |

- OF-S021 FACT: every part of the roster check catches its own errors and prints "UNKNOWN" (OFF L644-645, L653-654, L662-663, L674-675); an error of the whole check gives one line "UNKNOWN" (OFF L719-725). An unknown part does not raise the severity or the number of issues. In part (c) a failed request to Telegram or a failed test file is not "UNKNOWN" but "DEAD", CRITICAL (OFF L588-617, L657-663).
- OF-S022 FACT, discovery: lines of the live crontab whose job is not in REG are added to the report as RAN_UNVERIFIED (OFF L563-585). The word is given from the crontab line alone; no sign of a run is looked for. Lines that cannot be read are left to the drift check.
- OF-S023 FACT, change log: the names of all jobs are written to `data_store/cron_audit/job_list_<date>.json` and compared with the latest earlier list; the report names added and removed jobs under the heading "vs yesterday", although the latest earlier list is compared, on a Monday that of Friday (OFF L437-458; RND L328, L491). Changes of time, command or flags are not seen by it. When the latest earlier list cannot be read, the step ends before today's list is written, so every later report meets the same file again; a dry run and a simulated date write a list like a real run (OFF L437-458, L707; A03 G-13). No retention for this folder was found.
- OF-S024 FACT: `_PENDING_REDESIGN_JOBS`, the list of jobs whose check is suspended, is empty, by its comment since 29-Aug-2026 (HISTORICAL); the comment warns that a name there is never checked (OFF L52-65).
- OF-S025 FACT, `--check-change`: compares by script name, not by job, and leaves shell jobs out (OFF L273-340). Jobs that share a script fall together, so only the last of them is compared. The disabled `daily_report` counts as "in registry, not in crontab" (OFF L315-320), so this mode reports a difference whenever the live crontab equals the committed one; DG-S047 names a crontab that still held that line. A difference is printed, sent by Telegram as WARNING "Cron Divergence", also while Telegram is paused, and ends with 1; no difference is printed only and ends with 0; a `crontab` program that cannot be started ends with 1 (OFF L752-766, L888-900). The return code of `crontab -l` is not looked at: without a readable crontab the text lists all 37 script names as differences and is sent. The mode has no schedule (DG-S072).

## 4. Delivery and rendering

- OF-S026 FACT, routes (OFF L810-856): the evening report goes out as an e-mail (through an alert file that the alert watcher sends, A14) and by Telegram; the briefing by Telegram, with an e-mail as well when it is CRITICAL. While Telegram is paused by `telegram_ban_until` (CRG L169-176; DG-S018), both go by e-mail only. On A14's side: when more than three alert files wait in one pass, the alert watcher sends one digest with the title and the first line of each, so a report can arrive by e-mail without its content (`scripts/alert_watcher.py` L228-267, L505-594; `config/system_config.yaml` L383).
- OF-S008 FACT, how the Telegram text leaves: the officer passes `parse_mode="MarkdownV2"`, which the notifier's `send()` does not accept, so the fallback without it runs every time (OFF L799-805; `alerts/telegram_notifier.py` L348-356). The notifier puts its own head line "[severity] Cron Officer" before the text and sends the whole as HTML, with the signs of the other form as plain characters (`alerts/telegram_notifier.py` L858-886; A14). The pre-flight run sends its text through the same function of the officer (`scripts/preflight/deliver.py` L45; A20).
- OF-S027 FACT: delivery "never raises": a failed alert file or a failed Telegram call is a log line, and the SUCCESS heartbeat follows (OFF L786-807, L843-856, L930-931, L943-944). It follows also when both routes failed; Telegram that is not configured or switched off is an INFO line only (OFF L795-798; `alerts/telegram_notifier.py` L372-382). The heartbeat of the officer therefore means "report built and delivery attempted", not "received". The rendering stands outside these catches (OFF L821-829): an error there ends the run, in the evening with STARTED as the last sign, in the morning with no row.
- OF-S028 FACT, what the renderer shows (RND):

| Report | FAILED, MISSED | No signal, not tracked, unverified | Severity |
|---|---|---|---|
| evening, e-mail and plain text | listed by name | in the per-job table only (RND L300-349, L439-551) | shown |
| evening, Telegram | listed by name | neither counted nor listed (RND L201-241) | shown; a CRITICAL from the roster check or the security watcher has no reason here, because these lines, the change log and the excluded job are in the e-mail only (RND L327-344, L486-532; OFF L710-722) |
| briefing, every form | **neither counted nor listed** (RND L244-295, L352-385, L587-634) | neither | subject and e-mail text do not show it; the Telegram message shows it in the notifier's head line (OF-S008) and adds "Full list → email" when CRITICAL (RND L187-189, L290-291) |

- OF-S009 FACT: the evening's job table also shows a run time, which only jobs judged by heartbeat can have (RND L336; OFF L395). The progress bar of the briefing divides by all jobs less the skipped ones (RND L248, L605), another base than in the evening (OF-S038).
- OF-S029 FACT, consequence: a CRITICAL briefing gives no reason, with one exception: the line about the pre-flight run at its head shows a run that has not reported (RND L292-294, L380-384, L628). A state file of the security watcher that is old or missing is not named in it. The list of completed and of pending jobs is complete in the e-mail and shortened in Telegram (eight and five names), and a job that failed in the night is only visible as a gap between the total and the three counts, done, pending and skipped (RND L254-257, L359-362, L600-603). At the baseline that gap is at least four on every trading day, because `db_retention_vacuum` and `liveness_probe` (no signal), `check_cron_drift` (not tracked) and `evidence_backup` (MISSED) are always in it (OF-S015, OF-S016, OF-S034), so a failed job cannot be recognised from it.
- OF-S053 FACT, the briefing's table "will it trade today": the officer reads `trade_type` and `force_intraday_only` straight from the settings file, with INTRADAY and true as its own defaults, and gives them to A07's `scripts/strategy_status.py` (OFF L461-485); its text calls them "the same values the running app loads". Any error while the table is built gives no table at all and a WARNING in the officer's log only; no line of the briefing says that the table is missing (RND L374-376, L621-623). It does not read the third delivery switch, `delivery_enabled`, and it does not ask the running process. A02 K-05 and A07 SL-01 and SL-05 record the consequences.
- OF-S054 FACT, the folder of the alert files: the officer takes it from the configuration, with `data_store` when that fails (OFF L776-783); the watchdog writes to `data_store` always (WDG L67). With another configured folder the watchdog's alert would lie where the alert watcher does not look (A02 K-20).
- OF-S055 FACT, further lines of the evening report: the state of the security watcher, the mode of position sizing (`position_sizing.enabled`, read straight from the settings file, on when the key is missing) and the live rule of the output retention, which is asked from the job's own function so that report and job cannot differ (OFF L75-86, L503-528, L705-713); the mode and the short SHA-256 of REG are named in OF-S010.
- OF-S038 FACT: the evening's completion figure divides completed jobs by all jobs that are not pending (RND L202, L301, L462): skipped jobs, jobs without a signal and not tracked jobs lower it.
- OF-S039 FACT: the briefing states "EOD report ≈ 18:50 IST" as a fixed text (RND L287, L379, L626).
- OF-S048 FACT: the renderer reads no database and no crontab; it prints what the officer passes to it. The only file it reads is the accounts file, for the account tag, with "UNKNOWN" when that fails (RND L23, L173-176); the drift check and the watchdog put the same tag into their texts (DRF L51, L169-170; WDG L29, L61). The pre-flight report uses two of its functions (`scripts/preflight/report.py` L167; A20).
- OF-S049 HISTORICAL: the layouts were approved, by a record of 20-Jun-2026 with three frozen samples, before their activation; the crontab was installed again on 21-Jun-2026 (`docs/approvals/cron_officer/20-Jun-2026/README.md` L1-8).

## 5. The drift check (question 7)

- OF-S030 FACT, pass 1, missing signs (DRF L57-80): expected are the monitored jobs that are due today at or before the time of the run (18:00). A job judged by heartbeat needs a row of any status in the last 24 hours; a job judged by marker needs a readable marker of today. FAILED rows and markers with another code than 0 count as present (DRF L69, L76-79). For the two other values, `none` and `log_marker`, it asks for a heartbeat (DRF L73-79); no monitored job sets one.
- OF-S031 FACT, pass 2, content (DRF L103-129): the live crontab against the lines composed from REG, as sets. The committed CRON is not read.

| Case in the live crontab | Seen as |
|---|---|
| the line of an enabled job missing, or different in any character | "ABSENT from live", CRITICAL (WARNING for a job with `personal_tooling: true`; no job sets it, DG-S028) |
| a line that cannot be parsed | CRITICAL |
| a line of a job name that REG does not know | "RAN_UNVERIFIED", WARNING |
| a further line of a known job at another time | not seen, as long as the right line is there too |
| a line of the disabled `daily_report` | not seen: its name is in REG |
| the same line twice | not seen |
| a changed or missing `SHELL` line, comments, order | not seen |

- OF-S032 FACT, an unreadable crontab: the return code of `crontab -l` is not looked at. No text (no crontab, no permission, no program) means that pass 2 is left out (DRF L132-140, L195). No line of the message says so. At the baseline pass 1 always finds a missing job (OF-S036), so a WARNING goes out that lists that job and is silent about the crontab. When pass 1 finds nothing, the text is "Cron integrity OK: live == registry" (DRF L168-169), although no comparison was made; this text is only printed to the job's log, because "OK" sends nothing (DRF L195-203). The officer's roster line for the same case says "UNKNOWN" (OF-S020).
- OF-S033 FACT, whom it tells: Telegram only, WARNING or CRITICAL; a CRITICAL message through `send_alert` follows A14's rules for a further route (DRF L203-210), while a WARNING that Telegram does not take is lost, without an alert file and without an entry in the log of failed alerts (`alerts/telegram_notifier.py` L391-396, L567-591). When the database file is missing or the registry does not load, it prints to its log and ends with 1; a database that exists but cannot be opened or read ends it with an uncaught error (DRF L182-194). In each case there is no message and no heartbeat. The missing heartbeat is then what the officer's part (d) and the watchdog see.
- OF-S034 FACT, its own sign: a SUCCESS heartbeat after every completed check (DRF L216-221). REG excludes it from monitoring "by design" (REG L683-698), so the officer lists it as NOT_TRACKED and as an excluded job, and looks for its heartbeat in part (d). The text of REG calls it "no self-signal by design" (REG L692), while the program's head says that it records its own heartbeat (DRF L21-22), which it does (SI-S042 (p)).
- OF-S035 FACT, what the time of 18:00 leaves out: three monitored jobs start later, `forward_shadow_record` (18:15), `system_manager_eod` (18:45) and `cron_officer_eod` (18:50). In the scheduled run they are never in the expected set (in a run by hand after 18:50 they are, DRF L70-71), although the head of the file says that this pass "already watches the Officer" (DRF L7-9). The next day's window of 24 hours holds their rows, but on that day they are again not yet due.
- OF-S036 FACT: with `evidence_backup` monitored and without a heartbeat (HB-S062), pass 1 has at least one missing job on every trading day, so the run ends in WARNING and 1 even when all else is right.
- OF-S037 FACT: on a holiday or weekend the run is skipped, also when it is started by hand (HB-S008); no check of the live crontab takes place then, the evening officer's part (a) on a weekday holiday apart.

## 6. The watchdog (question 7)

- OF-S040 FACT: it is started by a systemd timer at 19:30 every day and stands outside cron by intent, "so it cannot fail the same way" (WDG L5-9; WTM L8-10). It shares with the jobs it watches: the database, the interpreter and its packages, the project folder and `.env` (WDG L19-29; WSV L14-15).
- OF-S041 FACT, its question: is there a heartbeat of any status today for `cron_officer_eod` and for `check_cron_drift` (WDG L32, L47-56). STARTED, SKIPPED and FAILED satisfy it. An officer that broke down after its STARTED row is therefore seen as having run.
- OF-S042 FACT: on Saturday and Sunday it ends with 0. A holiday on a weekday is not asked for; the SKIPPED row of the drift check and the officer's own run satisfy it on such a day (WDG L38-40; HB-S005).
- OF-S043 FACT: a missing sign leads to an alert file "CRITICAL", written through `alerts/critical.py`, which the alert watcher sends (WDG L58-69; A14). It never sends anything itself.
- OF-S044 FACT, its own failures: when the database file is missing it writes a log line and ends with 1, without an alert file (WDG L42-45); an error while opening or reading the database is not caught; when the alert file cannot be written it logs that and still prints "CRITICAL sentinel written" (WDG L70-72). The text at its head says that 1 means "sentinel written" (WDG L11).
- OF-S045 FACT: the unit has no `OnFailure`, no time limit and no `EnvironmentFile` (WSV L7-15). The watchdog leaves no sign of its own run except its log. The dashboard (A15) asks systemd for the state of `cron-watchdog.timer` and shows it on two pages: the main page, with the time of the last change (by the reader's comment for this timer the time when it last fired, not when it was armed; HISTORICAL), and System Health, where "inactive" or "failed" is FAILED; the address `/api/services`, which no page reads (OF-S063), gives it too (`ops_dashboard/backend/config/gui_config.yaml` L53-59; `ops_dashboard/backend/readers/host_reader.py` L29-54, L69-114, L125-201; `ops_dashboard/backend/api/system.py` L48; `ops_dashboard/backend/api/dashboard.py` L42; `ops_dashboard/backend/services/system_health.py` L72-76, L204-222). No program reads the result of a run, notices a missing alert or sends a message about the watchdog.
- OF-S046 INTERPRETATION (from WDG L36-49 and WTM L10): after a machine was off at 19:30, `Persistent=true` starts the run at the next start of the machine (systemd.timer(5), read 23-Dec-2026). A start before midnight still judges the right day. After midnight the script asks for signs of the new day: on a weekday before 18:50 that is a false alarm, on a Saturday or Sunday it ends with 0 (WDG L36-40, L47-53), and the day of the stop is never judged.
- OF-S047 FACT: no test of the baseline covers `cron_watchdog.py`.

## 7. Who watches whom

| Watched | By whom | What would be noticed | What would not |
|---|---|---|---|
| a monitored job judged by heartbeat, on a trading day | officer, drift check, control tower | no sign of today; FAILED by the officer and the control tower, and by the system manager, which only lists it | a bad result that is not stored as FAILED: PARTIAL, functional status, STARTED (OF-S013, OF-S030) |
| a monitored job judged by marker (pre-flight A, B, C, S&R backfill) | the same three | a missing marker by the drift check and the control tower, by the officer only as "No signal"; another code than 0 by the officer | another code than 0 by the drift check and the control tower (OF-S070) |
| a job that starts after 18:00 | officer (18:50) | the same; a job that ends after 18:50 is MISSED | — |
| a job without monitoring but with a marker | officer | an exit code other than 0 | a missing run (OF-S014); for `db_retention_vacuum` the code too, because its marker is never read (OF-S016) |
| a weekend run | nobody in A16 (OF-S018) | — | everything; the job's own message apart |
| the live crontab | drift check, officer's part (a) | a missing or changed line | OF-S031, OF-S032 |
| the drift check | officer's part (d), watchdog | no heartbeat | a wrong result |
| the officer's evening run | watchdog | no heartbeat at all | a break-down after STARTED; a report that did not arrive |
| the officer's briefing | the evening report, the drift check, the control tower (heartbeat, `monitored`; REG L169-182) | no heartbeat | a briefing that did not arrive |
| the watchdog | nobody that alarms; the dashboard shows the state of its timer (OF-S045) | a stopped timer, by whoever looks at the page | a run that failed, a missing alert |

- OF-S050 FACT: the table follows from the statements above; "nobody" means that no reader was found in the baseline that raises an alarm.
- OF-S051 FACT: if cron itself does not run, no A16 job runs. What speaks then is the watchdog at 19:30 on a weekday, provided that its unit is installed (DG-U01), and the other topics' services. Pre-flight phase A checks and starts the service `cron` (DG-S065), but it is started by cron itself, by the start hook in the morning window or by hand.
- OF-S052 FACT, one common cause for all three watchers: the officer (OFF L903-906), the drift check (DRF L191) and the watchdog (WDG L46) each open the database through the store without catching an error at that place. While a newer schema waits for the next start of the trading process outside market hours (HB-S015; `core/state_store.py` L180-184, L420-427), all three end with an error before they judge anything; each attempt leaves the store's own CRITICAL alert file, which speaks of the schema and not of the missing reports. HISTORICAL: the project's record of 28-Jul-2026 lists the officer's evening report, `system_manager` and two retention jobs as stopped that way after the deployment of 27-Jul at 18:17; it names neither the drift check, whose declared time of 18:00 lies before that deployment, nor the watchdog (`docs/decisions/ACTIONS_not_decisions.md` L240-265).

## 8. Other readers of the schedule and the signs

- OF-S060 FACT, control tower (`ops/control_tower/aggregator.py` L94-137; 17:05; A15): expects the monitored jobs due by its time; accepts a heartbeat of today or a marker file whose modification date is today, whatever code it holds; FAILED is a finding "HIGH", a missing sign "HIGH" for a critical job and "MEDIUM" for others. It is the only reader that uses `critical` for a missing job. It leaves itself out and names the drift check at 18:00 as its outside monitor.
- OF-S061 FACT, control tower, freshness (`ops/control_tower/freshness.py` L16-19, L82-85, L107-117): holds its own times 15:40 and 15:50 for the jobs `fetch_daily_candles` and `reconstruct_excursions` and 16:00 for the square-off of the trading process. A step that is present more than 15 minutes after its time is OVERDUE, a finding MEDIUM, and the delay in minutes is stored (L27-36, L54-80; `core/schema.sql` L1463-1470). It is the only reader that compares a time with a plan. The marker holds the end of a run, so a long run counts as late too. It judges by the data rows of these steps, and reads one marker, that of `fetch_daily_candles`, by its modification time; it reads no heartbeat.
- OF-S062 FACT, system manager (`scripts/system_manager.py` L424-434; 18:45; A15): counts the jobs with a heartbeat of any status today and lists FAILED ones; it has no expected set, so a missing job is not noticed by its sign. It looks at every row of the day, not at the latest: a FAILED row stays listed when a later run of the same job succeeded, for example a token refresh repeated by the pre-flight, while the officer, the control tower and the dashboard's job list (OF-S063) take the later one. Apart from the signs it warns when the products of three registry jobs are missing, small or old: the files of `daily_report` and `daily_trade_review` and the day's copy of the main database (L385-414; DG-S007).
- OF-S063 FACT, dashboard (A15): its address `/api/services` gives the enabled jobs of REG with their latest heartbeat of today; without one a monitored job is "PENDING" there all day, never "missed", and a job without monitoring "UNMONITORED" (`ops_dashboard/backend/api/system.py` L28-52; `ops_dashboard/backend/readers/db_reader.py` L1204-1213). No page of the baseline reads this address: a search finds it otherwise only in a comment, in tests and in documents, and the page `/services`, "System Health", shows units and components, but no list of jobs. Three pages show heartbeat rows as events, with the message of the row: system logs, live activity and, as a digest with at most 40 characters of the message, the recent events of the main page (`ops_dashboard/backend/services/live_activity.py` L1022, L1030, L1068, L1088-1119; `ops_dashboard/backend/services/system_logs.py` L194-212, L296, L344; `ops_dashboard/backend/services/live_activity.py` L422-441, L535, L550, L583, L796-809, L1122-1149; `ops_dashboard/backend/api/dashboard.py` L30-31; `ops_dashboard/backend/readers/db_reader.py` L3725-3740). Apart from a FAILED row, whose message the officer's evening report prints as the reason (OFF L396-398; RND L217-223, L315-318), these pages are the only place where the functional status can be seen, as part of the message. The logs page also shows one number of records with the oldest and the newest, for this table, `system_events` and `reconciliation_log` together (`db_reader.py` L3743-3769).
- OF-S064 FACT, pre-flight run (A20): checks that REG loads and has jobs, and that the marker folder can be written; its text leaves the comparison with the crontab to the drift check (`scripts/preflight/checks/config_integrity.py` L185-204; `recovery.py` L65-88, which also creates the folder as a repair). It also uses A16's code: the officer's function for its Telegram text, the pause `telegram_ban_until` of the officer block, and two helpers of the renderer (`scripts/preflight/deliver.py` L34-46, L94-96; `scripts/preflight/report.py` L167). It reads no heartbeat and no marker. Phase A checks the service `cron` (DG-S065).
- OF-S065 FACT, one job reads one marker (HB-S036).
- OF-S066 FACT, `get_last_heartbeat_for_job` of the store is called by a test only (`core/state_store.py` L3342-3355).
- OF-S067 FACT, readers that look at one day by the text of the date: control tower, system manager and dashboard compare the first ten characters of `executed_at`; the officer and the watchdog compare from midnight; the drift check takes 24 hours. All use the time of the end of a run, the officer's STARTED row apart.
- OF-S068 FACT: when the latest row of a day is chosen by `MAX(executed_at)` in a grouped query, the status shown is the one of that row (control tower, the dashboard's job list; SQLite's rule for bare columns, sqlite.org/lang_select.html, read 23-Dec-2026).

The same outcome in the five readers, for a monitored job that is judged by heartbeat:

| Outcome | Officer 18:50 | Drift check 18:00 | Control tower 17:05 | System manager 18:45 | Dashboard's job list |
|---|---|---|---|---|---|
| no sign | MISSED, CRITICAL | missing, WARNING | missing, HIGH or MEDIUM | not noticed | PENDING |
| FAILED | FAILED, CRITICAL | present | HIGH | listed, warning | FAILED |
| PARTIAL | COMPLETED | present | present | "ran" | PARTIAL |
| SUCCESS, functional FAILED | COMPLETED | present | present | "ran" | SUCCESS |
| SKIPPED | SKIPPED | present | present | "ran" | SKIPPED |
| STARTED only | COMPLETED | present | present | "ran" | STARTED |
| only a sign of an earlier day | as no sign | present when the row is less than 24 hours old, for example of a run by hand after 18:00 of the day before; else missing | as no sign | not noticed | PENDING |
| no row, but a marker of today | as no sign | as no sign | present (HB-S013) | not noticed | PENDING |

- OF-S070 FACT: four monitored jobs are judged by marker (pre-flight A, B and C, `sr_detector_backfill`; `detection_method: exit_code_file`, REG L238, L254, L270, L416), and on a trading day the readers treat them in this way (OFF L359-371, L418-434; DRF L73-79; `ops/control_tower/aggregator.py` L94-100, L121-135; `ops_dashboard/backend/api/system.py` L33-45):

| Outcome | Officer | Drift check | Control tower | System manager | Dashboard's job list |
|---|---|---|---|---|---|
| marker of today with 0 | COMPLETED | present | present | not counted | PENDING |
| marker of today with another code | FAILED, CRITICAL | present | present | not counted | PENDING |
| no marker, or an old one | "No signal", no change of severity (PENDING before the due time) | missing, WARNING | missing, MEDIUM | not noticed | PENDING |

  A marker of today that cannot be read counts as none for the officer and the drift check, and as present for the control tower, which asks only for the date of the file.

- OF-S071 FACT: the dashboard's job list, which no page shows (OF-S063), gives these four jobs as PENDING on every trading day, whatever they did, because it reads heartbeats only. For `evidence_backup` (HB-S062) the control tower accepts the marker, while the officer and the drift check report it missing and that list gives PENDING.
- OF-S069 FACT: the tables compare the code of the five readers; whether they ever differed on a live day is UNKNOWN (HB-U01).

## 9. Points for the AUDIT (no classification)

- OF-P01: the live report does not use the functional status, PARTIAL, or the e-mail warning, while texts say it does (OF-S013; HB-S018).
- OF-P02: the disabled `daily_report` in every report (OF-S012).
- OF-P03: severity without `critical`; a permanent CRITICAL through one job (OF-S014, OF-S015).
- OF-P04: the marker name of `db_retention_vacuum` (OF-S016).
- OF-P05: weekend runs without a reader (OF-S018).
- OF-P06: a CRITICAL briefing without its reason, an evening Telegram without the reasons of the roster check and the security watcher, and a critical pre-flight result that does not raise the briefing (OF-S014, OF-S028, OF-S029).
- OF-P07: SUCCESS after a failed delivery; the Telegram form that is never used (OF-S008, OF-S027).
- OF-P08: the drift check: "OK" without a comparison; cases it does not see; the officer that it says it watches (OF-S031, OF-S032, OF-S035).
- OF-P09: the drift check's and the officer's own failure without a message, and a WARNING that can be lost (OF-S002, OF-S033).
- OF-P10: the watchdog: any status, missing database, catch-up run, no test (OF-S041, OF-S044, OF-S046, OF-S047).
- OF-P11: five readers with different judgements of one sign; four jobs that the dashboard's job list gives as PENDING on every trading day; an earlier FAILED row that one reader keeps (section 8).
- OF-P12: `--check-change`: no schedule, comparison by script, a difference whenever the live crontab equals the committed one (OF-S025).
- OF-P13: stale times in texts and fixed times in the renderer; fixed words in the roster check (OF-S005, OF-S020, OF-S039).
